"""Render a per-question characterisation report from reliability data.

The report is the eval's deliverable: a profile of how reliably the gate (the
model under test) behaves, not a pass/fail. It reports raw rates
with no thresholds.

A rung is one answer on a question's staircase of answers of increasing detail.
This module takes plain dataclasses rather than the questioning module's types, so it
does not depend on one eval: tests/ai/questioning/test_questioning_reliability.py
adapts its RungReliability into RungRow before calling ``build_question_report`` and
``write_report``.
"""

from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class RunMetadata:
    """Provenance of a characterisation run."""

    model_id: str
    runs_per_rung: int
    region: str = ""
    timestamp: str = field(default_factory=lambda: _dt.datetime.now().isoformat(timespec="seconds"))
    git_commit: str = ""


@dataclass(frozen=True)
class RungRow:
    """One rung's reliability, flattened for presentation.

    Mirrors the questioning module's RungReliability without importing it, so this
    module does not depend on the questioning eval.
    """

    rung_index: int
    answer_preview: str
    expected_sufficient: bool
    sufficient_rate: float
    runs: int
    errors: int
    expected_tier: str | None
    tier_agreement: float | None
    stable: bool
    # Mechanical attribution signal for insufficient rungs (follow-ups):
    precedence_hit_rate: float | None = None
    attribution_violations: int = 0


@dataclass(frozen=True)
class JudgeVerdict:
    """A judge-panel verdict for one fuzzy property on one rung."""

    rung_index: int
    property_name: str  # the judged property id, as the judge returns it
    pass_rate: float  # fraction of runs the panel passed
    panel_size: int
    notes: str = ""


@dataclass(frozen=True)
class QuestionReport:
    """Everything needed to render one question's characterisation."""

    question_id: str
    is_gravity: bool
    expected_flip_index: int
    observed_flip_index: int | None  # first rung with majority-sufficient; None if never
    monotonic: bool
    rungs: tuple[RungRow, ...]
    judge_verdicts: tuple[JudgeVerdict, ...] = ()
    loop_claim_holds: bool | None = None  # whether the "asks one round / does not loop" claim holds
    notes: str = ""


def build_question_report(
    question_id: str,
    is_gravity: bool,
    expected_flip_index: int,
    rungs: tuple[RungRow, ...],
    judge_verdicts: tuple[JudgeVerdict, ...] = (),
    loop_claim_holds: bool | None = None,
    notes: str = "",
) -> QuestionReport:
    """Assemble a QuestionReport, deriving observed flip and monotonicity."""
    observed_flip = next(
        (r.rung_index for r in rungs if _is_number(r.sufficient_rate) and r.sufficient_rate >= 0.5),
        None,
    )
    monotonic = _derive_monotonic(rungs)
    return QuestionReport(
        question_id=question_id,
        is_gravity=is_gravity,
        expected_flip_index=expected_flip_index,
        observed_flip_index=observed_flip,
        monotonic=monotonic,
        rungs=rungs,
        judge_verdicts=judge_verdicts,
        loop_claim_holds=loop_claim_holds,
        notes=notes,
    )


def _is_number(value: float) -> bool:
    """True unless value is NaN."""
    return value == value


def _derive_monotonic(rungs: tuple[RungRow, ...]) -> bool:
    """Majority sufficiency must not regress as the staircase climbs."""
    seen = False
    for r in rungs:
        majority = _is_number(r.sufficient_rate) and r.sufficient_rate >= 0.5
        if majority:
            seen = True
        elif seen:
            return False
    return True


def _pct(value: float | None) -> str:
    """Render a 0..1 rate as a percentage, or n/a."""
    if value is None or not _is_number(value):
        return "n/a"
    return f"{value * 100:.0f}%"


