"""Questioning-eval sweep: run the live questioning eval on every question (41), or on the ones named.

Usage (from the repository root, on any platform)::

    AWS_PROFILE=<your-profile> python -m tests.ai.questioning.tools.run_full41              # every question
    AWS_PROFILE=<your-profile> python -m tests.ai.questioning.tools.run_full41 DPQ_C001 ... # only those

No arguments gives a ``full`` run id, named questions a ``subset`` one (tests/ai/shared/run_id.py). The run
writes ``run_meta.json``, ``progress/`` and ``consolidated_report.md`` to
``tests/ai/questioning/reports/<run-id>/``; the per-question logs and the run log (``sweep.log``, which ends
with the report path) go to ``keep-local/eval-logs/<run-id>/``. How the credentials are frozen, the token-life
check and the stop marker are described in tests/ai/shared/sweep.py.

Environment:
    AWS_PROFILE (required), AWS_REGION (default us-east-1), REQUIRED_SECONDS (default 10800),
    QUESTIONING_EVAL_N (default 10), QUESTIONING_EVAL_CONCURRENCY (default 5),
    QUESTIONING_EVAL_TAG (optional lower-case kebab-case words: what the run is for),
    BEDROCK_MODEL_ID (default us.anthropic.claude-sonnet-4-6), QUESTIONING_JUDGE_MODELS (default DEFAULT_JUDGES),
    QUESTIONING_EVAL_MAX_RETRIES (default 4), QUESTIONING_EVAL_INITIAL_BACKOFF_S (default 60).

Exit codes: 0 done; 1 the run could not start, or a worker stopped it (the report covers what finished);
2 an unknown question or a bad tag.
"""

from __future__ import annotations

import datetime
import sys
from collections.abc import Callable
from pathlib import Path

from tests.ai.shared import sweep
from tests.ai.shared.run_id import make_run_id

SCENARIOS = sweep.REPO_ROOT / "tests" / "ai" / "questioning" / "scenarios"
REPORTS = sweep.REPO_ROOT / "tests" / "ai" / "questioning" / "reports"
LOGS = sweep.REPO_ROOT / "keep-local" / "eval-logs"
DEFAULT_JUDGES = "us.anthropic.claude-opus-4-8,us.openai.gpt-6.1-sol,us.anthropic.claude-sonnet-5-5"
WORKER_DEFAULTS = {
    "AWS_REGION": sweep.DEFAULT_REGION,
    "BEDROCK_MODEL_ID": sweep.DEFAULT_GATE_MODEL,
    "QUESTIONING_JUDGE_MODELS": DEFAULT_JUDGES,
    "QUESTIONING_EVAL_N": "10",
    # Bounded retry per gate call (tests/ai/shared/eval_retry.py): 4 retries; transport waits 1, 2, 4, 8 min.
    "QUESTIONING_EVAL_MAX_RETRIES": "4",
    "QUESTIONING_EVAL_INITIAL_BACKOFF_S": "60",
}


def worker_command(qid: str) -> list[str]:
    """Return the pytest command that runs one question's scenario."""
    return sweep.python_command(
        "-m", "pytest", "-m", "live_eval", "tests/ai/questioning/test_questioning_reliability.py", "-k", qid, "-q"
    )


def sweep_logger(path: Path) -> Callable[[str], None]:
    """Return a function that appends a timestamped line to the run log and prints it."""

    def log(line: str) -> None:
        stamped = f"{datetime.datetime.now():%H:%M:%S} {line}"
        print(stamped)
        with path.open("a", encoding="utf-8") as out:
            out.write(stamped + "\n")

    return log


def main(argv: list[str]) -> int:
    """Run the sweep and return the exit code."""
    sys.stdout.reconfigure(line_buffering=True)  # progress lines appear in order with the workers' output
    env = sweep.base_environment()
    for name, value in WORKER_DEFAULTS.items():
        env.setdefault(name, value)
    n = int(env["QUESTIONING_EVAL_N"])
    concurrency = int(env.get("QUESTIONING_EVAL_CONCURRENCY") or 5)
    try:
        available = sorted(p.name for p in SCENARIOS.iterdir() if p.is_dir())
        scope, scenarios = sweep.choose_scenarios(argv, available)
        run_id = make_run_id(scope, n, env.get("QUESTIONING_EVAL_TAG"))
    except (sweep.SweepError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Resolving credentials once from profile '{env.get('AWS_PROFILE', '')}'...")
    try:
        worker_env, remaining, token_line = sweep.freeze_for_run(env)
    except sweep.SweepError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(token_line)
    run_dir, log_dir = REPORTS / run_id, LOGS / run_id
    log_dir.mkdir(parents=True, exist_ok=True)
    log = sweep_logger(log_dir / "sweep.log")
    worker_env.update({"QUESTIONING_EVAL_RUN_ID": run_id, "QUESTIONING_EVAL_LOGDIR": str(log_dir)})
    plan = sweep.SweepPlan(
        run_id=run_id,
        run_dir=run_dir,
        log_dir=log_dir,
        scenarios=scenarios,
        concurrency=concurrency,
        worker_command=worker_command,
        worker_env=worker_env,
        on_event=log,
    )
    sweep.write_run_meta(
        plan,
        {
            "run_id": run_id,
            "scope": scope,
            "tag": env.get("QUESTIONING_EVAL_TAG", ""),
            "scenarios": scenarios,
            "git_commit": sweep.git_commit(),
            "started": datetime.datetime.now().isoformat(timespec="seconds"),
            "n": n,
            "concurrency": concurrency,
            "gate_model": env["BEDROCK_MODEL_ID"],
            "judge_models": env["QUESTIONING_JUDGE_MODELS"],
        },
    )
    log(
        f"FULL41 START run_id={run_id} (scope={scope}, scenarios={len(scenarios)}, concurrency={concurrency}, "
        f"N={n}, token {remaining}s left)"
    )
    print(f"Watch progress live: {run_dir.relative_to(sweep.REPO_ROOT)}/progress/<scenario>.progress.log")
    sweep.run_sweep(plan)
    log("FULL41 SWEEP DONE; generating consolidated report...")
    report = run_dir / "consolidated_report.md"
    sweep.run_report(
        sweep.python_command(
            "-m",
            "tests.ai.questioning.tools.gen_report",
            str(run_dir / "transcripts"),
            str(report),
            f"Questioning Gate Eval — {run_id}",
        ),
        worker_env,
        log_dir / "sweep.log",
    )
    log(f"FULL41 COMPLETE -> {report.relative_to(sweep.REPO_ROOT)}")
    reason = sweep.stop_reason(plan)
    if reason:
        log(reason.strip())
        print("The sweep stopped early; the report covers only the scenarios that finished.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
