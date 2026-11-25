"""Consensus analysis of judge-panel verdicts, read at two levels.

The eval judges every gate run (N per rung), each with a blind panel of judges.
The judges and the gate are both probabilistic, so the result is read at two levels:

  Level 1, within one run: the judges vote, and a run's verdict for a property is
           the majority (PASS or FAIL). One judge disagreeing is not treated as a
           signal, so there is no separate "split" or "unanimous" state.

  Level 2, across the N runs: the fraction of runs whose majority was FAIL shows how
           consistently the gate is wrong on this (rung, property). It is banded
           coarsely so systemic issues stand out from noise:

             PASS   fails rarely (at most 20%)      -> sound
             CHECK  fails sometimes (between)       -> a person investigates
             FAIL   fails often (at least 70%)      -> act

Bands are per (rung, property) and use fractions, so they hold at any N (see
band_for). ``drill_down`` and ``render_diagnostic_dossier`` take a CHECK or FAIL cell
back to each run's follow-up question and every judge's verdict and reason.

Input is the run's transcripts folder (``<qid>.transcript.jsonl`` files written by
the reliability test, every record carrying run_index), so the analysis can be
repeated for any stored run. tools/gen_report.py renders the result.
"""

from __future__ import annotations

import glob
import json
import os
from dataclasses import dataclass
from typing import Literal

from ._json import extract_json

Band = Literal["PASS", "CHECK", "FAIL"]

QUALITY_PROPERTIES = ("scope", "resolves_tier", "volume", "no_steering")
PASS1_PROPERTIES = ("sufficiency", "tier_correct", "tier_support", "product_provider")
ALL_PROPERTIES = PASS1_PROPERTIES + QUALITY_PROPERTIES + ("knowledge_use",)


# ── Banding policy (by fraction, so it holds at any N) ───────────────────────
#
# Bands depend on the fail fraction, not raw counts, so the same policy holds at any
# N. The thresholds are asymmetric:
#   PASS needs a low fail fraction, because PASS means "no need to look": an
#   intermittent defect (for example 1 run in 3 failing) must not be hidden as PASS.
#   FAIL needs a high fail fraction: reliably wrong.
#   CHECK is the wide middle that a person adjudicates.
PASS_MAX_FAIL_FRAC = 0.20  # fail fraction <= 20% -> PASS (noise floor)
FAIL_MIN_FAIL_FRAC = 0.70  # fail fraction >= 70% -> FAIL (systemic)


def band_from_fraction(fail_frac: float) -> Band:
    """Return the band for a fail fraction (0.0 to 1.0); every band in this module comes from here."""
    if fail_frac <= PASS_MAX_FAIL_FRAC:
        return "PASS"
    if fail_frac >= FAIL_MIN_FAIL_FRAC:
        return "FAIL"
    return "CHECK"


def band_for(fail_runs: int, total_runs: int) -> Band:
    """Return the band for a (rung, property) from how many of its runs were majority-FAIL.

    Fail fraction = fail_runs / total_runs. With the 20% and 70% thresholds:
    N=5 gives PASS 0-1, CHECK 2-3, FAIL 4-5; N=10 gives PASS 0-2, CHECK 3-6, FAIL 7-10.
    No judged runs gives CHECK, never a silent PASS.
    """
    if total_runs <= 0:
        return "CHECK"  # no data: flag for a person, never a silent PASS
    return band_from_fraction(fail_runs / total_runs)


# ── Level 1: majority of judges within one run ───────────────────────────────


def majority_pass(votes: list[bool]) -> bool | None:
    """Return the majority verdict for one (rung, property, run): True is PASS, False is FAIL.

    Returns None only when no judge returned a usable verdict (the run is then
    skipped, not counted). A tie resolves to FAIL, so a PASS is credited only when
    the panel reached a majority for it.
    """
    if not votes:
        return None
    passes = sum(1 for v in votes if v)
    return passes * 2 > len(votes)


