"""Offline tests for the runner (runner.py): response adaptation, two-pass sequencing and the eval retry.

Deterministic: validate_answer and generate_followups are patched, so no Bedrock call
happens. Covers Pass 2 running only after an insufficient Pass 1, the liveness checks
on ai_metadata, the bounded retry and stop marker, and how a rung's answer is sent.
Not marked live_eval.
"""

from __future__ import annotations

import json
from unittest.mock import patch

import pytest

from app.models.responses import AIFollowUpResponse

from . import runner
from .staircase_helpers import make_scenario


def _scenario():
    """Return a two-rung gravity scenario: an insufficient rung, then a sufficient Large one."""
    return make_scenario(
        rungs=[
            {"provider_answers": {"aws": "vague"}, "sufficient": False, "expected_sources": ["general"]},
            {"provider_answers": {"aws": "resolving detail"}, "sufficient": True, "expected_tier": "Large"},
        ],
        question_id="DPQ_O002",
    )


def test_workload_info_shape():
    s = _scenario()
    wi = json.loads(runner._workload_info(s))
    assert wi == {
        "currentProvider": "aws",
        "targetPlatforms": ["azure", "gcp"],
        "providerLabels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
    }


def test_adapt_follow_ups_pairs_positionally():
    fus = runner._adapt_follow_ups(
        [
            {"knowledge_source": "organisational", "finding_id": None, "evidence": "e1"},
            {"knowledge_source": "external", "finding_id": "DPQ_O002-L1", "evidence": "e2"},
        ],
        ["q1?", "q2?"],
    )
    assert len(fus) == 2
    assert fus[0].knowledge_source == "organisational"
    assert fus[1].finding_id == "DPQ_O002-L1"


def test_adapt_follow_ups_tolerates_missing_attribution():
    fus = runner._adapt_follow_ups([], ["q1?"])
    assert fus[0].knowledge_source == ""


def test_run_rung_sufficient_skips_pass2():
    s = _scenario()
    sufficient_resp = AIFollowUpResponse(
        is_complete=True,
        needs_clarification=False,
        ai_metadata={
            "severity_tier": "Large",
            "pass": "pass1_sufficient",  # nosec B105 - pass label
            "outcome": "success",
            "degraded": False,
        },
    )
    with (
        patch.object(runner, "validate_answer", return_value=sufficient_resp) as p1,
        patch.object(runner, "generate_followups") as p2,
    ):
        result = runner.run_rung_once(s, s.rungs[1])
    assert result.is_sufficient is True
    assert result.severity_tier == "Large"
    assert result.follow_ups == ()
    p1.assert_called_once()
    p2.assert_not_called()  # a sufficient Pass 1 means Pass 2 must not run


def test_run_rung_insufficient_runs_pass2_and_adapts():
    s = _scenario()
    insufficient = AIFollowUpResponse(
        is_complete=False,
        needs_clarification=True,
        follow_up_questions=["need more"],
        ai_metadata={
            "severity_tier": "None",
            "pass": "pass1_insufficient",  # nosec B105 - pass label
            "pass1_reasoning": "missing X",
            "outcome": "success",
            "degraded": False,
        },
    )
    pass2 = AIFollowUpResponse(
        is_complete=False,
        needs_clarification=True,
        follow_up_questions=["Which provider and what coupling?"],
        knowledge_attributions=[{"knowledge_source": "organisational", "finding_id": None}],
    )
    with (
        patch.object(runner, "validate_answer", return_value=insufficient),
        patch.object(runner, "generate_followups", return_value=pass2) as p2,
    ):
        result = runner.run_rung_once(s, s.rungs[0])
    assert result.is_sufficient is False
    assert len(result.follow_ups) == 1
    assert result.follow_ups[0].knowledge_source == "organisational"
    # Pass 2 receives Pass 1's reasoning.
    assert p2.call_args.args[0].pass1_reasoning == "missing X"


