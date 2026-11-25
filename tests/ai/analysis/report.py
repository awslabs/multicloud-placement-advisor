"""Analysis-eval consolidated report, built from a run folder's transcripts and mechanical sidecars.

``generate_consolidated`` reads <run>/transcripts/*.transcript.jsonl (rolled up by consensus.py) and
<run>/results/*.json (``ScenarioResult`` sidecars written by test_analysis_characterise.py) and writes:
- consolidated_report.md, the overview: per-test totals, non-live runs, guardrails not owned by one stage,
  decision vs oracle, and retries;
- one <stage>_consolidated_report.md per stage beside it: that stage's totals, grid (rows = scenario/unit,
  columns = the stage's tests, cell = band and pass%), guardrails, verify drops, drift tables, and a diagnostic
  dossier for every non-PASS cell (what the judges saw and every judge's full reason).
Labels come from labels.py, so a column name is defined once.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field, fields
from datetime import UTC, datetime
from pathlib import Path

from .consensus import PropertyCell, analyse_transcripts, band_for
from .labels import GUARDRAIL_LABELS, STAGE_PROPERTIES, STAGES, label


@dataclass
class ScenarioResult:
    """Mechanical sidecar for one scenario (written to <run>/results/<name>.json)."""

    scenario: str
    n: int
    live_runs: int
    failed_runs: int
    run_errors: list[str] = field(default_factory=list)
    # The representative run's outcome, in the oracle's position labels (mechanical.outcome_of):
    highest_gravity: str | None = None  # provider id, "Tie(a+b)" or "None"
    gravity_lead: str | None = None  # "firm" / "not firm"; None on a tie or without gravity
    overall_score: float | None = None
    readiness_band: str | None = None
    migration_complexity: str | None = None
    # The oracle's acceptable positions per field (oracle_positions): a list per field; empty = not checked.
    oracle: dict = field(default_factory=dict)
    answers: dict = field(default_factory=dict)
    key_drivers_prose: str = ""
    mechanical: list[dict] = field(default_factory=list)
    mechanical_all_pass: bool | None = None
    guardrails: dict = field(default_factory=dict)  # check -> {"runs_failed": n, "runs": N, "examples": [...]}
    verify_drops: dict = field(default_factory=dict)  # "stage.counter" -> total across live runs
    eval_retries: dict = field(default_factory=dict)  # outer eval retries: transport/content totals + causes
    passed_on_attempt: dict = field(default_factory=dict)  # stage -> {attempt: calls/batches that passed on it}

    def write(self, results_dir: Path) -> Path:
        """Write the sidecar JSON."""
        results_dir.mkdir(parents=True, exist_ok=True)
        path = results_dir / f"{self.scenario}.json"
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")
        return path


def merge_retries(retries) -> dict:
    """Sum RetryCounts.as_dict() over a scenario's runs."""
    out: dict = {"transport": 0, "content": 0, "causes": {}}
    for r in retries:
        out["transport"] += int((r or {}).get("transport") or 0)
        out["content"] += int((r or {}).get("content") or 0)
        for cause, count in ((r or {}).get("causes") or {}).items():
            out["causes"][cause] = out["causes"].get(cause, 0) + count
    return out


def merge_passed_on_attempt(results) -> dict:
    """stage -> {attempt: count}: on which content attempt each call (requirement pass 2) or batch passed."""
    out: dict = {}
    for result in results:
        for stage in ((result or {}).get("ai_metadata") or {}).get("stages") or []:
            component = stage.get("component")
            passed = stage.get("passed_on_attempt")
            if component == "requirement_analysis":
                attempt = (stage.get("quality") or {}).get("passed_on_attempt")
                passed = {str(attempt): 1} if attempt else {}
            for attempt, count in (passed or {}).items():
                bucket = out.setdefault(component, {})
                bucket[str(attempt)] = bucket.get(str(attempt), 0) + int(count)
    return out


