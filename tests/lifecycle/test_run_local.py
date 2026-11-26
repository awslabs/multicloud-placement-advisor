"""scripts/run_local.py: loopback-only servers, the local environment, installs and clean shutdown.

No server, pip or npm ever runs: process starting, health waiting and setup commands are injected.
"""

from __future__ import annotations

import subprocess
import sys

import pytest
from conftest import _load, lifecycle

run_local = _load("run_local")


def _opts(**overrides):
    values = {"region": "us-east-1", "profile": "", "backend_port": 8000, "frontend_port": 5173, "install": False}
    values.update(overrides)
    return run_local.LocalOptions(**values)


class FakeProcess:
    """Stands in for subprocess.Popen: alive until stopped (or until ``exits_after`` polls)."""

    def __init__(self, exits_after=None):
        self.polls, self.exits_after, self.stopped = 0, exits_after, False

    def poll(self):
        self.polls += 1
        if self.stopped or (self.exits_after is not None and self.polls > self.exits_after):
            return 0
        return None


@pytest.fixture
def started(monkeypatch):
    """Record started servers; make sleep raise Ctrl+C so serve() returns; record stops."""
    calls, stops = [], []

    def starter(argv, cwd, env):
        calls.append((list(argv), cwd, env))
        return FakeProcess()

    def interrupt(_seconds):
        raise KeyboardInterrupt

    monkeypatch.setattr(run_local.time, "sleep", interrupt)
    monkeypatch.setattr(run_local, "stop_process", lambda p: stops.append(p))
    return calls, stops, starter


def test_a_model_outside_the_supported_families_is_rejected():
    with pytest.raises(lifecycle.LifecycleError, match="--model must be a Claude Sonnet, Claude Opus or GPT model id"):
        run_local.parse_args(["--model", "anthropic.claude-instant-v1"])


def test_model_flag_sets_the_models_regional_profile():
    opts = run_local.parse_args(["--region", "ap-southeast-2", "--model", "anthropic.claude-opus-4-8"])
    assert run_local.backend_env(opts)["BEDROCK_MODEL_ID"] == "au.anthropic.claude-opus-4-8"


def test_unsupported_region_is_rejected():
    with pytest.raises(lifecycle.LifecycleError, match="unsupported region 'us-west-2'"):
        run_local.parse_args(["--region", "us-west-2"])


def test_both_servers_bind_loopback_only(started):
    calls, _, starter = started
    run_local.serve(_opts(), "npm", starter=starter, waiter=lambda url, p: None)
    backend, frontend = calls[0][0], calls[1][0]
    assert backend[backend.index("--host") + 1] == "127.0.0.1"
    assert frontend[frontend.index("--host") + 1] == "127.0.0.1"
    assert "--strictPort" in frontend
    assert backend[:4] == [sys.executable, "-m", "uvicorn", "app.main:app"]
    assert calls[0][1] == run_local.BACKEND_DIR and calls[1][1] == run_local.FRONTEND_DIR


def test_backend_environment_is_local(monkeypatch):
    for leaked in ("JOBS_TABLE", "CONFIG_BUCKET", "AWS_LAMBDA_FUNCTION_NAME"):
        monkeypatch.setenv(leaked, "from-my-shell")
    env = run_local.backend_env(_opts(region="eu-west-1", profile="dev", frontend_port=5174))
    assert env["CORS_ORIGINS"] == "http://localhost:5174,http://127.0.0.1:5174"
    assert env["AWS_REGION"] == "eu-west-1" and env["BEDROCK_MODEL_ID"] == "eu.anthropic.claude-sonnet-4-6"
    assert env["AWS_PROFILE"] == "dev" and env["AUTH_ENABLED"] == "false"
    assert not {"JOBS_TABLE", "CONFIG_BUCKET", "AWS_LAMBDA_FUNCTION_NAME"} & set(env)


def test_frontend_points_at_the_local_api_without_cognito(monkeypatch):
    monkeypatch.setenv("VITE_COGNITO_CLIENT_ID", "from-my-shell")
    env = run_local.frontend_env(_opts(backend_port=8001))
    assert env["VITE_API_URL"] == "http://127.0.0.1:8001"
    assert "VITE_COGNITO_CLIENT_ID" not in env


def test_web_interface_starts_only_after_the_api_is_healthy(started):
    calls, stops, starter = started
    order = []
    run_local.serve(
        _opts(),
        "npm",
        starter=lambda a, c, e: (order.append("start"), starter(a, c, e))[1],
        waiter=lambda url, p: order.append(("health", url)),
    )
    assert order == ["start", ("health", "http://127.0.0.1:8000/api/v1/health"), "start"]
    assert len(stops) == 2  # both stopped on Ctrl+C, web interface first


