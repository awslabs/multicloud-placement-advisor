"""Offline unit tests for the characterisation report builder.

Deterministic, no Bedrock, not marked live_eval: it runs in the default suite.
"""

from __future__ import annotations

from .report import (
    JudgeVerdict,
    RungRow,
    RunMetadata,
    build_question_report,
    render_report,
    write_report,
)


def _rows_clean_flip_at_2() -> tuple[RungRow, ...]:
    return (
        RungRow(0, "vague answer", False, 0.0, 10, 0, None, None, True, precedence_hit_rate=1.0),
        RungRow(1, "more detail", False, 0.1, 10, 0, None, None, True, precedence_hit_rate=0.9),
        RungRow(2, "resolving answer", True, 1.0, 10, 0, "Medium", 1.0, True),
    )


def test_build_derives_observed_flip_and_monotonic():
    report = build_question_report(
        question_id="DPQ_O002",
        is_gravity=False,
        expected_flip_index=2,
        rungs=_rows_clean_flip_at_2(),
    )
    assert report.observed_flip_index == 2
    assert report.monotonic is True


def test_build_detects_flip_mismatch():
    rows = (
        RungRow(0, "a", False, 0.8, 10, 0, None, None, True),  # flips early
        RungRow(1, "b", True, 1.0, 10, 0, "Small", 1.0, True),
    )
    report = build_question_report("WCQ003", False, 1, rows)
    assert report.observed_flip_index == 0  # expected 1 → mismatch
    assert report.monotonic is True


def test_build_detects_non_monotonic():
    rows = (
        RungRow(0, "a", False, 0.9, 10, 0, None, None, False),
        RungRow(1, "b", True, 0.2, 10, 0, "Small", 0.0, False),  # regressed
    )
    report = build_question_report("WCQ003", False, 1, rows)
    assert report.monotonic is False


def test_observed_flip_none_when_never_sufficient():
    rows = (
        RungRow(0, "a", False, 0.0, 10, 0, None, None, True),
        RungRow(1, "b", True, 0.3, 10, 0, "Small", 0.0, False),  # never majority
    )
    report = build_question_report("WCQ003", False, 1, rows)
    assert report.observed_flip_index is None


def test_render_contains_key_sections_and_values():
    report = build_question_report(
        "DPQ_O002",
        False,
        2,
        _rows_clean_flip_at_2(),
        judge_verdicts=(JudgeVerdict(1, "scope", 0.9, 3, "stayed on gap"),),
        loop_claim_holds=True,
    )
    md = render_report(report, RunMetadata(model_id="claude-x", runs_per_rung=10, region="us-east-1"))
    assert "# Characterisation Report — DPQ_O002" in md
    assert "## Reliability signals" in md
    assert "## Per-rung behaviour" in md
    assert "## Judged properties" in md
    assert "match" in md  # flip matched
    assert "holds" in md  # loop claim
    assert "claude-x" in md
    assert "N" not in md.split("Runs per rung")[0]  # metadata present


def test_render_flags_mismatch_and_nonmonotonic_loudly():
    rows = (
        RungRow(0, "a", False, 0.9, 10, 0, None, None, False),
        RungRow(1, "b", True, 0.2, 10, 0, "Small", 0.0, False),
    )
    report = build_question_report("WCQ003", True, 1, rows, loop_claim_holds=False)
    md = render_report(report, RunMetadata(model_id="m", runs_per_rung=5))
    assert "NO — sufficiency regressed" in md
    assert "VIOLATED" in md
    assert "Gravity question**: yes" in md


def test_write_report_writes_own_path(tmp_path):
    report = build_question_report("DPQ_O002", False, 2, _rows_clean_flip_at_2())
    out = write_report(report, RunMetadata(model_id="m", runs_per_rung=10), tmp_path / "reports")
    assert out.exists()
    assert out.name == "DPQ_O002.md"
    assert "DPQ_O002" in out.read_text()
