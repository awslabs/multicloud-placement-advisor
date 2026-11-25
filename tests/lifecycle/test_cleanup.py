"""scripts/cleanup.py: read-only discovery, exact-target guards, typed confirmation and batched emptying."""

from __future__ import annotations

import io
import json

import pytest
from conftest import ACCOUNT, TTYInput, cleanup, lifecycle, stack_json

DELETE_CONFIRM = f"DELETE mcp-agent-dev IN us-east-1 FROM {ACCOUNT}\n"


def _run(argv, runner):
    return lifecycle.run_main(lambda a: cleanup.main(a, runner), argv)


def _mutations(runner):
    return [
        c
        for c in runner.aws_calls()
        if c[:2] in (["s3api", "delete-objects"], ["s3api", "delete-bucket"], ["cloudformation", "delete-stack"])
    ]


@pytest.mark.parametrize(
    "argv,message",
    [
        (["staging"], "environment must be dev"),
        (["dev", "mcp-agent", "us-west-2"], "unsupported region 'us-west-2'; supported regions:"),
        (["--delete-deployment-bucket", "x"], "unknown argument: --delete-deployment-bucket"),
        (["--force"], "unknown argument: --force"),
    ],
)
def test_invalid_arguments_fail_before_any_command(argv, message, runner, capsys):
    assert _run(argv, runner) == 1
    assert message in capsys.readouterr().err
    assert runner.calls == []


def test_stack_arn_from_another_account_is_refused(runner, capsys):
    runner.on("describe-stacks", out=stack_json(account="999999999999"))
    assert _run([], runner) == 1
    assert "stack ARN does not match requested region, caller account, and exact stack name" in capsys.readouterr().err
    assert _mutations(runner) == []


def test_buckets_that_are_not_distinct_are_refused(runner, capsys):
    runner.on("describe-stacks", out=stack_json(buckets=("same", "same", "logs", "res")))
    assert _run([], runner) == 1
    assert "stack bucket outputs are not distinct" in capsys.readouterr().err


def test_no_terminal_means_no_deletion(runner, monkeypatch, capsys):
    runner.on("describe-stacks", out=stack_json())
    monkeypatch.setattr("sys.stdin", io.StringIO(DELETE_CONFIRM))
    assert _run([], runner) == 1
    assert "cleanup requires an interactive typed confirmation" in capsys.readouterr().err
    assert _mutations(runner) == []


def test_wrong_confirmation_means_no_deletion(runner, monkeypatch, capsys):
    runner.on("describe-stacks", out=stack_json())
    monkeypatch.setattr("sys.stdin", TTYInput("DELETE it\n"))
    assert _run([], runner) == 1
    assert "confirmation did not match; no resources were changed" in capsys.readouterr().err
    assert _mutations(runner) == []


class _Bucket:
    """Answers list calls with one batch of objects/versions, then empty listings."""

    def __init__(self, runner):
        self.runner, self.served = runner, set()
        runner.responders.insert(0, self.respond)

    def respond(self, argv):
        for command, payload in (
            ("list-objects-v2", {"Contents": [{"Key": "a"}, {"Key": "b"}]}),
            (
                "list-object-versions",
                {"Versions": [{"Key": "a", "VersionId": "1"}], "DeleteMarkers": [{"Key": "b", "VersionId": "2"}]},
            ),
        ):
            if command in argv:
                key = (command, argv[argv.index("--bucket") + 1])
                first = key not in self.served
                self.served.add(key)
                return (0, json.dumps(payload if first else {}), "")
        return None


def test_full_cleanup_empties_each_bucket_then_deletes_the_stack(runner, monkeypatch, capsys):
    runner.on("describe-stacks", out=stack_json())
    _Bucket(runner)
    batches = []
    monkeypatch.setattr(
        cleanup, "_delete_batch", lambda aws, bucket, account, objects, what: batches.append((bucket, objects))
    )
    monkeypatch.setattr("sys.stdin", TTYInput(DELETE_CONFIRM))
    assert _run([], runner) == 0
    assert [b for b, _ in batches] == [
        "fe-bucket",
        "fe-bucket",
        "cfg-bucket",
        "cfg-bucket",
        "logs-bucket",
        "logs-bucket",
        "res-bucket",
        "res-bucket",
    ]
    assert batches[1][1] == [{"Key": "a", "VersionId": "1"}, {"Key": "b", "VersionId": "2"}]
    assert runner.index("cloudformation", "delete-stack") > runner.index("s3api", "list-object-versions")
    assert runner.index("s3api", "delete-bucket") == -1
    assert "kept: not tagged mpa:stack=mcp-agent-dev" in capsys.readouterr().out


def test_a_stack_without_the_results_bucket_output_is_refused(runner, capsys):
    runner.on("describe-stacks", out=stack_json(buckets=("fe-bucket", "cfg-bucket", "logs-bucket")))
    assert _run([], runner) == 1
    assert "one or more required bucket outputs are missing" in capsys.readouterr().err
    assert _mutations(runner) == []


