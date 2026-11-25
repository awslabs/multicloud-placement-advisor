"""Tests that the current provider from Workload Context feeds gravity, so migration complexity can use it.

Gravity is collected for the targets and the current provider (built-in, or a custom id such as
"other"), not for a hard-coded provider list. The current provider is never ranked or named
as the highest-gravity provider when it is not a target; its gravity only feeds the leaving cost.
"""

import json
from pathlib import Path

import pytest

from src.engine.gravity_extractor import extract_comprehensive_gravity, recognised_providers
from src.engine.provider_analyzer import analyze_provider_fit

ROOT = Path(__file__).resolve().parents[2]
QUESTIONS = [
    q
    for group in json.loads((ROOT / "data/questions.json").read_text())["decisionPointQuestions"].values()
    for q in group
]
MODEL_CONFIG = json.loads((ROOT / "data/model_config.json").read_text())
PRIORITIES = {f"DRV00{i}": 3 for i in range(1, 6)}
LEAVING_COST_QUESTION = "DPQ_G001"  # influencesMigrationComplexity, not inverted
TARGETS = ["aws", "gcp"]


def _answer_for(provider: str) -> dict:
    """A Yes answer naming only this provider on the leaving-cost question."""
    return {
        "question_id": LEAVING_COST_QUESTION,
        "answer": True,
        "provider_answers": {provider: "We hold a three-year commitment we would pay twice."},
    }


def _user_score(provider: str) -> dict:
    """A user-set score (no AI) for this provider's link."""
    return {(LEAVING_COST_QUESTION, provider): {"score": 8, "rationale": "user"}}


def test_leaving_cost_question_is_flagged():
    question = next(q for q in QUESTIONS if q["id"] == LEAVING_COST_QUESTION)
    assert question.get("influencesMigrationComplexity") is True
    assert not question["providerGravity"].get("inverted")


@pytest.mark.parametrize("current", ["azure", "on-premises", "other"])
def test_current_provider_not_a_target_gets_a_leaving_cost(current):
    """Built-in and custom ("other") current providers count the same way."""
    summary = analyze_provider_fit(
        [_answer_for(current)],
        QUESTIONS,
        current,
        60.0,
        PRIORITIES,
        [],
        model_config=MODEL_CONFIG,
        target_platforms=TARGETS,
        gravity_overrides=_user_score(current),
        workload_name="Payments platform",
    )
    assert summary.migration_complexity_details["current_gravity"] > 0
    assert summary.migration_complexity_details["normalized_gravity"] > 0
    # Never ranked or named: it is not a target.
    assert [ranking.provider for ranking in summary.provider_rankings] == ["aws", "gcp"]
    assert summary.highest_gravity_provider is None
    assert {row["provider"] for row in summary.gravity_spread["shares"]} == set(TARGETS)


def test_custom_and_built_in_current_provider_give_the_same_leaving_cost():
    costs = {
        current: analyze_provider_fit(
            [_answer_for(current)],
            QUESTIONS,
            current,
            60.0,
            PRIORITIES,
            [],
            model_config=MODEL_CONFIG,
            target_platforms=TARGETS,
            gravity_overrides=_user_score(current),
            workload_name="Payments platform",
        ).migration_complexity_details["normalized_gravity"]
        for current in ("azure", "other")
    }
    assert costs["azure"] == costs["other"]


def test_provider_neither_target_nor_current_creates_no_gravity():
    """Only what Workload Context names counts: no hard-coded provider list."""
    gravity = extract_comprehensive_gravity(
        [_answer_for("azure")],
        QUESTIONS,
        PRIORITIES,
        [],
        MODEL_CONFIG,
        TARGETS,
        gravity_overrides=_user_score("azure"),
        current_provider="other",
    )
    assert "azure" not in gravity


def test_recognised_providers_are_the_targets_and_the_current_provider():
    assert recognised_providers(["aws", "gcp"], "azure") == {"aws", "gcp", "azure"}
    assert recognised_providers(["aws", "gcp"], "Other") == {"aws", "gcp", "other"}
    assert recognised_providers(["aws", "gcp"], "aws") == {"aws", "gcp"}
    assert recognised_providers(["aws", "gcp"], "none") == {"aws", "gcp"}
    assert recognised_providers(["aws", "gcp"], None) == {"aws", "gcp"}


def test_leaving_cost_sources_carry_the_score_source_and_rationale():
    """Each leaving-cost tie records where its score came from and why, so it can be reviewed and judged."""
    summary = analyze_provider_fit(
        [_answer_for("other")],
        QUESTIONS,
        "other",
        60.0,
        PRIORITIES,
        [],
        model_config=MODEL_CONFIG,
        target_platforms=TARGETS,
        gravity_overrides=_user_score("other"),
        workload_name="Payments platform",
    )
    sources = summary.migration_complexity_details["leaving_cost_sources"]
    assert sources and all(
        s["score_source"] == "user" and s["score_rationale"] == "user" and s["scored_provider"] == "other"
        for s in sources
    )


def test_gravity_buckets_follow_the_target_order_on_every_run():
    """The provider order is the target order, then the current provider, whatever the process's hash seed.

    A set's iteration order changes with PYTHONHASHSEED, so the result is read in fresh processes with
    different seeds.
    """
    import os
    import subprocess
    import sys

    script = (
        "import json; from src.engine.gravity_extractor import extract_comprehensive_gravity as x; "
        "q=[g for v in json.load(open('data/questions.json'))['decisionPointQuestions'].values() for g in v]; "
        "m=json.load(open('data/model_config.json')); "
        "p=['oracle-cloud', 'aws', 'my-cloud', 'gcp', 'azure', 'other']; "
        "r=[{'question_id': 'DPQ_G001', 'answer': True, 'provider_answers': {n: 'Data is here.' for n in p}}]; "
        "o={('DPQ_G001', n): {'score': 5, 'rationale': 'user'} for n in p}; "
        "print(list(x(r, q, {f'DRV00{i}': 3 for i in range(1, 6)}, [], model_config=m, "
        "target_platforms=p[:5], gravity_overrides=o, current_provider='other')))"
    )
    orders = set()
    for seed in ("0", "1", "2", "3", "4", "5"):
        env = {**os.environ, "PYTHONHASHSEED": seed, "PYTHONPATH": os.pathsep.join([str(ROOT), str(ROOT / "src")])}
        out = subprocess.run(
            [sys.executable, "-c", script], cwd=ROOT, env=env, capture_output=True, text=True, check=True
        )
        orders.add(out.stdout.strip())
    assert orders == {"['oracle-cloud', 'aws', 'my-cloud', 'gcp', 'azure', 'other']"}
