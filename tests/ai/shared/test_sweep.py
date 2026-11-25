"""Tests for the eval sweep machinery (tests/ai/shared/sweep.py) behind run_all.py and run_full41.py.

What is tested: credentials are frozen into static variables with AWS_PROFILE removed; a run whose token
would expire first does not start; scenario choice gives full/subset and rejects unknown names; the sweep
runs every worker, records each exit code, and starts nothing once the stop marker exists.
Offline: no AWS. The workers are tiny Python commands run in a temporary folder.
"""

import datetime
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest

from tests.ai.shared import sweep

NOW = datetime.datetime(2026, 11, 18, 12, 0, 0, tzinfo=datetime.UTC)
CREDS = {
    "AccessKeyId": "AKIA",
    "SecretAccessKey": "secret",
    "SessionToken": "token",
    "Expiration": "2026-11-18T15:00:00Z",
}


def test_seconds_left_reads_the_expiry_and_reports_none_without_one():
    assert sweep.seconds_left(CREDS, now=NOW) == 3 * 3600
    assert sweep.seconds_left({"AccessKeyId": "AKIA"}, now=NOW) == sweep.NO_EXPIRY


def test_a_token_that_expires_during_the_run_stops_it_from_starting():
    with pytest.raises(sweep.SweepError, match="only 59 min left; the run needs ~180 min"):
        sweep.check_token_life(59 * 60, 10800, "genai")
    assert sweep.check_token_life(3 * 3600, 10800, "genai") == "Token OK: 180 min left (need 180)."
    assert "no expiry" in sweep.check_token_life(sweep.NO_EXPIRY, 10800, "genai")


def test_frozen_environment_has_static_credentials_and_no_profile():
    env = sweep.frozen_environment({"AWS_PROFILE": "genai", "KEEP": "1"}, CREDS)
    assert "AWS_PROFILE" not in env and env["KEEP"] == "1"
    assert (env["AWS_ACCESS_KEY_ID"], env["AWS_SECRET_ACCESS_KEY"], env["AWS_SESSION_TOKEN"]) == (
        "AKIA",
        "secret",
        "token",
    )


def test_freeze_for_run_needs_a_profile():
    with pytest.raises(sweep.SweepError, match="set AWS_PROFILE"):
        sweep.freeze_for_run({})


def test_export_credentials_reports_a_missing_cli_and_an_unresolved_profile(monkeypatch):
    monkeypatch.setattr(sweep.shutil, "which", lambda _name: None)
    with pytest.raises(sweep.SweepError, match="AWS CLI"):
        sweep.export_credentials("genai")
    monkeypatch.setattr(sweep.shutil, "which", lambda _name: "/usr/bin/aws")
    monkeypatch.setattr(sweep.subprocess, "run", lambda *a, **k: SimpleNamespace(returncode=255, stdout=""))
    with pytest.raises(sweep.SweepError, match="could not resolve credentials for profile 'genai'"):
        sweep.export_credentials("genai")
    monkeypatch.setattr(
        sweep.subprocess, "run", lambda *a, **k: SimpleNamespace(returncode=0, stdout=json.dumps(CREDS))
    )
    assert sweep.export_credentials("genai") == CREDS


def test_choose_scenarios_gives_full_or_subset_and_rejects_unknown_names():
    assert sweep.choose_scenarios([], ["a", "b"]) == ("full", ["a", "b"])
    assert sweep.choose_scenarios(["b"], ["a", "b"]) == ("subset", ["b"])
    with pytest.raises(sweep.SweepError, match="unknown scenario 'c'"):
        sweep.choose_scenarios(["c"], ["a", "b"])


def _plan(tmp_path, scenarios, script, concurrency=1):
    events = []
    plan = sweep.SweepPlan(
        run_id="run",
        run_dir=tmp_path / "run",
        log_dir=tmp_path / "logs",
        scenarios=scenarios,
        concurrency=concurrency,
        worker_env=dict(sweep.base_environment()),
        on_event=events.append,
        worker_command=lambda name: [sys.executable, "-c", script, name],
    )
    return plan, events


def test_the_sweep_runs_every_worker_and_records_each_exit_code(tmp_path):
    script = "import sys; print('ran', sys.argv[1]); sys.exit(3 if sys.argv[1] == 'b' else 0)"
    plan, events = _plan(tmp_path, ["a", "b", "c"], script, concurrency=2)
    assert sweep.run_sweep(plan) == {"a": 0, "b": 3, "c": 0}
    assert (plan.log_dir / "b.log").read_text(encoding="utf-8").strip() == "ran b"
    assert "  done: b (rc=3)" in events
    assert sweep.stop_reason(plan) is None


def test_no_scenario_starts_once_a_worker_writes_the_stop_marker(tmp_path):
    script = (
        "import os, sys, pathlib\n"
        "from tests.ai.shared.eval_retry import write_stop_marker\n"
        "if sys.argv[1] == 'a': write_stop_marker('RUN FAILED: retries ran out')\n"
    )
    plan, _events = _plan(tmp_path, ["a", "b", "c"], script, concurrency=1)
    assert sweep.run_sweep(plan) == {"a": 0, "b": None, "c": None}
    assert sweep.stop_reason(plan) == "RUN FAILED: retries ran out\n"


def test_run_meta_is_written_into_the_run_folder(tmp_path):
    plan, _events = _plan(tmp_path, ["a"], "")
    path = sweep.write_run_meta(plan, {"run_id": "run", "n": 5})
    assert json.loads(path.read_text(encoding="utf-8")) == {"run_id": "run", "n": 5}


def test_the_drivers_start_and_reject_an_unknown_scenario_without_touching_aws():
    for module in ("tests.ai.analysis.tools.run_all", "tests.ai.questioning.tools.run_full41"):
        result = subprocess.run(
            [sys.executable, "-m", module, "no-such-scenario"],
            capture_output=True,
            text=True,
            cwd=sweep.REPO_ROOT,
            env=sweep.base_environment(),
            check=False,
        )
        assert result.returncode == 2, result.stderr
        assert "unknown scenario 'no-such-scenario'" in result.stderr
