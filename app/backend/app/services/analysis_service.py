"""The analysis: request validation, the AI stages and the review-stage result.

``run_analysis`` is the entry point (called by routes/analysis.py, directly or from the job worker in
job_service). It validates the request against the configuration snapshot, runs the parallel AI stages
(services/analysis_stages.py), and returns the review-stage result: only what Review & Adjust needs. The full
calculation from the reviewed numbers runs later in recompute_service, which reuses the validation, input
preparation and response builders here (``_build_response`` builds the accepted result).
"""

import json
import logging
from datetime import UTC, datetime
from typing import Any

from fastapi import HTTPException

from app.knowledge_loader import load_knowledge
from app.models.requests import (
    TOTAL_ANSWER_MAX_CHARS,
    AnalysisRequest,
    QuestionResponseRequest,
    _normalize_target_provider,
)
from app.models.responses import AnalysisResponse
from app.questions import flatten_questions
from app.services.analysis_stages import StageInputs, run_stages
from app.services.run_record import new_run_record
from src.engine import readiness
from src.engine.ai_failure import AnalysisFailed
from src.engine.ai_requirement_analyzer import AIRequirementAnalyzer as _CanonicalAIRequirementAnalyzer
from src.engine.answers import answer_shape_error
from src.engine.calculator import (
    calculate_factor_assessments,
    driver_bound_breakdown,
    factor_effect,
    resolve_requirement_assessment,
)
from src.engine.driver_weights import factor_weights
from src.engine.factor_impact import answer_signs, neutral_factor_ids
from src.engine.gravity_extractor import extract_comprehensive_gravity
from src.engine.gravity_extractor import tier_bands as gravity_tier_bands
from src.engine.priority_scale import priority_max, priority_range
from src.models.schema import (
    ExistingCloudFootprint,
    OperatingModel,
    QuestionResponse,
    WorkloadContext,
)
from src.utils.analysis_budget import AnalysisRun

logger = logging.getLogger(__name__)


# ── Accessors through the service seam ──────────────────────────────────────
# Tests monkeypatch ``_config.get_config_snapshot``, ``_config.AIRequirementAnalyzer`` and
# ``_config.BedrockToolCaller`` (services/_config.py). They are looked up through that module at call time
# so the patches take effect.


def _get_stage_caller():
    """Return a Bedrock tool caller for the parallel AI stages, through the service seam."""
    from app.services import _config

    return _config.BedrockToolCaller()


def _get_config_snapshot(**kwargs):
    """Return the configuration snapshot through the service seam."""
    from app.services import _config

    return _config.get_config_snapshot(**kwargs)


def _get_ai_requirement_analyzer_class():
    """Return the AIRequirementAnalyzer class through the service seam."""
    from app.services import _config

    return getattr(_config, "AIRequirementAnalyzer", _CanonicalAIRequirementAnalyzer)


# ── Helpers ─────────────────────────────────────────────────────────────────

# ── Request validation ──────────────────────────────────────────────────────


def _require_configured_driver_ids(priorities: dict[str, int], drivers: list[dict[str, Any]]) -> None:
    """Require one priority for every configured driver and none for any other id.

    Raises:
        HTTPException: 422 naming the missing and the unknown driver ids.
    """
    configured = {driver["id"] for driver in drivers}
    missing = sorted(configured - set(priorities))
    unknown = sorted(set(priorities) - configured)
    if missing or unknown:
        parts = ([f"missing {', '.join(missing)}"] if missing else []) + (
            [f"unknown {', '.join(unknown)}"] if unknown else []
        )
        raise HTTPException(
            status_code=422,
            detail=f"driver_priorities must have one priority for each configured driver ({'; '.join(parts)})",
        )


