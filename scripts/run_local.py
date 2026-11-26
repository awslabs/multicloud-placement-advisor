#!/usr/bin/env python3
"""Run the Multicloud Placement Advisor on this machine: API and web interface (Windows, macOS, Linux).

Starts the backend API on http://127.0.0.1:8000 and the web interface on http://127.0.0.1:5173 (the default
ports), both bound to loopback only, and stops both on Ctrl+C. The counterpart of `deploy.py` (an AWS account):

    python scripts/run_local.py                      # macOS / Linux: python3 scripts/run_local.py
    python scripts/run_local.py --profile my-profile --region eu-west-1

What is different from a deployed stack: there is no login (Cognito is off), analysis runs in the API
process (no DynamoDB job table), the configuration is read from data/ and cannot be saved from the
Config page (no config bucket), and nothing is created in AWS. Analysis still calls Amazon Bedrock with
your AWS credentials, so the profile needs access to the model's inference profile in the region (--model,
default anthropic.claude-sonnet-4-6).

Dependencies it checks before starting: Python 3.13+, Node.js 20+ and npm; the Python and npm packages
(installed into the virtual environment and node_modules when missing, or with --install); and Pango, the
system library the audit PDF renderer (WeasyPrint) uses (installed with Homebrew on macOS when missing; on
Linux and Windows the run stops with the install command).
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mpa_lifecycle import (  # noqa: E402  (the sibling module is imported after the path is set)
    DEFAULT_MODEL,
    REGIONS,
    SUPPORTED_REGIONS,
    LifecycleError,
    find_executable,
    inference_profile,
    model_tested_note,
    run_main,
    validate_model,
)

APP_DIR = (
    Path(__file__).resolve().parents[1] / "app"
)  # the application this script deploys or runs (scripts/ sits beside app/)
BACKEND_DIR = APP_DIR / "backend"
FRONTEND_DIR = APP_DIR / "frontend"
LOOPBACK = "127.0.0.1"
HEALTH_TIMEOUT_SECONDS = 60
IS_WINDOWS = os.name == "nt"
IS_MACOS = sys.platform == "darwin"
# The API's Python packages that must import before it starts (the audit PDF renderer included).
PYTHON_MODULES = ("fastapi", "uvicorn", "boto3", "pydantic_settings", "weasyprint", "jinja2")
# The PDF renderer's system dependency is Pango (with HarfBuzz, fontconfig and GLib, which it pulls in).
# Homebrew installs it in these library directories, which the macOS loader does not search by default.
HOMEBREW_LIB_DIRS = ("/opt/homebrew/lib", "/usr/local/lib")
PANGO_INSTALL_HINT = {
    "darwin": "brew install pango",
    "linux": "install Pango with your package manager, e.g. sudo apt install libpango-1.0-0 libpangoft2-1.0-0 "
    "libharfbuzz-subset0 (Debian/Ubuntu) or sudo dnf install pango (Fedora/Amazon Linux)",
    "win32": "install the GTK 3 runtime (see https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)",
}
# Cleared so nothing in the caller's shell points the local run at AWS resources or turns the login on.
CLEARED_BACKEND_VARS = ("JOBS_TABLE", "CONFIG_BUCKET", "AWS_LAMBDA_FUNCTION_NAME", "BEDROCK_GUARDRAIL_ID")
CLEARED_FRONTEND_VARS = ("VITE_COGNITO_CLIENT_ID", "VITE_COGNITO_ISSUER", "VITE_COGNITO_DOMAIN")


@dataclass
class LocalOptions:
    """Parsed run_local flags."""

    region: str
    profile: str
    backend_port: int
    frontend_port: int
    install: bool
    model: str = DEFAULT_MODEL


def parse_args(argv: Sequence[str]) -> LocalOptions:
    """Parse flags; the region must be one of the deployable regions (it picks the Bedrock profile)."""
    parser = argparse.ArgumentParser(
        prog="run_local.py", description="Run the API and web interface locally (loopback only)."
    )
    parser.add_argument("--region", default="us-east-1", help=f"Bedrock region: {', '.join(SUPPORTED_REGIONS)}")
    parser.add_argument("--profile", default=os.environ.get("AWS_PROFILE", ""), help="AWS profile for Bedrock")
    parser.add_argument(
        "--model", default=DEFAULT_MODEL, help="Bedrock model: a Claude Sonnet, Claude Opus or GPT model id"
    )
    parser.add_argument("--backend-port", type=int, default=8000)
    parser.add_argument("--frontend-port", type=int, default=5173)
    parser.add_argument(
        "--install", action="store_true", help="install/refresh Python and npm dependencies before starting"
    )
    args = parser.parse_args(list(argv))
    if args.region not in REGIONS:
        raise LifecycleError(f"unsupported region '{args.region}'; supported regions: {', '.join(SUPPORTED_REGIONS)}")
    model = validate_model(args.model)
    return LocalOptions(args.region, args.profile, args.backend_port, args.frontend_port, args.install, model)


def check_python() -> None:
    """Require Python 3.13 or newer, the version the deployed Lambda runs."""
    # The check runs on whatever interpreter started the script, so it is not dead code under the 3.13 target.
    if sys.version_info < (3, 13):  # noqa: UP036
        raise LifecycleError(f"Python 3.13 or newer is required; found {sys.version.split()[0]}")


def check_node(node: str) -> None:
    """Require Node.js 20 or newer, which the web interface's dev server needs."""
    result = subprocess.run(
        [node, "-p", "process.versions.node.split('.')[0]"], capture_output=True, text=True, check=False
    )
    major = result.stdout.strip()
    if result.returncode != 0 or not major.isdigit():
        raise LifecycleError("unable to determine the Node.js version")
    if int(major) < 20:
        raise LifecycleError(f"Node.js 20 or newer is required; found v{major}")


