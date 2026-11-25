"""Tests that the Workload Readiness bands come from data/model_config.json only.

Covers: band lookup at the boundaries, the interpretation text, that changing the configuration
moves the engine's interpretation, and the config schema rules.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

from src.engine import readiness
from src.engine.calculator import calculate_overall_alignment
from src.models.schema import DriverAssessment

# The scoring working a DriverAssessment carries; the overall alignment does not read it.
_WORKING = {
    "base_score": 50.0,
    "difficulty_impact": 1.0,
    "difficulty_divisor": 15.0,
    "driver_min": -80.0,
    "driver_max": 80.0,
    "synergy_bonus": 0.0,
}

REPO = Path(__file__).resolve().parents[2]
PACKAGED = json.loads((REPO / "data" / "model_config.json").read_text(encoding="utf-8"))
DRIVERS = json.loads((REPO / "data" / "drivers.json").read_text(encoding="utf-8"))["drivers"]


@pytest.mark.parametrize(
    "score,category",
    [
        (100, "Excellent"),
        (80, "Excellent"),
        (79.9, "Good"),
        (60, "Good"),
        (59.9, "Moderate"),
        (40, "Moderate"),
        (39.9, "Poor"),
        (20, "Poor"),
        (19.9, "Critical"),
        (0, "Critical"),
        (-1, "Critical"),
    ],
)
def test_band_boundaries_come_from_the_packaged_config(score, category):
    assert readiness.band_for(score, PACKAGED)["category"] == category


def test_interpretation_is_the_bands_name():
    assert readiness.interpretation(readiness.band_for(45, PACKAGED)) == "Moderate"
    assert readiness.interpretation(readiness.band_for(10, PACKAGED)) == "Critical"


def test_a_band_has_only_min_category_and_status():
    assert all(set(band) == {"min", "category", "status"} for band in readiness.bands(PACKAGED))


def test_summary_carries_band_and_every_band():
    summary = readiness.readiness_summary(65, PACKAGED)
    assert summary["band"]["category"] == "Good" and summary["band"]["status"] == "success"
    assert [b["category"] for b in summary["bands"]] == ["Excellent", "Good", "Moderate", "Poor", "Critical"]
    assert set(summary) == {"band", "bands"}


def _assessment(score: float) -> DriverAssessment:
    return DriverAssessment(
        **_WORKING, driver_id="DRV001", difficulty=1, priority=3, factor_adjustment=0.0, alignment_score=score
    )


def test_changing_the_config_moves_the_engines_interpretation():
    config = copy.deepcopy(PACKAGED)
    config["readiness"]["bands"][1]["min"] = 50  # in this config Good starts at 50
    result = calculate_overall_alignment([_assessment(55.0)], {"DRV001": 3}, DRIVERS, model_config=config)
    assert result.interpretation == "Good"


def test_a_config_without_readiness_bands_is_refused():
    """The bands come only from the configuration in use: one without them raises instead of guessing."""
    with pytest.raises(ValueError, match="no readiness bands"):
        readiness.readiness_config({"driver_assessment": {}})


def _validate(doc):
    sys.path.insert(0, str(REPO / "app" / "backend"))
    from app.config_validation import validate_config_document

    return validate_config_document("model_config.json", doc)


def test_packaged_config_is_valid():
    _validate(PACKAGED)


@pytest.mark.parametrize(
    "mutate,message",
    [
        (lambda r: r["bands"].reverse(), "highest min down"),
        (lambda r: r["bands"][-1].update(min=5), "start at 0"),
        (lambda r: r["bands"][0].update(status="green"), "status"),
        (lambda r: r["bands"][1].update(category="Excellent"), "unique"),
    ],
)
def test_config_validation_rejects_bad_bands(mutate, message):
    doc = copy.deepcopy(PACKAGED)
    mutate(doc["readiness"])
    with pytest.raises(ValueError) as raised:
        _validate(doc)
    # The validator wraps the schema error ("invalid model_config.json"); the reason is its cause.
    assert message in str(raised.value.__cause__)


@pytest.mark.parametrize(
    "raw,shown,category",
    [
        (59.96, 60.0, "Good"),
        (59.94, 59.9, "Moderate"),
        (79.95, 80.0, "Excellent"),
        (39.951, 40.0, "Moderate"),
    ],
)
def test_the_band_follows_the_score_the_user_sees(raw, shown, category):
    """A raw 59.96 is shown as 60.0, so it is Good — never '60.0, Moderate' (rounded once, then banded)."""
    assert readiness.shown(raw) == shown
    assert readiness.band_for(raw, PACKAGED)["category"] == category


def test_overall_score_is_rounded_to_what_is_shown_before_banding():
    """The engine's overall score is the shown value, so its interpretation sees exactly the number
    the UI shows."""
    result = calculate_overall_alignment([_assessment(59.96)], {"DRV001": 3}, DRIVERS, model_config=PACKAGED)
    assert result.overall_score == 60.0
    assert result.interpretation == "Good"