def test_delete_batch_reports_errors_and_stops(runner, monkeypatch, capsys):
    runner.on("delete-objects", out=json.dumps({"Errors": [{"Key": "a", "Code": "AccessDenied"}]}))
    aws = lifecycle.AwsCli("us-east-1", "", runner)
    with pytest.raises(lifecycle.LifecycleError, match="current objects could not be deleted from fe-bucket"):
        cleanup._delete_batch(aws, "fe-bucket", ACCOUNT, [{"Key": "a"}], "current objects")
    sent = runner.calls[-1][runner.calls[-1].index("--delete") + 1]
    assert sent.startswith("file://") and "\\" not in sent  # posix path works on Windows too


BUCKET = f"mcp-agent-deploy-dev-{ACCOUNT}"
PROJECT, ROLE = "mcp-agent-weasyprint-layer-dev", "mcp-agent-layer-build-dev"
LOG_GROUP = f"/aws/codebuild/{PROJECT}"


def _deployment(runner, tag="mcp-agent-dev", layer=True):
    """A stack plus its deployment bucket (tagged ``tag``; None = no tags) and, optionally, the layer build."""
    runner.on("describe-stacks", "--stack-name", "mcp-agent-dev", "--output", "json", out=stack_json())
    runner.on("get-bucket-location", out="None\n")
    if tag is None:
        runner.on("get-bucket-tagging", code=254, err="An error occurred (NoSuchTagSet) when calling ...")
    else:
        runner.on("get-bucket-tagging", out=json.dumps({"TagSet": [{"Key": "mpa:stack", "Value": tag}]}))
    if layer:
        runner.on("projects[0].name", out=f"{PROJECT}\n").on("Role.RoleName", out=f"{ROLE}\n")
        runner.on("--log-group-name-prefix", LOG_GROUP, out=f"{LOG_GROUP}\n")
    return runner


def test_everything_the_deployment_created_is_deleted_after_the_stack(runner, monkeypatch, capsys):
    _deployment(runner)
    monkeypatch.setattr(cleanup, "_delete_batch", lambda *a: None)
    monkeypatch.setattr("sys.stdin", TTYInput(DELETE_CONFIRM))
    assert _run([], runner) == 0
    out = capsys.readouterr().out
    for name in (BUCKET, PROJECT, ROLE, LOG_GROUP):
        assert name in out.split("=" * 60)[2]  # listed in the summary before the confirmation
    stack = runner.index("cloudformation", "wait", "stack-delete-complete")
    assert stack < runner.index("codebuild", "delete-project")
    assert stack < runner.index("iam", "delete-role-policy") < runner.index("iam", "delete-role", "--role-name")
    assert stack < runner.index("logs", "delete-log-group")
    delete_bucket = runner.aws_calls()[runner.index("s3api", "delete-bucket")]
    assert BUCKET in delete_bucket and "--expected-bucket-owner" in delete_bucket
    assert "Deployment bucket deleted: " + BUCKET in out


@pytest.mark.parametrize("tag", [None, "another-stack"])
def test_a_deployment_bucket_not_tagged_with_this_stack_is_kept(runner, monkeypatch, capsys, tag):
    _deployment(runner, tag=tag, layer=False)
    monkeypatch.setattr(cleanup, "_delete_batch", lambda *a: None)
    monkeypatch.setattr("sys.stdin", TTYInput(DELETE_CONFIRM))
    assert _run([], runner) == 0
    assert runner.index("s3api", "delete-bucket") == -1
    assert f"{BUCKET} kept: not tagged mpa:stack=mcp-agent-dev" in capsys.readouterr().out


def test_a_layer_build_that_does_not_exist_is_not_deleted(runner, monkeypatch):
    _deployment(runner, layer=False)
    monkeypatch.setattr(cleanup, "_delete_batch", lambda *a: None)
    monkeypatch.setattr("sys.stdin", TTYInput(DELETE_CONFIRM))
    assert _run([], runner) == 0
    for call in (("codebuild", "delete-project"), ("iam", "delete-role"), ("logs", "delete-log-group")):
        assert runner.index(*call) == -1


def test_a_deployment_bucket_in_another_region_is_refused(runner, capsys):
    _deployment(runner)
    runner.responders.insert(0, lambda argv: (0, "eu-west-1\n", "") if "get-bucket-location" in argv else None)
    assert _run([], runner) == 1
    assert "is in 'eu-west-1', not requested region 'us-east-1'" in capsys.readouterr().err
    assert _mutations(runner) == []


def test_failed_stack_deletion_keeps_the_deployment_bucket_and_layer_build(runner, monkeypatch, capsys):
    _deployment(runner).on("wait", "stack-delete-complete", code=255)
    monkeypatch.setattr(cleanup, "_delete_batch", lambda *a: None)
    monkeypatch.setattr("sys.stdin", TTYInput(DELETE_CONFIRM))
    assert _run([], runner) == 1
    assert "The deployment bucket and the PDF layer build were not deleted." in capsys.readouterr().err
    for call in (("s3api", "delete-bucket"), ("codebuild", "delete-project"), ("iam", "delete-role")):
        assert runner.index(*call) == -1
