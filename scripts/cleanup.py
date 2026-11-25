#!/usr/bin/env python3
"""Destructive cleanup entry point for the Multicloud Placement Advisor (cross-platform).

It targets one exact CloudFormation stack and only empties buckets returned by that stack's outputs. It also
deletes the PDF renderer's layer build (scripts/build_layer.py) and the deployment artifact bucket.
Runs on Windows, macOS and Linux with Python 3.13+ and the AWS CLI v2. It guarantees:

  * every call before the typed confirmation is read-only;
  * the stack ARN must match the requested region, the caller account and the exact stack name;
  * the deployment artifact bucket is deleted only when it has the expected name, is in the requested
    region and is tagged with this stack's name (DEPLOYMENT_BUCKET_TAG); otherwise it is kept and reported.

Usage:  python scripts/cleanup.py [environment] [stack-prefix] [region] [options]   (see --help)
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_layer import LAYER_POLICY_NAME, layer_build_names  # noqa: E402
from mpa_lifecycle import (  # noqa: E402  (the sibling module is imported after the path is set)
    DEPLOYMENT_BUCKET_TAG,
    AwsCli,
    LifecycleError,
    Positionals,
    Runner,
    bucket_region,
    bucket_tags,
    caller_identity,
    confirm_exact,
    default_profile,
    deployment_bucket_name,
    find_executable,
    option_value,
    run_main,
    split_positionals,
    subprocess_runner,
    validate_target,
)

OUTPUT_BUCKETS = ("FrontendBucketName", "ConfigBucketName", "LogsBucketName", "ResultsBucketName")
BATCH_SIZE = "1000"

USAGE = """Usage: python scripts/cleanup.py [environment] [stack-prefix] [region] [options]
       (python3 on macOS and Linux)

Positionals:
  environment                 dev only (default: dev)
  stack-prefix                lowercase resource prefix (default: mcp-agent)
  region                      deployment region (default: us-east-1)
                              supported: us-east-1, eu-west-1,
                              ap-southeast-2, ap-northeast-1

Options:
  --profile PROFILE           AWS CLI profile to use for every AWS command
  -h, --help                  Show this help