def python_dependencies_missing() -> list[str]:
    """Return the backend modules (PYTHON_MODULES) that are not importable in this Python."""
    return [m for m in PYTHON_MODULES if importlib.util.find_spec(m) is None]


def in_virtual_environment() -> bool:
    """Return True inside a virtual environment (installing into a system Python is often blocked, see PEP 668)."""
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def venv_hint() -> str:
    """Return the commands to create and activate a virtual environment on this OS."""
    if IS_WINDOWS:
        return "py -m venv .venv  then  .venv\\Scripts\\activate  then  python scripts\\run_local.py --install"
    return "python3 -m venv .venv  then  source .venv/bin/activate  then  python scripts/run_local.py --install"


Runner = Callable[[Sequence[str], Path], int]


def run_blocking(argv: Sequence[str], cwd: Path) -> int:
    """Run a setup command to completion in ``cwd`` (output streams to the terminal)."""
    return subprocess.run(list(argv), cwd=str(cwd), check=False).returncode


def install_dependencies(opts: LocalOptions, npm: str, runner: Runner = run_blocking) -> None:
    """Install Python (dev) and npm dependencies when asked or when they are missing."""
    missing = python_dependencies_missing()
    if opts.install or missing:
        if not in_virtual_environment():
            raise LifecycleError(
                f"Python dependencies {missing or ''} need installing; use a virtual environment: " f"{venv_hint()}"
            )
        print("Installing Python dependencies...")
        if (
            runner(
                [sys.executable, "-m", "pip", "install", "-r", str(BACKEND_DIR / "requirements-dev.txt")], BACKEND_DIR
            )
            != 0
        ):
            raise LifecycleError("pip could not install the Python dependencies")
    if opts.install or not (FRONTEND_DIR / "node_modules").is_dir():
        print("Installing frontend dependencies (npm ci)...")
        if runner([npm, "ci"], FRONTEND_DIR) != 0:
            raise LifecycleError("npm ci failed")


