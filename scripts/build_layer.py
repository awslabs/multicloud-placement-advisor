#!/usr/bin/env python3
"""Build the WeasyPrint native-library Lambda layer in AWS CodeBuild (no Docker needed locally).

WeasyPrint (the audit PDF renderer) is a pure-Python package, installed with the Lambda's other wheels, but
it calls native libraries (Pango, HarfBuzz, fontconfig, GLib) that must be built for Amazon Linux 2023 on
x86_64, the python3.13 Lambda runtime. This script runs app/layers/weasyprint/buildspec.yml in a CodeBuild
project on the Amazon Linux 2023 image, which uploads the layer zip to the deployment bucket under
``layers/weasyprint-<buildspec hash>.zip``. scripts/deploy.py attaches that zip to the API Lambda, and builds it
first (through ``ensure_layer``) when it is missing.

The key depends only on the buildspec's content, so a layer is rebuilt only when the buildspec changes (or
with --force, for example to pick up patched Amazon Linux packages; then deploy again to attach it). The
deployment bucket must exist (scripts/deploy.py creates it).

Usage:  python scripts/build_layer.py [environment] [stack-prefix] [region] --profile PROFILE [--force]
"""

from __future__ import annotations

import hashlib
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mpa_lifecycle import (  # noqa: E402  (the sibling module is imported after the path is set)
    AwsCli,
    LifecycleError,
    caller_identity,
    default_profile,
    deployment_bucket_name,
    ensure_bucket_versioning,
    option_value,
    run_main,
    split_positionals,
    subprocess_runner,
    validate_target,
)

APP_DIR = (
    Path(__file__).resolve().parents[1] / "app"
)  # the application this script deploys or runs (scripts/ sits beside app/)
BUILDSPEC = APP_DIR / "layers" / "weasyprint" / "buildspec.yml"
CODEBUILD_IMAGE = "aws/codebuild/amazonlinux-x86_64-standard:5.0"  # Amazon Linux 2023
BUILD_TIMEOUT_MIN = 20
POLL_S = 15
# A step that can fail for a short-lived reason is tried again after each of these waits (each doubles the one
# before, plus up to RETRY_JITTER of it). The usual reason is IAM's eventual consistency: CodeBuild, and CloudWatch
# Logs on CodeBuild's behalf, can act on a new role or policy before they see it. A failure that stays is reported
# with AWS's message once the retries are spent.
RETRY_WAITS_S = (15, 30, 60)
RETRY_JITTER = 0.1
# CodeBuild phase status codes no retry can fix: the buildspec itself is invalid. Every other failed build, a
# failure in its commands included (a package mirror or network fault), is retried.
UNRETRYABLE_BUILD_CODES = ("YAML_FILE_ERROR",)


def layer_key() -> str:
    """Return the layer's S3 key, which changes exactly when the buildspec changes."""
    return f"layers/weasyprint-{hashlib.sha256(BUILDSPEC.read_bytes()).hexdigest()[:12]}.zip"


LAYER_POLICY_NAME = "LayerBuild"


def layer_build_names(prefix: str, environment: str) -> tuple[str, str]:
    """Return the layer build's CodeBuild project and IAM role names (cleanup.py deletes them by these names)."""
    return f"{prefix}-weasyprint-layer-{environment}", f"{prefix}-layer-build-{environment}"


def _wait_to_retry(attempt: int, what: str, reason: str) -> None:
    """Print why ``what`` failed and wait before retry ``attempt`` (0-based)."""
    wait = RETRY_WAITS_S[attempt] * (1 + random.uniform(0, RETRY_JITTER))
    print(f"  {what} failed ({reason[:200]}); retrying in {wait:.0f} s ({attempt + 1}/{len(RETRY_WAITS_S)})...")
    time.sleep(wait)


