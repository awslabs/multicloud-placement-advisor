"""Deterministic scoring: factor scores, driver difficulty, driver scores and the overall readiness score.

No AI calls are made here. The analysis and recompute services pass in the configuration (questions, factors,
requirements, drivers, synergies, model_config) and the AI or user-reviewed values, and get back dataclasses from
``src/models/schema.py``. Entry points, in pipeline order:

- ``calculate_factor_assessments``: each factor's score from the answers;
- ``calculate_driver_difficulty``: each driver's difficulty from the activated requirements;
- ``calculate_driver_assessments``: each driver's 0-100 score (bounds from ``compute_driver_bounds``);
- ``calculate_overall_alignment``: the priority-weighted overall readiness score and its band.
"""

import logging
import math
import operator
from typing import Any

from src.engine import answers, readiness
from src.engine.ai_failure import CONFIG, AnalysisFailed, Cause
from src.engine.driver_weights import factor_weights
from src.engine.factor_impact import answer_signs, linked_factor_ids, tier_for
from src.engine.priority_scale import priority_max
from src.engine.unvalidated import UNVALIDATED_RATIONALE, is_validated
from src.models.schema import (
    AlignmentCalculationResult,
    DriverAssessment,
    DriverContribution,
    FactorAssessment,
)

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Named constants
# ---------------------------------------------------------------------------

NOT_LINKED_SOURCE = "not_linked"  # the factor stage found no plausible link for this answer: impact 0
NEUTRAL_SCORE = 50.0
MAX_SCORE = 100.0
SOFT_CEILING_HEADROOM = 5.0

# Factor score interpretation thresholds: (lower_bound as a multiple of the factor's Large max L, template).
# One question-factor contribution is at most L, so a factor total of L is about one strong answer's worth
# (L = 10 gives 10 / 5 / 2). Evaluated top-down; first match where score > lower_bound x L wins.
# Positive thresholds use pos_desc, negative use neg_desc.
FACTOR_THRESHOLDS = [
    (1.0, "Very strong positive: {}"),
    (0.5, "Strong positive: {}"),
    (0.2, "Moderate positive: {}"),
    (-0.2, "Neutral - minimal influence on placement decision."),
    (-0.5, "Moderate negative: {}"),
    (-1.0, "Strong negative: {}"),
]
FACTOR_FLOOR_TEMPLATE = "Very strong negative: {}"

# Operator dispatch for synergy condition evaluation
OP_MAP = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
}


def _normalize_yes_no_answer(answer: Any) -> bool | None:
    """Return the definitive Yes/No: ``answer`` when it is a boolean, else None (not an answer)."""
    return answer if isinstance(answer, bool) else None


