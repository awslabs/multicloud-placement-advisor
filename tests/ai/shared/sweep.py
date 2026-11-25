"""Run an AI eval sweep: the shared machinery behind the analysis and questioning drivers.

The drivers (``tests/ai/analysis/tools/run_all.py``, ``tests/ai/questioning/tools/run_full41.py``) are thin
command lines over this module. It works the same on macOS, Linux and Windows: it uses only the Python
standard library, the AWS CLI and the current Python interpreter.

What a sweep does, in order:

1. **Freeze the credentials once.** ``aws configure export-credentials`` resolves the profile's credentials
   one time; the run then gives every worker those values as static environment variables, with
   ``AWS_PROFILE`` removed, so no worker re-invokes the profile's ``credential_process``. Under concurrency
   that helper intermittently returns a 401 even when the credential is valid. The user still authenticates;
   this only snapshots a credential that is already valid.
2. **Refuse to start a run that would outlive its token.** Re-authenticating is the user's step, so a run
   whose credentials expire before ``required_seconds`` does not start.
3. **Run one pytest worker per scenario**, ``concurrency`` at a time, each writing its output to its own log.
   All workers share one run id, so they write into one run folder.
4. **Stop early when a worker says so.** A worker that must halt the sweep writes the stop marker
   (``EVAL_STOP_FILE``, ``eval_retry.write_stop_marker``); no further scenario starts once it exists.
"""

from __future__ import annotations

import datetime
import json
import os
import shutil
import subprocess
import sys
import threading
from collections.abc import Callable, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from tests.ai.shared.eval_retry import STOP_FILE_ENV

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_REGION = "us-east-1"
DEFAULT_GATE_MODEL = "us.anthropic.claude-sonnet-4-6"
DEFAULT_REQUIRED_SECONDS = 10800
NO_EXPIRY = -1


class SweepError(RuntimeError):
    """A sweep cannot start; the message says why and what the user should do."""


# ── Credentials ─────────────────────────────────────────────────────────────


def export_credentials(profile: str) -> dict[str, str]:
    """The profile's credentials in AWS ``process`` format (``AccessKeyId``, ``SecretAccessKey``, ...).

    Raises:
        SweepError: the AWS CLI is missing or the profile's credentials could not be resolved.
    """
    aws = shutil.which("aws")
    if aws is None:
        raise SweepError("the AWS CLI (aws) is not on PATH; install it, then retry.")
    result = subprocess.run(
        [aws, "configure", "export-credentials", "--profile", profile, "--format", "process"],
        capture_output=True,
        text=True,
        check=False,
    )
    try:
        creds = json.loads(result.stdout or "{}")
    except json.JSONDecodeError:
        creds = {}
    if result.returncode != 0 or "AccessKeyId" not in creds:
        raise SweepError(
            f"could not resolve credentials for profile '{profile}'. "
            "Check the profile exists and your session is authenticated, then retry."
        )
    return creds


def seconds_left(creds: dict[str, str], now: datetime.datetime | None = None) -> int:
    """Seconds until the credentials expire, or NO_EXPIRY (-1) when they report no expiry."""
    expiry = creds.get("Expiration")
    if not expiry:
        return NO_EXPIRY
    expires = datetime.datetime.fromisoformat(expiry.replace("Z", "+00:00"))
    return int((expires - (now or datetime.datetime.now(datetime.UTC))).total_seconds())


def frozen_environment(base: dict[str, str], creds: dict[str, str]) -> dict[str, str]:
    """``base`` with the credentials as static variables and ``AWS_PROFILE`` removed."""
    env = {k: v for k, v in base.items() if k != "AWS_PROFILE"}
    env["AWS_ACCESS_KEY_ID"] = creds["AccessKeyId"]
    env["AWS_SECRET_ACCESS_KEY"] = creds["SecretAccessKey"]
    env["AWS_SESSION_TOKEN"] = creds.get("SessionToken", "")
    return env


def freeze_for_run(environ: dict[str, str]) -> tuple:
    """Resolve ``AWS_PROFILE``'s credentials once, check they outlive the run, and freeze them.

    Reads ``AWS_PROFILE`` (required) and ``REQUIRED_SECONDS`` (default 10800) from ``environ``.

    Returns:
        (worker environment, seconds left or NO_EXPIRY, the "Token OK" line)

    Raises:
        SweepError: no profile, unresolvable credentials, or a token that would expire during the run.
    """
    profile = environ.get("AWS_PROFILE", "").strip()
    if not profile:
        raise SweepError("set AWS_PROFILE to your AWS profile (no default).")
    required = int(environ.get("REQUIRED_SECONDS") or DEFAULT_REQUIRED_SECONDS)
    creds = export_credentials(profile)
    remaining = seconds_left(creds)
    message = check_token_life(remaining, required, profile)
    return frozen_environment(environ, creds), remaining, message