def _validate_analysis_request(
    request: AnalysisRequest,
    snapshot: Any | None = None,
) -> Any:
    """Validate an analysis (or recompute) request against the configuration; return the snapshot used.

    Checks at least two distinct targets, one priority for exactly the configured drivers, priorities inside the
    configured priority range, known and
    unduplicated question ids, each answer's shape for its question type, and the serialized size of the
    answers (TOTAL_ANSWER_MAX_CHARS). Reads the configuration again when no ``snapshot`` is given.

    Raises:
        HTTPException: 422 for the first check that fails.
    """
    canonical_targets = []
    try:
        for target in request.workload_context.target_platforms or []:
            if not isinstance(target, str):
                raise ValueError("target_platforms entries must be strings")
            canonical_targets.append(_normalize_target_provider(target))
    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid target_platforms: {exc}",
        ) from exc
    if len(set(canonical_targets)) < 2:
        raise HTTPException(
            status_code=422,
            detail=("target_platforms must contain at least two distinct providers " "after normalization"),
        )

    snapshot = snapshot or _get_config_snapshot(force_refresh=True)
    configured_drivers = snapshot.configs["drivers.json"].get("drivers") or []
    priorities = request.driver_priorities.model_dump()
    _require_configured_driver_ids(priorities, configured_drivers)
    low, high = priority_range(configured_drivers)
    for driver_id, value in priorities.items():
        if not low <= value <= high:
            raise HTTPException(
                status_code=422,
                detail=f"driver_priorities {driver_id} is {value}; the configured priority range is {low} to {high}",
            )
    known_question_ids = {
        question["id"]: question for question in flatten_questions(snapshot.configs["questions.json"])
    }
    seen_question_ids = set()
    for qr in request.question_responses:
        if qr.question_id in seen_question_ids:
            raise HTTPException(
                status_code=422,
                detail=f"Duplicate question response: {qr.question_id}",
            )
        if qr.question_id not in known_question_ids:
            raise HTTPException(
                status_code=422,
                detail=f"Unknown question response: {qr.question_id}",
            )
        shape_error = answer_shape_error(known_question_ids[qr.question_id], qr)
        if shape_error:
            raise HTTPException(status_code=422, detail=shape_error)
        seen_question_ids.add(qr.question_id)

    prompt_input = json.dumps(
        [response.model_dump(mode="json") for response in request.question_responses],
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    if len(prompt_input) > TOTAL_ANSWER_MAX_CHARS:
        raise HTTPException(
            status_code=422,
            detail=(
                f"Serialized question response input is {len(prompt_input)} bytes; " f"max {TOTAL_ANSWER_MAX_CHARS}."
            ),
        )
    return snapshot


# ── Input preparation ────────────────────────────────────────────────────────


def _prepare_analysis_inputs(request: AnalysisRequest, snapshot):
    """Read the config documents from the snapshot and convert the request into the engine's models.

    Returns (workload_context, responses, priorities, questions, requirements,
    factors, drivers, synergies, model_config).
    """
    questions = flatten_questions(snapshot.configs["questions.json"])
    requirements = snapshot.configs["requirements.json"].get("requirements", [])
    factors = snapshot.configs["factors.json"].get("factors", [])
    drivers = snapshot.configs["drivers.json"].get("drivers", [])
    synergies = snapshot.configs["synergies.json"].get("synergies", [])
    model_config = snapshot.configs["model_config.json"]

    objectives = [request.workload_context.business_objectives] if request.workload_context.business_objectives else []
    workload_context = WorkloadContext(
        name=request.workload_context.name,
        description=request.workload_context.description,
        business_objectives=objectives,
        operating_model=OperatingModel(request.workload_context.operating_model),
        current_provider=request.workload_context.current_provider or None,
        providers=list(request.workload_context.target_platforms),
        existing_cloud_footprint=[],
    )
    if request.workload_context.current_provider:
        workload_context.existing_cloud_footprint.append(
            ExistingCloudFootprint(
                provider=request.workload_context.current_provider,
                services=request.workload_context.services,
                data_volume=request.workload_context.data_volume or "",
                region_coverage=request.workload_context.regions,
            )
        )

    responses = [
        QuestionResponse(
            question_id=item.question_id,
            answer=item.answer,
            timestamp=datetime.now(UTC),
            confidence=item.confidence,
            workload_answer=item.workload_answer,
            severity_tier=item.severity_tier,
            provider_answers=item.provider_answers,
            provider_tiers=[tier.model_dump() for tier in item.provider_tiers] if item.provider_tiers else None,
        )
        for item in request.question_responses
    ]
    priorities = request.driver_priorities.model_dump()

    return (
        workload_context,
        responses,
        priorities,
        questions,
        requirements,
        factors,
        drivers,
        synergies,
        model_config,
    )


# ── Scoring pipeline ────────────────────────────────────────────────────────


def question_knowledge_for(responses) -> dict[str, str]:
    """Return the knowledge markdown per answered question (used for the ROC score of an unvalidated gravity link)."""
    ids = {
        getattr(r, "question_id", None) or (r.get("question_id") if isinstance(r, dict) else None) for r in responses
    }
    return {qid: load_knowledge(qid) or "" for qid in ids if qid}


def _run_requirement_analysis(request, responses, questions, requirements, priorities, drivers, budget_s=None):
    """Run the AI requirement analysis (one of the parallel stages). Returns (assessments, metadata).

    Gives the analyzer each answer's Pass 1 verdict (tier and supporting evidence) as data, and the full
    knowledge file per question (the analyzer extracts the Severity Test). A failure to start is returned as
    failed stage metadata, not raised.
    """
    try:
        validated = {
            item.question_id: {"tier": item.severity_tier, "evidence": item.supporting_evidence}
            for item in request.question_responses
            if item.severity_tier
        }
        knowledge_by_question = {
            item.question_id: load_knowledge(item.question_id) or "" for item in request.question_responses
        }
        logger.info("analysis_knowledge validated=%d questions=%d", len(validated), len(knowledge_by_question))

        ai_result = _get_ai_requirement_analyzer_class()().analyze_requirements(
            responses,
            questions,
            requirements,
            driver_priorities=priorities,
            drivers=drivers,
            knowledge_context=knowledge_by_question,
            validated=validated,
            budget_s=budget_s,
        )
        # The link assessments travel with the stage metadata to the pipeline, which moves them onto the
        # requirements (they are not stage metadata: see _run_review_pipeline).
        return ai_result.assessments, {**ai_result.metadata, LINK_ASSESSMENTS_KEY: ai_result.link_assessments}
    except Exception as exc:
        logger.warning(
            "ai_requirement_analysis_setup_failed failure_type=%s",
            type(exc).__name__,
        )
        from src.engine.ai_failure import cause_from

        return [], {
            "component": "requirement_analysis",
            "outcome": "failed",
            "degraded": True,
            "result_count": 0,
            "failures": [cause_from("requirement_analysis", exc, "requirement analysis could not start").as_dict()],
        }


def _run_review_pipeline(
    request: AnalysisRequest,
    workload_context,
    responses,
    priorities,
    questions,
    requirements,
    factors,
    drivers,
    synergies,
    model_config,
    run: AnalysisRun | None = None,
):
    """Run the AI stages and derive only what Review & Adjust shows.

    Returns (factor_assessments, requirement_assessments, review_gravity, ai_metadata, ai_degraded).
    No driver, readiness or provider calculation happens here: that runs once, on Accept
    and continue (recompute_service), from the reviewed result.
    """
    # Load each factor's knowledge markdown: the AI factor tiering stage judges Yes answers against its
    # Magnitude Test, and an unvalidated "Yes" is ROC-scored from its examples (the AI never assesses a "No").
    factor_knowledge = {}
    for f in factors:
        fid = f["id"]
        md = load_knowledge(f"factors/{fid}")
        if md:
            factor_knowledge[fid] = md

    # The AI stages run in parallel (requirements, factor tiering, provider scoring) inside the run's budget.
    run = run or AnalysisRun.starting_now()
    run.progress("ai_stages")
    budget_s = run.stage_budget_s()
    stages = run_stages(
        StageInputs(
            responses=responses,
            questions=questions,
            factors=factors,
            factor_knowledge=factor_knowledge,
            target_platforms=list(request.workload_context.target_platforms),
            current_provider=request.workload_context.current_provider or "",
            run_requirements=lambda: _run_requirement_analysis(
                request, responses, questions, requirements, priorities, drivers, budget_s
            ),
            caller_factory=_get_stage_caller,
            budget_s=budget_s,
            gravity_tier_bands=gravity_tier_bands(model_config),
        )
    )
    # There are no fallback numbers: any AI stage that did not produce a usable result fails the analysis
    # with its causes, and the user or the eval retries.
    causes = stages.failures()
    if causes:
        raise AnalysisFailed(causes)
    run.progress("scoring")
    # Every configured requirement, each with why each Yes answer is or is not linked to it (Review & Adjust).
    link_assessments = stages.requirement_metadata.pop(LINK_ASSESSMENTS_KEY, None) or {}
    requirement_assessments = attach_link_assessments(
        all_requirements(stages.requirement_assessments, requirements), link_assessments
    )
    ai_metadata = stages.ai_metadata()

    factor_assessments = calculate_factor_assessments(
        questions,
        responses,
        factors,
        factor_contributions=stages.factor_contributions,
        factor_knowledge=factor_knowledge,
        unvalidated_roc=True,
    )
    logger.info("factor_assessment_completed count=%d", len(factor_assessments))

    ai_degraded = bool(stages.requirement_metadata.get("degraded", False))
    review_gravity = review_gravity_for(
        responses,
        questions,
        priorities,
        drivers,
        model_config,
        list(request.workload_context.target_platforms),
        stages.provider_scores,
        question_knowledge_for(responses),
        request.workload_context.current_provider,
    )
    logger.info(
        "analysis_review_inputs_completed factors=%d requirements=%d degraded=%s",
        len(factor_assessments),
        sum(1 for a in requirement_assessments if a.get("informing_questions")),
        ai_metadata["degraded"],
    )
    return factor_assessments, requirement_assessments, review_gravity, ai_metadata, ai_degraded


def review_gravity_for(
    responses,
    questions,
    priorities,
    drivers,
    model_config,
    target_platforms,
    ai_scores,
    question_knowledge,
    current_provider=None,
) -> dict[str, Any]:
    """Return the per-question, per-provider gravity for Review: {provider: {driver_id: {score, sources}}}.

    The same extraction the provider ranking uses (each ranking's ``gravity_details``), without the ranking
    or its summary. Raises AnalysisFailed as the extraction does (a validated link with no AI score).
    """
    gravity = extract_comprehensive_gravity(
        responses,
        questions,
        priorities,
        drivers,
        model_config,
        target_platforms,
        ai_scores=ai_scores,
        question_knowledge=question_knowledge,
        current_provider=current_provider,
    )
    # Target platforms first (always present), then the current provider when it is not a target:
    # its AI-scored links are reviewed and must reach the Accept calculation too.
    out = {p: gravity.get(p, {}).get("gravity_by_driver", {}) for p in target_platforms}
    for provider, data in gravity.items():
        if provider not in out and data.get("gravity_by_driver"):
            out[provider] = data["gravity_by_driver"]
    return out


# ── Question impact generation ──────────────────────────────────────────────


def _build_question_impacts(request: AnalysisRequest, questions, factors):
    """Return question_impacts: per answered question, its text, answer, linked factors and a template
    rationale for each factor (the direction of the effect, not its size)."""
    questions_by_id = {q["id"]: q for q in questions}
    factors_by_id_map = {f["id"]: f for f in factors}

    def extract_subject(q_text: str) -> str:
        """Strip the question mark and a leading phrase such as "Does the " to leave the question's subject."""
        text = q_text.rstrip("?").strip()
        for prefix in [
            "Does the ",
            "Is the ",
            "Does the organization have any issues with ",
            "Does the organization ",
            "Does the workload ",
            "Does one provider ",
        ]:
            if text.startswith(prefix):
                text = text[len(prefix) :]
                break
        return text

    def generate_rationale(question: dict, qr: QuestionResponseRequest, factor_id: str, impact: int) -> str:
        """Return a template rationale from the answer's authored direction (``impact`` +1 or -1) on the factor."""
        fac = factors_by_id_map.get(factor_id, {})
        factor_name = fac.get("name", factor_id)
        q_text = question.get("text", "").rstrip("?").strip()
        subject = extract_subject(q_text)
        answer_is_false = qr.answer is False
        # A workload answer's own text leads the rationale; a decision answer's text is per
        # provider and is shown per provider, never joined into one line.
        answer_context = (qr.workload_answer or "").strip() if qr.answer else ""

        if impact > 0 and answer_is_false:
            pos_desc = fac.get("positiveImpactDescription", "")
            reason = pos_desc.split(",")[0].split(".")[0].strip() if pos_desc else f"supports {factor_name.lower()}"
            return f"No constraint: the workload is not affected by {subject}. {reason}"
        elif impact > 0 and not answer_is_false:
            pos_desc = fac.get("positiveImpactDescription", "")
            reason = pos_desc.split(",")[0].split(".")[0].strip() if pos_desc else f"supports {factor_name.lower()}"
            return f"{answer_context or 'Yes'} — {subject}. {reason}"
        elif impact < 0 and answer_is_false:
            return f"No constraint: the workload is not affected by {subject}, but this area has limited impact on {factor_name.lower()}"
        else:
            neg_desc = fac.get("negativeImpactDescription", "")
            reason = neg_desc.split(",")[0].split(".")[0].strip() if neg_desc else f"constrains {factor_name.lower()}"
            if answer_context:
                return f"{answer_context} — {reason[0].lower()}{reason[1:]}"
            return f"Yes — {subject}. {reason[0].upper()}{reason[1:]}"

    question_impacts = {}
    for qr in request.question_responses:
        q = questions_by_id.get(qr.question_id, {})
        # The authored direction of this answer per linked factor (+1 increase, -1 decrease; neutral links
        # omitted). The applied magnitude is in factor_assessments.
        answer_key = "yes" if qr.answer else "no"
        signs = answer_signs(q, answer_key)

        impact_rationales = {}
        for fid, sign in signs.items():
            impact_rationales[fid] = generate_rationale(q, qr, fid, sign)

        question_impacts[qr.question_id] = {
            "text": q.get("text", ""),
            "short_label": q.get("shortLabel", qr.question_id),
            "answer": qr.answer,
            **({"provider_answers": qr.provider_answers} if qr.answer and qr.provider_answers else {}),
            **({"workload_answer": qr.workload_answer} if qr.answer and qr.workload_answer else {}),
            "category": q.get("category", ""),
            "decision_type": q.get("group", ""),  # the decisionPointQuestions list the question sits in
            "linked_factors": list(signs),
            # Factors the question is configured for whose impact for this answer is neutral: shown in
            # Review & Adjust as neutral, not as "not a candidate".
            "neutral_factors": neutral_factor_ids(q, answer_key),
            "impact_rationales": impact_rationales,
            "context": q.get("context", ""),
        }

    return question_impacts


# ── Response assembly ────────────────────────────────────────────────────────

REQUIREMENT_FIELD_PROVENANCE = {
    "difficulty_level": "ai_requirement_analysis",
    "notes": "ai_requirement_analysis",
    "informing_questions": "ai_requirement_analysis",
    "activated_drivers": "ai_requirement_analysis",
    "requirement_text": "configuration",
    "affected_drivers": "configuration",
    "difficulty_max": "configuration",
}


def not_activated_requirement(requirement_id: str) -> dict[str, Any]:
    """Return a requirement the analysis did not activate: no links, score 0 (Review & Adjust shows it grey)."""
    return {
        "requirement_id": requirement_id,
        "applicable": False,
        "difficulty_level": 0,
        "difficulty_tier": None,
        "informing_questions": [],
        "activated_drivers": {},
        "notes": "",
        "informing_question_tiers": {},
        "informing_question_scores": {},
        "informing_question_rationales": {},
    }


LINK_ASSESSMENTS_KEY = "link_assessments"


def attach_link_assessments(
    requirement_assessments: list[dict[str, Any]], link_assessments: dict[str, dict[str, dict[str, Any]]]
) -> list[dict[str, Any]]:
    """Return each requirement with ``link_assessments`` added.

    ``link_assessments`` maps question id to {linked, reason, decided_by} for every Yes answer the analysis
    judged for the requirement (src/engine/requirement_critique.merge_link_assessments).
    """
    return [
        {**a, "link_assessments": dict(link_assessments.get(a["requirement_id"]) or {})}
        for a in requirement_assessments
    ]


def all_requirements(
    requirement_assessments: list[dict[str, Any]], requirements: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Return every configured requirement, in config order: the activated ones as assessed, the rest not activated."""
    by_id = {a["requirement_id"]: a for a in requirement_assessments}
    return [by_id.get(r["id"]) or not_activated_requirement(r["id"]) for r in requirements]


def enrich_requirements(
    requirement_assessments: list[dict[str, Any]], requirements: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Return each assessment with its configured text, allowed drivers and band top added.

    Its activation and difficulty are resolved from its linked question scores
    (src/engine/calculator.resolve_requirement_assessment).
    """
    requirements_by_id = {r["id"]: r for r in requirements}
    enriched = []
    for ra in requirement_assessments:
        req = requirements_by_id.get(ra["requirement_id"], {})
        enriched.append(
            {
                **ra,
                **resolve_requirement_assessment(ra),
                "requirement_text": req.get("text", ""),
                "affected_drivers": req.get("affectedDrivers", []),
                "difficulty_max": req["difficultyLevel"],
                "field_provenance": dict(REQUIREMENT_FIELD_PROVENANCE),
            }
        )
    return enriched


def _build_review_response(
    request: AnalysisRequest,
    snapshot,
    factor_assessments,
    requirement_assessments,
    review_gravity,
    ai_metadata,
    question_impacts,
    requirements,
    priorities,
    run_record,
) -> AnalysisResponse:
    """Return the review-stage result: only what Review & Adjust shows; nothing else is calculated."""
    return AnalysisResponse(
        stage="review",
        factor_assessments={
            a.factor_id: {
                "score": a.score,
                "interpretation": a.interpretation,
                "contributing_questions": a.contributing_questions,
            }
            for a in factor_assessments
        },
        requirement_assessments=enrich_requirements(
            all_requirements(requirement_assessments, requirements), requirements
        ),
        review_gravity=review_gravity,
        question_impacts=question_impacts,
        driver_priorities=priorities,
        ai_metadata=ai_metadata,
        config_provenance=snapshot.provenance,
        model_configuration=_model_configuration(snapshot),
        run_record=run_record,
    )


def _model_configuration(snapshot) -> dict[str, Any]:
    """Return the configuration documents the result was produced with (saved with the report)."""
    names = ("questions", "drivers", "factors", "requirements", "model_config", "synergies")
    return {name: snapshot.configs[f"{name}.json"] for name in names}


def _build_response(
    request: AnalysisRequest,
    snapshot,
    factor_assessments,
    driver_assessments,
    overall_result,
    provider_analysis,
    requirement_assessments,
    ai_metadata,
    ai_degraded,
    question_impacts,
    questions,
    factors,
    drivers,
    requirements,
    priorities,
) -> AnalysisResponse:
    """Assemble the accepted-stage AnalysisResponse from the engine results (called by recompute_service).

    Adds the explanations the results views show: factor-to-driver weights, and per driver the working of
    its score (contributing factors, scaling range, difficulty impact and a written formula).
    """
    factors_by_id_map = {f["id"]: f for f in factors}
    drivers_by_id = {d["id"]: d for d in drivers}
    # Synergies for the scaling-range (base-score bound) breakdown, from the same snapshot the scoring used.
    synergies_config = snapshot.configs["synergies.json"].get("synergies", [])

    # Factor-to-driver weights (non-zero only).
    factor_driver_weights = {}
    for f in factors:
        driver_weights = {}
        for d in drivers:
            w = factor_weights(d).get(f["id"])
            if w is not None and w != 0:
                driver_weights[d["id"]] = {"weight": w, "driver_name": d["name"]}
        factor_driver_weights[f["id"]] = {"name": f["name"], "drivers": driver_weights}

    # Build driver details from the engine's exact intermediates.
    driver_details_map = {}
    for assessment in driver_assessments:
        d = drivers_by_id.get(assessment.driver_id, {})
        p = assessment.priority
        diff = assessment.difficulty
        fa = assessment.factor_adjustment
        driver_name = d.get("name", assessment.driver_id)

        contributing_factors = {}
        for factor_id, w in factor_weights(d).items():
            fa_obj = next(
                (item for item in factor_assessments if item.factor_id == factor_id),
                None,
            )
            if fa_obj is None:
                continue
            if w != 0:
                contribution = fa_obj.score * w
                fac_info = factors_by_id_map.get(factor_id, {})
                factor_name = fac_info.get("name", factor_id)
                effect = factor_effect(fa_obj.score, w)
                effect_text = f"has no effect on {driver_name}" if effect == "none" else f"{effect} {driver_name}"
                rationale = f"{fa_obj.score:g} × {w:g} = {contribution:+g}; this {effect_text}."

                contributing_factors[factor_id] = {
                    "effect": effect,
                    "name": factor_name,
                    "factor_score": fa_obj.score,
                    "weight": w,
                    "contribution": contribution,
                    "rationale": rationale,
                }

        factor_contribution_total = sum(item["contribution"] for item in contributing_factors.values())
        if fa >= 0:
            bound_expression = f"max(driver_max={assessment.driver_max!r}, 1)"
            mapping_bound = max(assessment.driver_max, 1.0)
        else:
            bound_expression = f"max(abs(driver_min={assessment.driver_min!r}), 1)"
            mapping_bound = max(abs(assessment.driver_min), 1.0)
        unclamped_base_score = 50.0 + (fa / mapping_bound) * 50.0

        priority_contribution = overall_result.driver_contributions.get(assessment.driver_id)
        driver_details_map[assessment.driver_id] = {
            "name": driver_name,
            "priority": p,
            "difficulty": diff,
            "factor_adjustment": fa,
            "synergy_bonus": assessment.synergy_bonus,
            "base_score": assessment.base_score,
            "difficulty_impact": assessment.difficulty_impact,
            "difficulty_divisor": assessment.difficulty_divisor,
            "driver_min": assessment.driver_min,
            "driver_max": assessment.driver_max,
            "factor_adjustment_bounds": {
                "min": assessment.driver_min,
                "max": assessment.driver_max,
            },
            # The step-by-step working behind the scaling range (base-score denominator): per linked factor,
            # its tier ceiling × this driver's weight, plus the synergy ceiling. The UI shows how the range is
            # reached and from which factors.
            "base_score_bound": driver_bound_breakdown(
                d,
                questions,
                synergies_config,
                factors,
            ),
            "final_score": assessment.alignment_score,
            "overall_weight": (priority_contribution.weight if priority_contribution else 0.0),
            "overall_weighted_contribution": (priority_contribution.contribution if priority_contribution else 0.0),
            "contributing_factors": contributing_factors,
            "formula": (
                f"factor_adjustment = Σ(factor_score × weight) "
                f"({factor_contribution_total!r}) + synergy_bonus "
                f"({assessment.synergy_bonus!r}) = {fa!r}. "
                f"base_score = clamp(50 + factor_adjustment / "
                f"{bound_expression} × 50, 0, 100) = "
                f"clamp({unclamped_base_score!r}, 0, 100) = "
                f"{assessment.base_score!r}. difficulty_impact = "
                f"1 / (1 + difficulty({diff}) / divisor"
                f"({assessment.difficulty_divisor!r})) = "
                f"{assessment.difficulty_impact!r}. final_score = "
                f"base_score({assessment.base_score!r}) × "
                f"difficulty_impact({assessment.difficulty_impact!r}) = "
                f"{assessment.alignment_score!r}. Priority {p}/{priority_max(drivers)} affects "
                "only the overall weighted mean, not this individual "
                "driver score."
            ),
        }

    enriched_assessments = enrich_requirements(requirement_assessments, requirements)
    requirements_by_id = {r["id"]: r for r in requirements}

    applicable_requirement_ids_by_driver = {
        driver["id"]: [
            assessment["requirement_id"]
            for assessment in requirement_assessments
            if resolve_requirement_assessment(assessment)["applicable"]
            and driver["id"] in requirements_by_id.get(assessment.get("requirement_id"), {}).get("affectedDrivers", [])
        ]
        for driver in drivers
    }

    def difficulty_provenance(driver_id: str) -> dict[str, Any]:
        """Return where a driver's difficulty comes from: the applicable requirements, or "no_requirements" with none
        (difficulty 0)."""
        requirement_ids = applicable_requirement_ids_by_driver.get(driver_id, [])
        source = "ai_requirement_analysis" if requirement_ids else "no_requirements"
        return {
            "source": source,
            "requirement_ids": requirement_ids,
        }

    for driver_id, details in driver_details_map.items():
        details["difficulty_provenance"] = difficulty_provenance(driver_id)

    response = AnalysisResponse(
        stage="accepted",
        overall_score=overall_result.overall_score,
        interpretation=overall_result.interpretation,
        category="multicloud",
        driver_assessments={
            assessment.driver_id: {
                "score": assessment.alignment_score,
                "priority": assessment.priority,
                "difficulty": assessment.difficulty,
                "factor_adjustment": assessment.factor_adjustment,
                "synergy_bonus": assessment.synergy_bonus,
                "base_score": assessment.base_score,
                "difficulty_impact": assessment.difficulty_impact,
                "difficulty_divisor": assessment.difficulty_divisor,
                "driver_min": assessment.driver_min,
                "driver_max": assessment.driver_max,
                "difficulty_provenance": difficulty_provenance(assessment.driver_id),
            }
            for assessment in driver_assessments
        },
        factor_assessments={
            assessment.factor_id: {
                "score": assessment.score,
                "interpretation": assessment.interpretation,
                # Per-(question, factor) contributions with their provenance, which Review & Adjust edits and
                # the downloaded report records: each entry carries question_id, impact and source (ai, user,
                # tier_max_no, roc_unvalidated or not_linked; see calculate_factor_assessments).
                "contributing_questions": assessment.contributing_questions,
            }
            for assessment in factor_assessments
        },
        provider_gravity={
            "highest_gravity_provider": provider_analysis.highest_gravity_provider,
            "current_provider": provider_analysis.current_provider,
            "migration_complexity": provider_analysis.migration_complexity,
            "migration_complexity_details": provider_analysis.migration_complexity_details,
            "equivalent_candidates": provider_analysis.equivalent_candidates,
            "gravity_max_possible": provider_analysis.gravity_max_possible,
            "lead_robustness": provider_analysis.lead_robustness,
            "gravity_spread": provider_analysis.gravity_spread,
            "provider_rankings": [
                {
                    "provider": ranking.provider,
                    "total_score": ranking.total_score,
                    "gravity_bonus": ranking.gravity_bonus,
                    "gravity_score": ranking.gravity_score,
                    "gravity_details": ranking.gravity_details,
                    "strengths": ranking.strengths,
                    "considerations": ranking.considerations,
                    "risk_sources": getattr(ranking, "risk_sources", []),
                }
                for ranking in provider_analysis.provider_rankings
            ]
            if hasattr(provider_analysis, "provider_rankings")
            else [],
        },
        question_impacts=question_impacts,
        factor_driver_weights=factor_driver_weights,
        driver_details=driver_details_map,
        driver_priorities=priorities,
        requirement_assessments=enriched_assessments,
        ai_metadata=ai_metadata,
        config_provenance=snapshot.provenance,
        # The score's band and every band, from model_config readiness: the UI renders these, so it holds no
        # thresholds of its own.
        readiness=readiness.readiness_summary(overall_result.overall_score, snapshot.configs["model_config.json"]),
        model_configuration=_model_configuration(snapshot),
    )
    return response


# ── Core analysis pipeline ──────────────────────────────────────────────────


def run_analysis(request: AnalysisRequest, run: AnalysisRun | None = None) -> AnalysisResponse:
    """Run the analysis and return the review-stage result.

    ``run`` carries the AI stages' deadline and where to report progress (the asynchronous worker passes one
    built from its Lambda's remaining time and the job heartbeat). Without it (the eval, the synchronous local
    path) the budget comes from the configured analysis timeout.

    Steps: validate the request against a fresh configuration snapshot; convert it to the engine's models;
    run the AI stages (requirements, factor tiering, provider scoring) in parallel; score the factors and
    extract the per-provider gravity for review; build the review-stage response. Driver, readiness and
    provider scores are not calculated here (see recompute_service).

    Raises:
        HTTPException: 422 for an invalid request, 500 for an unexpected failure.
        AnalysisFailed: An AI stage did not produce a usable result.
    """
    run = run or AnalysisRun.starting_now()
    run_record = new_run_record()
    try:
        run.progress("preparing")
        snapshot = _get_config_snapshot(force_refresh=True)
        _validate_analysis_request(request, snapshot)
        logger.info(
            "analysis_started response_count=%d target_count=%d config_hash=%s",
            len(request.question_responses),
            len(request.workload_context.target_platforms),
            snapshot.config_hash,
        )

        (
            workload_context,
            responses,
            priorities,
            questions,
            requirements,
            factors,
            drivers,
            synergies,
            model_config,
        ) = _prepare_analysis_inputs(request, snapshot)

        (
            factor_assessments,
            requirement_assessments,
            review_gravity,
            ai_metadata,
            _ai_degraded,
        ) = _run_review_pipeline(
            request,
            workload_context,
            responses,
            priorities,
            questions,
            requirements,
            factors,
            drivers,
            synergies,
            model_config,
            run,
        )

        run.progress("finishing")
        question_impacts = _build_question_impacts(request, questions, factors)
        response = _build_review_response(
            request,
            snapshot,
            factor_assessments,
            requirement_assessments,
            review_gravity,
            ai_metadata,
            question_impacts,
            requirements,
            priorities,
            run_record,
        )
        logger.info(
            "analysis_completed stage=review target_count=%d requirements_activated=%d degraded=%s",
            len(request.workload_context.target_platforms),
            len(requirement_assessments),
            ai_metadata["degraded"],
        )
        return response

    except HTTPException:
        raise
    except AnalysisFailed as failed:
        logger.warning("analysis_ai_failed kind=%s causes=%s", failed.kind, failed.summary())
        raise
    except Exception as exc:
        logger.error("analysis_failed failure_type=%s", type(exc).__name__)
        raise HTTPException(status_code=500, detail="Analysis failed") from exc