def test_api_failing_to_start_stops_it_and_never_starts_the_web_interface(started):
    calls, stops, starter = started

    def unhealthy(url, process):
        raise lifecycle.LifecycleError("the API stopped while starting; see its output above")

    with pytest.raises(lifecycle.LifecycleError, match="the API stopped while starting"):
        run_local.serve(_opts(), "npm", starter=starter, waiter=unhealthy)
    assert len(calls) == 1 and len(stops) == 1


def test_wait_until_healthy_fails_fast_when_the_server_exits():
    with pytest.raises(lifecycle.LifecycleError, match="stopped while starting"):
        run_local.wait_until_healthy("http://127.0.0.1:9/api/v1/health", FakeProcess(exits_after=0), timeout=5)


def test_missing_python_dependencies_outside_a_venv_explain_how_to_make_one(monkeypatch):
    monkeypatch.setattr(run_local, "python_dependencies_missing", lambda: ["uvicorn"])
    monkeypatch.setattr(run_local, "in_virtual_environment", lambda: False)
    with pytest.raises(lifecycle.LifecycleError, match="use a virtual environment: .*venv"):
        run_local.install_dependencies(_opts(), "npm", runner=lambda argv, cwd: 0)


def test_install_runs_pip_dev_requirements_and_npm_ci(monkeypatch):
    monkeypatch.setattr(run_local, "python_dependencies_missing", lambda: [])
    monkeypatch.setattr(run_local, "in_virtual_environment", lambda: True)
    ran = []
    run_local.install_dependencies(_opts(install=True), "npm", runner=lambda argv, cwd: ran.append((argv, cwd)) or 0)
    assert ran[0][0][:4] == [sys.executable, "-m", "pip", "install"]
    assert ran[0][0][-1].endswith("requirements-dev.txt")
    assert ran[1] == (["npm", "ci"], run_local.FRONTEND_DIR)


def test_nothing_is_installed_when_everything_is_present(monkeypatch, tmp_path):
    monkeypatch.setattr(run_local, "python_dependencies_missing", lambda: [])
    (tmp_path / "node_modules").mkdir()
    monkeypatch.setattr(run_local, "FRONTEND_DIR", tmp_path)
    ran = []
    run_local.install_dependencies(_opts(), "npm", runner=lambda argv, cwd: ran.append(argv) or 0)
    assert ran == []


def test_start_process_uses_a_new_process_group_on_every_os(monkeypatch):
    seen = {}
    monkeypatch.setattr(subprocess, "Popen", lambda argv, **kw: seen.update(kw) or "proc")
    for windows in (False, True):
        seen.clear()
        monkeypatch.setattr(run_local, "IS_WINDOWS", windows)
        if windows:
            monkeypatch.setattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200, raising=False)
        run_local.start_process(["x"], run_local.APP_DIR, {})
        assert ("creationflags" in seen) if windows else seen.get("start_new_session") is True


def test_stop_handlers_turn_termination_into_a_clean_stop(monkeypatch):
    installed = {}
    monkeypatch.setattr(run_local.signal, "signal", lambda sig, handler: installed.__setitem__(sig, handler))
    run_local.install_stop_handlers()
    assert installed[run_local.signal.SIGINT] is run_local.signal.default_int_handler
    assert installed[run_local.signal.SIGTERM] is run_local._raise_interrupt
    with pytest.raises(KeyboardInterrupt):
        run_local._raise_interrupt(15, None)


# ---- Pango, the audit PDF renderer's system dependency ---------------------------------------------


def test_the_pdf_renderer_packages_are_python_dependencies(monkeypatch):
    assert {"weasyprint", "jinja2"} <= set(run_local.PYTHON_MODULES)
    monkeypatch.setattr(run_local.importlib.util, "find_spec", lambda m: None if m == "weasyprint" else object())
    assert run_local.python_dependencies_missing() == ["weasyprint"]