def render_retries(sidecars: dict[str, ScenarioResult]) -> str:
    """Outer eval retries, and the content attempt each AI call passed on (shows whether later attempts rescue calls)."""
    lines = [
        "### Retries and content attempts",
        "",
        "Eval retries re-run a whole analysis (transport: after 1/2/4/8 min; content: at once). "
        "Content attempts are inside the analysis: attempt k means the output passed every check on the k-th call.",
        "",
    ]
    transport = sum((s.eval_retries or {}).get("transport", 0) for s in sidecars.values())
    content = sum((s.eval_retries or {}).get("content", 0) for s in sidecars.values())
    lines.append(f"- Eval retries: **{transport}** transport, **{content}** content")
    causes: dict = {}
    for s in sidecars.values():
        for cause, count in ((s.eval_retries or {}).get("causes") or {}).items():
            causes[cause] = causes.get(cause, 0) + count
    lines += [f"  - {count}× {cause}" for cause, count in sorted(causes.items(), key=lambda kv: -kv[1])[:10]]
    stages: dict = {}
    for s in sidecars.values():
        for stage, by_attempt in (s.passed_on_attempt or {}).items():
            for attempt, count in by_attempt.items():
                stages.setdefault(stage, {})[attempt] = stages.setdefault(stage, {}).get(attempt, 0) + count
    if stages:
        attempts = sorted({a for by in stages.values() for a in by}, key=int)
        lines += [
            "",
            "| Stage | " + " | ".join(f"passed on attempt {a}" for a in attempts) + " |",
            "|---|" + "---|" * len(attempts),
        ]
        lines += [
            f"| {stage} | " + " | ".join(str(by.get(a, 0)) for a in attempts) + " |"
            for stage, by in sorted(stages.items())
        ]
    return "\n".join(lines)


_SIDECAR_FIELDS = frozenset(f.name for f in fields(ScenarioResult))


def _load_sidecars(results_dir: Path) -> dict[str, ScenarioResult]:
    out = {}
    if results_dir.exists():
        for jf in sorted(results_dir.glob("*.json")):
            d = json.loads(jf.read_text(encoding="utf-8"))
            # Only the fields ScenarioResult defines are read; any other field in the sidecar is ignored.
            out[d["scenario"]] = ScenarioResult(**{k: v for k, v in d.items() if k in _SIDECAR_FIELDS})
    return out


@dataclass(frozen=True)
class Margin:
    """Pooled fail fraction."""

    fail_runs: int
    judged_runs: int

    @property
    def pass_frac(self) -> float:
        """Pass fraction (0 when nothing judged)."""
        return 0.0 if self.judged_runs <= 0 else 1.0 - self.fail_runs / self.judged_runs

    @property
    def band(self) -> str:
        """Band for the pooled fraction."""
        return band_for(self.fail_runs, self.judged_runs)


def _margin(cells: list[PropertyCell]) -> Margin:
    return Margin(sum(c.fail_runs for c in cells), sum(c.total_runs for c in cells))


def _fmt(m: Margin) -> str:
    return "—" if m.judged_runs == 0 else f"{m.band} {m.pass_frac * 100:.0f}%"


# Report file prefix per stage: <prefix>_consolidated_report.md beside the overview.
STAGE_REPORTS = {
    "requirement": "requirements",
    "gravity": "gravity",
    "factor": "factors",
    "factor_link": "factor_links",
}
# Guardrail ids owned by each stage (the rest, e.g. result size, stay in the overview).
STAGE_GUARDRAIL_PREFIX = {
    "requirement": "req_",
    "gravity": "gravity_",
    "factor": "factor_",
    "factor_link": "factor_link_",
}
# Verify-drop counters owned by each stage.
STAGE_VERIFY_PREFIX = {
    "requirement": "requirement_analysis.",
    "gravity": "provider_scoring.",
    "factor": "factor_tiering.",
    "factor_link": "factor_tiering.",
}


def stage_report_name(stage: str) -> str:
    """File name of one stage's report."""
    return f"{STAGE_REPORTS[stage]}_consolidated_report.md"


def render_predominance(cells: list[PropertyCell], stages: list | None = None) -> str:
    """Per-test totals, grouped by stage (all stages unless ``stages`` is given)."""
    lines = [
        "## Per-test predominance (column totals)",
        "",
        "| Stage | Test | Band | Pass% | Judged runs |",
        "|---|---|---|---|---|",
    ]
    for stage, props in STAGE_PROPERTIES.items():
        if stages is not None and stage not in stages:
            continue
        for p in props:
            m = _margin([c for c in cells if c.stage == stage and c.property_name == p])
            pct = "—" if m.judged_runs == 0 else f"{m.pass_frac * 100:.0f}%"
            lines.append(
                f"| {STAGES[stage][0]} | {label(p)} | **{m.band if m.judged_runs else '—'}** | {pct} | {m.judged_runs} |"
            )
    return "\n".join(lines)