def check_token_life(remaining: int, required: int, profile: str) -> str:
    """The "Token OK" line, or SweepError when the token would expire during the run."""
    if remaining == NO_EXPIRY:
        return f"Token OK: no expiry reported by profile '{profile}'."
    if remaining < required:
        raise SweepError(
            f"credentials have only {remaining // 60} min left; the run needs ~{required // 60} min.\n"
            f"       Refresh your session (profile '{profile}') BEFORE starting, then re-run."
        )
    return f"Token OK: {remaining // 60} min left (need {required // 60})."


# ── Scenarios and run metadata ──────────────────────────────────────────────


def choose_scenarios(requested: Sequence[str], available: Sequence[str]) -> tuple:
    """(scope, scenarios): ``subset`` and the requested names when any are given, else ``full`` and all.

    Raises:
        SweepError: a requested name is not an available scenario.
    """
    if not requested:
        return "full", list(available)
    unknown = [name for name in requested if name not in available]
    if unknown:
        raise SweepError(f"unknown scenario '{unknown[0]}'")
    return "subset", list(requested)


def git_commit() -> str:
    """The short commit the run is testing ('' when git is unavailable)."""
    git = shutil.which("git")
    if git is None:
        return ""
    result = subprocess.run(
        [git, "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=REPO_ROOT, check=False
    )
    return result.stdout.strip()


# ── The sweep ──────────────────────────────────────────────────────────────


@dataclass
class SweepPlan:
    """Everything one sweep needs; the drivers fill it from their command line and environment.

    ``worker_command`` turns a scenario name into the pytest command line for it. ``worker_env`` holds the
    per-pipeline defaults the workers get (gate model, judge models, retries), already merged with the
    frozen credentials. ``on_event`` receives progress lines (default: print).
    """

    run_id: str
    run_dir: Path
    log_dir: Path
    scenarios: list[str]
    concurrency: int
    worker_command: Callable[[str], list[str]]
    worker_env: dict[str, str]
    on_event: Callable[[str], None] = field(default=print)

    @property
    def stop_file(self) -> Path:
        """Where a worker writes why the sweep must stop (tests/ai/shared/eval_retry.py)."""
        return self.run_dir / "STOP"


def write_run_meta(plan: SweepPlan, meta: dict[str, object]) -> Path:
    """Write ``run_meta.json`` (what the run was) into the run folder and return its path."""
    plan.run_dir.mkdir(parents=True, exist_ok=True)
    path = plan.run_dir / "run_meta.json"
    path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return path


def _run_worker(plan: SweepPlan, scenario: str, lock: threading.Lock) -> int | None:
    """Run one scenario's pytest worker; None when the stop marker meant it never started."""
    if plan.stop_file.exists():
        return None
    with lock:
        plan.on_event(f"  start: {scenario}")
    log_path = plan.log_dir / f"{scenario}.log"
    with log_path.open("w", encoding="utf-8") as log:
        rc = subprocess.run(
            plan.worker_command(scenario),
            stdout=log,
            stderr=subprocess.STDOUT,
            env=plan.worker_env,
            cwd=REPO_ROOT,
            check=False,
        ).returncode
    with lock:
        plan.on_event(f"  done: {scenario} (rc={rc})")
    return rc


def run_sweep(plan: SweepPlan) -> dict[str, int | None]:
    """Run every scenario's worker, ``plan.concurrency`` at a time; returns each scenario's exit code.

    A failing scenario does not stop the sweep. Once the stop marker exists, no further scenario starts
    (its exit code is None); scenarios already running finish.
    """
    plan.log_dir.mkdir(parents=True, exist_ok=True)
    plan.worker_env[STOP_FILE_ENV] = str(plan.stop_file)
    lock = threading.Lock()
    with ThreadPoolExecutor(max_workers=max(1, plan.concurrency)) as pool:
        futures = {name: pool.submit(_run_worker, plan, name, lock) for name in plan.scenarios}
    return {name: future.result() for name, future in futures.items()}


def stop_reason(plan: SweepPlan) -> str | None:
    """The stop marker's text when a worker stopped the sweep, else None."""
    return plan.stop_file.read_text(encoding="utf-8") if plan.stop_file.exists() else None


def run_report(command: list[str], env: dict[str, str], log: Path | None = None) -> int:
    """Generate the consolidated report in a child process with the run's environment; returns its exit code.

    The report reads the run's settings (gate model, judges, N) from the environment, as the workers did.
    """
    if log is None:
        return subprocess.run(command, env=env, cwd=REPO_ROOT, check=False).returncode
    with log.open("a", encoding="utf-8") as out:
        return subprocess.run(
            command, env=env, cwd=REPO_ROOT, stdout=out, stderr=subprocess.STDOUT, check=False
        ).returncode


def python_command(*args: str) -> list[str]:
    """A command line that runs the current Python interpreter (``python3`` is not on every platform)."""
    return [sys.executable, *args]


def base_environment() -> dict[str, str]:
    """The current environment with the repository on PYTHONPATH (repo root, src, app/backend)."""
    env = dict(os.environ)
    paths = [str(REPO_ROOT), str(REPO_ROOT / "src"), str(REPO_ROOT / "app" / "backend")]
    if env.get("PYTHONPATH"):
        paths.append(env["PYTHONPATH"])
    env["PYTHONPATH"] = os.pathsep.join(paths)
    return env
