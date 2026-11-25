"""Tests that drivers[].factorWeights is the one source of driver/factor weights: {factor: {weight, rationale}}."""

import json
from pathlib import Path

from src.engine.driver_weights import factor_weights

DRIVERS = json.loads((Path(__file__).resolve().parents[2] / "data" / "drivers.json").read_text())["drivers"]


def test_shipped_drivers_give_a_weight_and_a_rationale_per_pair():
    for driver in DRIVERS:
        for entry in driver["factorWeights"].values():
            assert set(entry) == {"weight", "rationale"} and entry["rationale"].strip()


def test_weights_by_factor():
    driver = {"factorWeights": {"F1": {"weight": 1.0, "rationale": "r"}, "F2": {"weight": -0.5, "rationale": ""}}}
    assert factor_weights(driver) == {"F1": 1.0, "F2": -0.5}