def test_macos_points_the_api_at_homebrew_libraries(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", True)
    monkeypatch.setattr(run_local, "HOMEBREW_LIB_DIRS", ("/", "/no/such/dir"))
    assert run_local.library_path_env({}) == {"DYLD_FALLBACK_LIBRARY_PATH": "/"}
    assert run_local.library_path_env({"DYLD_FALLBACK_LIBRARY_PATH": "/x"}) == {"DYLD_FALLBACK_LIBRARY_PATH": "/x:/"}
    assert run_local.library_path_env({"DYLD_FALLBACK_LIBRARY_PATH": "/"}) == {}
    monkeypatch.delenv("DYLD_FALLBACK_LIBRARY_PATH", raising=False)
    assert run_local.backend_env(_opts())["DYLD_FALLBACK_LIBRARY_PATH"] == "/"


def test_other_systems_leave_the_library_path_alone(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", False)
    assert run_local.library_path_env({}) == {}


def test_pango_present_installs_nothing(monkeypatch):
    ran = []
    run_local.ensure_pango(_opts(), runner=lambda argv, cwd: ran.append(argv) or 0, available=lambda env: True)
    assert ran == []


def test_pango_missing_on_macos_is_installed_with_homebrew(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", True)
    monkeypatch.setattr(run_local.shutil, "which", lambda name: "/opt/homebrew/bin/brew" if name == "brew" else None)
    checks, ran = iter([False, True]), []
    run_local.ensure_pango(_opts(), runner=lambda argv, cwd: ran.append(argv) or 0, available=lambda env: next(checks))
    assert ran == [["/opt/homebrew/bin/brew", "install", "pango"]]


def test_pango_still_unloadable_after_install_fails_clearly(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", True)
    monkeypatch.setattr(run_local.shutil, "which", lambda name: "/opt/homebrew/bin/brew")
    with pytest.raises(lifecycle.LifecycleError, match="still cannot load"):
        run_local.ensure_pango(_opts(), runner=lambda argv, cwd: 0, available=lambda env: False)


def test_a_failed_brew_install_stops_the_run(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", True)
    monkeypatch.setattr(run_local.shutil, "which", lambda name: "/opt/homebrew/bin/brew")
    with pytest.raises(lifecycle.LifecycleError, match="brew install pango failed"):
        run_local.ensure_pango(_opts(), runner=lambda argv, cwd: 1, available=lambda env: False)


@pytest.mark.parametrize("platform,hint", [("linux", "apt install libpango"), ("win32", "GTK 3 runtime")])
def test_pango_missing_elsewhere_stops_with_the_install_command(monkeypatch, platform, hint):
    monkeypatch.setattr(run_local, "IS_MACOS", False)
    monkeypatch.setattr(run_local.sys, "platform", platform)
    ran = []
    with pytest.raises(lifecycle.LifecycleError, match=f"Pango is required.*{hint}"):
        run_local.ensure_pango(_opts(), runner=lambda argv, cwd: ran.append(argv) or 0, available=lambda env: False)
    assert ran == []


def test_macos_without_homebrew_stops_with_the_install_command(monkeypatch):
    monkeypatch.setattr(run_local, "IS_MACOS", True)
    monkeypatch.setattr(run_local.shutil, "which", lambda name: None)
    monkeypatch.setattr(run_local.sys, "platform", "darwin")
    with pytest.raises(lifecycle.LifecycleError, match="brew install pango"):
        run_local.ensure_pango(_opts(), runner=lambda argv, cwd: 0, available=lambda env: False)


def test_the_renderer_check_runs_in_the_api_environment(monkeypatch):
    seen = {}
    monkeypatch.setattr(
        run_local.subprocess,
        "run",
        # nosemgrep: dangerous-subprocess-use-audit - test stub; nothing runs
        lambda argv, **kw: seen.update(argv=argv, env=kw["env"]) or subprocess.CompletedProcess(argv, 0),
    )
    assert run_local.pdf_renderer_available({"A": "1"}) is True
    assert seen["argv"][1:] == ["-c", "import weasyprint"] and seen["env"] == {"A": "1"}


def test_main_checks_pango_after_installing_the_packages(monkeypatch):
    order = []
    monkeypatch.setattr(run_local, "check_python", lambda: None)
    monkeypatch.setattr(run_local, "find_executable", lambda name: name)
    monkeypatch.setattr(run_local, "check_node", lambda node: None)
    monkeypatch.setattr(run_local, "install_dependencies", lambda opts, npm: order.append("packages"))
    monkeypatch.setattr(run_local, "ensure_pango", lambda opts: order.append("pango"))
    monkeypatch.setattr(run_local, "install_stop_handlers", lambda: None)
    monkeypatch.setattr(run_local, "serve", lambda opts, npm: order.append("serve"))
    assert run_local.main([]) == 0
    assert order == ["packages", "pango", "serve"]


def test_python_older_than_3_13_is_refused(monkeypatch):
    """An interpreter older than the Lambda's 3.13 stops the run with the version it found."""
    monkeypatch.setattr(run_local.sys, "version_info", (3, 12, 9))
    with pytest.raises(lifecycle.LifecycleError, match="Python 3.13 or newer is required"):
        run_local.check_python()


def test_python_3_13_is_accepted(monkeypatch):
    """Python 3.13 passes the check."""
    monkeypatch.setattr(run_local.sys, "version_info", (3, 13, 0))
    run_local.check_python()