@dataclass(frozen=True)
class RungPropertyConsensus:
    """Two-level consensus for one (rung, property): its run counts and band."""

    item_id: str
    property: str
    fail_runs: int  # runs whose majority verdict was FAIL
    pass_runs: int  # runs whose majority verdict was PASS
    judged_runs: int  # runs with at least one usable judge verdict

    @property
    def band(self) -> Band:
        """Return the PASS / CHECK / FAIL band from the fail count."""
        return band_for(self.fail_runs, self.judged_runs)

    @property
    def fail_frac(self) -> float:
        """Return the fraction of judged runs that were majority-FAIL (0.0 when none were judged)."""
        return self.fail_runs / self.judged_runs if self.judged_runs else 0.0

    @property
    def pass_frac(self) -> float:
        """Return the pass fraction shown to readers (100% is good).

        Display only: the band is computed from the fail fraction.
        """
        return self.pass_runs / self.judged_runs if self.judged_runs else 0.0


@dataclass(frozen=True)
class PropertyRollup:
    """Glance-level roll-up of one property across all its rungs."""

    name: str
    pass_cells: int
    check_cells: int
    fail_cells: int

    @property
    def total(self) -> int:
        """Return the number of cells (rungs judged for this property)."""
        return self.pass_cells + self.check_cells + self.fail_cells


def _verdicts_from_record(record: dict) -> dict[str, bool]:
    """Return {property: passed} from one transcript record.

    A question_quality or pass1_decision record's 'parsed' field holds a dict of its
    four properties; a knowledge_use record's holds a single boolean. Only properties
    with a valid PASS/FAIL verdict are returned.
    """
    kind = record.get("kind")
    out: dict[str, bool] = {}

    # Prefer the verdict the grader already computed and stored in 'parsed' (grading
    # used tolerant extraction and schema validation), so the analysis agrees with the
    # grading. Re-parse 'raw' only when 'parsed' is missing or holds no verdict.
    parsed = record.get("parsed")
    if kind == "knowledge_use":
        if isinstance(parsed, bool):
            out["knowledge_use"] = parsed
            return out
    elif kind in ("question_quality", "pass1_decision"):
        if isinstance(parsed, dict) and parsed:
            props = QUALITY_PROPERTIES if kind == "question_quality" else PASS1_PROPERTIES
            for p in props:
                if isinstance(parsed.get(p), bool):
                    out[p] = parsed[p]
            if out:
                return out

    # Fallback: re-parse raw with the same tolerant extractor the grading used.
    raw = record.get("raw")
    data, _ = extract_json(raw) if raw else (None, None)
    if kind == "question_quality":
        if isinstance(data, dict):
            for p in QUALITY_PROPERTIES:
                v = data.get(p)
                if v in ("PASS", "FAIL"):
                    out[p] = v == "PASS"
    elif kind == "pass1_decision":
        if isinstance(data, dict):
            for p in PASS1_PROPERTIES:
                v = data.get(p)
                if v in ("PASS", "FAIL"):
                    out[p] = v == "PASS"
    elif kind == "knowledge_use":
        if isinstance(data, dict):
            v = data.get("knowledge_use")
            if v in ("PASS", "FAIL"):
                out["knowledge_use"] = v == "PASS"
    return out


def _iter_records(reports_dir: str):
    """Yield every transcript record across all <qid>.transcript.jsonl files in a folder; unparseable lines are skipped."""
    for path in sorted(glob.glob(os.path.join(reports_dir, "*.transcript.jsonl"))):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    yield json.loads(line)
                except ValueError:
                    continue


