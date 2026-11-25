"""Tests for accept_service: accepting a review-stage result with no edits.

What is tested:
    - unchanged_factor_contributions: only AI-judged contributions, as source "ai", integer values,
      rationale and link rationale kept, tier from the entry or from the value's band (the browser's tierForValue)
    - unchanged_gravity_scores: only AI-scored links, one per (question, scored provider), source "ai"
    - unchanged_requirements: every requirement, including not-activated ones at difficulty 0
    - accept_unchanged: the full calculation runs and a not-activated requirement adds no difficulty

Why:
    The analysis eval and tests reach a final result through this function instead of the browser.
    It must send exactly what the browser sends for untouched values, or the eval measures a
    different calculation from the one users get.
"""

from app.models.requests import AnalysisRequest
from app.models.responses import AnalysisResponse
from app.services import _config, analysis_service
from app.services.accept_service import (
    accept_unchanged,
    unchanged_factor_contributions,
    unchanged_gravity_scores,
    unchanged_requirements,
)
from src.engine.ai_requirement_analyzer import AIRequirementAnalysisResult
from src.engine.calculator import factor_effect


def _review(**fields) -> AnalysisResponse:
    return AnalysisResponse(stage="review", **fields)


# The factor bands the review result was produced with (its model_configuration).
F005_BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}


def test_factor_contributions_are_the_ai_ones_only():
    review = _review(
        model_configuration={"factors": {"factors": [{"id": "F005", "tierBands": F005_BANDS}]}},
        factor_assessments={
            "F005": {
                "score": 6,
                "contributing_questions": [
                    {
                        "question_id": "DPQ_G001",
                        "impact": -10.0,
                        "source": "ai",
                        "tier": "Large",
                        "rationale": " big ",
                        "link_rationale": " linked ",
                    },
                    {"question_id": "WCQ003", "impact": 5, "source": "ai"},  # no tier on the entry
                    {"question_id": "WCQ004", "impact": 2, "source": "tier_max_no"},  # reproduced by the engine
                    {"question_id": "WCQ005", "impact": 1, "source": "roc_unvalidated"},  # reproduced by the engine
                ],
            }
        },
    )
    assert unchanged_factor_contributions(review) == [
        {
            "question_id": "DPQ_G001",
            "factor_id": "F005",
            "tier": "Large",
            "value": 10,
            "source": "ai",
            "rationale": "big",
            "link_rationale": "linked",
        },
        {"question_id": "WCQ003", "factor_id": "F005", "tier": "Medium", "value": 5, "source": "ai"},
    ]


def test_gravity_scores_are_the_ai_ones_once_per_question_and_provider():
    source = {
        "question_id": "DPQ_G001",
        "scored_provider": "aws",
        "score": 3.0,
        "tier": "Small",
        "score_source": "ai_provider_score",
        "score_rationale": "8TB",
    }
    review = _review(
        review_gravity={
            "aws": {"DRV001": {"sources": [source]}, "DRV002": {"sources": [source]}},  # same link twice
            "gcp": {
                "DRV001": {
                    "sources": [
                        {
                            **source,
                            "scored_provider": None,
                            "question_id": "DPQ_G002",
                            "score_source": "roc_unvalidated",
                        }
                    ]
                }
            },  # ROC: omitted
        }
    )
    assert unchanged_gravity_scores(review) == [
        {"question_id": "DPQ_G001", "provider": "aws", "tier": "Small", "score": 3, "source": "ai", "rationale": "8TB"},
    ]


def test_requirements_include_the_not_activated_ones():
    review = _review(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 7,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {"WCQ001": 7},
                "informing_question_tiers": {"WCQ001": "Large"},
                "requirement_text": "display only",
            },
            {
                "requirement_id": "REQ002",
                "applicable": False,
                "difficulty_level": 0,
                "difficulty_tier": None,
                "informing_questions": [],
                "informing_question_scores": {},
            },
        ]
    )
    out = unchanged_requirements(review)
    assert [r["requirement_id"] for r in out] == ["REQ001", "REQ002"]
    assert "requirement_text" not in out[0] and "difficulty_tier" not in out[1]
    assert out[1]["difficulty_level"] == 0


