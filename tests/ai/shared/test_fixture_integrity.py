"""Fixture integrity: the eval and UI fixtures must look like what the real UI sends (offline, no Bedrock).

- ``answer`` is the definitive Yes/No: a boolean, never text (src/engine/answers.py).
- A Yes carries its text in the named object for its question type, and only there: a decision
  question (DPQ_*) in ``provider_answers`` (gravity links come only from those keys), a workload
  question (WCQ*) in ``workload_answer``. A No carries no text.
- A Yes answer marked ``validated`` carries Pass 1's tier (else analysis would silently score it by ROC).
- Every complete-scenario Yes answer is validated (complete = every answer passed Pass 1).
- A complete scenario answers every question, once (an unanswered question would be analysed as No).
- A questioning staircase's ``is_gravity`` matches the question config, and every rung carries
  exactly its question type's object (provider_answers for a decision question, workload_answer
  otherwise) and no ``answer`` key (so the eval sends what the UI sends).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[3]
SCENARIOS = sorted((REPO / "tests" / "scenarios").glob("*/*/scenario.json"))
STAIRCASES = sorted((REPO / "tests" / "ai" / "questioning" / "scenarios").glob("*/staircase.yaml"))
TIERS = {"Large", "Medium", "Small"}


def _gravity_ids() -> set:
    doc = json.loads((REPO / "data" / "questions.json").read_text(encoding="utf-8"))
    return {q["id"] for group in doc["decisionPointQuestions"].values() for q in group if q.get("providerGravity")}


GRAVITY = _gravity_ids()


def _all_question_ids() -> set:
    doc = json.loads((REPO / "data" / "questions.json").read_text(encoding="utf-8"))
    workload = {q["id"] for q in doc["workloadContextQuestions"]}
    return workload | {q["id"] for group in doc["decisionPointQuestions"].values() for q in group}


ALL_QUESTIONS = _all_question_ids()


def _shape_problems(r: dict) -> list:
    """Why one response does not have the boolean-answer + named-object shape ([] when it does)."""
    qid, answer = r["question_id"], r.get("answer")
    decision = qid.startswith("DPQ")
    problems = []
    if not isinstance(answer, bool):
        problems.append(f"{qid}: answer must be true/false, got {type(answer).__name__}")
    if answer is True and decision and not r.get("provider_answers"):
        problems.append(f"{qid}: Yes decision answer without provider_answers")
    if answer is True and not decision and not str(r.get("workload_answer") or "").strip():
        problems.append(f"{qid}: Yes workload answer without workload_answer")
    if decision and "workload_answer" in r:
        problems.append(f"{qid}: decision answer with workload_answer")
    if not decision and "provider_answers" in r:
        problems.append(f"{qid}: workload answer with provider_answers")
    if answer is False and (r.get("provider_answers") or r.get("workload_answer")):
        problems.append(f"{qid}: No answer with text")
    return problems


@pytest.mark.parametrize("path", SCENARIOS, ids=lambda p: f"{p.parent.parent.name}/{p.parent.name}")
def test_scenario_answers_match_what_the_ui_sends(path):
    scenario = json.loads(path.read_text(encoding="utf-8"))
    completion = scenario.get("question_completion") or {}
    complete = path.parent.parent.name == "complete"
    problems = []
    for r in scenario["question_responses"]:
        qid, state = r["question_id"], completion.get(r["question_id"])
        problems += _shape_problems(r)
        if r.get("answer") is not True:
            continue
        if complete and state != "validated":
            problems.append(f"{qid}: complete scenario, but its answer is {state!r}")
        if state == "validated" and r.get("severity_tier") not in TIERS:
            problems.append(f"{qid}: marked validated but has no Pass 1 tier")
    assert not problems, problems


COMPLETE_SCENARIOS = [p for p in SCENARIOS if p.parent.parent.name == "complete"]


@pytest.mark.parametrize("path", COMPLETE_SCENARIOS, ids=lambda p: p.parent.name)
def test_complete_scenario_answers_every_question_once(path):
    """A complete scenario has one response per question: none missing (it would be analysed as No), none extra."""
    ids = [r["question_id"] for r in json.loads(path.read_text(encoding="utf-8"))["question_responses"]]
    missing, unknown = sorted(ALL_QUESTIONS - set(ids)), sorted(set(ids) - ALL_QUESTIONS)
    repeated = sorted({qid for qid in ids if ids.count(qid) > 1})
    assert not (missing or unknown or repeated), {"missing": missing, "unknown": unknown, "repeated": repeated}


@pytest.mark.parametrize("path", STAIRCASES, ids=lambda p: p.parent.name)
def test_staircase_rungs_carry_their_question_types_object(path):
    staircase = yaml.safe_load(path.read_text(encoding="utf-8"))
    qid = staircase["question_id"]
    assert bool(staircase.get("is_gravity")) == (
        qid in GRAVITY
    ), f"{qid}: is_gravity disagrees with the question config"
    key, other = (
        ("provider_answers", "workload_answer") if qid.startswith("DPQ") else ("workload_answer", "provider_answers")
    )
    bad = [i for i, rung in enumerate(staircase["rungs"]) if not rung.get(key) or other in rung or "answer" in rung]
    assert not bad, f"{qid}: rungs without only {key}: {bad}"


def test_shape_check_catches_each_wrong_shape():
    """The checker itself: each wrong shape is reported, the right ones are not."""
    assert _shape_problems({"question_id": "DPQ_G001", "answer": True, "provider_answers": {"aws": "x"}}) == []
    assert _shape_problems({"question_id": "WCQ001", "answer": True, "workload_answer": "x"}) == []
    assert _shape_problems({"question_id": "WCQ001", "answer": False}) == []
    for bad in (
        {"question_id": "DPQ_G001", "answer": "AWS: x", "provider_answers": {"aws": "x"}},
        {"question_id": "DPQ_G001", "answer": True},
        {"question_id": "WCQ001", "answer": True},
        {"question_id": "WCQ001", "answer": False, "workload_answer": "x"},
        {"question_id": "WCQ001", "answer": True, "workload_answer": "x", "provider_answers": {"aws": "x"}},
    ):
        assert _shape_problems(bad), bad
