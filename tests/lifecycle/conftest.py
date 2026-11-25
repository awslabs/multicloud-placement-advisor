"""Fixtures for the cross-platform deploy/cleanup entry points (scripts/deploy.py, scripts/cleanup.py).

The scripts live in scripts/, which is not an importable package, so they are loaded by file path
(scripts/ is also put on sys.path so they can import mpa_lifecycle). Every test drives them through a FakeRunner: no subprocess, AWS call, pip or
npm ever runs.
"""

from __future__ import annotations

import importlib.util
import io
import json
import sys
from collections.abc import Callable, Sequence
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2] / "scripts"  # where the lifecycle scripts live
ACCOUNT = "123456789012"
ARN = f"arn:aws:iam::{ACCOUNT}:user/tester"


def _load(name: str):
    """Load scripts/<name>.py under a private module name, registered so dataclasses can resolve it."""
    module_name = f"lifecycle_{name}"
    spec = importlib.util.spec_from_file_location(module_name, SCRIPTS_DIR / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
import mpa_lifecycle as lifecycle  # noqa: E402  (the same module object deploy.py / cleanup.py import)

deploy = _load("deploy")
cleanup = _load("cleanup")

Responder = Callable[[list[str]], tuple[int, str, str] | None]


class FakeRunner:
    """Records every command; answers each with the first responder that matches, else success + ''."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []
        self.envs: list[dict[str, str]] = []
        self.responders: list[Responder] = []

    def on(self, *needle: str, out: str = "", code: int = 0, err: str = "") -> FakeRunner:
        """Answer any command containing ``needle`` as a contiguous run of arguments."""
        n = list(needle)

        def respond(argv: list[str]):
            joined = [argv[i : i + len(n)] for i in range(len(argv) - len(n) + 1)]
            return (code, out, err) if n in joined else None

        self.responders.append(respond)
        return self

    def __call__(self, argv: Sequence[str], capture: bool, env: dict[str, str]):
        argv = list(argv)
        self.calls.append(argv)
        self.envs.append(env)
        for responder in self.responders:
            hit = responder(argv)
            if hit is not None:
                return lifecycle.CommandResult(*hit)
        return lifecycle.CommandResult(0, "", "")

    def aws_calls(self) -> list[list[str]]:
        """The AWS CLI calls with the global prefix (aws --region R --no-cli-pager [--profile P]) removed."""
        out = []
        for c in self.calls:
            if c and c[0] == "aws":
                rest = c[4:]
                out.append(rest[2:] if rest[:1] == ["--profile"] else rest)
        return out

    def index(self, *needle: str) -> int:
        """Position of the first AWS call starting with ``needle`` (-1 when none)."""
        for i, call in enumerate(self.aws_calls()):
            if call[: len(needle)] == list(needle):
                return i
        return -1


class TTYInput(io.StringIO):
    """A stdin stand-in that claims to be a terminal."""

    def isatty(self) -> bool:
        return True


@pytest.fixture
def runner() -> FakeRunner:
    return FakeRunner().on("sts", "get-caller-identity", out=f"{ACCOUNT}\t{ARN}\n")


@pytest.fixture(autouse=True)
def tools_on_path(monkeypatch):
    """Every required executable 'exists' as its bare name; no real environment profile leaks in."""
    for module in (lifecycle, deploy, cleanup):
        monkeypatch.setattr(module, "find_executable", lambda name: name, raising=False)
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    monkeypatch.delenv("AWS_DEFAULT_PROFILE", raising=False)


def stack_json(
    stack_name: str = "mcp-agent-dev",
    region: str = "us-east-1",
    account: str = ACCOUNT,
    buckets: tuple[str, ...] = ("fe-bucket", "cfg-bucket", "logs-bucket", "res-bucket"),
) -> str:
    """A describe-stacks JSON answer for cleanup: the frontend, config, logs and results bucket outputs, in order."""
    outputs = [
        {"OutputKey": k, "OutputValue": v}
        for k, v in zip(
            ("FrontendBucketName", "ConfigBucketName", "LogsBucketName", "ResultsBucketName"), buckets, strict=False
        )
    ]
    return json.dumps(
        {
            "Stacks": [
                {
                    "StackName": stack_name,
                    "StackStatus": "CREATE_COMPLETE",
                    "Outputs": outputs,
                    "StackId": f"arn:aws:cloudformation:{region}:{account}:stack/{stack_name}/abc-123",
                }
            ]
        }
    )