def calculate_factor_assessments(
    questions: list[dict[str, Any]],
    responses: list[Any],
    factors: list[dict[str, Any]],
    factor_contributions: dict[str, dict[str, dict[str, Any]]] | None = None,
    factor_knowledge: dict[str, str] | None = None,
    unvalidated_roc: bool = False,
) -> list[FactorAssessment]:
    """Calculate factor assessments from question responses.

    The factor score is a pure sum: for each answered linked (question, factor) whose answer is not
    neutral, a signed magnitude is added and recorded in contributing_questions with its source and
    tier. The sign comes from the question's authored ``affectedFactors.<F>.<answer>.impact``
    (increase / decrease / neutral); the magnitude never comes from config:

    - ``factor_contributions`` (optional): per-(question, factor) values, shape
      ``{question_id: {factor_id: {"tier": str, "value": int, "override"?: bool}}}`` — the AI's
      tiering of a validated "yes", or a user override from Review & Adjust (``override`` True).
    - ``factor_knowledge`` (optional): ``{factor_id: markdown}`` for the live factor knowledge files,
      used only for the unvalidated-"yes" ROC (Rank Order Centroid) magnitude. A positive "no" earns
      the factor's tier maximum (``tierBands.Large.max``); a neutral "no" adds nothing.
    - ``unvalidated_roc`` (the analysis and recompute paths set it): a "yes" that did not complete
      Pass 1 validation, or has no detail to judge, is never AI-sized; its magnitude is the factor's
      ROC, source "roc_unvalidated". Without the factor's knowledge there is nothing to compute it
      from, and the analysis fails (no fallback).

    A contribution with no magnitude source raises AnalysisFailed (code ``no_magnitude``): there is
    no authored number to fall back on. An unvalidated "yes" whose factor has no tiered examples
    raises AnalysisFailed (code ``roc_unavailable``). Every contribution carries a tier: the AI's or the user's,
    or, for ROC and the tier maximum, the band the magnitude falls in (``tier_for``).
    """
    factor_contributions = factor_contributions or {}
    factor_knowledge = factor_knowledge or {}
    # Per-factor tier bands from factors.json, the one source for tier numbers.
    factor_tier_bands: dict[str, Any] = {f["id"]: f["tierBands"] for f in factors}

    def _factor_tier_max(factor_id: str) -> float:
        """Return the factor's positive maximum, the top of its Large band (``tierBands.Large.max``).

        Read per factor from factors.json (``tierBands`` is required and validated), so changing a
        factor's Large band in config moves its positive-"no" credit with it.
        """
        return float(factor_tier_bands[factor_id]["Large"]["max"])

    def _tier_max_magnitude(factor_id: str) -> int | None:
        """Return the magnitude credited to a positive "no": the factor's tier maximum.

        Having none of the harms a question probes is maximum readiness on that factor, with
        no remaining drag the questions can see, so the absence earns the factor's full positive
        reach (its Large-band max), not an average over the factor's examples.
        """
        return int(round(_factor_tier_max(factor_id)))

    # An unvalidated "yes" is sized by the ROC over the factor's tiered examples: a present but
    # unvalidated problem is not lifted to the ceiling. Cached per factor from the knowledge markdown.
    _roc_mag_cache: dict[str, int | None] = {}

    def _roc_magnitude(factor_id: str) -> int | None:
        if factor_id not in _roc_mag_cache:
            md = factor_knowledge.get(factor_id)
            _roc_mag_cache[factor_id] = _factor_roc_magnitude(md, factor_tier_bands[factor_id]) if md else None
        return _roc_mag_cache[factor_id]

    _roc_breakdown_cache: dict[str, dict[str, Any] | None] = {}

    def _roc_breakdown(factor_id: str) -> dict[str, Any] | None:
        """Return the ROC working behind an unvalidated-"yes" magnitude (counts, weights, terms, result)."""
        if factor_id not in _roc_breakdown_cache:
            md = factor_knowledge.get(factor_id)
            _roc_breakdown_cache[factor_id] = _factor_roc_breakdown(md, factor_tier_bands[factor_id]) if md else None
        return _roc_breakdown_cache[factor_id]

    _no_breakdown_cache: dict[str, dict[str, Any] | None] = {}

    def _tier_max_breakdown(factor_id: str) -> dict[str, Any] | None:
        """Return the working behind a positive-"no" credit: the factor's tier maximum.

        A clean "no" means the workload has none of the harms the question probes, so it earns
        this factor's full positive reach (its Large-band max). ``result`` is the magnitude, the
        same key the ROC breakdown uses, so readers of ``magnitude_breakdown`` treat both alike.
        """
        if factor_id not in _no_breakdown_cache:
            tier_max = int(round(_factor_tier_max(factor_id)))
            self_explaining = (
                "None of the harms this question probes are present, so the factor is "
                f"credited with its configured tier maximum ({tier_max})."
            )
            _no_breakdown_cache[factor_id] = {
                "method": "tier_maximum",
                "tier_max": tier_max,
                "result": tier_max,
                "equation": f"absence of harm → configured tier maximum = {tier_max}",
                "explanation": self_explaining,
            }
        return _no_breakdown_cache[factor_id]

    factor_scores: dict[str, dict] = {}

    for factor in factors:
        factor_scores[factor["id"]] = {"score": 0, "questions": []}

    # A response is an object with question_id and answer attributes, or a dict with those keys.
    for response in responses:
        q_id = response.question_id if hasattr(response, "question_id") else response["question_id"]
        question = next((q for q in questions if q["id"] == q_id), None)
        if not question:
            continue

        answer = response.answer if hasattr(response, "answer") else response["answer"]

        # Only yes/no questions link to factors: affectedFactors records an impact per "yes" and "no".
        if question.get("responseType") != "yes_no":
            continue
        normalized_answer = _normalize_yes_no_answer(answer)
        if normalized_answer is None:
            logger.warning(
                "unsupported_yes_no_answer question_id=%s answer_type=%s",
                q_id,
                type(answer).__name__,
            )
            continue
        signs = answer_signs(question, "yes" if normalized_answer else "no")

        q_contribs = factor_contributions.get(q_id, {})
        unvalidated_yes = (
            unvalidated_roc and normalized_answer is True and (not is_validated(response) or not _has_detail(response))
        )

        # Apply each non-neutral link: authored sign, magnitude from user / ROC / tier max / AI.
        for factor_id, sign in signs.items():
            if factor_id not in factor_scores:
                continue
            ai_contribution = q_contribs.get(factor_id)
            # Positive-"no" credit is the factor's tier maximum (absence of harm is maximum
            # readiness on that factor). An unvalidated "yes" takes the ROC magnitude: a present
            # but unvalidated problem is not a worst case, so it is not lifted to the ceiling.
            tier_max_no = _tier_max_magnitude(factor_id)
            roc_yes = _roc_magnitude(factor_id)
            if unvalidated_yes and roc_yes is None:
                raise AnalysisFailed(
                    [
                        Cause(
                            "factor_tiering",
                            "roc_unavailable",
                            CONFIG,
                            "factor knowledge has no tiered examples",
                            (f"{q_id}/{factor_id}",),
                        )
                    ]
                )
            impact, source = _resolve_factor_impact(
                sign=sign,
                is_yes=(normalized_answer is True),
                ai_contribution=ai_contribution,
                roc_magnitude=tier_max_no,
                unvalidated_magnitude=roc_yes,
                unvalidated=unvalidated_yes,
            )
            if source is None:
                raise AnalysisFailed(
                    [Cause("factor_scoring", "no_magnitude", CONFIG, "no magnitude source", (f"{q_id}/{factor_id}",))]
                )
            factor_scores[factor_id]["score"] += impact
            entry: dict[str, Any] = {
                "question_id": q_id,
                "impact": impact,
                "source": source,
                "tier": _contribution_tier(source, impact, ai_contribution, factor_tier_bands[factor_id]),
            }
            if source == NOT_LINKED_SOURCE:
                entry["sign"] = sign  # the authored direction, so a reviewer who links it sees which way it moves
            # A user, AI or not-linked contribution carries its own rationale (for a user override, the
            # reason the user gave), so the UI shows it instead of the authored default rationale.
            if source in ("user", "ai", NOT_LINKED_SOURCE) and isinstance(ai_contribution, dict):
                user_rationale = ai_contribution.get("rationale")
                if isinstance(user_rationale, str) and user_rationale.strip():
                    entry["rationale"] = user_rationale.strip()
                link_rationale = ai_contribution.get("link_rationale")
                if source == "ai" and isinstance(link_rationale, str) and link_rationale.strip():
                    entry["link_rationale"] = link_rationale.strip()
            # Attach the working behind the basis of this contribution: when it applied directly, and
            # also when a user override replaced it, so the UI can still show it ("you set +8; absence
            # credit was +10"). A positive "no" is the tier-maximum absence credit; an unvalidated "yes"
            # is the ROC over the factor's examples.
            is_positive_no = (normalized_answer is False) and (sign > 0)
            if source == "roc_unvalidated":
                entry["rationale"] = f"{UNVALIDATED_RATIONALE}."
            elif source == "tier_max_no":
                bd = _tier_max_breakdown(factor_id)
                if bd is not None:
                    entry["rationale"] = bd.get("explanation")
            if source == "tier_max_no" or (source == "user" and is_positive_no):
                bd = _tier_max_breakdown(factor_id)
                if bd is not None:
                    entry["magnitude_breakdown"] = bd
            elif source == "roc_unvalidated" or (source == "user" and unvalidated_yes):
                bd = _roc_breakdown(factor_id)
                if bd is not None:
                    entry["magnitude_breakdown"] = bd
            factor_scores[factor_id]["questions"].append(entry)

    assessments = []
    for factor in factors:
        data = factor_scores[factor["id"]]
        assessments.append(
            FactorAssessment(
                factor_id=factor["id"],
                score=float(data["score"]),
                contributing_questions=data["questions"],
                interpretation=_interpret_factor_score(factor, data["score"]),
            )
        )

    return assessments


