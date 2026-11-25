"""Drift from the authored outcome, set against the judges' criteria verdict.

The judges are blind to the authored outcome (sufficient, tier, expected sources). This module
compares the gate's own decisions with that authored outcome in code, and crosses the result with
the judges' band (consensus.py), so a deviation that still meets the criteria shows up as a test
quality issue rather than a gate failure. tools/gen_report.py calls ``render_drift`` for the
consolidated report.

Per rung, two crossings:
- Pass 1: does the gate's decision match the authored outcome (sufficient, and the tier when
  sufficient) in most runs? Crossed with the judges' sufficiency band (combined with tier_correct
  when sufficient).
- Pass 2: are the gate's follow-up source tags within the authored expected sources in most runs?
  Crossed with the judges' knowledge_use band.

Grid values are upper case: MATCH YES/NO, JUDGES PASS/FAIL/CHECK, and one CLASS:
  WORKING                    matches the authored outcome and meets the criteria
  GATE FAILURE               deviates and fails the criteria
  TEST QUALITY: EXPECTATION  deviates but the judges say it meets the criteria (the authored outcome is suspect)
  TEST QUALITY: CRITERIA     matches but the judges say it fails (the rung or the rubric is suspect)
  MIXED                      the judges are split (CHECK band) - read the dossier
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass

CLASSES = ("WORKING", "GATE FAILURE", "TEST QUALITY: EXPECTATION", "TEST QUALITY: CRITERIA", "MIXED")


@dataclass(frozen=True)
class DriftRow:
    """One rung's crossing for one pass."""

    item_id: str
    expected: str  # the authored outcome, e.g. "INSUFFICIENT" / "SUFFICIENT MEDIUM" / "ORGANISATIONAL"
    observed: str  # the gate's most common decision over the runs
    match_runs: int
    runs: int
    judges: str  # PASS / FAIL / CHECK
    klass: str

    @property
    def match(self) -> str:
        """Return YES when more than half of the runs matched the authored outcome, else NO."""
        return "YES" if self.match_runs * 2 > self.runs else "NO"


def classify(match: str, judges: str) -> str:
    """The class for one crossing (see module docstring)."""
    if judges == "CHECK":
        return "MIXED"
    if match == "YES":
        return "WORKING" if judges == "PASS" else "TEST QUALITY: CRITERIA"
    return "TEST QUALITY: EXPECTATION" if judges == "PASS" else "GATE FAILURE"


def combine_bands(bands: Iterable[str | None]) -> str | None:
    """FAIL if any band FAILs, PASS if all PASS, CHECK otherwise; None when no band is known."""
    known = [b for b in bands if b]
    if not known:
        return None
    if "FAIL" in known:
        return "FAIL"
    return "PASS" if all(b == "PASS" for b in known) else "CHECK"


def _records(reports_dir: str, kind: str) -> dict[str, dict[int, dict]]:
    """Return item_id -> run_index -> the first record of that kind seen for the run.

    ``reports_dir`` is the transcripts folder, as for consensus.analyse_transcripts.
    """
    from tests.ai.questioning.consensus import _iter_records

    out: dict[str, dict[int, dict]] = {}
    for rec in _iter_records(reports_dir):
        if rec.get("kind") == kind:
            out.setdefault(rec["item_id"], {}).setdefault(int(rec.get("run_index", 0)), rec)
    return out


def _pass1_label(sufficient: bool, tier: str | None) -> str:
    """Return "INSUFFICIENT" or "SUFFICIENT <TIER>"."""
    return f"SUFFICIENT {str(tier).upper()}" if sufficient else "INSUFFICIENT"


def _majority(labels: list[str]) -> str:
    """Return the most common label (ties go to the alphabetically first), or "-" when there are none."""
    return max(sorted(set(labels)), key=labels.count) if labels else "-"