def analyse_transcripts(reports_dir: str) -> dict[tuple[str, str], RungPropertyConsensus]:
    """Return the two-level consensus per (item_id, property) across all runs.

    Level 1: group judge verdicts by (item_id, property, run_index); the majority of
             judges gives that run's PASS or FAIL.
    Level 2: for each (item_id, property), count the majority-FAIL runs.

    Args:
        reports_dir: The run's transcripts folder.

    Returns:
        One RungPropertyConsensus per (item_id, property).
    """
    # (item_id, property, run_index) -> list[bool], one per judge with a verdict
    by_run: dict[tuple[str, str, int], list[bool]] = {}
    for rec in _iter_records(reports_dir):
        item = rec.get("item_id")
        if not item:
            continue
        run_index = int(rec.get("run_index", 0))
        for prop, passed in _verdicts_from_record(rec).items():
            by_run.setdefault((item, prop, run_index), []).append(passed)

    # Level 1: each run becomes one majority verdict.
    # (item_id, property) -> [per-run majority verdicts]
    by_cell: dict[tuple[str, str], list[bool]] = {}
    for (item, prop, _run), votes in by_run.items():
        verdict = majority_pass(votes)
        if verdict is None:
            continue
        by_cell.setdefault((item, prop), []).append(verdict)

    # Level 2: count fails across runs per (item_id, property).
    out: dict[tuple[str, str], RungPropertyConsensus] = {}
    for (item, prop), run_verdicts in by_cell.items():
        judged = len(run_verdicts)
        passes = sum(1 for v in run_verdicts if v)
        out[(item, prop)] = RungPropertyConsensus(
            item_id=item,
            property=prop,
            fail_runs=judged - passes,
            pass_runs=passes,
            judged_runs=judged,
        )
    return out


def rollup_by_property(
    cells: dict[tuple[str, str], RungPropertyConsensus],
) -> dict[str, PropertyRollup]:
    """Roll the per-(rung, property) bands up to one PASS / CHECK / FAIL tally per property."""
    empty = {"PASS": 0, "CHECK": 0, "FAIL": 0}  # nosec B105 - verdict keys, not a password
    tally: dict[str, dict[str, int]] = {p: dict(empty) for p in ALL_PROPERTIES}
    for cell in cells.values():
        if cell.property in tally:
            tally[cell.property][cell.band] += 1
    return {
        p: PropertyRollup(
            name=p,
            pass_cells=tally[p]["PASS"],
            check_cells=tally[p]["CHECK"],
            fail_cells=tally[p]["FAIL"],
        )
        for p in ALL_PROPERTIES
    }


# ── Margin totals: per property (column) and per rung (row) ──────────────────


@dataclass(frozen=True)
class MarginTotal:
    """A pooled fail-fraction band over a row (rung) or a column (property).

    Pools the run-level counts (fail_runs and judged_runs) across the row or column,
    then bands the pooled fraction, so the band reflects the share of judged runs
    that failed rather than the share of cells that failed.
    """

    key: str  # the rung id (row) or property name (column)
    fail_runs: int
    judged_runs: int

    @property
    def fail_frac(self) -> float:
        """Return the pooled fail fraction (0.0 when nothing was judged)."""
        return self.fail_runs / self.judged_runs if self.judged_runs else 0.0

    @property
    def pass_frac(self) -> float:
        """Return the pooled pass fraction shown to readers (100% is good). Display only."""
        return (self.judged_runs - self.fail_runs) / self.judged_runs if self.judged_runs else 0.0

    @property
    def band(self) -> Band:
        """Return the band of the pooled fail fraction."""
        return band_for(self.fail_runs, self.judged_runs)


def column_totals(
    cells: dict[tuple[str, str], RungPropertyConsensus],
) -> dict[str, MarginTotal]:
    """Return the per-property (column) totals: each property's cells pooled across all rungs.

    Shows how consistently the gate handles one property across every rung.
    """
    acc: dict[str, list[int]] = {p: [0, 0] for p in ALL_PROPERTIES}  # [fail, judged]
    for cell in cells.values():
        if cell.property in acc:
            acc[cell.property][0] += cell.fail_runs
            acc[cell.property][1] += cell.judged_runs
    return {p: MarginTotal(p, acc[p][0], acc[p][1]) for p in ALL_PROPERTIES}


def row_totals(
    cells: dict[tuple[str, str], RungPropertyConsensus],
) -> dict[str, MarginTotal]:
    """Return the per-rung (row) totals: each rung's cells pooled across all properties.

    Shows whether a rung is handled cleanly overall or fails on several properties.
    """
    acc: dict[str, list[int]] = {}
    for (item, _prop), cell in cells.items():
        a = acc.setdefault(item, [0, 0])
        a[0] += cell.fail_runs
        a[1] += cell.judged_runs
    return {item: MarginTotal(item, f, j) for item, (f, j) in acc.items()}


