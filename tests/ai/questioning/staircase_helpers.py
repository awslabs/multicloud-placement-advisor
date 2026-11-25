"""Test-only builder for Scenario objects, used by the offline unit tests.

``make_scenario`` builds a validated Scenario from plain rung dicts, so the offline
tests exercise the mechanical analysis with hand-built staircases instead of the
YAML fixtures under scenarios/.
"""

from __future__ import annotations

from .staircase import Rung, Scenario


def make_scenario(rungs: list[dict], question_id: str = "WCQ999", is_gravity: bool = False) -> Scenario:
    """Build a validated Scenario from a list of rung dicts (keys as in staircase.yaml)."""
    scenario = Scenario(
        question_id=question_id,
        is_gravity=is_gravity,
        current_provider="aws",
        target_platforms=("azure", "gcp"),
        priorities={},
        rungs=tuple(
            Rung(
                sufficient=r["sufficient"],
                expected_tier=r.get("expected_tier"),
                expected_sources=tuple(r.get("expected_sources", []) or []),
                gap=r.get("gap", ""),
                provider_answers=r.get("provider_answers"),
                workload_answer=r.get("workload_answer"),
            )
            for r in rungs
        ),
    )
    scenario.validate()
    return scenario