def library_path_env(environ: dict[str, str]) -> dict[str, str]:
    """Return, on macOS, the library search path that lets the PDF renderer find Homebrew's Pango; elsewhere {}.

    Appends the Homebrew library directories that exist to any DYLD_FALLBACK_LIBRARY_PATH already set.
    """
    if not IS_MACOS:
        return {}
    current = [d for d in environ.get("DYLD_FALLBACK_LIBRARY_PATH", "").split(":") if d]
    extra = [d for d in HOMEBREW_LIB_DIRS if Path(d).is_dir() and d not in current]
    return {"DYLD_FALLBACK_LIBRARY_PATH": ":".join(current + extra)} if extra else {}


def pdf_renderer_available(env: dict[str, str]) -> bool:
    """Return whether the PDF renderer loads in the API's environment: WeasyPrint imports only when Pango does."""
    result = subprocess.run([sys.executable, "-c", "import weasyprint"], env=env, capture_output=True, check=False)
    return result.returncode == 0


def pango_install_hint() -> str:
    """Return how to install Pango on this OS."""
    return PANGO_INSTALL_HINT.get(sys.platform, PANGO_INSTALL_HINT["linux"])


def ensure_pango(
    opts: LocalOptions,
    runner: Runner = run_blocking,
    available: Callable[[dict[str, str]], bool] = pdf_renderer_available,
) -> None:
    """Make sure the PDF renderer's system dependency, Pango, is installed.

    On macOS with Homebrew it is installed with ``brew install pango`` when it is missing; on Linux and
    Windows (which need administrator rights) the run stops with the command to use.
    """
    env = backend_env(opts)
    if available(env):
        return
    brew = shutil.which("brew") if IS_MACOS else None
    if brew is None:
        raise LifecycleError(
            f"Pango is required (the audit PDF renderer uses it) and was not found: "
            f"{pango_install_hint()}, then run this again"
        )
    print("Installing Pango for the audit PDF renderer (brew install pango)...")
    if runner([brew, "install", "pango"], APP_DIR) != 0:
        raise LifecycleError("brew install pango failed")
    if not available(backend_env(opts)):
        raise LifecycleError(
            "Pango is installed but the PDF renderer still cannot load it; check "
            "`brew --prefix` and DYLD_FALLBACK_LIBRARY_PATH"
        )


def backend_command(opts: LocalOptions) -> list[str]:
    """Return the API command: uvicorn on loopback, run from app/backend (main.py finds src/ at the repository root)."""
    return [sys.executable, "-m", "uvicorn", "app.main:app", "--host", LOOPBACK, "--port", str(opts.backend_port)]


def backend_env(opts: LocalOptions) -> dict[str, str]:
    """Return the API's environment: local CORS, the Bedrock region and model, auth off and no AWS resources."""
    env = {k: v for k, v in os.environ.items() if k not in CLEARED_BACKEND_VARS}
    web = (f"http://localhost:{opts.frontend_port}", f"http://{LOOPBACK}:{opts.frontend_port}")
    env.update(
        {
            "CORS_ORIGINS": ",".join(web),
            "AUTH_ENABLED": "false",
            "AWS_REGION": opts.region,
            "BEDROCK_MODEL_ID": inference_profile(opts.region, opts.model),
        }
    )
    env.update(library_path_env(env))
    if opts.profile:
        env["AWS_PROFILE"] = opts.profile
    return env


def frontend_command(opts: LocalOptions, npm: str) -> list[str]:
    """Return the Vite dev server command: loopback at a fixed port (it fails rather than move to another port)."""
    return [npm, "run", "dev", "--", "--host", LOOPBACK, "--port", str(opts.frontend_port), "--strictPort"]


def frontend_env(opts: LocalOptions) -> dict[str, str]:
    """Return the web interface's environment: the local API, and no Cognito (login is off locally)."""
    env = {k: v for k, v in os.environ.items() if k not in CLEARED_FRONTEND_VARS}
    env["VITE_API_URL"] = f"http://{LOOPBACK}:{opts.backend_port}"
    return env


Starter = Callable[[Sequence[str], Path, dict[str, str]], subprocess.Popen]