# ── Drill-down: the evidence behind a CHECK or FAIL cell ─────────────────────


@dataclass(frozen=True)
class RunDetail:
    """One run's evidence for a (rung, property) drill-down."""

    run_index: int
    majority: bool | None  # the run's majority verdict (None if unjudged)
    question: str  # the first follow-up question in the run's records ("" for Pass 1 properties)
    judge_reasons: tuple[tuple[str, bool | None, str], ...]  # (model, pass, reason)


def _reason_for(record: dict, prop: str) -> str:
    """Return the judge's reason for one property from a record's raw JSON, or the record's error."""
    raw = record.get("raw")
    if not raw:
        return record.get("error", "") or ""
    data, _ = extract_json(raw)  # tolerant: bare / fenced / balanced (matches grading)
    if not isinstance(data, dict):
        return ""
    if prop == "knowledge_use":
        return str(data.get("knowledge_use_reason", ""))
    return str(data.get(f"{prop}_reason", ""))


def _kind_for_prop(prop: str) -> str:
    """Return the transcript record kind that carries a property's verdict."""
    if prop == "knowledge_use":
        return "knowledge_use"
    if prop in PASS1_PROPERTIES:
        return "pass1_decision"
    return "question_quality"


def drill_down(reports_dir: str, item_id: str, prop: str) -> list[RunDetail]:
    """Return per-run evidence for a (rung, property), so a CHECK or FAIL can be investigated.

    For each run: the gate's first follow-up question (when the records carry one),
    each judge's PASS/FAIL on this property with its reason, and the run's majority
    verdict.
    """
    kind = _kind_for_prop(prop)
    # run_index -> list of records
    by_run: dict[int, list[dict]] = {}
    for rec in _iter_records(reports_dir):
        if rec.get("item_id") != item_id or rec.get("kind") != kind:
            continue
        by_run.setdefault(int(rec.get("run_index", 0)), []).append(rec)

    details: list[RunDetail] = []
    for run_index in sorted(by_run):
        recs = by_run[run_index]
        question = ""
        for r in recs:
            fus = r.get("follow_ups") or []
            if fus:
                question = fus[0].get("question", "")
                break
        reasons: list[tuple[str, bool | None, str]] = []
        votes: list[bool] = []
        for r in recs:
            model = (r.get("model") or "?").split(".")[-1]
            v = _verdicts_from_record(r).get(prop)
            if v is not None:
                votes.append(v)
            reasons.append((model, v, _reason_for(r, prop)))
        details.append(
            RunDetail(
                run_index=run_index,
                majority=majority_pass(votes),
                question=question,
                judge_reasons=tuple(reasons),
            )
        )
    return details


# ── rendering ─────────────────────────────────────────────────────────────────


def render_consensus(cells: dict[tuple[str, str], RungPropertyConsensus]) -> str:
    """Render the per-property roll-up and the non-PASS cells as Markdown.

    Two tables: a roll-up by property, then every non-PASS (rung, property) cell,
    FAIL first, with its pass and judged run counts.
    """
    rollup = rollup_by_property(cells)
    lines = [
        "### Per-property roll-up (cells = rungs judged for that property)",
        "| Property | PASS | CHECK | FAIL | Total |",
        "|---|---|---|---|---|",
    ]
    for p in ALL_PROPERTIES:
        r = rollup[p]
        lines.append(f"| {p} | {r.pass_cells} | {r.check_cells} | {r.fail_cells} | {r.total} |")

    lines += [
        "",
        "### Non-PASS cells (CHECK = investigate, FAIL = systemic) — passes / runs",
        "| Rung | Property | Band | Pass runs | Judged runs |",
        "|---|---|---|---|---|",
    ]
    non_pass = sorted(
        (c for c in cells.values() if c.band != "PASS"),
        key=lambda c: (c.band != "FAIL", c.item_id, c.property),  # FAIL first
    )
    if not non_pass:
        lines.append("| _(none — all cells PASS)_ |  |  |  |  |")
    for c in non_pass:
        lines.append(f"| {c.item_id} | {c.property} | **{c.band}** | {c.pass_runs} | {c.judged_runs} |")
    return "\n".join(lines)