def render_stage_grid(stage: str, cells: list[PropertyCell]) -> str:
    """One stage's grid: rows = scenario/unit, columns = that stage's tests."""
    props = STAGE_PROPERTIES[stage]
    rows: dict[str, dict[str, PropertyCell]] = {}
    for c in cells:
        if c.stage == stage:
            rows.setdefault(f"{c.scenario}/{c.unit}", {})[c.property_name] = c
    title, unit = STAGES[stage]
    lines = [f"## {title} — per-{unit} grid (band + pass% across N runs)", ""]
    if not rows:
        return "\n".join(lines + ["_(nothing judged for this stage)_"])
    lines += [
        "| Scenario / unit | " + " | ".join(label(p) for p in props) + " | **Row** |",
        "|" + "|".join(["---"] * (len(props) + 2)) + "|",
    ]
    for key in sorted(rows):
        row = [_fmt(Margin(rows[key][p].fail_runs, rows[key][p].total_runs)) if p in rows[key] else "—" for p in props]
        lines.append(f"| {key} | " + " | ".join(row) + f" | **{_fmt(_margin(list(rows[key].values())))}** |")
    foot = [f"**{_fmt(_margin([c for c in cells if c.stage == stage and c.property_name == p]))}**" for p in props]
    lines.append("| **Column total** | " + " | ".join(foot) + " | — |")
    return "\n".join(lines)


def render_verify_drops(sidecars: dict[str, ScenarioResult], prefix: str = "") -> str:
    """AI outputs the code's VERIFY checks dropped or corrected, totalled over each scenario's live runs.

    ``prefix`` keeps only one stage's counters (e.g. "factor_tiering.").
    """
    counters = sorted({c for s in sidecars.values() for c in (s.verify_drops or {}) if c.startswith(prefix)})
    if not counters:
        return "## Verify drops — none recorded"
    lines = [
        "## Verify drops (code checks of the AI's evidence fields) — total over live runs",
        "",
        "| Scenario | Live runs | " + " | ".join(counters) + " |",
        "|" + "|".join(["---"] * (len(counters) + 2)) + "|",
    ]
    for name, s in sorted(sidecars.items()):
        lines.append(
            f"| {name} | {s.live_runs} | " + " | ".join(str((s.verify_drops or {}).get(c, 0)) for c in counters) + " |"
        )
    totals = [str(sum((s.verify_drops or {}).get(c, 0) for s in sidecars.values())) for c in counters]
    lines.append(f"| **Total** | {sum(s.live_runs for s in sidecars.values())} | " + " | ".join(totals) + " |")
    return "\n".join(lines)


def render_guardrails(sidecars: dict[str, ScenarioResult], checks: list | None = None) -> str:
    """Mechanical guardrails: runs with a violation, per scenario and check (all checks unless given)."""
    checks = list(GUARDRAIL_LABELS) if checks is None else checks
    lines = [
        "## Guardrails (mechanical, every live run) — runs with a violation / live runs",
        "",
        "| Scenario | " + " | ".join(GUARDRAIL_LABELS[c] for c in checks) + " |",
        "|" + "|".join(["---"] * (len(checks) + 1)) + "|",
    ]
    examples = []
    for name, s in sorted(sidecars.items()):
        g = s.guardrails or {}
        cells = []
        for c in checks:
            entry = g.get(c)
            if not entry:
                cells.append("—")
                continue
            cells.append("ok" if entry["runs_failed"] == 0 else f"**{entry['runs_failed']}/{entry['runs']}**")
            if entry["runs_failed"]:
                examples.append(f"- {name} — {GUARDRAIL_LABELS[c]}: {', '.join(entry.get('examples', [])[:5])}")
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    if examples:
        lines += ["", "**Violations (examples):**", *examples]
    return "\n".join(lines)


