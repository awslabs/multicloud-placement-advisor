"""Recompute: the full, deterministic scoring from the user's reviewed numbers, with no AI calls.

The flow has two steps. The analysis (with AI) proposes tiers and numbers; the user reviews and adjusts
them on the Review & Adjust screen and clicks Accept and Continue; then ``recompute`` (POST /api/v1/recompute)
calculates the scores from those final numbers. It runs the same scoring engine as an analysis, but takes the
user's reviewed factor contributions, requirement assessments and gravity scores as input instead of calling
Bedrock.

The scoring maths lives only in the Python engine (src/engine), so the frontend does not re-implement the
multi-criteria scoring: it sends the final numbers here.
"""

from __future__ import annotations

import logging
from typing import Any

from fastapi import HTTPException

from app.knowledge_loader import load_knowledge
from app.models.requests import RecomputeRequest
from app.models.responses import AnalysisResponse
from src.engine.ai_failure import AnalysisFailed
from src.engine.calculator import (
    calculate_driver_assessments,
    calculate_driver_difficulty,
    calculate_factor_assessments,
    calculate_overall_alignment,
)
from src.engine.provider_analyzer import analyze_provider_fit

logger = logging.getLogger(__name__)


def _factor_contributions_map(
    overrides: list[Any],
) -> dict[str, dict[str, dict[str, Any]]]:
    """Convert the flat contribution list into {question_id: {factor_id: entry}}.

    Entries with source "user" are user overrides: the ``override`` flag tells the engine that a user override
    wins over every other source, including the magnitude for a "No". Entries with source "ai" carry the
    analysis AI's value through unchanged (recompute makes no AI calls), so the engine applies them as AI
    values. Entries with source "not_linked" become ``{"not_linked": True}``.
    """
    out: dict[str, dict[str, dict[str, Any]]] = {}
    for c in overrides:
        if getattr(c, "source", "user") == "not_linked":
            entry_nl: dict[str, Any] = {"not_linked": True, "override": False}
            if getattr(c, "rationale", ""):
                entry_nl["rationale"] = c.rationale
            out.setdefault(c.question_id, {})[c.factor_id] = entry_nl
            continue
        entry: dict[str, Any] = {
            "tier": c.tier,
            "value": c.value,
            "override": getattr(c, "source", "user") == "user",
        }
        # Carry the rationale through to the engine, which attaches it to the contributing_questions entry.
        rationale = getattr(c, "rationale", "") or ""
        if rationale:
            entry["rationale"] = rationale
        link_rationale = getattr(c, "link_rationale", "") or ""
        if link_rationale and getattr(c, "source", "user") == "ai":
            entry["link_rationale"] = link_rationale
        out.setdefault(c.question_id, {})[c.factor_id] = entry
    return out


def _gravity_score_maps(
    scores: list[Any],
) -> tuple[dict[tuple[str, str], dict[str, Any]], dict[tuple[str, str], dict[str, Any]]]:
    """Split reviewed gravity scores into (user overrides, analysis AI scores).

    Both are keyed by (question_id, named provider). User scores win over every other source; AI scores are
    the analysis values carried through unchanged (recompute makes no AI calls), so the engine keeps them.
    """
    user: dict[tuple[str, str], dict[str, Any]] = {}
    ai: dict[tuple[str, str], dict[str, Any]] = {}
    for o in scores:
        target = ai if getattr(o, "source", "user") == "ai" else user
        target[(o.question_id, o.provider)] = {"score": o.score, "tier": o.tier, "rationale": o.rationale}
    return user, ai


def _load_factor_knowledge(factors: list[dict[str, Any]]) -> dict[str, str]:
    """Load each factor's knowledge markdown (``factors/<id>``), keyed by factor id.

    Used for the ROC (Rank-Order-Centroid) magnitude of an unvalidated "Yes", computed at runtime from the
    factor's examples (shipped and organisational).
    """
    knowledge: dict[str, str] = {}
    for f in factors:
        fid = f["id"]
        md = load_knowledge(f"factors/{fid}")
        if md:
            knowledge[fid] = md
    return knowledge