def render_rung_grid(cells: dict[tuple[str, str], RungPropertyConsensus]) -> str:
    """Render the grid as Markdown: rows are rungs, columns are properties, each cell is band and pass %.

    Adds both margin totals (pooled fail fraction, banded):
      - a "ROW" column: the per-rung total across all properties;
      - a "COLUMN TOTAL" row: the per-property total across all rungs.
    """
    rungs = sorted({k[0] for k in cells})
    rtot = row_totals(cells)
    ctot = column_totals(cells)

    def cell_str(c: RungPropertyConsensus | None) -> str:
        return "—" if c is None else f"{c.band} {c.pass_frac*100:.0f}%"

    def margin_str(m: MarginTotal) -> str:
        return f"{m.band} {m.pass_frac*100:.0f}%"

    header = "| Rung | " + " | ".join(ALL_PROPERTIES) + " | **ROW (per-rung)** |"
    sep = "|" + "|".join(["---"] * (len(ALL_PROPERTIES) + 2)) + "|"
    lines = [
        "### Per-question grid — band + pass% across N runs (percentage-based, N-agnostic)",
        header,
        sep,
    ]
    for rung in rungs:
        row = [rung]
        for p in ALL_PROPERTIES:
            row.append(cell_str(cells.get((rung, p))))
        row.append(f"**{margin_str(rtot[rung])}**")
        lines.append("| " + " | ".join(row) + " |")
    # Column-total footer row (per property).
    foot = ["**COLUMN TOTAL (per-task)**"]
    for p in ALL_PROPERTIES:
        foot.append(f"**{margin_str(ctot[p])}**")
    foot.append("—")
    lines.append("| " + " | ".join(foot) + " |")
    return "\n".join(lines)


def render_drill_down(details: list[RunDetail], item_id: str, prop: str) -> str:
    """Render the per-run evidence for one (rung, property) as Markdown."""
    lines = [f"#### Drill-down: {item_id} / {prop}"]
    for d in details:
        verdict = "—" if d.majority is None else ("PASS" if d.majority else "FAIL")
        lines.append(f"- **run {d.run_index}** → majority **{verdict}**")
        lines.append(f"    - Q: {d.question}")
        for model, v, reason in d.judge_reasons:
            vs = "—" if v is None else ("PASS" if v else "FAIL")
            lines.append(f"    - [{model}] {vs}: {reason}")
    return "\n".join(lines)


@dataclass(frozen=True)
class DossierContext:
    """Scenario-side context for a diagnostic dossier, supplied by the caller.

    consensus.py does not load scenarios; the report generator (tools/gen_report.py),
    which loads the scenarios and knowledge files, builds this.
    """

    question_id: str
    is_gravity: bool
    current_provider: str
    target_platforms: tuple[str, ...]
    user_answer: str  # the rung answer that drove the follow-up
    gap: str  # the rung's authored gap (Rung.gap)
    expected_tier: str
    expected_sources: tuple[str, ...]
    severity_table: str  # tier criteria
    knowledge_excerpt: str  # the organisational or external section(s) in play, or a note when none is expected


def _pass1_gate_by_run(reports_dir: str, item_id: str) -> dict[int, dict]:
    """Return the gate's own Pass 1 response per run for a rung: run_index -> record.

    Reads the ``pass1_gate`` transcript records (the gate's is_sufficient, severity_tier,
    supporting_finding_id, supporting_evidence and gap), which are separate from the
    judge verdicts, so the dossier can show what the gate decided and its full reasoning.
    """
    out: dict[int, dict] = {}
    for rec in _iter_records(reports_dir):
        if rec.get("item_id") == item_id and rec.get("kind") == "pass1_gate":
            out[int(rec.get("run_index", 0))] = rec
    return out


