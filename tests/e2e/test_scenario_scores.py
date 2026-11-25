"""Golden regression test for the reference scenarios' overall readiness scores.

What is being tested:
    The full deterministic scoring pipeline (factor assessments -> driver
    assessments -> overall alignment) run over every scenario in
    ``tests/scenarios/complete/*/scenario.json`` against the live config in ``data/``.

Why this test exists:
    The golden scores freeze each scenario's overall readiness, so any change to
    the scoring model (question-to-factor impact directions, factor-to-driver signs
    and weights, bounds or formulas) shows up as a test diff rather than silently
    shifting the numbers.

How it works:
    Loads real config and each scenario's question_responses, runs the real
    engine functions (no AI, no mocks) with a neutral difficulty of 1 so the
    test isolates the factor/weight contribution from the separate
    requirement-difficulty layer, and asserts the overall score matches the
    frozen EXPECTED_OVERALL value within a small tolerance.

What is NOT covered:
    - AI requirement analysis / driver difficulty (held neutral at 1 here)
    - Gravity / provider recommendation
    - API, UI, narrative generation
"""

import json
from pathlib import Path

import pytest

from engine.calculator import (
    calculate_driver_assessments,
    calculate_factor_assessments,
    calculate_overall_alignment,
)

# ---------------------------------------------------------------------------
# Config + scenario loading
# ---------------------------------------------------------------------------

_REPO_ROOT = Path(__file__).resolve().parents[2]
_DATA = _REPO_ROOT / "data"
# Complete scenarios (each with an oracle.md of expected results), shared with the AI analysis
# eval. Incomplete scenarios live under tests/scenarios/incomplete/ and are not
# score-tested: an incomplete assessment has no stable frozen score.
_SCENARIOS = _REPO_ROOT / "tests" / "scenarios" / "complete"

# Neutral difficulty isolates the factor/weight model under test from the
# separate requirement-difficulty layer.
_NEUTRAL_DIFFICULTY = 1

# Tolerance for the frozen overall score (floating-point + rounding headroom).
_TOL = 0.1

# Frozen golden overall readiness scores (difficulty = 1, neutral). Update them deliberately, with review,
# when the scoring model changes on purpose; an unexpected diff here is a regression signal.
EXPECTED_OVERALL = {
    "aws-gcp-azure-concentration-risk": 76.5,
    "aws-locked-legacy-migration": 40.0,
    "azure-regulatory-mandate": 36.3,
    "balanced-no-preference": 82.6,
    "best-of-breed-manufacturing": 72.8,
    "cloud-native-portable": 83.5,
    "cost-arbitrage-portable": 84.7,
    "cost-driven-multi-commit": 81.6,
    "cross-cloud-analytics-split": 75.3,
    "gcp-ml-data-gravity": 44.3,
    "hybrid-on-prem-aws": 41.2,
    "migrate-to-azure-compliance": 81.0,
    "migrate-to-gcp-analytics": 77.0,
    "minimal-simple-webapp": 82.6,
    "on-prem-legacy-migration": 40.8,
    "post-merger-aws-azure": 75.2,
    "regulated-bank-concentration-exit": 85.5,
    "resilience-active-active": 59.2,
    "single-provider-skills-gap": 73.4,
    "vendor-lockin-escape": 28.9,
    # Story scenarios (based on customer stories). Static engine scores (difficulty neutral).
    "claims-sql-estate-ea-renewal": 55.9,
    "dc-exit-microsoft-estate": 57.7,
    "mainframe-channels-lease-exit": 50.6,
    "media-analytics-colo-exit": 59.0,
    "payments-dora-exit-plan": 50.6,
    "post-merger-analytics-consolidation": 54.0,
    "public-sector-sovereign-case-management": 49.7,
    "retail-personalisation-on-bigquery": 55.4,
    "shadow-it-loyalty-platform": 42.3,
    "vmware-renewal-dc-exit": 43.2,
}