def test_accept_unchanged_runs_the_full_calculation(config_snapshot, monkeypatch):
    class OneRequirement:
        def analyze_requirements(self, _responses, _questions, requirements, **_kwargs):
            return AIRequirementAnalysisResult(
                assessments=[
                    {
                        "requirement_id": "REQ011",
                        "applicable": True,
                        "difficulty_level": 6,
                        "difficulty_tier": "Medium",
                        "informing_questions": ["WCQ001"],
                        "informing_question_tiers": {"WCQ001": "Medium"},
                        "informing_question_scores": {"WCQ001": 6},
                        "informing_question_rationales": {"WCQ001": "r"},
                        "informing_question_quotes": {"WCQ001": "the AI's quoted words"},
                        "informing_question_conditions": {"WCQ001": "the criterion met"},
                        "activated_drivers": {"DRV002": "r"},
                        "notes": "n",
                    }
                ],
                outcome="success_nonempty",
            )

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: OneRequirement())
    request = AnalysisRequest(
        workload_context={
            "name": "w",
            "description": "d",
            "current_provider": "aws",
            "target_platforms": ["azure", "gcp"],
            "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
        },
        question_responses=[],
        driver_priorities={f"DRV00{i}": 3 for i in range(1, 6)},
    )
    review = analysis_service.run_analysis(request)
    accepted = accept_unchanged(request, review)

    assert accepted.stage == "accepted" and accepted.overall_score is not None
    # No answers, so no gravity: no provider is named, but every target is ranked.
    assert accepted.provider_gravity["highest_gravity_provider"] is None
    assert {r["provider"] for r in accepted.provider_gravity["provider_rankings"]} == {"azure", "gcp"}
    # REQ011 (Cost) at its linked score; the 16 not-activated requirements add nothing.
    assert accepted.driver_assessments["DRV002"]["difficulty"] == 6
    assert accepted.driver_assessments["DRV003"]["difficulty"] == 0
    reviewed = {r["requirement_id"]: r for r in accepted.requirement_assessments}
    assert len(reviewed) == len(config_snapshot.configs["requirements.json"]["requirements"])
    assert reviewed["REQ011"]["applicable"] is True and reviewed["REQ001"]["applicable"] is False
    # Accepted unchanged, everything the AI produced passes through, including its evidence for each link.
    assert reviewed["REQ011"]["informing_question_quotes"] == {"WCQ001": "the AI's quoted words"}
    assert reviewed["REQ011"]["informing_question_conditions"] == {"WCQ001": "the criterion met"}
    assert reviewed["REQ011"]["informing_question_rationales"] == {"WCQ001": "r"}
    # Each factor's effect on a driver is the sign of score x weight, and its rationale says so.
    for detail in accepted.driver_details.values():
        for cf in detail["contributing_factors"].values():
            assert cf["effect"] == factor_effect(cf["factor_score"], cf["weight"])
            word = "no effect" if cf["effect"] == "none" else cf["effect"]
            assert word in cf["rationale"] and "factor adjustment" not in cf["rationale"]


def test_link_assessments_reach_every_requirement_and_survive_accept(config_snapshot, monkeypatch):
    """Each requirement carries its link assessments and Accept keeps them.

    The link assessments (why each Yes answer is or is not linked, from requirement_critique) are on every
    requirement in the review result, activated or not, never in ai_metadata, and pass through Accept unchanged.
    """
    linked = {"linked": True, "reason": 'The answer says "x": meets the condition.', "decided_by": "critique"}
    refused = {"linked": False, "reason": "WCQ001 states no regulation.", "decided_by": "link"}

    class OneRequirement:
        def analyze_requirements(self, _responses, _questions, requirements, **_kwargs):
            return AIRequirementAnalysisResult(
                assessments=[
                    {
                        "requirement_id": "REQ011",
                        "applicable": True,
                        "difficulty_level": 6,
                        "difficulty_tier": "Medium",
                        "informing_questions": ["WCQ001"],
                        "informing_question_tiers": {"WCQ001": "Medium"},
                        "informing_question_scores": {"WCQ001": 6},
                        "informing_question_rationales": {"WCQ001": "r"},
                        "activated_drivers": {"DRV002": "r"},
                        "notes": "n",
                    }
                ],
                outcome="success_nonempty",
                link_assessments={"REQ011": {"WCQ001": linked}, "REQ001": {"WCQ001": refused}},
            )

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: OneRequirement())
    request = AnalysisRequest(
        workload_context={
            "name": "w",
            "description": "d",
            "current_provider": "aws",
            "target_platforms": ["azure", "gcp"],
            "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
        },
        question_responses=[],
        driver_priorities={f"DRV00{i}": 3 for i in range(1, 6)},
    )
    review = analysis_service.run_analysis(request)
    by_id = {r["requirement_id"]: r for r in review.requirement_assessments}
    assert by_id["REQ011"]["link_assessments"] == {"WCQ001": linked}
    assert by_id["REQ001"]["link_assessments"] == {"WCQ001": refused}  # not activated, still explained
    assert by_id["REQ002"]["link_assessments"] == {}
    assert "link_assessments" not in str(review.ai_metadata)

    accepted = {r["requirement_id"]: r for r in accept_unchanged(request, review).requirement_assessments}
    assert accepted["REQ011"]["link_assessments"] == {"WCQ001": linked}
    assert accepted["REQ001"]["link_assessments"] == {"WCQ001": refused}


def test_tier_for_value_follows_the_configured_bands():
    """A contribution without a tier gets one from the bands the result was produced with, like the browser's tierForValue."""
    from app.services.accept_service import tier_for_value

    wide = {"Small": {"min": 1, "max": 4}, "Medium": {"min": 5, "max": 7}, "Large": {"min": 8, "max": 10}}
    assert tier_for_value(7, wide) == "Medium"
    assert tier_for_value(8, wide) == "Large"
