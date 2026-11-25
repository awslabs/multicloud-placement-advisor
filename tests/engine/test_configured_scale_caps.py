"""Each scale tops out at its configured Large band max, in the engine as in the Review & Adjust sliders:
gravity (gravity.tier_bands, also the AI scoring tool schema), factors and requirements (their tierBands).
Config validation keeps that max within the 1 to 10 scale (tests/backend/test_config_validation.py)."""

import json
from pathlib import Path

from src.engine import gravity_extractor as ge
from src.engine import provider_scoring as ps

# The shipped gravity bands (data/model_config.json gravity.tier_bands).
SHIPPED = json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())["gravity"][
    "tier_bands"
]
NARROW = {"Small": {"min": 1, "max": 2}, "Medium": {"min": 3, "max": 5}, "Large": {"min": 6, "max": 8}}


def test_top_score_is_the_highest_band_max():
    assert ge.top_score(SHIPPED) == 10
    assert ge.top_score(NARROW) == 8


def test_user_score_is_clamped_to_the_configured_top():
    """A user score has no tier: it stays in 0 to the top of the configured bands, not a fixed 10."""
    assert ge._clamp_to_tier(10, None, NARROW) == 8.0
    assert ge._clamp_to_tier(0, None, NARROW) == 0.0
    assert ge._clamp_to_tier(10, None, SHIPPED) == 10.0


def test_ai_tool_schema_maximum_follows_the_configured_bands():
    def score_max(bands):
        return ps._tool_schema(bands)["input_schema"]["properties"]["scores"]["items"]["properties"]["score"]["maximum"]

    assert score_max(SHIPPED) == 10
    assert score_max(NARROW) == 8


def test_ai_tool_schema_minimum_follows_the_configured_bands():
    """The lowest score the scoring tool accepts is the bottom of the configured bands (Small.min), not 1."""

    def score_min(bands):
        return ps._tool_schema(bands)["input_schema"]["properties"]["scores"]["items"]["properties"]["score"]["minimum"]

    assert score_min(SHIPPED) == 1
    raised = {"Small": {"min": 2, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}
    assert score_min(raised) == 2


def test_factor_user_value_is_capped_at_the_factor_large_max():
    """Review & Adjust's factor slider stops at the factor's Large max; the engine caps a user value there too."""
    from src.engine.calculator import _resolve_factor_impact

    user = {"override": True, "value": 10}
    assert _resolve_factor_impact(sign=-1, is_yes=True, ai_contribution=user, roc_magnitude=7) == (-7.0, "user")
    assert _resolve_factor_impact(
        sign=-1, is_yes=True, ai_contribution={"override": True, "value": 5}, roc_magnitude=7
    ) == (-5.0, "user")


def test_requirement_user_score_is_capped_at_the_requirement_large_max():
    """Review & Adjust's requirement slider stops at the requirement's Large max (= difficultyLevel)."""
    from src.engine.calculator import calculate_driver_difficulty

    requirement = {
        "id": "REQ001",
        "affectedDrivers": ["DRV001"],
        "difficultyLevel": 6,
        "tierBands": {"Small": {"min": 1, "max": 2}, "Medium": {"min": 3, "max": 4}, "Large": {"min": 5, "max": 6}},
    }
    assessment = {
        "requirement_id": "REQ001",
        "applicable": True,
        "informing_questions": ["Q1"],
        "informing_question_scores": {"Q1": 10},
        "informing_question_tiers": {"Q1": "Large"},
    }
    assert calculate_driver_difficulty([requirement], [assessment], [{"id": "DRV001"}]) == {"DRV001": 6}


def test_factor_wording_is_measured_against_the_factor_large_max():
    """One contribution is at most Large max L; the wording counts strong answers: >L very strong, >L/2 strong."""
    from src.engine.calculator import _interpret_factor_score

    def factor(large_max):
        return {
            "positiveImpactDescription": "P",
            "negativeImpactDescription": "N",
            "tierBands": {
                "Small": {"min": 1, "max": 2},
                "Medium": {"min": 3, "max": 4},
                "Large": {"min": 5, "max": large_max},
            },
        }

    assert _interpret_factor_score(factor(10), 11) == "Very strong positive: P"  # shipped L=10: 10 / 5 / 2
    assert _interpret_factor_score(factor(10), 6) == "Strong positive: P"
    assert _interpret_factor_score(factor(10), 1) == "Neutral - minimal influence on placement decision."
    assert _interpret_factor_score(factor(6), 7) == "Very strong positive: P"  # L=6: 6 / 3 / 1.2
    assert _interpret_factor_score(factor(6), -4) == "Strong negative: N"  # -L < -4 <= -L/2
    assert _interpret_factor_score(factor(6), -2) == "Moderate negative: N"  # -L/2 < -2 <= -L/5
