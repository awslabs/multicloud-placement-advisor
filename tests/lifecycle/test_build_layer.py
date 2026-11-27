"""Tests for the layer build's IAM propagation handling (scripts/build_layer.py), with a fake command runner.

A step that fails is tried again after growing waits, because most failures here are short-lived: a new CodeBuild
role, or a new policy on it, takes a few seconds to reach CodeBuild and CloudWatch Logs, and a package mirror or the
network can fail once. Only a failure no retry can fix (an invalid buildspec) stops at once; the error that ends the
retries quotes AWS's message.
"""

from __future__ import annotations

import json

import build_layer
import pytest
from conftest import FakeRunner, lifecycle

LOG_STREAM_DENIED = (
    "Service role arn:aws:iam::123456789012:role/mcp-agent-layer-build-dev does not allow AWS CodeBuild to create "
    "Amazon CloudWatch Logs log streams for build arn:aws:codebuild:eu-west-1:123456789012:build/x:1. Error message: "
    "User: arn:aws:sts::123456789012:assumed-role/mcp-agent-layer-build-dev/AWSCodeBuild-1 is not authorized to "
    "perform: logs:CreateLogStream"
)
ASSUME_DENIED = (
    "An error occurred (InvalidInputException) when calling the CreateProject operation: CodeBuild is not authorized "
    "to perform: sts:AssumeRole on arn:aws:iam::123456789012:role/mcp-agent-layer-build-dev"
)


@pytest.fixture
def waits(monkeypatch):
    """Record every sleep instead of sleeping."""
    slept: list[float] = []
    monkeypatch.setattr(build_layer.time, "sleep", slept.append)
    return slept


def _aws(runner: FakeRunner) -> lifecycle.AwsCli:
    return lifecycle.AwsCli("eu-west-1", "", runner)


def _in_order(runner: FakeRunner, needle: str, answers: list[tuple[int, str, str]]) -> None:
    """Answer each call containing ``needle`` with the next of ``answers``; the last one repeats."""
    left = list(answers)

    def respond(argv: list[str]):
        if needle not in argv:
            return None
        return left.pop(0) if len(left) > 1 else left[0]

    runner.responders.insert(0, respond)


def _builds(runner: FakeRunner, statuses: list[str], failed_phase: list | None) -> None:
    """Script the build statuses in turn, and the failed phase (phase, status code, message) every failed build has."""
    _in_order(runner, "builds[0].buildStatus", [(0, f"{s}\n", "") for s in statuses])
    runner.on("start-build", out="mcp-agent-weasyprint-layer-dev:1\n")
    runner.on(
        "builds[0].phases[?phaseStatus && phaseStatus != 'SUCCEEDED']"
        ".[phaseType, contexts[0].statusCode, contexts[0].message] | [0]",
        out=json.dumps(failed_phase),
    )


def _starts(runner: FakeRunner) -> int:
    return [c[:2] for c in runner.aws_calls()].count(["codebuild", "start-build"])


def test_a_build_denied_its_log_stream_while_the_policy_propagates_is_run_again(waits):
    runner = FakeRunner()
    _builds(runner, ["FAILED", "SUCCEEDED"], ["QUEUED", "CLIENT_ERROR", LOG_STREAM_DENIED])
    assert build_layer._run_build(_aws(runner), "p", "s3://b/k") == "SUCCEEDED"
    assert _starts(runner) == 2
    retry_waits = [w for w in waits if w != build_layer.POLL_S]
    assert len(retry_waits) == 1 and 15 <= retry_waits[0] <= 15 * 1.1


def test_the_retries_wait_longer_each_time_and_stop_with_codebuilds_message(waits):
    runner = FakeRunner()
    _builds(runner, ["FAILED"], ["QUEUED", "CLIENT_ERROR", LOG_STREAM_DENIED])
    with pytest.raises(lifecycle.LifecycleError, match="layer build FAILED in QUEUED: Service role .* does not allow"):
        build_layer._run_build(_aws(runner), "p", "s3://b/k")
    retry_waits = [w for w in waits if w != build_layer.POLL_S]
    assert len(retry_waits) == len(build_layer.RETRY_WAITS_S)
    for wait, base in zip(retry_waits, build_layer.RETRY_WAITS_S, strict=True):
        assert base <= wait <= base * (1 + build_layer.RETRY_JITTER)
    assert _starts(runner) == 4