def render_decisions(consensus, sidecars: dict[str, ScenarioResult]) -> str:
    """Decision vs oracle and the deterministic consistency checks."""
    lines = [
        "## Decision & mechanical (per scenario)",
        "",
        "| Scenario | Live/N | Outcome stable | Outcome (highest gravity/lead/band/complexity) | Oracle match | Mechanical |",
        "|---|---|---|---|---|---|",
    ]
    cons = {c.scenario: c for c in consensus}
    for name in sorted(set(sidecars) | set(cons)):
        s, c = sidecars.get(name), cons.get(name)
        live = f"{s.live_runs}/{s.n}{' ⚠' if s.failed_runs else ''}" if s else "?"
        stable = ("yes" if c.decision.stable else "NO") if c and c.decision else "n/a"
        decision = (
            f"{s.highest_gravity}/{s.gravity_lead or '—'}/{s.readiness_band}/{s.migration_complexity or '—'}"
            if s and s.live_runs
            else "—"
        )
        mech = "n/a" if not s or s.mechanical_all_pass is None else ("PASS" if s.mechanical_all_pass else "FAIL")
        lines.append(f"| {name} | {live} | {stable} | {decision} | {_oracle_match(s)} | {mech} |")
    failing = [(n, m) for n, s in sorted(sidecars.items()) for m in (s.mechanical or []) if not m.get("passed")]
    if failing:
        lines += ["", "**Mechanical failures:**", *[f"- {n} — {m['name']}: {m.get('detail', '')}" for n, m in failing]]
    return "\n".join(lines)


def _content_lines(cell: PropertyCell, content: dict) -> list[str]:
    """What the judges saw for this unit, by stage."""
    if cell.stage == "requirement":
        link = (content.get("links") or {}).get(cell.sub_id, {})
        return [
            f"**Requirement:** {content.get('requirement_text', '')}",
            f"**activationCriteria:** {content.get('activationCriteria', '')}",
            f"**tierBands:** `{json.dumps(content.get('tierBands'))}`",
            f"**Answer {cell.sub_id}:** {link.get('answer', '')}",
            f"**AI quote:** \"{link.get('quote', '')}\" — **condition met:** {link.get('condition', '')}",
            f"**AI:** tier {link.get('tier')}, score {link.get('score')} — {link.get('rationale', '')}",
        ]
    if cell.stage == "gravity":
        link = (content.get("links") or {}).get(cell.sub_id, {})
        return [
            f"**Question:** {content.get('question_text', '')} (concentration risk: {content.get('inverted')})",
            f"**Provider {cell.sub_id} answer:** {link.get('answer', '')}",
            f"**AI:** tier {link.get('tier')}, score {link.get('score')} — {link.get('rationale', '')}",
        ]
    f = (content.get("factors") or {}).get(cell.sub_id, {})
    if cell.stage == "factor_link":
        decision = "LINKED" if f.get("linked") else "NOT LINKED"
        return [
            f"**Question:** {content.get('question_text', '')}",
            f"**Answer:** {content.get('answer', '')}",
            f"**AI link decision for {cell.sub_id}:** {decision} — {f.get('reason', '')}",
        ]
    return [
        f"**Question:** {content.get('question_text', '')}",
        f"**Answer:** {content.get('answer', '')}",
        f"**AI for {cell.sub_id}:** tier {f.get('tier')}, value {f.get('value')} — {f.get('rationale', '')}",
    ]


def _dossier(cell: PropertyCell, contents: dict) -> str:
    """One self-contained diagnostic for a non-PASS cell; judge reasoning never truncated."""
    passed = cell.total_runs - cell.fail_runs
    fails = [d["run_index"] for d in cell.run_details if d["verdict"] == "FAIL"]
    pick = fails[0] if fails else (cell.run_details[0]["run_index"] if cell.run_details else None)
    content = contents.get((cell.stage, cell.item_id, pick), {})
    lines = [
        f"### DOSSIER — {STAGES[cell.stage][0]} — {label(cell.property_name)} — {cell.scenario}/{cell.unit} — "
        f"**{cell.band} ({cell.pass_pct:.0f}% pass, {passed}/{cell.total_runs} runs)**",
        "",
        f"**What was judged (run {pick}):**",
        "",
        *_content_lines(cell, content),
        "",
        "**Panel verdicts (per run, per judge):**",
    ]
    for d in cell.run_details:
        lines.append(f"- run {d['run_index']} → **{d['verdict'] or 'disputed / no verdict'}**")
        lines += [f"    - [{j['model']}] {j['verdict']}: {j['reasoning']}" for j in d["judges"]]
    return "\n".join(lines + ["", "---"])


def _header(title: str, meta: dict) -> list[str]:
    lines = [
        f"# {title}",
        "",
        f"**Generated**: {datetime.now(UTC).isoformat()}  ",
        f"**Gate model**: `{meta.get('model_id', '?')}`  ",
        f"**Judge panel**: {', '.join(meta.get('judge_models', []))}  ",
        f"**Runs per scenario (N)**: {meta.get('n', '?')}  ",
    ]
    if meta.get("git_commit"):
        lines.append(f"**Commit**: `{meta['git_commit']}`  ")
    if meta.get("run_failed"):
        lines += ["", f"> ⛔ **{meta['run_failed']}** — the sweep stopped; scenarios not started are absent."]
    return lines + [
        "",
        "> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision "
        "quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL "
        "≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.",
        "",
    ]


