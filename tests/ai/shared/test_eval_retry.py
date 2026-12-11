"""The eval's bounded outer retry (eval_retry.py): settings, doubling backoff, content at once, config stops, exhaustion."""

from __future__ import annotations

import pytest
from fastapi import HTTPException

from src.engine.ai_failure import CONFIG, CONTENT, TRANSPORT, AnalysisFailed, Cause
from tests.ai.shared import eval_retry as er


def _failed(kind: str, code: str = "x") -> AnalysisFailed:
    return AnalysisFailed([Cause("factor_tiering", code, kind)])


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch):
    for name in ("T_EVAL_MAX_RETRIES", "T_EVAL_INITIAL_BACKOFF_S", "EVAL_STOP_FILE"):
        monkeypatch.delenv(name, raising=False)


def _flaky(errors, result="ok"):
    calls = {"n": 0}

    def fn():
        calls["n"] += 1
        if errors:
            raise errors.pop(0)
        return result

    return fn, calls


def test_defaults_are_four_retries_and_sixty_seconds(monkeypatch):
    assert er.max_retries("T") == 4 and er.initial_backoff_s("T") == 60.0
    monkeypatch.setenv("T_EVAL_MAX_RETRIES", "2")
    monkeypatch.setenv("T_EVAL_INITIAL_BACKOFF_S", "5")
    assert er.max_retries("T") == 2 and er.initial_backoff_s("T") == 5.0
    monkeypatch.setenv("T_EVAL_MAX_RETRIES", "-1")
    monkeypatch.setenv("T_EVAL_INITIAL_BACKOFF_S", "soon")
    assert er.max_retries("T") == 4 and er.initial_backoff_s("T") == 60.0


def test_transport_waits_double_one_two_four_eight_minutes():
    def no_jitter(lo, hi):
        return 0.0

    assert [er.backoff_s(60, n, no_jitter) for n in range(4)] == [60, 120, 240, 480]
    assert 60 <= er.backoff_s(60, 0) <= 66  # jitter: up to 10%


def test_transport_failures_wait_and_doubling_restarts_only_on_transport():
    waits = []
    fn, calls = _flaky([_failed(TRANSPORT), _failed(CONTENT), _failed(TRANSPORT)])
    counts = er.RetryCounts()
    assert er.call_with_eval_retry(fn, "T", counts, sleep=waits.append) == "ok"
    assert calls["n"] == 4
    assert len(waits) == 2 and 60 <= waits[0] <= 66 and 120 <= waits[1] <= 132  # content did not wait
    assert (counts.transport, counts.content) == (2, 1)


def test_content_failures_retry_at_once_and_share_the_retry_count():
    waits = []
    fn, calls = _flaky([_failed(CONTENT, "checks_failed")] * 5)
    counts = er.RetryCounts()
    with pytest.raises(er.CouldNotComplete) as raised:
        er.call_with_eval_retry(fn, "T", counts, sleep=waits.append)
    assert calls["n"] == 5 and waits == [] and counts.content == 4
    assert raised.value.kind == CONTENT and raised.value.tries == 5
    assert counts.causes == {"content:factor_tiering: The AI response failed its evidence checks": 4}


def test_config_failure_stops_at_once():
    fn, calls = _flaky([_failed(CONFIG, "access_denied")])
    with pytest.raises(er.StopRun):
        er.call_with_eval_retry(fn, "T", er.RetryCounts(), sleep=lambda s: None)
    assert calls["n"] == 1


def test_http_and_credential_errors_are_classified():
    class NoCredentialsError(Exception):
        pass

    assert er.classify(HTTPException(status_code=429))[0] == TRANSPORT
    assert er.classify(HTTPException(status_code=403))[0] == CONFIG
    assert er.classify(NoCredentialsError())[0] == CONFIG
    assert er.classify(HTTPException(status_code=502))[0] == er.ERROR
    assert er.classify(KeyError("bug"))[0] == er.ERROR


def test_a_bug_is_not_retried():
    fn, calls = _flaky([KeyError("bug")])
    with pytest.raises(KeyError):
        er.call_with_eval_retry(fn, "T", er.RetryCounts(), sleep=lambda s: None)
    assert calls["n"] == 1


def test_stop_marker_keeps_the_first_reason(tmp_path, monkeypatch):
    assert er.write_stop_marker("no file configured") is None
    marker = tmp_path / "run" / "STOP"
    monkeypatch.setenv("EVAL_STOP_FILE", str(marker))
    er.write_stop_marker("RUN FAILED — could not complete: s1 run 2")
    er.write_stop_marker("second")
    assert marker.read_text(encoding="utf-8") == "RUN FAILED — could not complete: s1 run 2\n"