def _has_detail(response: Any) -> bool:
    """Return True when a "yes" carries text for the AI to judge (src/engine/answers.py); a bare "yes" has none."""
    return answers.has_detail(response)


def _factor_roc_breakdown(
    markdown: str,
    tier_bands: dict[str, Any],
) -> dict[str, Any] | None:
    """Return the ROC module's working (counts, ranked tiers, weights, terms, result)."""
    from src.engine.factor_no_magnitude import roc_magnitude_breakdown

    return roc_magnitude_breakdown(markdown, tier_bands)


def _contribution_tier(
    source: str,
    impact: float,
    contribution: dict[str, Any] | None,
    tier_bands: dict[str, Any],
) -> str:
    """Return the tier a contribution carries.

    That is the AI's or the user's chosen tier, else (ROC, tier maximum) the band its magnitude falls in,
    so every contribution has one. A not-linked contribution carries "None".
    """
    if source == NOT_LINKED_SOURCE:
        return "None"
    chosen = contribution.get("tier") if source in ("user", "ai") and isinstance(contribution, dict) else None
    if chosen in ("Small", "Medium", "Large"):
        return chosen
    return tier_for(impact, tier_bands)


def _factor_roc_magnitude(
    markdown: str,
    tier_bands: dict[str, Any],
) -> int | None:
    """Return the factor's ROC magnitude from its knowledge markdown, or None when it cannot be computed.

    Any error from the ROC module is logged and read as None; the caller then fails the analysis with
    ``roc_unavailable`` when the magnitude is needed.
    """
    try:
        from src.engine.factor_no_magnitude import roc_magnitude

        return roc_magnitude(markdown, tier_bands)
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning("factor_no_magnitude_failed error=%s", type(exc).__name__)
        return None