def _ensure_role(aws: AwsCli, role: str, bucket: str, project: str, account: str, region: str) -> str:
    """Create or update the CodeBuild service role and return its ARN.

    The role may write its own logs and put objects under the bucket's layers/ prefix only. The inline policy is
    written only when it differs from the role's current one, so a redeploy does not start a new IAM propagation.
    """
    trust = {
        "Version": "2012-10-17",
        "Statement": [
            {"Effect": "Allow", "Principal": {"Service": "codebuild.amazonaws.com"}, "Action": "sts:AssumeRole"}
        ],
    }
    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
                "Resource": f"arn:aws:logs:{region}:{account}:log-group:/aws/codebuild/{project}*",
            },
            {"Effect": "Allow", "Action": "s3:PutObject", "Resource": f"arn:aws:s3:::{bucket}/layers/*"},
        ],
    }
    if aws.run("iam", "get-role", "--role-name", role).returncode != 0:
        aws.must(
            "iam",
            "create-role",
            "--role-name",
            role,
            "--assume-role-policy-document",
            json.dumps(trust),
            "--description",
            "Builds the WeasyPrint Lambda layer (scripts/build_layer.py)",
            failure=f"unable to create IAM role {role}",
        )
    current = aws.run(
        "iam",
        "get-role-policy",
        "--role-name",
        role,
        "--policy-name",
        LAYER_POLICY_NAME,
        "--query",
        "PolicyDocument",
        "--output",
        "json",
    )
    if current.returncode == 0 and _parsed(current.stdout) == policy:
        return f"arn:aws:iam::{account}:role/{role}"
    aws.must(
        "iam",
        "put-role-policy",
        "--role-name",
        role,
        "--policy-name",
        LAYER_POLICY_NAME,
        "--policy-document",
        json.dumps(policy),
        failure=f"unable to set the policy on {role}",
    )
    return f"arn:aws:iam::{account}:role/{role}"


def _parsed(text: str) -> object:
    """Return the JSON in ``text``, or None when it is not JSON."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def _ensure_project(aws: AwsCli, project: str, role_arn: str) -> None:
    """Create or update the CodeBuild project with the buildspec from the repository."""
    spec = BUILDSPEC.read_text(encoding="utf-8")
    source = json.dumps({"type": "NO_SOURCE", "buildspec": spec})
    env = json.dumps({"type": "LINUX_CONTAINER", "image": CODEBUILD_IMAGE, "computeType": "BUILD_GENERAL1_SMALL"})
    common = [
        "--source",
        source,
        "--artifacts",
        '{"type":"NO_ARTIFACTS"}',
        "--environment",
        env,
        "--service-role",
        role_arn,
        "--timeout-in-minutes",
        str(BUILD_TIMEOUT_MIN),
    ]
    exists = (
        aws.text(
            "codebuild",
            "batch-get-projects",
            "--names",
            project,
            "--query",
            "length(projects)",
            "--output",
            "text",
            failure="unable to read CodeBuild projects",
        )
        == "1"
    )
    verb = "update-project" if exists else "create-project"
    # Any failure is retried: the call takes a second, and CodeBuild rejects a role it cannot assume yet.
    for attempt in range(len(RETRY_WAITS_S) + 1):
        result = aws.run("codebuild", verb, "--name", project, *common)
        if result.returncode == 0:
            return
        if attempt == len(RETRY_WAITS_S):
            break
        _wait_to_retry(attempt, f"codebuild {verb}", result.stderr.strip() or f"exit code {result.returncode}")
    raise LifecycleError(f"unable to {verb} {project}: {result.stderr.strip()[:300]}")


def _start_build(aws: AwsCli, project: str, s3_uri: str) -> str:
    """Start one build of the project and return its id."""
    override = json.dumps([{"name": "LAYER_S3_URI", "value": s3_uri, "type": "PLAINTEXT"}])
    return aws.text(
        "codebuild",
        "start-build",
        "--project-name",
        project,
        "--environment-variables-override",
        override,
        "--query",
        "build.id",
        "--output",
        "text",
        failure="unable to start the build",
    )


def _wait_for_build(aws: AwsCli, build_id: str) -> str:
    """Poll the build until it finishes; return its final status."""
    print(f"Build {build_id} started; waiting...")
    deadline = time.time() + BUILD_TIMEOUT_MIN * 60 + 120
    while time.time() < deadline:
        time.sleep(POLL_S)
        status = aws.text(
            "codebuild",
            "batch-get-builds",
            "--ids",
            build_id,
            "--query",
            "builds[0].buildStatus",
            "--output",
            "text",
            failure="unable to read the build status",
        )
        if status != "IN_PROGRESS":
            print(f"Build {build_id}: {status}")
            return status
    raise LifecycleError(f"build {build_id} did not finish within {BUILD_TIMEOUT_MIN} minutes")


def _failed_phase(aws: AwsCli, build_id: str) -> tuple[str, str, str]:
    """Return (phase, status code, message) of the build's first phase that did not succeed; empty when none is."""
    result = aws.run(
        "codebuild",
        "batch-get-builds",
        "--ids",
        build_id,
        "--query",
        "builds[0].phases[?phaseStatus && phaseStatus != 'SUCCEEDED']"
        ".[phaseType, contexts[0].statusCode, contexts[0].message] | [0]",
        "--output",
        "json",
    )
    found = _parsed(result.stdout) if result.returncode == 0 else None
    if isinstance(found, list) and len(found) == 3:
        return str(found[0] or ""), str(found[1] or ""), str(found[2] or "")
    return "", "", ""


