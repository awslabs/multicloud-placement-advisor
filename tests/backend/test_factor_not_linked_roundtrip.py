"""A not_linked factor contribution survives Accept -> recompute (which makes no AI calls) unchanged."""

from types import SimpleNamespace

from app.models.requests import FactorContributionOverride
from app.services.accept_service import unchanged_factor_contributions
from app.services.recompute_service import _factor_contributions_map


def _review():
    return SimpleNamespace(
        factor_assessments={
            "F008": {
                "contributing_questions": [
                    {
                        "question_id": "WCQ002",
                        "impact": 0.0,
                        "source": "not_linked",
                        "tier": "None",
                        "sign": -1,
                        "rationale": "Database logic says nothing about controls.",
                    },
                    {"question_id": "WCQ006", "impact": -7.0, "source": "ai", "tier": "Large", "rationale": "r"},
                ]
            }
        }
    )


def test_accept_carries_not_linked_and_recompute_restores_it():
    sent = unchanged_factor_contributions(_review())
    assert {
        "question_id": "WCQ002",
        "factor_id": "F008",
        "tier": "Small",
        "value": 0,
        "source": "not_linked",
        "rationale": "Database logic says nothing about controls.",
    } in sent
    models = [FactorContributionOverride(**c) for c in sent]
    mapped = _factor_contributions_map(models)
    assert mapped["WCQ002"]["F008"] == {
        "not_linked": True,
        "override": False,
        "rationale": "Database logic says nothing about controls.",
    }
    assert mapped["WCQ006"]["F008"]["override"] is False and mapped["WCQ006"]["F008"]["value"] == 7


def test_user_link_of_a_not_linked_pair_is_a_user_override():
    mapped = _factor_contributions_map(
        [
            FactorContributionOverride(
                question_id="WCQ002", factor_id="F008", tier="Medium", value=5, source="user", rationale="RLS in the DB"
            )
        ]
    )
    assert mapped["WCQ002"]["F008"]["override"] is True and mapped["WCQ002"]["F008"]["value"] == 5