def _resolve_factor_impact(
    sign: int,
    is_yes: bool,
    ai_contribution: dict[str, Any] | None,
    roc_magnitude: int | None,
    unvalidated_magnitude: int | None = None,
    unvalidated: bool = False,
) -> tuple[float, str | None]:
    """Resolve the signed magnitude for one non-neutral (question, factor) contribution.

    ``sign`` (+1 / -1) is the authored direction of the answer's impact on the factor
    (``affectedFactors.<F>.<answer>.impact``); the magnitude comes from, in precedence order:
      1. "user": a recorded user override from Review & Adjust (recompute marks a contribution
         whose source is "user" with override=True); wins over everything, including the
         absence credit on a "no".
      2. "tier_max_no": a positive "no" with no user override: the factor's tier maximum
         (``tierBands.Large.max``, passed as ``roc_magnitude``). Having none of the harms the
         question probes is maximum readiness on that factor, so the absence earns the factor's
         full positive reach. A "no" is never AI-scored (there is no answer detail to judge).
      2b. "roc_unvalidated": a "yes" that did not complete validation (or has no detail): the
         factor's ROC magnitude (``unvalidated_magnitude``) with the authored sign; never
         AI-sized and never lifted to the ceiling, as a present but unvalidated problem is not a
         worst case.
      2c. "not_linked": a "yes" the factor stage found no plausible link for: impact 0.
      3. "ai": an AI pass-1 value for a "yes" (or a "no" lacking a credit).

    Returns (impact, source), or (0.0, None) when no source applies: the caller then fails, as
    there is no authored magnitude to fall back on.
    """
    # 1. A user override wins over everything (including the tier maximum on a "no"). Recompute
    #    sets override=True only for a contribution whose source is "user" (recompute_service).
    #    The override supplies the magnitude; the authored sign is kept.
    #    A user value is capped at the factor's tier maximum (``roc_magnitude``, its Large-band max):
    #    the Review & Adjust slider stops there, while the API accepts 0-10.
    if ai_contribution is not None and ai_contribution.get("override") is True:
        value = ai_contribution.get("value")
        if isinstance(value, int | float) and not isinstance(value, bool):
            magnitude = abs(value) if roc_magnitude is None else min(abs(value), roc_magnitude)
            return float(magnitude * sign), "user"

    # 2. A positive "no" earns the factor's tier maximum, never an AI value. The user answered
    #    "no", so none of the harms the question probes are present: maximum readiness on that
    #    factor, credited at its full positive reach (tierBands.Large.max).
    if (not is_yes) and sign > 0 and roc_magnitude is not None:
        return float(roc_magnitude), "tier_max_no"

    # 2b. An unvalidated "yes" (or one with no detail) takes the factor's ROC magnitude, never an AI
    #     value and never the ceiling: Pass 1 did not judge it sufficient to size, but a present
    #     problem is sized by the example distribution, not treated as a worst case.
    if unvalidated and unvalidated_magnitude is not None:
        return float(unvalidated_magnitude * sign), "roc_unvalidated"

    # 2c. Not linked: the factor stage found no plausible link between this answer and the factor (its link pass,
    #     or the review pass, dropped the candidate). The configured link says the question can affect the factor;
    #     this answer does not, so it contributes nothing. A user can still link it by setting a value (step 1).
    if is_yes and ai_contribution is not None and ai_contribution.get("not_linked") is True:
        return 0.0, NOT_LINKED_SOURCE

    # 3. An AI pass-1 value applies to a "yes" (the AI judged it from the answer
    #    detail), or a "no" when no tier maximum applies. Magnitude only; authored sign preserved.
    if ai_contribution is not None:
        value = ai_contribution.get("value")
        if isinstance(value, int | float) and not isinstance(value, bool):
            return float(abs(value) * sign), "ai"

    # No magnitude source: the caller raises (no authored number to fall back on).
    return 0.0, None


def _factor_large_max(factor: dict[str, Any]) -> float:
    """Return the factor's configured Large-band max (tierBands), the most one question-factor contribution can be."""
    return float(factor["tierBands"]["Large"]["max"])


def _driver_assessment_constant(model_config: dict[str, Any] | None, key: str) -> float:
    """Return one ``driver_assessment`` constant of the model configuration in use (``model_config.json``).

    Raises:
        ValueError: when the configuration does not set it (config validation requires ``difficulty_divisor``
            and ``priority_exponent``).
    """
    value = ((model_config or {}).get("driver_assessment") or {}).get(key)
    if not isinstance(value, int | float):
        raise ValueError(f"model_config.json has no driver_assessment.{key}")
    return float(value)


def _interpret_factor_score(factor: dict[str, Any], score: float) -> str:
    """Interpret a factor score against its Large max (FACTOR_THRESHOLDS are multiples of it)."""
    pos_desc = factor.get("positiveImpactDescription", "")
    neg_desc = factor.get("negativeImpactDescription", "")
    large_max = _factor_large_max(factor)

    for threshold, template in FACTOR_THRESHOLDS:
        if score > threshold * large_max:
            # The neutral band has no placeholder.
            if "{}" in template:
                desc = pos_desc if threshold >= 0 else neg_desc
                return template.format(desc)
            return template
    return FACTOR_FLOOR_TEMPLATE.format(neg_desc)


def _evaluate_synergy_condition(factor_score: float, threshold: float, op_str: str) -> bool:
    """Evaluate a single synergy condition using operator dispatch."""
    op_func = OP_MAP.get(op_str)
    if op_func is None:
        logger.warning("unknown_synergy_operator operator=%s", op_str)
        return False
    return op_func(factor_score, threshold)


