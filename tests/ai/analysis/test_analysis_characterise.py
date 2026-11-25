"""Live characterisation eval for the analysis AI flow.

Marked live_eval, so it is excluded from the default suite. For each scenario (scenarios.py) it calls the
production run_analysis in-process (not the deployed API) N times through runner.py, then for every live run:
judges every analysis-AI decision with the blind panel (items.py, judge.py: requirements, gravity, factors and
factor links), checks the guardrails, counts verify drops, and records the outcome. The
oracle checks (mechanical.py) run on the first live run. Results go to <run>/transcripts/ and <run>/results/;
conftest.py builds the consolidated report at session end.

A run where the AI did not genuinely respond (degraded, failed, null or missing ai_metadata, or run_analysis
raised) is a failed run. If no run of a scenario was live, the test fails; it never passes on an empty or
fallback result.

Run with:
    pytest -m live_eval tests/ai/analysis
    pytest -m live_eval tests/ai/analysis -k migrate-to-gcp-analytics
Requires AWS credentials (for example AWS_PROFILE) and a region (AWS_REGION, AWS_DEFAULT_REGION or the
profile's), plus BEDROCK_MODEL_ID. Tune N with ANALYSIS_EVAL_N (default 5).
"""

from __future__ import annotations

import logging
import os
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from tests.ai.shared import progress as _progress
from tests.ai.shared.eval_retry import CONFIG, TRANSPORT, write_stop_marker
from tests.ai.shared.run_id import resolve_run_id

from .items import all_items, guardrail_violations, load_config, verify_counts
from .judge import grade, resolve_judge_models, set_transcript_sink
from .mechanical import mechanical_checks, outcome_of
from .report import ScenarioResult, merge_passed_on_attempt, merge_retries, oracle_positions
from .runner import run_scenario_n_times
from .scenarios import discover_scenarios, load_scenario

REPORTS_ROOT = Path(__file__).parent / "reports"
# Judge items in parallel per scenario (each item runs its panel sequentially inside grade()).
JUDGE_PARALLEL = int(os.environ.get("ANALYSIS_JUDGE_PARALLEL", "6"))

logger = logging.getLogger(__name__)


def _halts_sweep(stop_reason: str) -> bool:
    """Whether a run's ``.stop`` reason must halt the whole sweep, not just this scenario.

    Only two things stop the sweep: the model is not responding (transport, after the eval retry's
    backoff is exhausted), or a config/credential failure that a retry cannot fix
    (``stopped_config:...``). A content failure (the model answered but its output failed a check)
    does not stop the sweep: the sweep moves on to the next scenario.

    The reason strings come from ``runner.run_scenario_once``:
      ``could_not_complete:<kind>:<cause>`` and ``stopped_config:<msg>``.
    """
    if stop_reason.startswith("stopped_config:"):
        return True
    if stop_reason.startswith("could_not_complete:"):
        kind = stop_reason.split(":", 2)[1]
        return kind in (TRANSPORT, CONFIG)
    # Unknown shape: be conservative and halt, so an unclassified stop is never silently continued.
    return True


def _stop_outcome(runs, scenario_name: str) -> tuple:
    """(halt_reason, content_failure) for a scenario's runs; each is "" when it does not apply.

    A transport or config stop halts the sweep (nothing worth judging). A content stop discards that run
    and the caller judges the live runs, so the scenario does not fail. runner.run_scenario_n_times
    starts no further run of the scenario after any stop.
    """
    stopped = next((r for r in runs if r.stop), None)
    if stopped is None:
        return "", ""
    where = f"{scenario_name} run {stopped.run_index + 1}"
    if _halts_sweep(stopped.stop):
        return f"RUN FAILED — could not complete: {where}: {stopped.stop}", ""
    return "", f"{where} discarded (content): {stopped.stop}"


def _n() -> int:
    try:
        return max(1, int(os.environ.get("ANALYSIS_EVAL_N", "5")))
    except ValueError:
        return 5


