#!/usr/bin/env python3
"""Generate the consolidated eval report, with inline diagnostic dossiers.

One Markdown document: the per-property column totals, the per-rung grid (with row
and column margins), the per-property roll-up and non-PASS cells (consensus.py), the
drift section (drift.py), and a self-contained diagnostic dossier for every non-PASS
(CHECK or FAIL) cell. The dossiers join the transcript verdicts with the scenario
(user answer, gap, expected tier and sources), the Severity Test and the knowledge
section in play, so a reader can reach a conclusion on each issue in one place.

Called by conftest.py at the end of a live_eval session and by tools/run_full41.py at
the end of a sweep. Output goes into the run's folder under reports/; git ignores
everything there except consolidated_report.md.

Usage:
    python3 -m tests.ai.questioning.tools.gen_report REPORTS_DIR OUT.md ["Title"]
  or import and call generate_report(reports_dir, out_path, title).

REPORTS_DIR is the folder holding the run's *.transcript.jsonl files (normally
tests/ai/questioning/reports/<run-id>/transcripts). OUT.md defaults to
consolidated_report.md inside REPORTS_DIR.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Resolve the repository root from this file's location (tests/ai/questioning/tools) and put it and
# app/backend on sys.path, so the tool runs from any working directory.
_REPO_ROOT = Path(__file__).resolve().parents[4]
for _p in (_REPO_ROOT, _REPO_ROOT / "app" / "backend"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from tests.ai.questioning.consensus import (  # noqa: E402
    ALL_PROPERTIES,
    DossierContext,
    analyse_transcripts,
    column_totals,
    render_consensus,
    render_diagnostic_dossier,
    render_rung_grid,
)
from tests.ai.questioning.judge import _external_section, _org_section  # noqa: E402
from tests.ai.questioning.staircase import knowledge_fixture_path, load_scenario  # noqa: E402


def _severity_table(km: str) -> str:
    """Return the Severity Test section of a knowledge file, or a placeholder when it is missing."""
    start = km.find("## Severity Test")
    end = km.find("## Organisational Knowledge", start)
    if start >= 0 and end >= 0:
        return km[start:end].strip()
    return "(severity table unavailable)"


def _knowledge_excerpt(km: str, sources: tuple[str, ...]) -> str:
    """Return the organisational and external sections for this rung's expected sources.

    The external section is cut to its first 900 characters. When neither source is
    expected, returns a note saying the expected source is general.
    """
    parts = []
    if "organisational" in sources:
        parts.append(_org_section(km))
    if "external" in sources:
        parts.append(_external_section(km)[:900])
    if not parts:  # only general knowledge is expected
        return "(expected source is general — no specific curated item should match)"
    return "\n\n".join(parts)


def _rung_index(item_id: str) -> int:
    """Return the rung index from an item id such as DPQ_C001-r2."""
    return int(item_id.rsplit("-r", 1)[1])


def _question_id(item_id: str) -> str:
    """Return the question id from an item id such as DPQ_C001-r2."""
    return item_id.rsplit("-r", 1)[0]


def _drift_section(reports_dir: str, cells: dict) -> str:
    """Return the drift section: the authored outcome compared in code, crossed with the judges' band per rung."""
    from tests.ai.questioning.drift import render_drift

    scenarios: dict[str, object] = {}

    def rung_of(item_id: str):
        qid, ri = _question_id(item_id), _rung_index(item_id)
        if qid not in scenarios:
            try:
                scenarios[qid] = load_scenario(qid)
            except Exception:  # noqa: BLE001 - a missing scenario only drops its rows
                scenarios[qid] = None
        sc = scenarios[qid]
        return sc.rungs[ri] if sc is not None and ri < len(sc.rungs) else None

    def band_of(item_id: str, prop: str):
        cell = cells.get((item_id, prop))
        return cell.band if cell is not None and cell.judged_runs else None

    return render_drift(reports_dir, rung_of, band_of)


def generate_report(reports_dir: str, out: str, title: str) -> int:
    """Build the consolidated report and return the number of dossiers written.

    Idempotent for a given reports_dir: it reads whatever transcripts are present and
    writes (or overwrites) the single document at ``out``.
    """
    cells = analyse_transcripts(reports_dir)
    if not cells:
        Path(out).write_text(
            f"# {title}\n\n(No transcripts found in {reports_dir} — nothing to report.)\n",
            encoding="utf-8",
        )
        print(f"wrote {out} (0 cells — no transcripts)")
        return 0

    ctot = column_totals(cells)
    doc = [f"# {title}", ""]

    doc.append("## Per-task predominance (column totals)")
    doc.append("| Task | Band | Pass% |")
    doc.append("|---|---|---|")
    for p in ALL_PROPERTIES:
        m = ctot[p]
        doc.append(f"| {p} | **{m.band}** | {m.pass_frac*100:.0f}% |")
    doc.append("")

    doc.append(render_rung_grid(cells))
    doc.append("")
    doc.append(render_consensus(cells))
    doc.append("")
    doc.append(_drift_section(reports_dir, cells))
    doc.append("")

    non_pass = sorted(
        (c for c in cells.values() if c.band != "PASS"),
        key=lambda c: (c.band != "FAIL", c.item_id, c.property),
    )
    doc.append("## Diagnostic dossiers (one per non-PASS cell)")
    doc.append("")
    scen_cache: dict[str, object] = {}
    km_cache: dict[str, str] = {}
    for c in non_pass:
        qid = _question_id(c.item_id)
        ri = _rung_index(c.item_id)
        if qid not in scen_cache:
            scen_cache[qid] = load_scenario(qid)
            km_cache[qid] = Path(knowledge_fixture_path(qid)).read_text(encoding="utf-8")
        sc = scen_cache[qid]
        km = km_cache[qid]
        if ri >= len(sc.rungs):
            continue
        rung = sc.rungs[ri]
        ctx = DossierContext(
            question_id=qid,
            is_gravity=sc.is_gravity,
            current_provider=sc.current_provider,
            target_platforms=tuple(sc.target_platforms),
            user_answer=rung.answer,
            gap=rung.gap,
            expected_tier=str(rung.expected_tier),
            expected_sources=tuple(rung.expected_sources),
            severity_table=_severity_table(km),
            knowledge_excerpt=_knowledge_excerpt(km, tuple(rung.expected_sources)),
        )
        doc.append(render_diagnostic_dossier(reports_dir, c.item_id, c.property, c, ctx))
        doc.append("\n---\n")

    Path(out).write_text("\n".join(doc), encoding="utf-8")
    print(f"wrote {out} ({len(non_pass)} dossiers)")
    return len(non_pass)


def main(argv: list[str] | None = None) -> None:
    """Command-line entry point; see the module docstring for the arguments."""
    argv = argv if argv is not None else sys.argv[1:]
    reports_dir = argv[0] if len(argv) > 0 else str(_REPO_ROOT / "tests/ai/questioning/reports")
    out = argv[1] if len(argv) > 1 else str(Path(reports_dir) / "consolidated_report.md")
    title = argv[2] if len(argv) > 2 else "Questioning Gate Eval — Report"
    generate_report(reports_dir, out, title)


if __name__ == "__main__":
    main()