def _calculate_synergy_bonuses(
    factor_assessments: list[FactorAssessment], synergies_config: list[dict[str, Any]] = None
) -> dict[str, float]:
    """Calculate per-driver synergy bonuses (synergies.json) for the factors whose conditions hold.

    A synergy applies when all its conditions hold (a missing factor scores 0, an unknown operator
    fails the condition). Returns {driver_id: bonus}; each synergy adds its bonus only to its
    affectedDrivers (config validation requires at least one).
    """
    if not synergies_config:
        return {}

    driver_bonuses: dict[str, float] = {}

    factor_scores = {fa.factor_id: fa.score for fa in factor_assessments}

    for synergy in synergies_config:
        conditions = synergy.get("conditions", [])
        all_conditions_met = True

        for condition in conditions:
            factor_id = condition.get("factorId")
            threshold = condition.get("threshold", 0)
            op_str = condition.get("operator", ">")

            factor_score = factor_scores.get(factor_id, 0)

            if not _evaluate_synergy_condition(factor_score, threshold, op_str):
                all_conditions_met = False
                break

        if all_conditions_met:
            bonus = synergy.get("bonus", 0.0)
            for driver_id in synergy.get("affectedDrivers") or []:
                driver_bonuses[driver_id] = driver_bonuses.get(driver_id, 0.0) + bonus

    return driver_bonuses


def factor_effect(factor_score: float, weight: float) -> str:
    """Return whether a factor helps or hurts a driver for this workload: "helps", "hurts" or "none".

    A factor adds ``factor_score x weight`` to the driver's adjustment, and a higher adjustment is a better
    driver score (``_calculate_base_score``), so the effect is the sign of that product: same signs help,
    different signs hurt. Never read it from the weight's sign alone (a negative weight helps when the
    factor score is negative). The frontend applies the same rule (app/frontend/src/utils/factorEffect.ts).
    """
    product = factor_score * weight
    return "helps" if product > 0 else "hurts" if product < 0 else "none"


def _assessment_field(assessment: Any, name: str, default: Any = None) -> Any:
    """Return ``name`` from a requirement assessment object or dict (``default`` when absent)."""
    if isinstance(assessment, dict):
        return assessment.get(name, default)
    return getattr(assessment, name, default)


def resolve_requirement_assessment(assessment: Any) -> dict[str, Any]:
    """Work out a requirement's activation and difficulty from its linked question scores.

    The calculation owns the "highest score wins" rule: a requirement's difficulty is the highest
    score among its linked questions, and its tier is that question's tier. A requirement with no
    linked question scoring above 0 (every link removed, or only Not Set links) is not activated
    and scores 0.

    Returns:
        {"applicable": bool, "difficulty_level": int, "difficulty_tier": Optional[str]}
    """
    scores = _assessment_field(assessment, "informing_question_scores") or {}
    applicable = bool(_assessment_field(assessment, "applicable", False))
    set_scores = {qid: int(score) for qid, score in scores.items() if isinstance(score, int | float) and score > 0}
    if not applicable or not set_scores:
        return {"applicable": False, "difficulty_level": 0, "difficulty_tier": None}
    top = max(set_scores, key=lambda qid: set_scores[qid])
    tiers = _assessment_field(assessment, "informing_question_tiers") or {}
    return {"applicable": True, "difficulty_level": set_scores[top], "difficulty_tier": tiers.get(top)}


def _requirement_top(requirement: dict[str, Any]) -> int:
    """Return the top of a requirement's scale: its configured Large-band max (tierBands, equal to difficultyLevel).

    A user score above it (the Review & Adjust slider stops there; the API accepts 1-10) is capped to it.
    """
    return int(requirement["tierBands"]["Large"]["max"])