def render_report(report: QuestionReport, metadata: RunMetadata) -> str:
    """Render a single question's characterisation report as Markdown."""
    lines: list[str] = []
    lines.append(f"# Characterisation Report — {report.question_id}")
    lines.append("")
    lines.append(f"**Generated**: {metadata.timestamp}  ")
    lines.append(f"**Model**: `{metadata.model_id}`  ")
    if metadata.region:
        lines.append(f"**Region**: `{metadata.region}`  ")
    lines.append(f"**Runs per rung (N)**: {metadata.runs_per_rung}  ")
    if metadata.git_commit:
        lines.append(f"**Commit**: `{metadata.git_commit}`  ")
    lines.append(f"**Gravity question**: {'yes' if report.is_gravity else 'no'}")
    lines.append("")
    lines.append(
        "> Characterisation run — raw rates only, no pass/fail bar. "
        "The acceptable reliability bar is set from these observed numbers."
    )
    lines.append("")

    # Headline reliability signals
    lines.append("## Reliability signals")
    lines.append("")
    flip_match = (
        "n/a"
        if report.observed_flip_index is None
        else ("match" if report.observed_flip_index == report.expected_flip_index else "MISMATCH")
    )
    lines.append("| Property | Value |")
    lines.append("|---|---|")
    lines.append(f"| Expected flip rung | {report.expected_flip_index} |")
    lines.append(
        f"| Observed flip rung | "
        f"{'never' if report.observed_flip_index is None else report.observed_flip_index} ({flip_match}) |"
    )
    lines.append(f"| Monotonic | {'yes' if report.monotonic else 'NO — sufficiency regressed'} |")
    if report.loop_claim_holds is not None:
        lines.append(f"| 'Asks one round / does not loop' | " f"{'holds' if report.loop_claim_holds else 'VIOLATED'} |")
    lines.append("")

    # Per-rung table
    lines.append("## Per-rung behaviour")
    lines.append("")
    lines.append(
        "| Rung | Answer | Expected | Sufficient-rate | Stable | Errors | "
        "Tier agree | Precedence hit | Attr. violations |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for r in report.rungs:
        expected = "sufficient" if r.expected_sufficient else "insufficient"
        lines.append(
            f"| {r.rung_index} "
            f"| {_truncate(r.answer_preview, 40)} "
            f"| {expected} "
            f"| {_pct(r.sufficient_rate)} ({r.runs - r.errors}/{r.runs}) "
            f"| {'yes' if r.stable else 'NO'} "
            f"| {r.errors} "
            f"| {_pct(r.tier_agreement)}{'' if r.expected_tier is None else ' → ' + r.expected_tier} "
            f"| {_pct(r.precedence_hit_rate)} "
            f"| {r.attribution_violations} |"
        )
    lines.append("")

    # Judge verdicts
    if report.judge_verdicts:
        lines.append("## Judged properties (blind judge panel)")
        lines.append("")
        lines.append("| Rung | Property | Panel pass-rate | Panel size | Notes |")
        lines.append("|---|---|---|---|---|")
        for v in report.judge_verdicts:
            lines.append(
                f"| {v.rung_index} | {v.property_name} | {_pct(v.pass_rate)} "
                f"| {v.panel_size} | {_truncate(v.notes, 60)} |"
            )
        lines.append("")

    if report.notes:
        lines.append("## Notes")
        lines.append("")
        lines.append(report.notes)
        lines.append("")

    return "\n".join(lines)


def _truncate(text: str, limit: int) -> str:
    """Single-line, length-bounded cell text."""
    flat = " ".join((text or "").split())
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def write_report(report: QuestionReport, metadata: RunMetadata, reports_dir: Path) -> Path:
    """Render and write the report to reports_dir/<question_id>.md.

    Returns the path written. The caller owns the directory choice so the eval
    writes to tests/ai/questioning/reports/ and never the unit-test report path.
    """
    reports_dir.mkdir(parents=True, exist_ok=True)
    path = reports_dir / f"{report.question_id}.md"
    path.write_text(render_report(report, metadata), encoding="utf-8")
    return path