def _cells_and_contents(consensus):
    cells = [cell for c in consensus for cell in c.cells]
    contents = {}
    for c in consensus:
        contents.update({(c.scenario,) + k: v for k, v in c.contents.items()})
    return cells, contents


def render(consensus, sidecars: dict[str, ScenarioResult], meta: dict) -> str:
    """The overview report: headline totals, non-live runs, cross-stage guardrails, decisions, links."""
    cells, _ = _cells_and_contents(consensus)
    lines = _header("Analysis Eval — Consolidated Report (overview)", meta)
    lines += ["Per-stage detail (grid, stage guardrails, verify drops, dossiers):", ""]
    lines += [f"- [{STAGES[st][0]}]({stage_report_name(st)})" for st in STAGE_PROPERTIES]
    lines.append("")
    flagged = [s for s in sidecars.values() if s.failed_runs]
    if flagged:
        lines.append("### ⚠ Non-live runs (the analysis failed or could not complete) — these runs FAILED")
        lines += [
            f"- **{s.scenario}**: {s.failed_runs}/{s.n} runs — {', '.join(sorted(set(s.run_errors)))}" for s in flagged
        ]
        lines.append("")
    owned = tuple(STAGE_GUARDRAIL_PREFIX.values())
    lines += [
        render_predominance(cells),
        "",
        render_guardrails(sidecars, [c for c in GUARDRAIL_LABELS if not c.startswith(owned)]),
        "",
        render_decisions(consensus, sidecars),
        "",
        render_retries(sidecars),
        "",
    ]
    return "\n".join(lines)


OUTCOME_CLASS = {
    ("YES", "PASS"): "WORKING",
    ("NO", "FAIL"): "STAGE FAILURE",
    ("YES", "FAIL"): "TEST QUALITY: CRITERIA",
    ("NO", "PASS"): "TEST QUALITY: ORACLE OR SCORING",
}
OUTCOME_ORDER = ["WORKING", "STAGE FAILURE", "TEST QUALITY: ORACLE OR SCORING", "TEST QUALITY: CRITERIA", "MIXED"]
# The oracle outcome each stage drives: factors -> readiness band; gravity -> highest gravity provider and lead.
STAGE_OUTCOME = {
    "factor": (("readiness_band",), "BAND"),
    "gravity": (("highest_gravity", "gravity_lead"), "HIGHEST GRAVITY PROVIDER / LEAD"),
}
# ScenarioResult outcome field -> its oracle field (oracle_positions keys).
ORACLE_FIELD = {
    "highest_gravity": "highest_gravity",
    "gravity_lead": "gravity_lead",
    "readiness_band": "readiness_bands",
    "migration_complexity": "migration_complexity",
}


def oracle_positions(oracle) -> dict:
    """An Oracle as JSON: each field's acceptable positions as a list of labels (empty = not checked)."""
    return {
        "highest_gravity": [p.label() for p in oracle.highest_gravity],
        "gravity_lead": [oracle.gravity_lead] if oracle.gravity_lead else [],
        "readiness_bands": list(oracle.readiness_bands),
        "migration_complexity": list(oracle.migration_complexity),
    }


def outcome_matches(s: ScenarioResult, key: str) -> bool | None:
    """Whether the run's outcome for one field is ANY of the oracle's positions; None when not stated."""
    positions = (s.oracle or {}).get(ORACLE_FIELD[key]) or []
    if not positions or not s.live_runs:
        return None
    return getattr(s, key) in positions


def _outcome_match(s: ScenarioResult, keys: tuple) -> str | None:
    """YES when every oracle field the stage drives matches the run's outcome; None when the oracle sets none."""
    checked = [m for m in (outcome_matches(s, k) for k in keys) if m is not None]
    if not checked:
        return None
    return "YES" if all(checked) else "NO"


