"""The driver priority scale comes from drivers[].priorityRange: the readiness weight divides by its max."""

import json
from pathlib import Path

import pytest

from src.engine.calculator import calculate_overall_alignment
from src.engine.priority_scale import priority_range
from src.models.schema import DriverAssessment

# The readiness bands every model configuration carries; these tests change only the driver assessment.
READINESS = json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())["readiness"]

# The scoring working a DriverAssessment carries; the overall alignment does not read it.
_WORKING = {
    "base_score": 50.0,
    "difficulty_impact": 1.0,
    "difficulty_divisor": 15.0,
    "driver_min": -80.0,
    "driver_max": 80.0,
    "synergy_bonus": 0.0,
}

DRIVERS = json.loads((Path(__file__).resolve().parents[2] / "data" / "drivers.json").read_text())["drivers"]


def test_shipped_range_is_1_to_5_on_every_driver():
    assert {(d["priorityRange"]["min"], d["priorityRange"]["max"]) for d in DRIVERS} == {(1, 5)}
    assert priority_range(DRIVERS) == (1, 5)


def test_no_driver_with_a_range_is_an_error():
    with pytest.raises(ValueError, match="priorityRange"):
        priority_range([])


def test_overall_weight_divides_by_the_configured_max():
    """Priority 5 weighs 1.0 on a 1-5 scale and 0.5 on 1-10. Dividing every weight by the same max leaves the
    weighted mean, the readiness score, unchanged; the weights the panel, PDF and chat show do change."""
    das = [
        DriverAssessment(
            **_WORKING, driver_id="DRV001", difficulty=1, priority=5, factor_adjustment=0.0, alignment_score=80.0
        ),
        DriverAssessment(
            **_WORKING, driver_id="DRV002", difficulty=1, priority=1, factor_adjustment=0.0, alignment_score=20.0
        ),
    ]
    priorities = {"DRV001": 5, "DRV002": 1}
    config = {"driver_assessment": {"priority_exponent": 1.0}, "readiness": READINESS}
    on_5 = calculate_overall_alignment(das, priorities, DRIVERS, model_config=config)
    ten = [{"id": d, "priorityRange": {"min": 1, "max": 10}} for d in ("DRV001", "DRV002")]
    on_10 = calculate_overall_alignment(das, priorities, ten, model_config=config)
    assert on_5.driver_contributions["DRV001"].weight == 1.0
    assert on_10.driver_contributions["DRV001"].weight == 0.5
    assert on_10.overall_score == on_5.overall_score