def test_run_rung_pass1_transient_with_no_retries_left_could_not_complete(monkeypatch):
    """With no retries left, a transient fault raises CouldNotComplete instead of becoming a graded run.

    A transport failure that ends this way also writes the stop marker, which halts the sweep.
    """
    from fastapi import HTTPException

    from tests.ai.shared.eval_retry import CouldNotComplete

    monkeypatch.setenv("QUESTIONING_EVAL_MAX_RETRIES", "0")  # no retry and no wait in this test
    monkeypatch.delenv("EVAL_STOP_FILE", raising=False)
    s = _scenario()
    with patch.object(runner, "validate_answer", side_effect=HTTPException(status_code=429)):
        with pytest.raises(CouldNotComplete):
            runner.run_rung_once(s, s.rungs[0])


def test_run_rung_n_times_count():
    s = _scenario()
    resp = AIFollowUpResponse(
        is_complete=True,
        needs_clarification=False,
        ai_metadata={"severity_tier": "Large", "outcome": "success", "degraded": False},
    )
    with patch.object(runner, "validate_answer", return_value=resp):
        results = runner.run_rung_n_times(s, s.rungs[1], 5)
    assert len(results) == 5
    assert all(r.is_sufficient for r in results)


# ── Bounded eval retry (tests/ai/shared/eval_retry.py) ───────────────────────


@pytest.fixture
def no_wait(monkeypatch):
    """Set the retry backoff to zero and clear any stop-marker path from the environment."""
    monkeypatch.setenv("QUESTIONING_EVAL_INITIAL_BACKOFF_S", "0")  # no real sleep
    monkeypatch.delenv("EVAL_STOP_FILE", raising=False)


def test_pass1_throttle_retried_in_run_rung(monkeypatch, no_wait):
    """A transient 429 on Pass 1 is retried and can still succeed."""
    monkeypatch.setenv("QUESTIONING_EVAL_MAX_RETRIES", "2")
    from fastapi import HTTPException

    s = _scenario()
    sufficient = AIFollowUpResponse(
        is_complete=True,
        needs_clarification=False,
        ai_metadata={"severity_tier": "Large", "outcome": "success", "degraded": False},
    )
    seq = [HTTPException(status_code=429), sufficient]

    def flaky(_req):
        item = seq.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    with patch.object(runner, "validate_answer", side_effect=flaky):
        result = runner.run_rung_once(s, s.rungs[1])
    assert result.error is None
    assert result.is_sufficient is True


def test_failed_check_retried_then_could_not_complete_stops_the_sweep(monkeypatch, no_wait, tmp_path):
    """A content failure that keeps happening is retried, then raises CouldNotComplete without a stop marker.

    The scenario fails but the sweep goes on: only exhausted transport retries or a config
    failure halt the sweep.
    """
    from src.engine.ai_failure import CONTENT, AnalysisFailed, Cause
    from tests.ai.shared.eval_retry import CouldNotComplete

    monkeypatch.setenv("QUESTIONING_EVAL_MAX_RETRIES", "2")
    stop = tmp_path / "STOP"
    monkeypatch.setenv("EVAL_STOP_FILE", str(stop))
    s = _scenario()
    failed = AnalysisFailed([Cause("answer_validation", "no_tool_output", CONTENT)])
    with patch.object(runner, "validate_answer", side_effect=failed) as gate:
        with pytest.raises(CouldNotComplete):
            runner.run_rung_once(s, s.rungs[1])
    assert gate.call_count == 3  # first try + 2 retries
    assert not stop.exists()  # a content failure does not halt the sweep


def test_transport_exhausted_writes_stop_marker(monkeypatch, no_wait, tmp_path):
    """A transport fault that keeps happening uses up the retries, raises CouldNotComplete and writes the stop marker.

    The model is not responding, so the whole sweep halts.
    """
    from src.engine.ai_failure import TRANSPORT, AnalysisFailed, Cause
    from tests.ai.shared.eval_retry import CouldNotComplete

    monkeypatch.setenv("QUESTIONING_EVAL_MAX_RETRIES", "2")
    stop = tmp_path / "STOP"
    monkeypatch.setenv("EVAL_STOP_FILE", str(stop))
    s = _scenario()
    failed = AnalysisFailed([Cause("answer_validation", "throttled", TRANSPORT)])
    with patch.object(runner, "validate_answer", side_effect=failed) as gate:
        with pytest.raises(CouldNotComplete):
            runner.run_rung_once(s, s.rungs[1])
    assert gate.call_count == 3
    assert "RUN FAILED — could not complete: questioning DPQ_O002 rung 2 pass1" in stop.read_text(encoding="utf-8")