def pass1_rows(
    reports_dir: str, rung_of: Callable[[str], object], band_of: Callable[[str, str], str | None]
) -> list[DriftRow]:
    """Return the Pass 1 crossing per rung, from the transcript's pass1_gate records.

    ``rung_of(item_id)`` returns the staircase rung (or None); ``band_of(item_id, property)``
    returns the judges' band for that cell (or None). Rungs with no rung or no band are skipped.
    """
    rows = []
    for item_id, runs in sorted(_records(reports_dir, "pass1_gate").items()):
        rung = rung_of(item_id)
        if rung is None:
            continue
        want = _pass1_label(bool(rung.sufficient), rung.expected_tier)
        got = [
            _pass1_label(
                str(r.get("is_sufficient")) == "True" or r.get("is_sufficient") is True, r.get("severity_tier")
            )
            for r in runs.values()
        ]
        props = ("sufficiency", "tier_correct") if rung.sufficient else ("sufficiency",)
        judges = combine_bands(band_of(item_id, p) for p in props)
        if judges is None:
            continue
        hits = sum(g == want for g in got)
        match = "YES" if hits * 2 > len(got) else "NO"
        rows.append(DriftRow(item_id, want, _majority(got), hits, len(got), judges, classify(match, judges)))
    return rows


def pass2_rows(
    reports_dir: str, rung_of: Callable[[str], object], band_of: Callable[[str, str], str | None]
) -> list[DriftRow]:
    """Return the Pass 2 crossing per rung that was graded for knowledge use.

    A run matches when its follow-ups carry at least one source tag and every tag is in the
    rung's expected sources. Crossed with the judges' knowledge_use band.
    """
    rows = []
    for item_id, runs in sorted(_records(reports_dir, "knowledge_use").items()):
        rung = rung_of(item_id)
        if rung is None or not getattr(rung, "expected_sources", None):
            continue
        want = {s.lower() for s in rung.expected_sources}
        got = []
        for r in runs.values():
            tags = {str(fu.get("knowledge_source") or "").lower() for fu in r.get("follow_ups") or []} - {""}
            got.append("+".join(sorted(tags)).upper() or "NONE")
        hits = sum(bool(g != "NONE" and set(g.lower().split("+")) <= want) for g in got)
        judges = band_of(item_id, "knowledge_use")
        if judges is None:
            continue
        match = "YES" if hits * 2 > len(got) else "NO"
        rows.append(
            DriftRow(
                item_id, "/".join(sorted(want)).upper(), _majority(got), hits, len(got), judges, classify(match, judges)
            )
        )
    return rows


def render(title: str, rows: list[DriftRow]) -> str:
    """Render one crossing as Markdown: counts per class, then every rung that is not WORKING."""
    lines = [f"### {title}", "", "| CLASS | RUNGS |", "|---|---|"]
    lines += [f"| {k} | {sum(r.klass == k for r in rows)} |" for k in CLASSES]
    lines += ["", "| RUNG | EXPECTED | OBSERVED | MATCH | JUDGES | CLASS |", "|---|---|---|---|---|---|"]
    order = {k: i for i, k in enumerate(CLASSES)}
    for r in sorted((r for r in rows if r.klass != "WORKING"), key=lambda r: (order[r.klass], r.item_id)):
        lines.append(f"| {r.item_id} | {r.expected} | {r.observed} | {r.match} | " f"{r.judges} | **{r.klass}** |")
    if all(r.klass == "WORKING" for r in rows):
        lines.append("| (every rung WORKING) | | | | | |")
    return "\n".join(lines)


def render_drift(reports_dir: str, rung_of, band_of) -> str:
    """Render the full drift section (Pass 1 and Pass 2) for the consolidated report."""
    head = (
        "## Drift from the authored outcome vs the judges' criteria verdict\n\n"
        "The judges never see the authored outcome. Code compares the gate's decisions with it (MATCH), and "
        "the judges grade the criteria (JUDGES). EXPECTED is the authored outcome; OBSERVED is the gate's decision in "
        "most runs. A deviation the judges PASS is a TEST QUALITY issue, not a gate failure.\n"
    )
    return "\n\n".join(
        [
            head,
            render("Pass 1 (sufficiency and tier)", pass1_rows(reports_dir, rung_of, band_of)),
            render("Pass 2 (follow-up knowledge source)", pass2_rows(reports_dir, rung_of, band_of)),
        ]
    )
