"""Analysis-eval sweep: run the live analysis eval on every scenario, or on the ones named.

Usage (from the repository root, on any platform)::

    AWS_PROFILE=<your-profile> python -m tests.ai.analysis.tools.run_all                 # every scenario
    AWS_PROFILE=<your-profile> python -m tests.ai.analysis.tools.run_all <scenario> ...  # only those

No arguments gives a ``full`` run id, named scenarios a ``subset`` one (tests/ai/shared/run_id.py). The run
writes to ``tests/ai/analysis/reports/<run-id>/``: one log per scenario in ``logs/``, live progress in
``progress/``, ``run_meta.json``, and ``consolidated_report.md`` at the end. How the credentials are frozen,
the token-life check and the stop marker are described in tests/ai/shared/sweep.py.

Environment:
    AWS_PROFILE (required), AWS_REGION (default us-east-1), REQUIRED_SECONDS (default 10800),
    ANALYSIS_EVAL_N (default 5), ANALYSIS_EVAL_CONCURRENCY (default 5),
    ANALYSIS_EVAL_TAG (optional lower-case kebab-case words: what the run is for),
    BEDROCK_MODEL_ID (default us.anthropic.claude-sonnet-4-6), ANALYSIS_JUDGE_MODELS (default panel),
    ANALYSIS_EVAL_MAX_RETRIES (default 4), ANALYSIS_EVAL_INITIAL_BACKOFF_S (default 60).

Exit codes: 0 done; 1 the run could not start, or a worker stopped it (the report covers what finished);
2 an unknown scenario or a bad tag.
"""

from __future__ import annotations

import datetime
import sys

from tests.ai.analysis.scenarios import discover_scenarios
from tests.ai.shared import sweep
from tests.ai.shared.run_id import make_run_id

REPORTS = sweep.REPO_ROOT / "tests" / "ai" / "analysis" / "reports"


def worker_command(scenario: str) -> list[str]:
    """The pytest command that runs one analysis scenario."""
    return sweep.python_command(
        "-m", "pytest", "-m", "live_eval", "tests/ai/analysis", "-k", scenario, "-q", "-p", "no:cacheprovider"
    )


def main(argv: list[str]) -> int:
    """Run the sweep; returns the exit code."""
    sys.stdout.reconfigure(line_buffering=True)  # progress lines appear in order with the workers' output
    env = sweep.base_environment()
    env.setdefault("AWS_REGION", sweep.DEFAULT_REGION)
    env.setdefault("BEDROCK_MODEL_ID", sweep.DEFAULT_GATE_MODEL)
    n = int(env.setdefault("ANALYSIS_EVAL_N", "5"))
    concurrency = int(env.get("ANALYSIS_EVAL_CONCURRENCY") or 5)
    try:
        scope, scenarios = sweep.choose_scenarios(argv, discover_scenarios())
        run_id = make_run_id(scope, n, env.get("ANALYSIS_EVAL_TAG"))
    except (sweep.SweepError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Resolving + freezing credentials from profile '{env.get('AWS_PROFILE', '')}' for the whole run...")
    try:
        worker_env, _remaining, token_line = sweep.freeze_for_run(env)
    except sweep.SweepError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(token_line)
    worker_env["ANALYSIS_EVAL_RUN_ID"] = run_id
    run_dir = REPORTS / run_id
    plan = sweep.SweepPlan(
        run_id=run_id,
        run_dir=run_dir,
        log_dir=run_dir / "logs",
        scenarios=scenarios,
        concurrency=concurrency,
        worker_command=worker_command,
        worker_env=worker_env,
    )
    sweep.write_run_meta(
        plan,
        {
            "run_id": run_id,
            "scope": scope,
            "tag": env.get("ANALYSIS_EVAL_TAG", ""),
            "scenarios": scenarios,
            "git_commit": sweep.git_commit(),
            "started": datetime.datetime.now().isoformat(timespec="seconds"),
            "n": n,
            "concurrency": concurrency,
            "gate_model": env["BEDROCK_MODEL_ID"],
            "judge_models": env.get("ANALYSIS_JUDGE_MODELS", "(default)"),
        },
    )
    print(
        f"Run id: {run_id}  (scope={scope}, N={n}, concurrency={concurrency}, "
        f"gate={env['BEDROCK_MODEL_ID']}, scenarios={len(scenarios)})"
    )
    print(f"Per-scenario logs + progress: {run_dir.relative_to(sweep.REPO_ROOT)}/{{logs,progress}}/")
    sweep.run_sweep(plan)
    print("Generating consolidated report...")
    sweep.run_report(sweep.python_command("-m", "tests.ai.analysis.tools.gen_report", str(run_dir)), worker_env)
    print(f"Consolidated report: {(run_dir / 'consolidated_report.md').relative_to(sweep.REPO_ROOT)}")
    reason = sweep.stop_reason(plan)
    if reason:
        print(reason, file=sys.stderr)
        print("The sweep stopped early; the report covers only the scenarios that finished.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
