"""Live characterisation eval for the questioning gate.

Marked live_eval, so it is excluded from the default suite. For every scenario under
scenarios/, it installs the scenario's knowledge file, runs each staircase rung N
times through the production services on Bedrock (runner.py), computes the mechanical
signals (mechanical.py) and has the judge panel grade every run (judge.py). It asserts
no pass/fail reliability bar: it asserts only that the run produced data, then writes
a characterisation report per question.

Output goes to reports/<run-id>/: the per-question report, and transcripts/ with the
gate's Pass 1 responses and every judge record, which consensus.py and tools/gen_report.py read.

Run with:
    pytest -m live_eval tests/ai/questioning
Requires AWS credentials (for example AWS_PROFILE) and BEDROCK_MODEL_ID for the gate.
The region comes from AWS_REGION, AWS_DEFAULT_REGION or the profile.

Set N with QUESTIONING_EVAL_N (default 10).
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from tests.ai.shared import progress as _progress
from tests.ai.shared.reporting import (
    JudgeVerdict,
    RunMetadata,
    build_question_report,
    write_report,
)
from tests.ai.shared.reporting.report import RungRow
from tests.ai.shared.run_id import resolve_run_id

from .judge import _emit as _emit_transcript
from .judge import grade_item, grade_knowledge_use, grade_pass1_decision, resolve_judge_models, set_transcript_sink
from .mechanical import (
    best_available_source,
    check_follow_up_integrity,
    summarise_rung,
)
from .runner import RETRIES as runner_retries
from .runner import run_rung_n_times
from .staircase import discover_scenarios, knowledge_fixture_path, load_scenario

REPORTS_ROOT = Path(__file__).parent / "reports"


def _n() -> int:
    """Return the runs per rung from QUESTIONING_EVAL_N (default 10, at least 1)."""
    try:
        return max(1, int(os.environ.get("QUESTIONING_EVAL_N", "10")))
    except ValueError:
        return 10


def _run_id() -> str:
    """Return the run folder id (tests/ai/shared/run_id.py).

    The sweep driver sets QUESTIONING_EVAL_RUN_ID once and exports it, so every
    per-scenario pytest process and the report generator use one folder; the id is
    checked against the naming convention. A direct pytest run (no driver) gets a fresh
    ``adhoc`` id, so it never overwrites an earlier run.
    """
    return resolve_run_id(os.environ.get("QUESTIONING_EVAL_RUN_ID"), _n())


RUN_DIR = REPORTS_ROOT / _run_id()
TRANSCRIPTS_DIR = RUN_DIR / "transcripts"


def _git_commit() -> str:
    """Return the short HEAD commit for the report, or "" when git is unavailable."""
    try:
        out = subprocess.run(  # nosec B603 - fixed argv, no shell
            ["git", "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return out.stdout.strip()
    except Exception:
        return ""


def _model_id() -> str:
    """Best-effort record of which Bedrock model the gate used."""
    from src.utils.aws_runtime_config import resolve_bedrock_model_id

    try:
        return resolve_bedrock_model_id()
    except Exception:
        return os.environ.get("BEDROCK_MODEL_ID", "unknown")


def _severity_table(knowledge_markdown: str) -> str:
    """Extract the Severity Test section (the oracle the judge needs)."""
    start = knowledge_markdown.find("## Severity Test")
    end = knowledge_markdown.find("## Organisational Knowledge", start)
    if start >= 0 and end >= 0:
        return knowledge_markdown[start:end].strip()
    return "(severity table unavailable)"


def _judge_pass1(
    question_id,
    rung_index,
    rung,
    results,
    severity_table,
    knowledge_markdown,
    judge_models,
    current_provider="",
    target_platforms=(),
):
    """Judge the Pass 1 decision for every non-errored run of a rung.

    For each run it first writes the gate's own Pass 1 response to the transcript
    (kind "pass1_gate"), then runs the Pass 1 decision panel (grade_pass1_decision),
    on sufficient and insufficient runs alike, so Pass 1 is graded across all N. The
    knowledge file is passed as arbiter so a real finding or organisational reference
    is not mistaken for fabrication. Each judge verdict goes to the transcript with its
    run_index, and consensus.py rolls them up like any other property.

    Returns:
        One JudgeVerdict per (run, property) for the per-question report.
    """
    verdicts = []
    item_id = f"{question_id}-r{rung_index}"
    for run_index, r in enumerate(results):
        if r.error is not None:
            continue  # a failed invocation has no decision to judge
        # Record the gate's own Pass 1 response (not a judge verdict) for this run, so the
        # dossier can show what the gate decided, its finding and its full supporting_evidence.
        _emit_transcript(
            {
                "kind": "pass1_gate",
                "item_id": item_id,
                "run_index": run_index,
                "is_sufficient": r.is_sufficient,
                "severity_tier": r.severity_tier,
                "supporting_finding_id": r.pass1_finding_id,
                "supporting_evidence": r.pass1_rationale,
                "gap": r.pass1_gap,
            }
        )
        grades = grade_pass1_decision(
            item_id=item_id,
            severity_table=severity_table,
            user_answer=rung.answer,
            is_sufficient=r.is_sufficient,
            severity_tier=r.severity_tier,
            rationale=r.pass1_rationale,
            gap=r.pass1_gap,
            judge_models=judge_models,
            run_index=run_index,
            knowledge_markdown=knowledge_markdown,
            current_provider=current_provider,
            target_platforms=target_platforms,
        )
        for prop, grade in grades.grades.items():
            if grade.passed is None and grade.votes_total == 0:
                continue
            pass_rate = (grade.votes_pass / grade.votes_total) if grade.votes_total else 0.0
            note = f"run{run_index}" + (" disputed(split)" if grade.passed is None else "")
            verdicts.append(
                JudgeVerdict(
                    rung_index=rung_index,
                    property_name=prop,
                    pass_rate=pass_rate,
                    panel_size=grade.votes_total,
                    notes=note,
                )
            )
    return verdicts


def _judge_rung(
    question_id,
    rung_index,
    rung,
    runs_with_followups,
    severity_table,
    knowledge_markdown,
    judge_models,
    current_provider="",
    target_platforms=(),
):
    """Grade the follow-ups of every run that produced them, for one insufficient rung.

    Every such run is graded, so the properties are measured across the gate's
    run-to-run variation, not from one sample. Each (run, judge, property) verdict
    goes to the transcript with its run_index, and consensus.py does the two-level
    roll-up (majority of judges per run, then the fail fraction across runs). Two
    graders run on each:
      - follow-up question quality (grade_item: scope, resolves_tier, volume, no_steering);
      - follow-up knowledge use (grade_knowledge_use: the right source and finding, or general).

    Returns:
        One JudgeVerdict per (run, property) for the per-question report; the
        cross-run analysis comes from the transcript and consensus.py.
    """
    verdicts = []
    if not runs_with_followups:
        return verdicts
    item_id = f"{question_id}-r{rung_index}"
    for run_index, sample in enumerate(runs_with_followups):
        item = grade_item(
            item_id=item_id,
            question_id=question_id,
            severity_table=severity_table,
            gap=sample.pass1_gap or "(not stated)",  # the gap the gate itself sent to Pass 2
            user_answer=rung.answer,
            follow_ups=sample.follow_ups,
            judge_models=judge_models,
            run_index=run_index,
            current_provider=current_provider,
            target_platforms=target_platforms,
        )
        for prop, grade in item.grades.items():
            if grade.passed is None and grade.votes_total == 0:
                continue  # no judge returned this property, so there is nothing to report
            pass_rate = (grade.votes_pass / grade.votes_total) if grade.votes_total else 0.0
            note = f"run{run_index}" + (" disputed(split)" if grade.passed is None else "")
            verdicts.append(
                JudgeVerdict(
                    rung_index=rung_index,
                    property_name=prop,
                    pass_rate=pass_rate,
                    panel_size=grade.votes_total,
                    notes=note,
                )
            )

        # Pass 2 follow-up knowledge use: the knowledge file is the arbiter.
        ku = grade_knowledge_use(
            item_id=item_id,
            gap=sample.pass1_gap or "(not stated)",
            user_answer=rung.answer,
            follow_ups=sample.follow_ups,
            knowledge_markdown=knowledge_markdown,
            judge_models=judge_models,
            run_index=run_index,
        )
        if not (ku.passed is None and ku.votes_total == 0):
            ku_rate = (ku.votes_pass / ku.votes_total) if ku.votes_total else 0.0
            ku_note = f"run{run_index}" + (" disputed(split)" if ku.passed is None else "")
            verdicts.append(
                JudgeVerdict(
                    rung_index=rung_index,
                    property_name="knowledge_use",
                    pass_rate=ku_rate,
                    panel_size=ku.votes_total,
                    notes=ku_note,
                )
            )
    return verdicts


@pytest.mark.live_eval
@pytest.mark.parametrize("question_id", discover_scenarios())
def test_characterise_question(question_id, knowledge_for):
    """Characterise the gate's reliability for one scenario.

    Installs the scenario's version-controlled knowledge file (the knowledge_for
    fixture in tests/ai/conftest.py), starts a fresh transcript, runs each rung N times
    on Bedrock with judging, and writes a characterisation report. No reliability
    threshold is asserted.
    """
    scenario = load_scenario(question_id)
    fixture = knowledge_fixture_path(question_id)
    knowledge_for(question_id, fixture)
    knowledge_markdown = fixture.read_text(encoding="utf-8")
    severity_table = _severity_table(knowledge_markdown)
    gate_model = _model_id()
    judge_models = resolve_judge_models(gate_model)  # 2 or 3 distinct models, none equal to the gate

    # Capture the gate's Pass 1 responses and every raw judge verdict in a local JSONL transcript, so the
    # judge results can be investigated or re-judged offline. Transcripts go in the run
    # folder's transcripts/ subfolder; the per-scenario report goes in the run folder.
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    transcript_path = TRANSCRIPTS_DIR / f"{question_id}.transcript.jsonl"
    transcript_path.write_text("", encoding="utf-8")  # fresh per scenario

    def _sink(record):
        import json as _json

        with transcript_path.open("a", encoding="utf-8") as fh:
            fh.write(_json.dumps(record, ensure_ascii=False) + "\n")

    set_transcript_sink(_sink)
    _progress.start(RUN_DIR, question_id)
    _progress.progress("config", rungs=len(scenario.rungs), n=_n(), gate=gate_model)
    try:
        _run_characterisation(question_id, scenario, knowledge_markdown, severity_table, judge_models)
        _progress.done("report written")
    finally:
        set_transcript_sink(None)


def _run_characterisation(question_id, scenario, knowledge_markdown, severity_table, judge_models):
    """Run every rung N times, judge the runs, write the per-question report and assert it holds data."""
    n = _n()
    rung_rows: list[RungRow] = []
    judge_verdicts: list[JudgeVerdict] = []

    for index, rung in enumerate(scenario.rungs):
        _progress.progress("rung", at=f"{index + 1}/{len(scenario.rungs)}", phase="gate_calls")
        results = run_rung_n_times(scenario, rung, n)
        summary = summarise_rung(index, results, scenario)
        _progress.progress(
            "rung",
            at=f"{index + 1}/{len(scenario.rungs)}",
            phase="gate_done",
            sufficient_rate=f"{summary.sufficient_rate:.0%}",
            errors=summary.errors,
            eval_retries=f"transport={runner_retries.transport} content={runner_retries.content}",
        )

        # Pass 1 judging on every run, sufficient and insufficient, so the gate's call is
        # graded across all N, not only on runs that produced a follow-up.
        judge_verdicts.extend(
            _judge_pass1(
                question_id,
                index,
                rung,
                results,
                severity_table,
                knowledge_markdown,
                judge_models,
                scenario.current_provider,
                scenario.target_platforms,
            )
        )
        _progress.progress("rung", at=f"{index + 1}/{len(scenario.rungs)}", phase="pass1_judged")

        # Precedence and attribution signals for insufficient rungs (where Pass 2 ran):
        # how often the follow-ups used the best available source, and how many runs
        # broke an attribution check.
        precedence_hit_rate: float | None = None
        attribution_violations = 0
        if not rung.sufficient:
            target = best_available_source(rung.expected_sources, knowledge_markdown)
            runs_with_followups = [r for r in results if r.error is None and r.follow_ups]
            if runs_with_followups and target is not None:
                hits = 0
                for r in runs_with_followups:
                    sources = {fu.knowledge_source for fu in r.follow_ups}
                    if target in sources:
                        hits += 1
                    violations = check_follow_up_integrity(r.follow_ups, knowledge_markdown)
                    if not violations.clean:
                        attribution_violations += 1
                precedence_hit_rate = hits / len(runs_with_followups)

            # Judge-panel grading of every run's follow-ups for this rung.
            judge_verdicts.extend(
                _judge_rung(
                    question_id,
                    index,
                    rung,
                    runs_with_followups,
                    severity_table,
                    knowledge_markdown,
                    judge_models,
                    scenario.current_provider,
                    scenario.target_platforms,
                )
            )

        rung_rows.append(
            RungRow(
                rung_index=index,
                answer_preview=rung.answer,
                expected_sufficient=rung.sufficient,
                sufficient_rate=summary.sufficient_rate,
                runs=summary.runs,
                errors=summary.errors,
                expected_tier=summary.expected_tier,
                tier_agreement=summary.tier_agreement,
                stable=summary.decision_stable,
                precedence_hit_rate=precedence_hit_rate,
                attribution_violations=attribution_violations,
            )
        )

    report = build_question_report(
        question_id=question_id,
        is_gravity=scenario.is_gravity,
        expected_flip_index=scenario.flip_index,
        rungs=tuple(rung_rows),
        judge_verdicts=tuple(judge_verdicts),
        notes=scenario.notes,
    )
    metadata = RunMetadata(
        model_id=_model_id(),
        runs_per_rung=n,
        region=os.environ.get("AWS_REGION", "us-east-1"),
        git_commit=_git_commit(),
    )
    path = write_report(report, metadata, RUN_DIR)

    # Characterisation, not pass/fail: assert only that the run produced data.
    assert path.exists()
    assert all(r.runs == n for r in rung_rows)
    # Fail only if every run errored (for example broken credentials): the
    # characterisation is then empty and the run has no meaning.
    total_errors = sum(r.errors for r in rung_rows)
    total_runs = sum(r.runs for r in rung_rows)
    assert total_errors < total_runs, (
        f"{question_id}: every Bedrock call errored ({total_errors}/{total_runs}) — "
        f"check AWS auth (your AWS_PROFILE) and region. Report: {path}"
    )