def calculate_driver_difficulty(
    requirements: list[dict[str, Any]],
    requirement_assessments: list[Any],
    drivers: list[dict[str, Any]],
    default_difficulty: int = 0,
    compounding_k: float = 0.0,
) -> dict[str, int]:
    """Calculate driver difficulty from the requirements that affect each driver.

    A driver constrained by several requirements is harder to achieve than one constrained by a
    single requirement. ``compounding_k`` (0..1) controls how much the extra requirements add,
    via diminishing-returns weighting: the affecting requirements' difficulties are sorted
    highest-first and summed with a geometric weight ``k**rank``:

        D = d1 + k*d2 + k**2*d3 + ...   (d1 >= d2 >= ...)

    - k = 0 (default): D = d1, the single highest difficulty ("highest wins").
    - k = 1: D = sum of all affecting requirement difficulties (undampened compounding).
    - 0 < k < 1: each additional requirement adds a shrinking amount; D is bounded by d1/(1-k).

    D may exceed the 0-10 single-requirement scale; that is intended and reflects compounding.
    The downstream hyperbolic damper (1/(1+D/divisor), ``_apply_difficulty_penalty``) accepts any D >= 0.
    ``recompute_service`` passes ``driver_assessment.compounding_difficulty_k`` from model_config.json. Each difficulty is capped at its requirement's Large-band max before summing.

    Each requirement's activation and difficulty come from ``resolve_requirement_assessment`` (the
    highest linked question score), not from a difficulty the caller computed.

    Args:
        requirements: List of requirement definitions
        requirement_assessments: Requirement assessments (from the AI requirement analysis, or the
            user-reviewed ones on recompute)
        drivers: List of driver definitions
        default_difficulty: Difficulty for drivers without an applicable requirement. Defaults to 0
            (no requirement detected -> no difficulty -> no penalty).
        compounding_k: Diminishing-returns weight in [0, 1]. Defaults to 0.0 (highest-wins, no
            compounding).

    Returns:
        Dictionary mapping driver IDs to difficulty levels
    """
    k = min(1.0, max(0.0, float(compounding_k)))
    requirements_by_id = {r["id"]: r for r in requirements}
    # Collect every applicable requirement difficulty per driver.
    per_driver: dict[str, list[int]] = {driver["id"]: [] for driver in drivers}
    for assessment in requirement_assessments:
        resolved = resolve_requirement_assessment(assessment)
        requirement = requirements_by_id.get(_assessment_field(assessment, "requirement_id"))
        if not resolved["applicable"] or not requirement:
            continue
        level = min(resolved["difficulty_level"], _requirement_top(requirement))
        for driver_id in requirement.get("affectedDrivers", []):
            per_driver.setdefault(driver_id, []).append(level)

    driver_difficulty: dict[str, int] = {}
    for driver in drivers:
        driver_id = driver["id"]
        diffs = sorted(per_driver.get(driver_id, []), reverse=True)
        if not diffs:
            driver_difficulty[driver_id] = default_difficulty
            continue
        # Diminishing-returns weighted sum. k=0 collapses to diffs[0] (the max).
        d = sum(value * (k**rank) for rank, value in enumerate(diffs))
        driver_difficulty[driver_id] = int(round(d))
    return driver_difficulty


def _factor_envelope(
    questions: list[dict[str, Any]],
    ceiling: Any,
) -> tuple[dict[str, float], dict[str, float]]:
    """Return per-factor signed (best, worst) reach summed over the questions that link the factor.

    For each linked (question, factor) the reachable values are 0 (the answer that leaves it alone)
    and the factor's tier ceiling carrying each answer's authored sign; a factor can increase on one
    question and decrease on another. ``ceiling(fid)`` gives the factor's Large-band max.
    """
    factor_best: dict[str, float] = {}
    factor_worst: dict[str, float] = {}
    for q in questions:
        yes_signs = answer_signs(q, "yes")
        no_signs = answer_signs(q, "no")
        for fid in linked_factor_ids(q):
            m = ceiling(fid)
            reachable = [0.0] + [sign * m for sign in (yes_signs.get(fid), no_signs.get(fid)) if sign]
            factor_best[fid] = factor_best.get(fid, 0.0) + max(reachable)
            factor_worst[fid] = factor_worst.get(fid, 0.0) + min(reachable)
    return factor_best, factor_worst


def compute_driver_bounds(
    drivers: list[dict[str, Any]],
    questions: list[dict[str, Any]],
    synergies_config: list[dict[str, Any]],
    factors: list[dict[str, Any]],
) -> dict[str, dict[str, float]]:
    """Derive theoretical min/max factor adjustments per driver.

    Pure arithmetic over config data, no AI. The bound must reflect the furthest a
    factor's contribution can reach, so the base-score normalisation
    (``_calculate_base_score`` divides by it) maps the real signal onto 0-100.

    At analysis time a factor's magnitude is assigned within the factor's ``tierBands``
    (at most the Large band's max per linked question); the sign is authored in each
    question's ``affectedFactors`` impact (increase / decrease). So for each factor we sum,
    over the questions that link it, that factor's reachable ceiling (``tierBands.Large.max``)
    carrying the authored sign, then multiply by the driver's weight (a negative
    weight flips which extreme feeds max vs min) and add every synergy bonus that names the
    driver to the max.

    ``factors`` supplies per-factor ``tierBands``.

    Returns ``{driver_id: {"min": float, "max": float}}``.
    """
    # Per-factor reachable ceiling (Large band max).
    factor_ceiling = {f["id"]: _factor_large_max(f) for f in factors}

    def ceiling(fid: str) -> float:
        return factor_ceiling[fid]

    # Per-factor signed best/worst envelope, summed over the questions that link the
    # factor. The magnitude is the factor's tier ceiling; the sign is the question's
    # authored polarity for that factor (a factor can be + on one question, - on another).
    factor_best, factor_worst = _factor_envelope(questions, ceiling)

    # Per-driver synergy bonus totals.
    synergy_totals: dict[str, float] = {}
    for rule in synergies_config or []:
        bonus = rule.get("bonus", 0.0)
        for did in rule.get("affectedDrivers") or []:
            synergy_totals[did] = synergy_totals.get(did, 0.0) + bonus

    bounds: dict[str, dict[str, float]] = {}
    for driver in drivers:
        did = driver["id"]
        d_max = 0.0
        d_min = 0.0
        for fid, w in factor_weights(driver).items():
            best = factor_best.get(fid, 0.0)
            worst = factor_worst.get(fid, 0.0)
            # Negative weight flips which extreme contributes to max vs min.
            d_max += max(best * w, worst * w)
            d_min += min(best * w, worst * w)
        d_max += synergy_totals.get(did, 0.0)
        bounds[did] = {"min": round(d_min, 1), "max": round(d_max, 1)}
    return bounds


