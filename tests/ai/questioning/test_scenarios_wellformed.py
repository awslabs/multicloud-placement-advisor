"""Offline guard: every scenario under scenarios/ is well-formed ground truth.

Runs in the default suite (not live_eval) and makes no Bedrock call. Checks that each
staircase loads, is monotonic, declares a tier on every sufficient rung and sources on
every insufficient rung, and that its knowledge fixture has organisational knowledge
and at least one external finding, so a rung that expects organisational can reach it.

It catches a malformed scenario before it reaches a live run.
"""

from __future__ import annotations

import pytest

from .mechanical import (
    best_available_source,
    extract_finding_ids,
    has_organisational_knowledge,
)
from .staircase import discover_scenarios, knowledge_fixture_path, load_scenario

_SCENARIOS = discover_scenarios()


@pytest.mark.parametrize("question_id", _SCENARIOS)
def test_scenario_loads_and_is_monotonic(question_id):
    scenario = load_scenario(question_id)  # raises ValueError when a staircase rule is broken
    assert scenario.question_id == question_id
    assert len(scenario.rungs) >= 2
    seen_sufficient = False
    for rung in scenario.rungs:
        if rung.sufficient:
            seen_sufficient = True
            assert rung.expected_tier in ("Large", "Medium", "Small")
        else:
            assert not seen_sufficient, "sufficiency regressed (non-monotonic)"
            assert rung.expected_sources, "insufficient rung must declare sources"


@pytest.mark.parametrize("question_id", _SCENARIOS)
def test_fixture_supports_declared_precedence(question_id):
    md = knowledge_fixture_path(question_id).read_text(encoding="utf-8")
    assert has_organisational_knowledge(md), f"{question_id}: org knowledge missing"
    assert extract_finding_ids(md), f"{question_id}: no external findings parsed"
    scenario = load_scenario(question_id)
    for index, rung in enumerate(scenario.rungs):
        if "organisational" in rung.expected_sources:
            assert (
                best_available_source(rung.expected_sources, md) == "organisational"
            ), f"{question_id} rung {index}: organisational declared but not reachable"


def test_at_least_the_three_anchors_exist():
    assert {"DPQ_O002", "DPQ_G003", "WCQ003"} <= set(_SCENARIOS)