def render_diagnostic_dossier(
    reports_dir: str,
    item_id: str,
    prop: str,
    cell: RungPropertyConsensus,
    ctx: DossierContext,
) -> str:
    """Render a self-contained Markdown diagnostic for one non-PASS (rung, property) cell.

    Puts the whole chain in one place, so a reader can reach a conclusion without
    opening other files: question and tier criteria, the user's answer, the rung's gap,
    the gate's follow-up, the knowledge item in play, then per run the gate's Pass 1
    decision and full reasoning and each judge's verdict with its full reason (never
    truncated), and finally the pass % and band.
    """
    details = drill_down(reports_dir, item_id, prop)
    gate_by_run = _pass1_gate_by_run(reports_dir, item_id)
    # The first follow-up question from any run that produced one.
    follow_tag = ""
    for d in details:
        if d.question:
            follow_tag = d.question
            break

    L = [
        f"### DOSSIER — {item_id} / {prop} — **{cell.band} ({cell.pass_frac*100:.0f}% pass, "
        f"{cell.pass_runs}/{cell.judged_runs} runs)**",
        "",
        f"**1. Question** `{ctx.question_id}` "
        f"({'gravity' if ctx.is_gravity else 'workload'}; {ctx.current_provider} → "
        f"{', '.join(ctx.target_platforms)})",
        "",
        "**Severity table (tier criteria):**",
        "```",
        ctx.severity_table.strip(),
        "```",
        "",
        "**2. User's answer (what drove the follow-up):**",
        f"> {ctx.user_answer.strip()}",
        f"- Expected tier: `{ctx.expected_tier}` | Expected source(s): `{', '.join(ctx.expected_sources) or 'none'}`",
        "",
        "**3. Authored gap (what was missing):**",
        f"> {ctx.gap.strip()}",
        "",
        "**4. Gate's follow-up:**",
        f"> {follow_tag.strip() or '(none captured)'}",
        "",
        "**5. Knowledge in play:**",
        "```",
        ctx.knowledge_excerpt.strip() or "(no curated item identified for this gap)",
        "```",
        "",
        "**6. Per run — the gate's Pass 1 response, then the panel verdicts:**",
    ]
    for d in details:
        v = "—" if d.majority is None else ("PASS" if d.majority else "FAIL")
        L.append(f"- **run {d.run_index}** → majority **{v}**")
        g = gate_by_run.get(d.run_index)
        if g is not None:
            # The structured decision is always shown: it is the context for reading the judge
            # verdicts (what the gate decided against what the scenario expected). The free-text
            # evidence is not split into sections, because its headings vary from run to run; it
            # is shown whole, collapsed, for anyone who wants the full reasoning.
            suff = g.get("is_sufficient")
            tier = g.get("severity_tier") or "—"
            exp = ctx.expected_tier or "—"
            tier_str = f"{tier}" if tier == exp else f"{tier} (expected: {exp})"
            L.append(
                f"    - gate decision: sufficient={suff} | tier={tier_str} "
                f"| finding={g.get('supporting_finding_id') or '—'}"
            )
            gap = (g.get("gap") or "").strip()
            if gap:
                L.append(f"    - gate stated gap: {gap}")
            ev = (g.get("supporting_evidence") or "").strip()
            # Full evidence, never truncated, collapsed in a <details> block at column 0: indented
            # HTML renders as a code block, so starting at column 0 makes GitLab and GitHub show
            # a real expander.
            if ev:
                L.append("")
                L.append(
                    f"<details><summary>run {d.run_index} — gate's full Pass 1 reasoning (click to expand)</summary>"
                )
                L.append("")
                for ln in ev.splitlines():
                    L.append(f"> {ln}" if ln.strip() else ">")
                L.append("")
                L.append("</details>")
                L.append("")
        for model, mv, reason in d.judge_reasons:
            mvs = "—" if mv is None else ("PASS" if mv else "FAIL")
            L.append(f"    - [{model}] {mvs}: {reason}")
    L += [
        "",
        f"**7. Verdict:** {cell.band} — {cell.pass_runs} of {cell.judged_runs} runs passed "
        f"({cell.pass_frac*100:.0f}%).",
    ]
    return "\n".join(L)