def _run_id() -> str:
    """Run folder id (tests/ai/shared/run_id.py).

    The driver's ANALYSIS_EVAL_RUN_ID, checked against the naming convention, or ``<ts>-adhoc-n<N>`` for a
    direct pytest run (it still needs a folder).
    """
    return resolve_run_id(os.environ.get("ANALYSIS_EVAL_RUN_ID"), _n())


RUN_DIR = REPORTS_ROOT / _run_id()
RESULTS_DIR = RUN_DIR / "results"
TRANSCRIPTS_DIR = RUN_DIR / "transcripts"


def _git_commit() -> str:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],  # nosec B603 - fixed argv, no shell
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return out.stdout.strip()
    except Exception:
        return ""


def _model_id() -> str:
    from src.utils.aws_runtime_config import resolve_bedrock_model_id

    try:
        return resolve_bedrock_model_id()
    except Exception:
        return os.environ.get("BEDROCK_MODEL_ID", "unknown")


@pytest.mark.live_eval
@pytest.mark.parametrize("scenario_name", discover_scenarios())
def test_characterise_analysis(scenario_name):
    """Characterise the analysis AI for one scenario (in-process run_analysis).

    Judges every live run (not just the first) and writes per-judge and per-run decision records
    to a per-scenario transcript, which the consolidated report rolls up across the N runs. Writes
    a mechanical sidecar (report.ScenarioResult) for the deterministic facts.
    """
    import json as _json

    from app.models.requests import AnalysisRequest

    scenario = load_scenario(scenario_name)
    gate_model = _model_id()
    judge_models = resolve_judge_models(gate_model)  # validated: 2-3 distinct, != gate
    n = _n()
    _progress.start(RUN_DIR, scenario_name)
    _progress.progress("config", n=n, gate=gate_model)

    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    transcript_path = TRANSCRIPTS_DIR / f"{scenario_name}.transcript.jsonl"
    transcript_path.write_text("", encoding="utf-8")  # fresh per scenario

    lock = threading.Lock()

    def _sink(record):
        line = _json.dumps(record, ensure_ascii=False) + "\n"
        with lock, transcript_path.open("a", encoding="utf-8") as fh:
            fh.write(line)

    request_model = AnalysisRequest(**scenario.analysis_payload())
    _progress.progress("gate_calls", runs=n)
    runs = run_scenario_n_times(request_model, n)
    live = [r for r in runs if r.live]
    failed = [r for r in runs if not r.live]
    _progress.progress("gate_done", live=len(live), failed=len(failed))

    sr = ScenarioResult(
        scenario=scenario_name,
        n=n,
        live_runs=len(live),
        failed_runs=len(failed),
        run_errors=[r.error for r in failed if r.error],
        oracle=oracle_positions(scenario.oracle),
        answers=dict(scenario.answers),
        key_drivers_prose=scenario.oracle.key_drivers_prose,
        eval_retries=merge_retries(r.retries for r in runs),
        passed_on_attempt=merge_passed_on_attempt(r.result for r in live),
    )

    # A run returned a ``.stop`` reason: either the retries ran out (``could_not_complete``) or a
    # config/credential failure (``stopped_config``). Decide whether this halts the whole sweep:
    #   - transport (model not responding, after the eval retry's backoff) or config/StopRun
    #     -> write the stop marker so the driver launches no more scenarios, and fail this test.
    #   - content (the model answered, its output failed a check) -> only that run is discarded: the
    #     live runs are judged and recorded below, and the failed run is listed under "Non-live runs"
    #     in the report.
    halt_reason, content_failure = _stop_outcome(runs, scenario_name)
    if halt_reason:
        sr.write(RESULTS_DIR)
        logger.error("sweep halt: %s", halt_reason)
        write_stop_marker(halt_reason)
        _progress.done(halt_reason)
        pytest.fail(halt_reason)
    if content_failure:
        logger.warning("run discarded: %s", content_failure)

    # If the AI never genuinely responded, the scenario is a failure, not a pass.
    if not live:
        sr.write(RESULTS_DIR)
        _progress.done(f"FAIL-LOUD no live runs ({n} failed)")
        pytest.fail(
            f"{scenario_name}: AI did not respond on any of {n} runs — "
            f"errors={sorted(set(sr.run_errors))}. Check AWS auth (your AWS_PROFILE), region, and model "
            f"access. A degraded/failed/NULL AI response is a FAILURE, not a result."
        )

    set_transcript_sink(_sink)
    cfg = load_config()
    guardrails: dict = {}
    try:
        # Judge every live run; emit a per-run decision record and the per-judge verdicts.
        for ri, r in enumerate(live):
            result = r.result
            outcome = outcome_of(result)
            _progress.progress(
                "judging",
                run=f"{ri + 1}/{len(live)}",
                decision=f"{outcome['highest_label']}/{outcome['gravity_lead']}/{outcome['readiness_band']}",
            )
            score = outcome["overall_score"]
            # Every run's full outcome: what the oracle fields are checked and rebaselined against.
            _sink(
                {
                    "kind": "analysis_decision",
                    "scenario": scenario_name,
                    "run_index": r.run_index,
                    "highest_gravity": outcome["highest_label"],
                    "gravity_lead": outcome["gravity_lead"],
                    "leader_share": outcome["leader_share"],
                    "tie_reading": outcome["tie_reading"],
                    "overall_score": round(score, 1) if isinstance(score, int | float) else None,
                    "readiness_band": outcome["readiness_band"],
                    "migration_complexity": outcome["migration_complexity"],
                    "migration_complexity_score": outcome["migration_complexity_score"],
                }
            )
            items = all_items(result, scenario.request, cfg)
            with ThreadPoolExecutor(JUDGE_PARALLEL) as pool:
                list(
                    pool.map(
                        lambda it, run_index=r.run_index: grade(
                            it, judge_models, scenario=scenario_name, run_index=run_index
                        ),
                        items,
                    )
                )
            for counter, count in verify_counts(result).items():
                sr.verify_drops[counter] = sr.verify_drops.get(counter, 0) + count
            for check, found in guardrail_violations(result, scenario.request, cfg).items():
                g = guardrails.setdefault(check, {"runs_failed": 0, "runs": 0, "examples": []})
                g["runs"] += 1
                if found:
                    g["runs_failed"] += 1
                    g["examples"] = (g["examples"] + found)[:10]
    finally:
        set_transcript_sink(None)

    # The sidecar's outcome and the mechanical checks come from the first live run, as the representative.
    rep = live[0].result
    rep_outcome = outcome_of(rep)
    rep_score = rep_outcome["overall_score"]
    sr.highest_gravity = rep_outcome["highest_label"]
    sr.gravity_lead = rep_outcome["gravity_lead"]
    sr.overall_score = round(rep_score, 1) if isinstance(rep_score, int | float) else None
    sr.readiness_band = rep_outcome["readiness_band"]
    sr.migration_complexity = rep_outcome["migration_complexity"]
    checks = mechanical_checks(rep, scenario.oracle, set(scenario.answers.keys()))
    sr.mechanical = [{"name": c.name, "passed": c.passed, "detail": c.detail} for c in checks]
    sr.mechanical_all_pass = all(c.passed for c in checks)
    sr.guardrails = guardrails
    sr.write(RESULTS_DIR)
    _progress.done(
        f"{sr.highest_gravity}/{sr.gravity_lead}/{sr.readiness_band}/{sr.migration_complexity} "
        f"live={sr.live_runs}/{n} mech={'PASS' if sr.mechanical_all_pass else 'FAIL'}"
        + (f" | {sr.failed_runs} run(s) discarded" if sr.failed_runs else "")
    )

    # Characterisation asserts data was produced. A failed run is discarded, not a scenario failure: it is
    # recorded (failed_runs/run_errors) and listed under "Non-live runs" in the report.
    assert sr.live_runs > 0