def start_process(argv: Sequence[str], cwd: Path, env: dict[str, str]) -> subprocess.Popen:
    """Start a server in its own process group, so stopping it also stops its children (npm -> node)."""
    extra = (
        {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
        if IS_WINDOWS  # type: ignore[attr-defined]
        else {"start_new_session": True}
    )
    return subprocess.Popen(list(argv), cwd=str(cwd), env=env, **extra)


def stop_process(process: subprocess.Popen) -> None:
    """Stop a server and its process group: gracefully, then forcefully after 10 seconds."""
    if process.poll() is not None:
        return
    try:
        if IS_WINDOWS:
            process.send_signal(signal.CTRL_BREAK_EVENT)  # type: ignore[attr-defined]
        else:
            os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=10)
    except (subprocess.TimeoutExpired, ProcessLookupError, OSError):
        if IS_WINDOWS:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], check=False, capture_output=True)
        else:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


def wait_until_healthy(url: str, process: subprocess.Popen, timeout: float = HEALTH_TIMEOUT_SECONDS) -> None:
    """Poll the API health route until it answers 200, the server exits, or the timeout passes."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise LifecycleError("the API stopped while starting; see its output above")
        try:
            with urllib.request.urlopen(url, timeout=2) as response:  # noqa: S310 (fixed loopback URL)
                if response.status == 200:
                    return
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            pass
        time.sleep(0.5)
    raise LifecycleError(f"the API did not become healthy within {int(timeout)} seconds ({url})")


def print_ready(opts: LocalOptions) -> None:
    """Print where to go, and what is different locally."""
    print("=" * 60 + "\n Multicloud Placement Advisor running locally\n" + "=" * 60)
    print(f" Web interface:  http://{LOOPBACK}:{opts.frontend_port}")
    print(f" API:            http://{LOOPBACK}:{opts.backend_port}")
    print(
        f" Bedrock:        {inference_profile(opts.region, opts.model)} in {opts.region} ({model_tested_note(opts.model)})"
        f" (profile: {opts.profile or '<default credential chain>'})"
    )
    print(" Local mode:     no login; configuration read from data/ (Config page cannot save)")
    print(" Stop:           Ctrl+C")
    print("=" * 60, flush=True)


def _raise_interrupt(_signum, _frame) -> None:
    """Signal handler: turn the signal into KeyboardInterrupt, so ``serve`` stops both servers."""
    raise KeyboardInterrupt


def install_stop_handlers() -> None:
    """Make Ctrl+C, termination (kill / closing the terminal) and Ctrl+Break all stop both servers cleanly.

    SIGINT is reset explicitly because a process started in the background inherits it as ignored.
    """
    signal.signal(signal.SIGINT, signal.default_int_handler)
    for name in ("SIGTERM", "SIGBREAK", "SIGHUP"):  # SIGBREAK is Windows-only; SIGHUP is POSIX-only
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), _raise_interrupt)


def serve(
    opts: LocalOptions,
    npm: str,
    starter: Starter = start_process,
    waiter: Callable[[str, subprocess.Popen], None] = wait_until_healthy,
) -> None:
    """Start the API, wait until healthy, start the web interface, and keep both up until Ctrl+C."""
    processes: list[subprocess.Popen] = []
    try:
        processes.append(starter(backend_command(opts), BACKEND_DIR, backend_env(opts)))
        waiter(f"http://{LOOPBACK}:{opts.backend_port}/api/v1/health", processes[0])
        processes.append(starter(frontend_command(opts, npm), FRONTEND_DIR, frontend_env(opts)))
        print_ready(opts)
        while all(p.poll() is None for p in processes):
            time.sleep(0.5)
        raise LifecycleError("a server stopped unexpectedly; see its output above")
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        for process in reversed(processes):
            stop_process(process)


def main(argv: list[str]) -> int:
    """Check prerequisites, install what is missing, then run both servers until Ctrl+C."""
    opts = parse_args(argv)
    check_python()
    npm = find_executable("npm")
    check_node(find_executable("node"))
    install_dependencies(opts, npm)
    ensure_pango(opts)
    install_stop_handlers()
    serve(opts, npm)
    return 0


if __name__ == "__main__":
    sys.exit(run_main(main))