def test_a_build_that_fails_in_its_commands_is_retried(waits):
    """A command failure can be short-lived too (a package mirror or the network), so it is retried."""
    runner = FakeRunner()
    _builds(runner, ["FAILED", "SUCCEEDED"], ["INSTALL", "COMMAND_EXECUTION_ERROR", "dnf: Curl error (28)"])
    assert build_layer._run_build(_aws(runner), "p", "s3://b/k") == "SUCCEEDED"
    assert _starts(runner) == 2


def test_a_fault_is_retried(waits):
    runner = FakeRunner()
    _builds(runner, ["FAULT", "SUCCEEDED"], ["PROVISIONING", "", "Internal service error"])
    assert build_layer._run_build(_aws(runner), "p", "s3://b/k") == "SUCCEEDED"
    assert _starts(runner) == 2


def test_an_invalid_buildspec_is_not_retried(waits):
    runner = FakeRunner()
    _builds(runner, ["FAILED"], ["DOWNLOAD_SOURCE", "YAML_FILE_ERROR", "YAML_FILE_ERROR: did not find expected key"])
    with pytest.raises(lifecycle.LifecycleError, match="layer build FAILED in DOWNLOAD_SOURCE: YAML_FILE_ERROR"):
        build_layer._run_build(_aws(runner), "p", "s3://b/k")
    assert _starts(runner) == 1
    assert all(w == build_layer.POLL_S for w in waits)


def test_a_failure_without_a_phase_message_points_at_the_build_logs(waits):
    runner = FakeRunner()
    _builds(runner, ["FAILED"], None)
    with pytest.raises(lifecycle.LifecycleError, match="see CloudWatch log group /aws/codebuild/p"):
        build_layer._run_build(_aws(runner), "p", "s3://b/k")
    assert _starts(runner) == 4


def test_creating_the_project_waits_for_codebuild_to_see_a_new_role(waits):
    runner = FakeRunner().on("length(projects)", out="0\n")
    _in_order(runner, "create-project", [(254, "", ASSUME_DENIED), (0, "", "")])
    build_layer._ensure_project(_aws(runner), "p", "arn:aws:iam::123456789012:role/r")
    assert [c[:2] for c in runner.aws_calls()].count(["codebuild", "create-project"]) == 2
    assert len(waits) == 1 and 15 <= waits[0] <= 15 * 1.1


def test_a_project_error_that_stays_is_reported_after_the_retries(waits):
    runner = FakeRunner().on("length(projects)", out="0\n")
    runner.on("create-project", code=254, err="An error occurred (InvalidInputException): Invalid image")
    with pytest.raises(lifecycle.LifecycleError, match="unable to create-project p: .*Invalid image"):
        build_layer._ensure_project(_aws(runner), "p", "arn:aws:iam::123456789012:role/r")
    assert [c[:2] for c in runner.aws_calls()].count(["codebuild", "create-project"]) == 4
    assert len(waits) == len(build_layer.RETRY_WAITS_S)


def test_a_new_role_is_not_followed_by_a_fixed_sleep(waits):
    runner = FakeRunner().on("iam", "get-role", code=254).on("get-role-policy", code=254, err="NoSuchEntity")
    build_layer._ensure_role(_aws(runner), "r", "bucket", "p", "123456789012", "eu-west-1")
    calls = [c[:2] for c in runner.aws_calls()]
    assert ["iam", "create-role"] in calls and ["iam", "put-role-policy"] in calls
    assert waits == []


def _current_policy(runner: FakeRunner) -> dict:
    """The policy the role would be given, read from a first call that writes it."""
    build_layer._ensure_role(_aws(runner), "r", "bucket", "p", "123456789012", "eu-west-1")
    put = runner.aws_calls()[runner.index("iam", "put-role-policy")]
    return json.loads(put[put.index("--policy-document") + 1])


def test_an_unchanged_policy_is_not_written_again(waits):
    policy = _current_policy(FakeRunner())
    runner = FakeRunner().on("get-role-policy", out=json.dumps(policy))
    build_layer._ensure_role(_aws(runner), "r", "bucket", "p", "123456789012", "eu-west-1")
    assert runner.index("iam", "put-role-policy") == -1


def test_a_changed_policy_is_written(waits):
    runner = FakeRunner().on("get-role-policy", out=json.dumps({"Version": "2012-10-17", "Statement": []}))
    build_layer._ensure_role(_aws(runner), "r", "bucket", "p", "123456789012", "eu-west-1")
    assert runner.index("iam", "put-role-policy") != -1
