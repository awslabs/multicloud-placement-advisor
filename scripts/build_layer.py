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


def layer_key() -> str:
    """Return the layer's S3 key, which changes exactly when the buildspec changes."""
    return f"layers/weasyprint-{hashlib.sha256(BUILDSPEC.read_bytes()).hexdigest()[:12]}.zip"


LAYER_POLICY_NAME = "LayerBuild"


def layer_build_names(prefix: str, environment: str) -> tuple[str, str]:
    """Return the layer build's CodeBuild project and IAM role names (cleanup.py deletes them by these names)."""
    return f"{prefix}-weasyprint-layer-{environment}", f"{prefix}-layer-build-{environment}"


def _ensure_role(aws: AwsCli, role: str, bucket: str, project: str, account: str, region: str) -> str:
    """Create or update the CodeBuild service role and return its ARN.

    The role may write its own logs and put objects under the bucket's layers/ prefix only.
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
        time.sleep(10)  # IAM is eventually consistent: CodeBuild may not see a brand-new role at once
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
    for attempt in range(4):  # a brand-new role can still be propagating
        result = aws.run("codebuild", verb, "--name", project, *common)
        if result.returncode == 0:
            return
        time.sleep(10 * (attempt + 1))
    raise LifecycleError(f"unable to {verb} {project}: {result.stderr.strip()[:300]}")


def _run_build(aws: AwsCli, project: str, s3_uri: str) -> str:
    """Start the build and wait for it; return the final status."""
    override = json.dumps([{"name": "LAYER_S3_URI", "value": s3_uri, "type": "PLAINTEXT"}])
    build_id = aws.text(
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
    if _run_build(aws, project, f"s3://{bucket}/{key}") != "SUCCEEDED":
        raise LifecycleError(f"layer build failed: see CloudWatch log group /aws/codebuild/{project}")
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