def _run_build(aws: AwsCli, project: str, s3_uri: str) -> str:
    """Run the build to the end and return "SUCCEEDED"; raise LifecycleError when it does not succeed.

    A build that does not succeed is started again after each of RETRY_WAITS_S, unless its failure is one no retry
    can fix (UNRETRYABLE_BUILD_CODES).
    """
    for attempt in range(len(RETRY_WAITS_S) + 1):
        build_id = _start_build(aws, project, s3_uri)
        status = _wait_for_build(aws, build_id)
        if status == "SUCCEEDED":
            return status
        phase, code, message = _failed_phase(aws, build_id)
        if code in UNRETRYABLE_BUILD_CODES or attempt == len(RETRY_WAITS_S):
            break
        _wait_to_retry(attempt, "The layer build", f"{status} in {phase or 'an unknown phase'}: {message}")
    where = f" in {phase}" if phase else ""
    detail = f": {message}" if message else f"; see CloudWatch log group /aws/codebuild/{project}"
    raise LifecycleError(f"layer build {status}{where}{detail}")


def ensure_layer(aws: AwsCli, values, account: str, bucket: str, force: bool = False) -> tuple[str, str]:
    """Return the layer zip's (bucket, key) in the existing deployment ``bucket``.

    Builds it in CodeBuild first when it is missing (or ``force``). ``values`` are the parsed positionals
    (environment, prefix, region).
    """
    key = layer_key()
    if (
        not force
        and aws.run(
            "s3api", "head-object", "--bucket", bucket, "--key", key, "--expected-bucket-owner", account
        ).returncode
        == 0
    ):
        print(f"WeasyPrint layer: s3://{bucket}/{key} (already built; --force rebuilds it)")
        return bucket, key
    project, role = layer_build_names(values.stack_prefix, values.environment)
    print(f"Building the WeasyPrint layer in CodeBuild project {project} (about 5 minutes)...")
    role_arn = _ensure_role(aws, role, bucket, project, account, values.region)
    _ensure_project(aws, project, role_arn)
    _run_build(aws, project, f"s3://{bucket}/{key}")
    size = aws.text(
        "s3api",
        "head-object",
        "--bucket",
        bucket,
        "--key",
        key,
        "--expected-bucket-owner",
        account,
        "--query",
        "ContentLength",
        "--output",
        "text",
        failure="the build did not upload the layer",
    )
    print(f"Layer built: s3://{bucket}/{key} ({int(size) / 1e6:.1f} MB)")
    return bucket, key


def main(argv: list[str]) -> int:
    """Parse the arguments, check the deployment bucket and build the layer when needed; return the exit code."""
    values, rest = split_positionals(argv)
    profile, force = default_profile(), False
    while rest:
        arg = rest.pop(0)
        if arg == "--profile":
            profile = option_value(rest, arg, "--profile requires a profile name")
        elif arg == "--force":
            force = True
        elif arg in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            raise LifecycleError(f"unknown option: {arg}")
    region = validate_target(values)
    aws = AwsCli(values.region, profile, subprocess_runner)
    account, _arn = caller_identity(aws)
    bucket = deployment_bucket_name(values, region, account)
    aws.must(
        "s3api",
        "head-bucket",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        account,
        failure=f"deployment bucket {bucket} does not exist: run scripts/deploy.py first",
    )
    ensure_bucket_versioning(aws, bucket, account)  # a rebuild gets a new version id, so the next deploy attaches it
    ensure_layer(aws, values, account, bucket, force)
    if force:
        print("Deploy again to attach the rebuilt layer.")
    return 0


if __name__ == "__main__":
    sys.exit(run_main(main))