def render_outcome_drift(stage: str, cells, sidecars: dict[str, ScenarioResult]) -> str:
    """Scenario-level drift for factors and gravity.

    Whether the oracle outcome the stage drives matches (checked in code), crossed with the stage's pooled judge
    band for that scenario. A miss the judges PASS points at the oracle or the scoring maths, not the stage's AI
    (TEST QUALITY); a match the judges FAIL points at the criteria.
    """
    keys, label = STAGE_OUTCOME[stage]
    rows = []
    for name, s in sorted(sidecars.items()):
        match = _outcome_match(s, keys)
        m = _margin([c for c in cells if c.stage == stage and c.scenario == name])
        if match is None or not m.judged_runs:
            continue
        judges = m.band
        rows.append((name, match, judges, "MIXED" if judges == "CHECK" else OUTCOME_CLASS[(match, judges)]))
    if not rows:
        return f"## Drift from the oracle {label.lower()} — no oracle outcome for these scenarios"
    lines = [
        f"## Drift from the oracle {label.lower()} vs the judges' verdict (per scenario)",
        "",
        f"EXPECTED is whether the scenario's {label.lower()} matches its oracle.md (code); JUDGES is this stage's "
        "pooled verdict for the scenario. A miss the judges PASS is a TEST QUALITY issue: the oracle or the "
        "scoring maths, not this stage's AI.",
        "",
        "| CLASS | SCENARIOS |",
        "|---|---|",
    ]
    lines += [f"| {k} | {sum(r[3] == k for r in rows)} |" for k in OUTCOME_ORDER]
    lines += ["", f"| SCENARIO | {label} MATCHES ORACLE | JUDGES | CLASS |", "|---|---|---|---|"]
    for name, match, judges, k in sorted(
        (r for r in rows if r[3] != "WORKING"), key=lambda r: (OUTCOME_ORDER.index(r[3]), r[0])
    ):
        lines.append(f"| {name} | {match} | {judges} | **{k}** |")
    return "\n".join(lines)


def render_stage(stage: str, consensus, sidecars: dict[str, ScenarioResult], meta: dict) -> str:
    """One stage's report: its totals, grid, guardrails, verify drops and dossiers."""
    cells, contents = _cells_and_contents(consensus)
    lines = _header(f"Analysis Eval — {STAGES[stage][0]}", meta)
    lines += [
        "[Back to the overview](consolidated_report.md)",
        "",
        render_predominance(cells, [stage]),
        "",
        render_stage_grid(stage, cells),
        "",
        render_guardrails(sidecars, [c for c in GUARDRAIL_LABELS if c.startswith(STAGE_GUARDRAIL_PREFIX[stage])]),
        "",
        render_verify_drops(sidecars, STAGE_VERIFY_PREFIX[stage]),
        "",
    ]
    if stage in STAGE_OUTCOME:
        lines += [render_outcome_drift(stage, cells, sidecars), ""]
    non_pass = sorted(
        (c for c in cells if c.stage == stage and c.band != "PASS" and c.total_runs),
        key=lambda c: (c.band != "FAIL", c.scenario, c.unit, c.property_name),
    )
    lines += ["## Diagnostic dossiers (one per non-PASS cell)", ""]
    if not non_pass:
        lines.append("_(none — all judged cells PASS)_")
    for cell in non_pass:
        scoped = {k[1:]: v for k, v in contents.items() if k[0] == cell.scenario}
        lines += [_dossier(cell, scoped), ""]
    return "\n".join(lines)


def _oracle_match(s: ScenarioResult | None) -> str:
    if s is None or not s.live_runs:
        return "n/a"
    bits = []
    for key, short in (
        ("highest_gravity", "prov"),
        ("gravity_lead", "lead"),
        ("readiness_band", "band"),
        ("migration_complexity", "cplx"),
    ):
        match = outcome_matches(s, key)
        if match is not None:
            bits.append(short if match else f"{short.upper()}✗")
    return " ".join(bits) if bits else "n/a"


def generate_consolidated(run_dir: Path, out_path: Path, meta: dict) -> Path:
    """Build the overview report at ``out_path`` and one <stage>_consolidated_report.md per stage beside it."""
    transcripts_dir = run_dir / "transcripts"
    consensus = analyse_transcripts(str(transcripts_dir)) if transcripts_dir.exists() else []
    sidecars = _load_sidecars(run_dir / "results")
    out_path.write_text(render(consensus, sidecars, meta), encoding="utf-8")
    for stage in STAGE_PROPERTIES:
        (out_path.parent / stage_report_name(stage)).write_text(
            render_stage(stage, consensus, sidecars, meta), encoding="utf-8"
        )
    return out_path