def driver_bound_breakdown(
    driver: dict[str, Any],
    questions: list[dict[str, Any]],
    synergies_config: list[dict[str, Any]],
    factors: list[dict[str, Any]],
) -> dict[str, Any]:
    """Return the step-by-step working behind one driver's scaling range (the base-score
    denominator), so the UI can show how the range is reached and from which factors.

    Mirrors ``compute_driver_bounds`` exactly, but keeps the per-factor terms instead
    of only the totals. For each factor linked to the driver it returns the factor's
    tier ceiling, the reachable signed envelope (summed over the questions that link
    it), the driver's weight, and the resulting contribution to each extreme. Returns
    both extremes plus the synergy ceiling; the caller picks the side the base score
    actually divides by (``driver_max`` for a positive adjustment, ``|driver_min|``
    for a negative one).

    Method name: "reachable envelope", the furthest this driver's factors could move
    it, at their tier ceilings, carrying each question's authored sign.
    """
    factor_ceiling = {f["id"]: _factor_large_max(f) for f in factors}
    factor_name = {f["id"]: f.get("name", f["id"]) for f in factors}

    def ceiling(fid: str) -> float:
        return factor_ceiling[fid]

    # Per-factor signed best/worst envelope over the linked questions (as in compute_driver_bounds).
    factor_best, factor_worst = _factor_envelope(questions, ceiling)

    synergy_ceiling = 0.0
    for rule in synergies_config or []:
        if driver["id"] in (rule.get("affectedDrivers") or []):
            synergy_ceiling += rule.get("bonus", 0.0)

    terms: list[dict[str, Any]] = []
    d_max = 0.0
    d_min = 0.0
    for fid, w in factor_weights(driver).items():
        best = factor_best.get(fid, 0.0)
        worst = factor_worst.get(fid, 0.0)
        max_contribution = max(best * w, worst * w)
        min_contribution = min(best * w, worst * w)
        d_max += max_contribution
        d_min += min_contribution
        terms.append(
            {
                "factor_id": fid,
                "name": factor_name.get(fid, fid),
                "ceiling": ceiling(fid),
                "reach_best": round(best, 1),
                "reach_worst": round(worst, 1),
                "weight": w,
                "max_contribution": round(max_contribution, 1),
                "min_contribution": round(min_contribution, 1),
            }
        )
    d_max += synergy_ceiling

    return {
        "method": "reachable_envelope",
        "terms": terms,
        "synergy_ceiling": round(synergy_ceiling, 1),
        "max": round(d_max, 1),
        "min": round(d_min, 1),
    }


def _calculate_base_score(
    factor_adjustment: float,
    driver_max: float,
    driver_min: float,
) -> float:
    """Map factor_adjustment to a 0-100 score with a linear value function (the usual MCDA approach).

    A positive adjustment is divided by ``driver_max`` and a negative one by ``|driver_min|`` (each at
    least 1), scaled by 50 and added to 50; the result is clamped to 0-100.

    Why linear: it keeps proportional differences in factor adjustments, so a +20 improvement always
    means twice a +10 improvement. A non-linear mapping would compress or exaggerate gaps depending on
    the region, making driver comparisons misleading.

    Why 50 is neutral: a zero factor adjustment means the workload has no net positive or negative
    signal on this driver. 50 centres the scale, so positive adjustments have as much room to grow
    toward 100 as negative adjustments have to fall toward 0.
    """
    if factor_adjustment >= 0:
        base_score = NEUTRAL_SCORE + (factor_adjustment / max(driver_max, 1.0)) * NEUTRAL_SCORE
    else:
        base_score = NEUTRAL_SCORE + (factor_adjustment / max(abs(driver_min), 1.0)) * NEUTRAL_SCORE
    return max(0.0, min(MAX_SCORE, base_score))


def _apply_difficulty_penalty(
    base_score: float,
    difficulty: int,
    divisor: float,
) -> float:
    """Apply difficulty as a pure cost multiplier, with a soft ceiling above 100.

    The multiplier is the hyperbolic damper 1 / (1 + difficulty / divisor).

    Why pure cost: difficulty is the implementation effort to achieve the strategy on this
    driver. A harder requirement always reduces alignment, never helps. A multiplier below 1
    dampens the score the same way whether the base signal is positive or negative.

    A result in (0, 100] is returned as is; zero or below returns 0. A result above 100 is
    compressed into the 95-100 band with 95 + 5 * (1 - exp(-overflow / 50)), so a larger
    overflow still scores higher instead of every overflow clamping to 100.
    """
    difficulty_impact = 1.0 / (1.0 + (difficulty / divisor))
    normalized_score = base_score * difficulty_impact

    if normalized_score <= 0:
        return 0.0
    if normalized_score > MAX_SCORE:
        overflow = normalized_score - MAX_SCORE
        compressed = SOFT_CEILING_HEADROOM * (1.0 - math.exp(-overflow / NEUTRAL_SCORE))
        return (MAX_SCORE - SOFT_CEILING_HEADROOM) + compressed
    return normalized_score


