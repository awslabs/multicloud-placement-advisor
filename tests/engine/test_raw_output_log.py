"""Tests for src/engine/raw_output_log.py: the debug-only raw AI output log behind a failed check.

The output quotes the user's answers, so nothing is logged unless LOG_RAW_MODEL_OUTPUT is on; when it is, one
line carries the stage, the attempt, the failed checks and the output, capped at RAW_OUTPUT_LOG_CHARS. The
factor tiering stage logs every attempt that leaves a pair failing.
"""

import logging

import pytest

from src.engine import raw_output_log
from src.engine.raw_output_log import RAW_OUTPUT_LOG_CHARS, log_raw_output, raw_output_logging_on


@pytest.mark.parametrize("value,on", [("true", True), ("1", True), ("YES", True), ("false", False), ("", False)])
def test_the_switch_reads_the_values_settings_reads(monkeypatch, value, on):
    monkeypatch.setenv("LOG_RAW_MODEL_OUTPUT", value)
    assert raw_output_logging_on() is on


def test_nothing_is_logged_when_the_switch_is_off(monkeypatch, caplog):
    monkeypatch.delenv("LOG_RAW_MODEL_OUTPUT", raising=False)
    with caplog.at_level(logging.WARNING, logger=raw_output_log.__name__):
        log_raw_output("factor_tiering:F003#1", 1, {"secret": "the user's answer"}, ["a check"])
    assert caplog.records == []


def test_one_line_carries_the_stage_attempt_failures_and_capped_output(monkeypatch, caplog):
    monkeypatch.setenv("LOG_RAW_MODEL_OUTPUT", "true")
    with caplog.at_level(logging.WARNING, logger=raw_output_log.__name__):
        log_raw_output("factor_tiering:F003#1:retry1", 2, {"text": "x" * (RAW_OUTPUT_LOG_CHARS * 2)}, ["C31 is Medium"])
    (record,) = caplog.records
    line = record.getMessage()
    assert "stage=factor_tiering:F003#1:retry1 attempt=2" in line and '["C31 is Medium"]' in line
    assert len(line.split(" raw=", 1)[1]) == RAW_OUTPUT_LOG_CHARS


def test_factor_tiering_logs_each_attempt_that_leaves_a_pair_failing(monkeypatch, caplog):
    """Every failing attempt of a batch is logged with its own output, the retries included."""
    from src.engine import factor_tiering as ft

    monkeypatch.setenv("LOG_RAW_MODEL_OUTPUT", "true")
    monkeypatch.setattr(ft, "validate", lambda raw, batch, factors, crits, audit: ({}, {("Q1", "F1"): "bad tier"}))

    class Caller:
        calls = 0

        def call(self, prompt, tool, stage, guarded=None):
            Caller.calls += 1
            return {"contributions": [], "n": Caller.calls}

    pair = ft.FactorPair("Q1", "F1", "q", (("aws", "answer"),))
    with caplog.at_level(logging.WARNING, logger=raw_output_log.__name__):
        ft._attempt_batch(Caller(), "F1#1", [pair], {}, "prompt", "guarded", ft.StageResult(requested=1))
    stages = [r.getMessage().split(" ")[1] for r in caplog.records if "ai_raw_output" in r.getMessage()]
    assert stages == [
        "stage=factor_tiering:F1#1",
        "stage=factor_tiering:F1#1:retry1",
        "stage=factor_tiering:F1#1:retry2",
    ]