def recompute(request: RecomputeRequest) -> AnalysisResponse:
    """Run the deterministic scoring from the user's reviewed final numbers and return the accepted result.

    The configuration is read again (``force_refresh``) and the request is validated as an analysis request.

    Raises:
        HTTPException: 422 for an invalid request, 500 for any unexpected failure.
        AnalysisFailed: A validated gravity link has no AI score (there is no fallback).
    """
    # Import through the analysis service so test monkeypatches on config loading apply.
    from app.services import analysis_service as _svc

    try:
        snapshot = _svc._get_config_snapshot(force_refresh=True)
        # RecomputeRequest carries the same workload_context, question_responses and driver_priorities fields
        # as an analysis request, so the analysis validation applies.
        _svc._validate_analysis_request(request, snapshot)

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
        ) = _svc._prepare_analysis_inputs(request, snapshot)

        # --- Factor scoring with the user's reviewed contributions (no AI) ---
        factor_contributions = _factor_contributions_map(request.factor_contributions)
        factor_knowledge = _load_factor_knowledge(factors)
        factor_assessments = calculate_factor_assessments(
            questions,
            responses,
            factors,
            factor_contributions=factor_contributions,
            factor_knowledge=factor_knowledge,
            unvalidated_roc=True,
        )

        # --- Requirement assessments come straight from the reviewed input ---
        # A requirement carries source="user" only when the user changed it in Review & Adjust (the frontend
        # sets this per requirement); untouched AI-assessed requirements keep their AI provenance.
        requirement_assessments = [
            {
                "requirement_id": r.requirement_id,
                "applicable": r.applicable,
                "difficulty_level": r.difficulty_level,
                "difficulty_tier": r.difficulty_tier,
                "informing_questions": list(r.informing_questions),
                "activated_drivers": dict(r.activated_drivers),
                "notes": r.notes,
                # Per-question values travel through so the stored result is complete (a later
                # Review & Adjust seeds from them; nothing is defaulted).
                "informing_question_tiers": dict(r.informing_question_tiers),
                "informing_question_scores": dict(r.informing_question_scores),
                "informing_question_rationales": dict(r.informing_question_rationales),
                # The AI's evidence for its links passes through to the result (Results, saved reports).
                "informing_question_quotes": dict(r.informing_question_quotes),
                "informing_question_conditions": dict(r.informing_question_conditions),
                # Why each Yes answer is or is not linked (the AI's judgement): carried unchanged to the result.
                "link_assessments": {q: la.model_dump() for q, la in r.link_assessments.items()},
                **(
                    {"informing_question_unvalidated": list(r.informing_question_unvalidated)}
                    if r.informing_question_unvalidated
                    else {}
                ),
                **({"source": r.source} if getattr(r, "source", None) else {}),
            }
            for r in request.requirement_assessments
        ]

        gravity_user, gravity_ai = _gravity_score_maps(request.gravity_scores)

        # --- The rest of the scoring, as in an analysis (no AI) ---
        compounding_k = float(
            (model_config or {}).get("driver_assessment", {}).get("compounding_difficulty_k", 0.0) or 0.0
        )
        driver_difficulty = calculate_driver_difficulty(
            requirements,
            requirement_assessments,
            drivers,
            default_difficulty=0,
            compounding_k=compounding_k,
        )
        driver_assessments = calculate_driver_assessments(
            drivers,
            factor_assessments,
            driver_difficulty,
            priorities,
            synergies,
            model_config,
            questions=questions,
            factors=factors,
        )
        overall_result = calculate_overall_alignment(
            driver_assessments,
            priorities,
            drivers,
            model_config=model_config,
        )
        provider_analysis = analyze_provider_fit(
            responses,
            questions,
            request.workload_context.current_provider,
            overall_result.overall_score,
            priorities,
            drivers,
            {item.factor_id: {"score": item.score} for item in factor_assessments},
            model_config,
            request.workload_context.target_platforms,
            gravity_overrides=gravity_user,
            ai_scores=gravity_ai,
            question_knowledge=_svc.question_knowledge_for(responses),
            provider_labels=request.workload_context.provider_labels,
            workload_name=request.workload_context.name,
        )

        ai_metadata = {
            "component": "recompute",
            "outcome": "recomputed",
            "degraded": False,
            "result_count": len(requirement_assessments),
        }
        question_impacts = _svc._build_question_impacts(request, questions, factors)
        response = _svc._build_response(
            request,
            snapshot,
            factor_assessments,
            driver_assessments,
            overall_result,
            provider_analysis,
            requirement_assessments,
            ai_metadata,
            False,
            question_impacts,
            questions,
            factors,
            drivers,
            requirements,
            priorities,
        )
        # The run that produced the AI values, unchanged: recompute makes no AI calls.
        response.run_record = request.run_record.model_dump()
        logger.info(
            "recompute_completed targets=%d contributions=%d requirements=%d",
            len(request.workload_context.target_platforms),
            len(request.factor_contributions),
            len(requirement_assessments),
        )
        return response

    except (HTTPException, AnalysisFailed):
        raise  # AnalysisFailed: a validated gravity link has no AI score (no fallback)
    except Exception as exc:
        logger.error("recompute_failed failure_type=%s", type(exc).__name__)
        raise HTTPException(status_code=500, detail="Recompute failed") from exc