def _scenario_name(scenario_path: Path) -> str:
    """Return the scenario name, which is its fixture directory: tests/scenarios/complete/<name>/scenario.json."""
    return scenario_path.parent.name


def _load_json(name: str):
    with open(_DATA / name, encoding="utf-8") as fh:
        return json.load(fh)


def _flatten_questions(questions_doc: dict) -> list[dict]:
    qs = list(questions_doc.get("workloadContextQuestions", []))
    for category_qs in questions_doc.get("decisionPointQuestions", {}).values():
        qs.extend(category_qs)
    return qs


class _Resp:
    """Minimal response object matching the engine's attribute access."""

    def __init__(self, question_id: str, answer):
        self.question_id = question_id
        self.answer = answer


@pytest.fixture(scope="module")
def engine_inputs():
    """Return the real configuration and factor knowledge the engine needs, loaded once per module."""
    questions_doc = _load_json("questions.json")
    return {
        "questions": _flatten_questions(questions_doc),
        "factors": _load_json("factors.json")["factors"],
        "drivers": _load_json("drivers.json")["drivers"],
        "synergies": _load_json("synergies.json").get("synergies", []),
        "model_config": _load_json("model_config.json"),
        "factor_knowledge": {
            p.stem: p.read_text(encoding="utf-8") for p in sorted((_DATA / "knowledge" / "factors").glob("F*.md"))
        },
    }


def _score_scenario(scenario_path: Path, inputs: dict) -> float:
    scenario = json.loads(scenario_path.read_text(encoding="utf-8"))
    responses = [_Resp(r["question_id"], r["answer"]) for r in scenario["question_responses"]]
    priorities = {d["id"]: 0 for d in inputs["drivers"]}
    priorities.update(scenario.get("driver_priorities") or {})

    # The no-AI path (questions.json holds only impact directions): the scenario answers carry no
    # Pass 1 tier, so each "yes" is ROC-sized from the factor's knowledge and a positive "no" earns
    # the factor's tier maximum.
    factor_assessments = calculate_factor_assessments(
        inputs["questions"],
        responses,
        inputs["factors"],
        factor_knowledge=inputs["factor_knowledge"],
        unvalidated_roc=True,
    )
    difficulty = {d["id"]: _NEUTRAL_DIFFICULTY for d in inputs["drivers"]}
    driver_assessments = calculate_driver_assessments(
        inputs["drivers"],
        factor_assessments,
        difficulty,
        priorities,
        inputs["synergies"],
        inputs["model_config"],
        questions=inputs["questions"],
        factors=inputs["factors"],
    )
    overall = calculate_overall_alignment(
        driver_assessments,
        priorities,
        drivers=inputs["drivers"],
        model_config=inputs["model_config"],
    )
    return overall.overall_score


def _scenario_files() -> list[Path]:
    return sorted(_SCENARIOS.glob("*/scenario.json"))


def test_all_scenarios_have_a_frozen_expected_score():
    """Every scenario file must have a golden entry (and vice versa) so a new
    scenario cannot be added without consciously freezing its score."""
    on_disk = {_scenario_name(p) for p in _scenario_files()}
    frozen = set(EXPECTED_OVERALL)
    assert on_disk == frozen, (
        f"scenario/golden mismatch: "
        f"missing golden for {sorted(on_disk - frozen)}; "
        f"stale golden for {sorted(frozen - on_disk)}"
    )


@pytest.mark.e2e
@pytest.mark.parametrize("scenario_path", _scenario_files(), ids=_scenario_name)
def test_scenario_overall_score_matches_golden(scenario_path, engine_inputs):
    expected = EXPECTED_OVERALL[_scenario_name(scenario_path)]
    actual = _score_scenario(scenario_path, engine_inputs)
    assert actual == pytest.approx(expected, abs=_TOL), (
        f"{_scenario_name(scenario_path)}: overall readiness {actual:.1f} != "
        f"frozen {expected:.1f} (tolerance {_TOL}). If this change is "
        f"intentional, update EXPECTED_OVERALL with review."
    )