def calculate_driver_assessments(
    drivers: list[dict[str, Any]],
    factor_assessments: list[FactorAssessment],
    driver_difficulty: dict[str, int],
    driver_priority: dict[str, int],
    synergies_config: list[dict[str, Any]] = None,
    model_config: dict[str, Any] = None,
    *,
    questions: list[dict[str, Any]],
    factors: list[dict[str, Any]],
) -> list[DriverAssessment]:
    """Calculate each driver's score from the factor scores.

    For each driver: the factor adjustment is the sum of factor score x factor weight plus the
    synergy bonuses (synergies.json); the linear value function maps it to a 0-100 base score using
    the driver's bounds (compute_driver_bounds); the difficulty penalty then lowers it, never raises
    it (difficulty is a pure cost).

    Args:
        driver_priority: The user's priority per driver, on the configured priorityRange. It is carried
            on each assessment and weights the overall readiness (calculate_overall_alignment); it never
            changes a driver's score.
        model_config: Supplies ``driver_assessment.difficulty_divisor`` (required).
    """
    assessments = []

    synergy_bonuses = _calculate_synergy_bonuses(factor_assessments, synergies_config)

    computed_bounds = compute_driver_bounds(drivers, questions, synergies_config or [], factors)

    for driver in drivers:
        driver_id = driver["id"]
        difficulty = driver_difficulty.get(driver_id, 1)
        priority = driver_priority.get(driver_id, 0)

        factor_adjustment = 0.0
        for factor_id, weight in factor_weights(driver).items():
            fa = next((f for f in factor_assessments if f.factor_id == factor_id), None)
            if fa:
                factor_adjustment += fa.score * weight

        synergy_bonus = synergy_bonuses.get(driver_id, 0.0)
        factor_adjustment += synergy_bonus

        driver_max = computed_bounds[driver_id]["max"]
        driver_min = computed_bounds[driver_id]["min"]

        base_score = _calculate_base_score(factor_adjustment, driver_max, driver_min)

        # Difficulty is a pure cost. Priority is not applied here: the driver score is the
        # workload's readiness on this driver; priority weights the overall readiness score
        # (calculate_overall_alignment) and provider gravity (gravity_extractor).
        divisor = _driver_assessment_constant(model_config, "difficulty_divisor")
        difficulty_impact = 1.0 / (1.0 + (difficulty / divisor))
        normalized_score = _apply_difficulty_penalty(base_score, difficulty, divisor)

        assessments.append(
            DriverAssessment(
                driver_id=driver_id,
                difficulty=difficulty,
                priority=priority,
                factor_adjustment=factor_adjustment,
                alignment_score=normalized_score,
                base_score=base_score,
                difficulty_impact=difficulty_impact,
                difficulty_divisor=divisor,
                driver_min=driver_min,
                driver_max=driver_max,
                synergy_bonus=synergy_bonus,
            )
        )

    return assessments


def calculate_overall_alignment(
    driver_assessments: list[DriverAssessment],
    driver_priorities: dict[str, int],
    drivers: list[dict[str, Any]] = None,
    *,
    model_config: dict[str, Any],
) -> AlignmentCalculationResult:
    """Calculate the overall readiness score as the weighted mean of the driver scores.

    ``model_config`` is the configuration in use (``model_config.json``): it sets the readiness bands.

    A driver's weight is (priority ÷ the configured priority max) ^ priority_exponent (``drivers`` supplies
    the priorityRange; ``model_config.driver_assessment.priority_exponent``). Every driver assessed has a
    priority (request validation requires one per configured driver). The score is rounded to what the UI shows before its band is chosen.
    """
    total_weighted_score = 0.0
    total_weight = 0.0
    contributions: dict[str, DriverContribution] = {}

    exponent = _driver_assessment_constant(model_config, "priority_exponent")
    top_priority = priority_max(drivers or [])

    for assessment in driver_assessments:
        priority = driver_priorities[assessment.driver_id]
        weight = (priority / float(top_priority)) ** exponent
        contribution = assessment.alignment_score * weight

        total_weighted_score += contribution
        total_weight += weight

        contributions[assessment.driver_id] = DriverContribution(
            score=assessment.alignment_score, weight=weight, contribution=contribution
        )

    # Rounded once, to what the UI shows, so the shown score and its band agree.
    overall_score = readiness.shown(total_weighted_score / total_weight if total_weight > 0 else 0.0)

    return AlignmentCalculationResult(
        overall_score=overall_score,
        driver_contributions=contributions,
        interpretation=readiness.interpretation(readiness.band_for(overall_score, model_config)),
    )