Deletes everything deploy.py created for this stack: the stack and its buckets, the
deployment artifact bucket (only when tagged mpa:stack=<stack name>), and the PDF
renderer's layer build (CodeBuild project, its IAM role and its log group).
"""


@dataclass
class CleanupOptions:
    """Parsed cleanup flags."""

    profile: str = ""
    show_help: bool = False


def parse_args(argv: Sequence[str]) -> tuple[Positionals, CleanupOptions]:
    """Parse positionals and flags (unknown flags fail closed)."""
    values, rest = split_positionals(argv)
    opts = CleanupOptions(profile=default_profile())
    while rest:
        arg = rest.pop(0)
        if arg == "--profile":
            opts.profile = option_value(rest, arg, "--profile requires a value")
        elif arg in ("-h", "--help"):
            opts.show_help = True
            return values, opts
        else:
            raise LifecycleError(f"unknown argument: {arg}")
    return values, opts


@dataclass
class Target:
    """The exact stack and buckets resolved by read-only discovery."""

    stack_name: str
    stack_id: str
    stack_status: str
    account: str
    arn: str
    buckets: list[str]
    deployment_bucket: str = ""
    deployment_bucket_note: str = ""
    layer_project: str = ""
    layer_role: str = ""
    layer_log_group: str = ""


def describe_stack(aws: AwsCli, values: Positionals, account: str) -> dict[str, Any]:
    """Return the stack description, after checking its name and ARN match the request exactly."""
    stack_name = f"{values.stack_prefix}-{values.environment}"
    raw = aws.text(
        "cloudformation",
        "describe-stacks",
        "--stack-name",
        stack_name,
        "--output",
        "json",
        failure=f"stack not found or not readable: {stack_name}",
    )
    stack = (json.loads(raw).get("Stacks") or [{}])[0]
    actual, stack_id = stack.get("StackName", ""), stack.get("StackId", "")
    if actual != stack_name:
        raise LifecycleError(f"resolved stack name '{actual}' does not exactly match '{stack_name}'")
    if not stack_id:
        raise LifecycleError("stack did not return a StackId")
    arn_pattern = rf"^arn:aws[a-z-]*:cloudformation:{re.escape(values.region)}:{account}:stack/{re.escape(stack_name)}/"
    if not re.match(arn_pattern, stack_id):
        raise LifecycleError(
            f"stack ARN does not match requested region, caller account, and exact stack name: {stack_id}"
        )
    return stack


def output_buckets(stack: dict[str, Any]) -> list[str]:
    """Return the stack's four output buckets (frontend, config, logs and results).

    Raises LifecycleError, rather than guess, when one is missing or they are not distinct.
    """
    outputs = {o.get("OutputKey"): o.get("OutputValue") for o in stack.get("Outputs") or []}
    buckets = [outputs.get(key) or "" for key in OUTPUT_BUCKETS]
    if not all(buckets) or "null" in buckets:
        raise LifecycleError("one or more required bucket outputs are missing; refusing to guess resource names")
    if len(set(buckets)) != len(buckets):
        raise LifecycleError("stack bucket outputs are not distinct")
    return buckets


def find_deployment_bucket(aws: AwsCli, values: Positionals, target: Target) -> None:
    """Find this deployment's artifact bucket: the expected name, owned, in-region and tagged with this stack.

    A bucket without the tag (or with another stack's) is left in place and reported, never deleted.
    """
    expected = deployment_bucket_name(values, validate_target(values), target.account)
    if expected in target.buckets:
        raise LifecycleError("deployment bucket must not match a stack-managed output bucket")
    if aws.run("s3api", "head-bucket", "--bucket", expected, "--expected-bucket-owner", target.account).returncode:
        target.deployment_bucket_note = f"{expected} not found (nothing to delete)"
        return
    location = bucket_region(
        aws, expected, target.account, failure=f"unable to determine region for deployment bucket {expected}"
    )
    if location != values.region:
        raise LifecycleError(
            f"deployment bucket '{expected}' is in '{location}', not requested region " f"'{values.region}'"
        )
    tag = bucket_tags(aws, expected, target.account).get(DEPLOYMENT_BUCKET_TAG)
    if tag != target.stack_name:
        target.deployment_bucket_note = (
            f"{expected} kept: not tagged {DEPLOYMENT_BUCKET_TAG}={target.stack_name} "
            f"(deploy again to tag it, or delete it yourself)"
        )
        return
    target.deployment_bucket = expected


def find_layer_build(aws: AwsCli, values: Positionals, target: Target) -> None:
    """Find the PDF renderer's layer build by the exact names build_layer.py gives it; record each that exists."""
    project, role = layer_build_names(values.stack_prefix, values.environment)
    found = aws.run(
        "codebuild", "batch-get-projects", "--names", project, "--query", "projects[0].name", "--output", "text"
    )
    target.layer_project = project if found.returncode == 0 and found.stdout.strip() == project else ""
    found = aws.run("iam", "get-role", "--role-name", role, "--query", "Role.RoleName", "--output", "text")
    target.layer_role = role if found.returncode == 0 and found.stdout.strip() == role else ""
    log_group = f"/aws/codebuild/{project}"
    found = aws.run(
        "logs",
        "describe-log-groups",
        "--log-group-name-prefix",
        log_group,
        "--query",
        f"logGroups[?logGroupName=='{log_group}'].logGroupName | [0]",
        "--output",
        "text",
    )
    target.layer_log_group = log_group if found.returncode == 0 and found.stdout.strip() == log_group else ""


def discover(aws: AwsCli, values: Positionals) -> Target:
    """Run all read-only discovery: caller, exact stack, output buckets, deployment bucket and layer build."""
    account, arn = caller_identity(aws)
    stack = describe_stack(aws, values, account)
    target = Target(
        stack["StackName"], stack["StackId"], stack.get("StackStatus", ""), account, arn, output_buckets(stack)
    )
    find_deployment_bucket(aws, values, target)
    find_layer_build(aws, values, target)
    return target


def print_summary(values: Positionals, opts: CleanupOptions, target: Target) -> None:
    """Print the summary of everything the cleanup will delete."""
    rows = [
        ("Environment", values.environment),
        ("Exact stack", target.stack_name),
        ("Stack status", target.stack_status),
        ("Stack ARN", target.stack_id),
        ("Region", values.region),
        ("AWS profile", opts.profile or "<default credential chain>"),
        ("Caller account", target.account),
        ("Caller ARN", target.arn),
    ]
    print("=" * 60 + "\n DESTRUCTIVE Multicloud Placement Advisor Cleanup\n" + "=" * 60)
    for label, value in rows:
        print(f" {label + ':':<20}{value}")
    print(" Stack output buckets:")
    for bucket in target.buckets:
        print(f"   - {bucket}")
    print(f" {'Deployment bucket:':<20}{target.deployment_bucket or target.deployment_bucket_note}")
    print(" PDF layer build:")
    for label, value in (
        ("CodeBuild project", target.layer_project),
        ("IAM role", target.layer_role),
        ("Log group", target.layer_log_group),
    ):
        print(f"   - {label}: {value or '<none>'}")
    print("=" * 60)


def confirm(values: Positionals, target: Target) -> None:
    """Ask for the typed confirmation; nothing is changed until it matches exactly."""
    common = {
        "not_interactive": "cleanup requires an interactive typed confirmation",
        "mismatch": "confirmation did not match; no resources were changed",
        "stderr_prompt": True,
    }
    confirm_exact(
        "This permanently deletes everything listed above: the exact regional stack, all data in its "
        f"{len(target.buckets)} output buckets, the deployment bucket and the PDF layer build.",
        f"DELETE {target.stack_name} IN {values.region} FROM {target.account}",
        **common,
    )


def _delete_batch(aws: AwsCli, bucket: str, account: str, objects: list[dict[str, str]], what: str) -> None:
    """Delete one batch via a temporary JSON file (avoids Windows command-line length limits)."""
    with tempfile.TemporaryDirectory() as tmp:
        batch = Path(tmp) / "delete-batch.json"
        batch.write_text(json.dumps({"Objects": objects, "Quiet": True}), encoding="utf-8")
        raw = aws.text(
            "s3api",
            "delete-objects",
            "--bucket",
            bucket,
            "--expected-bucket-owner",
            account,
            "--delete",
            f"file://{batch.as_posix()}",
            "--output",
            "json",
            failure=f"one or more {what} could not be deleted from {bucket}",
        )
    errors = (json.loads(raw) if raw else {}).get("Errors") or []
    if errors:
        print(json.dumps(errors, indent=2), file=sys.stderr)
        raise LifecycleError(f"one or more {what} could not be deleted from {bucket}")


def _listing(aws: AwsCli, command: str, bucket: str, account: str) -> dict[str, Any]:
    """Return one page (up to BATCH_SIZE entries) of an S3 listing command for ``bucket``."""
    raw = aws.text(
        "s3api",
        command,
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        account,
        "--max-keys",
        BATCH_SIZE,
        "--no-paginate",
        "--output",
        "json",
        failure=f"unable to list {bucket}",
    )
    return json.loads(raw) if raw else {}


def empty_bucket(aws: AwsCli, bucket: str, account: str) -> None:
    """Delete every current object, then every version and delete marker, in bounded batches."""
    print(f"Emptying bucket owned by account {account}: {bucket}")
    while True:
        contents = _listing(aws, "list-objects-v2", bucket, account).get("Contents") or []
        if not contents:
            break
        _delete_batch(aws, bucket, account, [{"Key": o["Key"]} for o in contents], "current objects")
    while True:
        listing = _listing(aws, "list-object-versions", bucket, account)
        versions = (listing.get("Versions") or []) + (listing.get("DeleteMarkers") or [])
        if not versions:
            break
        _delete_batch(
            aws, bucket, account, [{"Key": v["Key"], "VersionId": v["VersionId"]} for v in versions], "object versions"
        )
    print(f"Bucket is empty: {bucket}")


def delete_stack(aws: AwsCli, stack_name: str) -> None:
    """Delete the exact stack and wait; on a failed wait, show its status and stop before the artifact bucket."""
    print(f"Deleting exact CloudFormation stack: {stack_name}")
    aws.must("cloudformation", "delete-stack", "--stack-name", stack_name, failure="delete-stack failed")
    print("Waiting for stack deletion to complete...")
    if (
        aws.run("cloudformation", "wait", "stack-delete-complete", "--stack-name", stack_name, capture=False).returncode
        != 0
    ):
        print("ERROR: CloudFormation waiter reported that stack deletion did not complete.", file=sys.stderr)
        aws.run(
            "cloudformation",
            "describe-stacks",
            "--stack-name",
            stack_name,
            "--query",
            "Stacks[0].[StackStatus,StackStatusReason]",
            "--output",
            "table",
            capture=False,
        )
        raise LifecycleError(
            "Inspect CloudFormation events before retrying. The deployment bucket and the PDF "
            "layer build were not deleted."
        )
    print(f"Stack deletion completed: {stack_name}")


def delete_layer_build(aws: AwsCli, target: Target) -> None:
    """Delete the PDF layer build found by discovery: the CodeBuild project, its role (inline policy first)
    and its log group."""
    if target.layer_project:
        aws.must(
            "codebuild",
            "delete-project",
            "--name",
            target.layer_project,
            failure=f"unable to delete CodeBuild project {target.layer_project}",
        )
        print(f"CodeBuild project deleted: {target.layer_project}")
    if target.layer_role:
        if (
            aws.run(
                "iam", "get-role-policy", "--role-name", target.layer_role, "--policy-name", LAYER_POLICY_NAME
            ).returncode
            == 0
        ):
            aws.must(
                "iam",
                "delete-role-policy",
                "--role-name",
                target.layer_role,
                "--policy-name",
                LAYER_POLICY_NAME,
                failure=f"unable to delete the policy of IAM role {target.layer_role}",
            )
        aws.must(
            "iam",
            "delete-role",
            "--role-name",
            target.layer_role,
            failure=f"unable to delete IAM role {target.layer_role}",
        )
        print(f"IAM role deleted: {target.layer_role}")
    if target.layer_log_group:
        aws.must(
            "logs",
            "delete-log-group",
            "--log-group-name",
            target.layer_log_group,
            failure=f"unable to delete log group {target.layer_log_group}",
        )
        print(f"Log group deleted: {target.layer_log_group}")


def main(argv: list[str], runner: Runner = subprocess_runner) -> int:
    """Clean up one stack. Nothing is changed before the typed confirmation."""
    values, opts = parse_args(argv)
    if opts.show_help:
        print(USAGE, end="")
        return 0
    validate_target(values)
    aws = AwsCli(values.region, opts.profile, runner, find_executable("aws"))
    target = discover(aws, values)
    print_summary(values, opts, target)
    confirm(values, target)
    for bucket in target.buckets:
        empty_bucket(aws, bucket, target.account)
    delete_stack(aws, target.stack_name)
    delete_layer_build(aws, target)
    if target.deployment_bucket:
        empty_bucket(aws, target.deployment_bucket, target.account)
        aws.must(
            "s3api",
            "delete-bucket",
            "--bucket",
            target.deployment_bucket,
            "--expected-bucket-owner",
            target.account,
            failure=f"unable to delete {target.deployment_bucket}",
        )
        print(f"Deployment bucket deleted: {target.deployment_bucket}")
    else:
        print(f"Deployment bucket: {target.deployment_bucket_note}")
    print(f"Cleanup completed successfully for {target.stack_name} in {values.region}, account {target.account}.")
    return 0


if __name__ == "__main__":
    sys.exit(run_main(main))
