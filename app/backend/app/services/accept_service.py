"""Accept a review-stage result unchanged: the full calculation from the AI's numbers.

The analysis returns only Review & Adjust's inputs. The user then reviews and clicks Accept and continue,
and the browser sends the reviewed result to the recompute endpoint (the full calculation). This module
builds that same reviewed result when there are no edits, so code that needs the final result of an
analysis without a person in the loop (the analysis eval, tests) runs the production path: analysis, then
the Accept calculation. The entry point is ``accept_unchanged``.

It mirrors the browser's Accept payload for untouched values (app/frontend/src/pages/ReviewAdjust.tsx
buildFactorContribs / buildRequirements / buildGravityScores):

- factor contributions: every AI-judged contribution as source "ai" and every not-linked judgement as source
  "not_linked"; contributions from other sources (the ROC magnitude of an unvalidated Yes, the tier maximum
  of a No) are omitted so the calculation reproduces them from their own source;
- requirements: every assessment as analysed (the not-activated ones included), with the AI's quotes and
  conditions for its links;
- gravity: every AI-scored (question, provider) as source "ai"; ROC-scored links are omitted.
"""

from __future__ import annotations

from typing import Any

from app.models.requests import AnalysisRequest, RecomputeRequest
from app.models.responses import AnalysisResponse

AI_FACTOR_SOURCE = "ai"
NOT_LINKED_SOURCE = "not_linked"  # src/engine/calculator.NOT_LINKED_SOURCE: carried through recompute unchanged
AI_GRAVITY_SOURCE = "ai_provider_score"
REQUIREMENT_FIELDS = (
    "requirement_id",
    "applicable",
    "difficulty_level",
    "difficulty_tier",
    "informing_questions",
    "activated_drivers",
    "notes",
    "informing_question_tiers",
    "informing_question_scores",
    "informing_question_rationales",
    "informing_question_quotes",
    "informing_question_conditions",
    "informing_question_unvalidated",
    "link_assessments",
)


def tier_for_value(value: float, bands: dict[str, dict[str, int]]) -> str:
    """Return the tier whose band a value falls in, as the browser's tierForValue does.

    Large from its band's min, then Medium from its min, else Small.
    """
    return "Large" if value >= bands["Large"]["min"] else "Medium" if value >= bands["Medium"]["min"] else "Small"


def _factor_bands(review: AnalysisResponse) -> dict[str, dict[str, dict[str, int]]]:
    """Return {factor id: tierBands} from the configuration the review result was produced with."""
    factors = ((getattr(review, "model_configuration", None) or {}).get("factors") or {}).get("factors") or []
    return {f["id"]: f["tierBands"] for f in factors}


def unchanged_factor_contributions(review: AnalysisResponse) -> list[dict[str, Any]]:
    """Return every AI-judged factor contribution, unchanged, as source "ai", and every not-linked one.

    An AI contribution keeps its rationale and link rationale, as the browser's Accept sends them.
    A not-linked judgement is sent as tier Small, value 0, source "not_linked".
    """
    out = []
    bands = _factor_bands(review)
    for factor_id, assessment in review.factor_assessments.items():
        for cq in assessment.get("contributing_questions") or []:
            if cq.get("source") == NOT_LINKED_SOURCE:
                entry_nl = {
                    "question_id": cq["question_id"],
                    "factor_id": factor_id,
                    "tier": "Small",
                    "value": 0,
                    "source": NOT_LINKED_SOURCE,
                }
                if (cq.get("rationale") or "").strip():
                    entry_nl["rationale"] = cq["rationale"].strip()
                out.append(entry_nl)
                continue
            if cq.get("source") != AI_FACTOR_SOURCE:
                continue
            value = int(round(abs(cq.get("impact", 0))))  # the browser sends a JSON integer
            entry = {
                "question_id": cq["question_id"],
                "factor_id": factor_id,
                "tier": cq.get("tier") or tier_for_value(value, bands[factor_id]),
                "value": value,
                "source": "ai",
            }
            if (cq.get("rationale") or "").strip():
                entry["rationale"] = cq["rationale"].strip()
            if (cq.get("link_rationale") or "").strip():
                entry["link_rationale"] = cq["link_rationale"].strip()
            out.append(entry)
    return out


def unchanged_requirements(review: AnalysisResponse) -> list[dict[str, Any]]:
    """Return every requirement assessment as analysed (only the fields the recompute request carries)."""
    return [{k: r[k] for k in REQUIREMENT_FIELDS if r.get(k) is not None} for r in review.requirement_assessments]


def unchanged_gravity_scores(review: AnalysisResponse) -> list[dict[str, Any]]:
    """Return every AI-scored (question, named provider) gravity link, unchanged, as source "ai"."""
    seen, out = set(), []
    for target, by_driver in review.review_gravity.items():
        for detail in by_driver.values():
            for source in detail.get("sources") or []:
                key = (source.get("question_id"), source.get("scored_provider") or target)
                if source.get("score_source") != AI_GRAVITY_SOURCE or key in seen or key[0] is None:
                    continue
                seen.add(key)
                entry = {
                    "question_id": key[0],
                    "provider": key[1],
                    "tier": source.get("tier"),
                    "score": round(source["score"]),
                    "source": "ai",
                }
                if (source.get("score_rationale") or "").strip():
                    entry["rationale"] = source["score_rationale"].strip()
                out.append(entry)
    return out


def accept_unchanged(request: AnalysisRequest, review: AnalysisResponse) -> AnalysisResponse:
    """Return the accepted result of ``review`` with no edits: the full calculation (recompute_service)."""
    from app.services.recompute_service import recompute  # local: recompute imports analysis_service

    recompute_request = RecomputeRequest(
        workload_context=request.workload_context,
        question_responses=request.question_responses,
        driver_priorities=request.driver_priorities,
        factor_contributions=unchanged_factor_contributions(review),
        requirement_assessments=unchanged_requirements(review),
        gravity_scores=unchanged_gravity_scores(review),
        run_record=review.run_record,
    )
    return recompute(recompute_request)