def test_config_failure_stops_at_once(monkeypatch, no_wait, tmp_path):
    from src.engine.ai_failure import CONFIG, AnalysisFailed, Cause
    from tests.ai.shared.eval_retry import StopRun

    stop = tmp_path / "STOP"
    monkeypatch.setenv("EVAL_STOP_FILE", str(stop))
    s = _scenario()
    denied = AnalysisFailed([Cause("answer_validation", "access_denied", CONFIG)])
    with patch.object(runner, "validate_answer", side_effect=denied) as gate:
        with pytest.raises(StopRun):
            runner.run_rung_once(s, s.rungs[1])
    assert gate.call_count == 1
    assert stop.exists()  # a config failure halts the whole sweep


def test_non_retryable_error_is_recorded_not_retried(no_wait):
    from fastapi import HTTPException

    s = _scenario()
    with patch.object(runner, "validate_answer", side_effect=HTTPException(status_code=502)) as gate:
        result = runner.run_rung_once(s, s.rungs[1])
    assert result.error == "pass1_http_502" and gate.call_count == 1


def test_verify_demoted_insufficient_is_graded_not_an_error():
    """Pass 1 demoted a claim whose quote failed the evidence check: a real decision, not an outage."""
    s = _scenario()
    demoted = AIFollowUpResponse(
        is_complete=False,
        needs_clarification=True,
        follow_up_questions=["gap"],
        ai_metadata={
            "severity_tier": "None",
            "pass": "pass1_insufficient",  # nosec B105 - pass label
            "pass1_reasoning": "gap",
            "outcome": "success",
            "degraded": True,
            "verify_failures": ["ANSWER: answer_quote ..."],
        },
    )
    pass2 = AIFollowUpResponse(
        is_complete=False,
        needs_clarification=True,
        follow_up_questions=["q?"],
        knowledge_attributions=[{"knowledge_source": "general", "finding_id": None}],
    )
    with (
        patch.object(runner, "validate_answer", return_value=demoted),
        patch.object(runner, "generate_followups", return_value=pass2),
    ):
        result = runner.run_rung_once(s, s.rungs[0])
    assert result.error is None and result.is_sufficient is False


def test_per_provider_rung_is_sent_as_provider_answers():
    s = make_scenario(
        rungs=[
            {
                "sufficient": False,
                "expected_sources": ["general"],
                "provider_answers": {"aws": "8TB in S3", "azure": "some data"},
            },
            {"provider_answers": {"aws": "x"}, "sufficient": True, "expected_tier": "Small"},
        ],
        question_id="DPQ_G001",
    )
    ok = AIFollowUpResponse(
        is_complete=True,
        needs_clarification=False,
        follow_up_questions=[],
        ai_metadata={"severity_tier": "Small", "outcome": "success", "degraded": False},
    )
    with patch.object(runner, "validate_answer", return_value=ok) as p1:
        runner.run_rung_once(s, s.rungs[0])
    assert p1.call_args.args[0].provider_answers == {"aws": "8TB in S3", "azure": "some data"}
    assert p1.call_args.args[0].workload_answer is None  # the text is sent once, per provider, never joined


def test_workload_rung_is_sent_as_workload_answer():
    s = make_scenario(
        rungs=[
            {"workload_answer": "vague", "sufficient": False, "expected_sources": ["general"]},
            {"workload_answer": "detail", "sufficient": True, "expected_tier": "Small"},
        ]
    )
    ok = AIFollowUpResponse(
        is_complete=True,
        needs_clarification=False,
        follow_up_questions=[],
        ai_metadata={"severity_tier": "Small", "outcome": "success", "degraded": False},
    )
    with patch.object(runner, "validate_answer", return_value=ok) as p1:
        runner.run_rung_once(s, s.rungs[0])
    assert p1.call_args.args[0].workload_answer == "vague"
    assert p1.call_args.args[0].provider_answers is None
