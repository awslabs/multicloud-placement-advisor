#!/usr/bin/env python3
"""Secure deployment entry point for the Multicloud Placement Advisor (cross-platform).

Runs on Windows, macOS and Linux with Python 3.13+ and the AWS CLI v2, Node.js 20+ and npm. It guarantees:

  * no AWS mutation happens before the caller identity is resolved, any typed confirmation is given and the
    Bedrock inference profile preflight passes;
  * the Lambda is packaged with Linux (manylinux2014_x86_64) wheels whatever OS builds it;
  * the artifact bucket is created private and encrypted, and tagged with the stack name for cleanup.py;
  * the stack is deployed with the environment, authentication and inference mode shown in the summary.

Steps: package the Lambda, prepare the artifact bucket (and the PDF layer, scripts/build_layer.py), deploy the
CloudFormation stack, upload the configuration files in data/ to the config bucket, read its outputs, provision the Cognito login user, build and upload the frontend, and
invalidate CloudFront.

Usage:  python scripts/deploy.py [environment] [stack-prefix] [region] [options]   (see --help)
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_layer import ensure_layer  # noqa: E402
from mpa_lifecycle import (  # noqa: E402  (the sibling module is imported after the path is set)
    DEFAULT_MODEL,
    DEPLOYMENT_BUCKET_TAG,
    LAMBDA_PYTHON_VERSION,
    LAMBDA_WHEEL_PLATFORMS,
    AwsCli,
    LifecycleError,
    Positionals,
    RegionProfile,
    Runner,
    bucket_region,
    bucket_tags,
    caller_identity,
    confirm_exact,
    default_profile,
    deployment_bucket_name,
    ensure_bucket_versioning,
    find_executable,
    inference_profile,
    model_tested_note,
    object_version,
    option_value,
    run_main,
    split_positionals,
    subprocess_runner,
    validate_model,
    validate_target,
)

APP_DIR = (
    Path(__file__).resolve().parents[1] / "app"
)  # the application this script deploys or runs (scripts/ sits beside app/)
PROJECT_ROOT = APP_DIR.parent
EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
LAMBDA_SOURCE_DIRS = (
    (APP_DIR / "backend" / "app", "app"),
    (APP_DIR / "backend" / "prompts", "prompts"),
    (PROJECT_ROOT / "src", "src"),
    (PROJECT_ROOT / "data", "data"),
)
# The configuration files every deploy uploads to the config bucket under CONFIG_BASE_PREFIX: the base the API
# reads (app/backend/app/config_loader.py BASE_FILES; tests/lifecycle/test_deploy.py checks the two match).
# An administrator's changes live in config-overrides.json in the same bucket, which a deploy never writes.
CONFIG_BASE_PREFIX = "base/"
CONFIG_UPLOAD_FILES = (
    "drivers.json",
    "factors.json",
    "questions.json",
    "requirements.json",
    "model_config.json",
    "synergies.json",
    "explanations.json",
    "providers.json",
)

USAGE = """Usage: python scripts/deploy.py [environment] [stack-prefix] [region] [options]
       (python3 on macOS and Linux)

Positionals:
  environment                 dev only (default: dev)
  stack-prefix                lowercase resource prefix (default: mcp-agent)
  region                      deployment region (default: us-east-1)
                              supported: us-east-1, eu-west-1,
                              ap-southeast-2, ap-northeast-1

Options:
  --profile PROFILE           AWS CLI profile to use for every AWS command
  --user-email EMAIL          Create or reuse this Cognito login user and send
                              an invitation when the user is not yet confirmed
  --model MODEL               The Bedrock model the AI steps use: a Claude Sonnet,
                              Claude Opus or GPT model id without a profile prefix
                              (default: anthropic.claude-sonnet-4-6); every deploy
                              without this flag uses the default
  --allow-global-inference    Explicitly use the global Bedrock inference profile
                              instead of the region's geography profile
  --log-raw-model-output      Debug only: log the raw AI output behind every failed
                              check to CloudWatch (it quotes the users' answers);
                              every deploy without this flag turns it off
  --enable-auth               Explicitly retain the secure authentication default
  --allow-unauthenticated-public-access
                              Disable Cognito and expose the API publicly; requires
                              typed confirmation unless the CI acknowledgement is used
  --ci-acknowledge-unauthenticated-public-access
                              Non-interactive public-access acknowledgement; requires
                              the public-access flag
  -h, --help                  Show this help

Example:
  python scripts/deploy.py dev mcp-agent us-east-1 --user-email owner@example.com
"""


@dataclass
class DeployOptions:
    """Parsed deploy flags."""

    profile: str = ""
    user_email: str = ""
    enable_auth: bool = True
    allow_public: bool = False
    ci_ack_public: bool = False
    allow_global_inference: bool = False
    log_raw_model_output: bool = False
    model: str = DEFAULT_MODEL
    show_help: bool = False


def parse_args(argv: Sequence[str]) -> tuple[Positionals, DeployOptions]:
    """Parse positionals and flags (unknown flags fail closed)."""
    values, rest = split_positionals(argv)
    opts = DeployOptions(profile=default_profile())
    while rest:
        arg = rest.pop(0)
        if arg == "--profile":
            opts.profile = option_value(rest, arg, "--profile requires a value")
        elif arg == "--user-email":
            opts.user_email = option_value(rest, arg, "--user-email requires a value")
        elif arg == "--model":
            opts.model = option_value(rest, arg, "--model requires a value")
        elif arg == "--allow-global-inference":
            opts.allow_global_inference = True
        elif arg == "--log-raw-model-output":
            opts.log_raw_model_output = True
        elif arg == "--enable-auth":
            opts.enable_auth = True
        elif arg == "--allow-unauthenticated-public-access":
            opts.enable_auth, opts.allow_public = False, True
        elif arg == "--ci-acknowledge-unauthenticated-public-access":
            opts.ci_ack_public = True
        elif arg in ("-h", "--help"):
            opts.show_help = True
            return values, opts
        else:
            raise LifecycleError(f"unknown argument: {arg}")
    return values, opts


def validate_options(opts: DeployOptions) -> None:
    """Reject invalid flag combinations and an untested model before any AWS access."""
    validate_model(opts.model)
    if opts.user_email:
        if not EMAIL_PATTERN.match(opts.user_email):
            raise LifecycleError("--user-email is not a valid email address")
        if opts.allow_public:
            raise LifecycleError("--user-email cannot be used with --allow-unauthenticated-public-access")
    if opts.ci_ack_public and not opts.allow_public:
        raise LifecycleError("the CI public-access acknowledgement requires --allow-unauthenticated-public-access")


@dataclass
class Tools:
    """Resolved executables (full paths, so Windows .cmd shims work)."""

    aws: str
    npm: str
    python: str


def check_tools(runner: Runner) -> Tools:
    """Find aws, node and npm, and require Node.js 20 or newer."""
    aws, node, npm = find_executable("aws"), find_executable("node"), find_executable("npm")
    result = runner([node, "-p", "process.versions.node.split('.')[0]"], True, dict(os.environ))
    major = result.stdout.strip()
    if result.returncode != 0:
        raise LifecycleError("unable to determine the Node.js version")
    if not major.isdigit():
        raise LifecycleError(f"Node.js returned an invalid major version: {major}")
    if int(major) < 20:
        raise LifecycleError(f"Node.js 20 or newer is required; found v{major}")
    return Tools(aws=aws, npm=npm, python=sys.executable)


@dataclass
class Plan:
    """Everything derived before the first AWS mutation."""

    values: Positionals
    opts: DeployOptions
    region: RegionProfile
    account: str
    arn: str

    @property
    def stack_name(self) -> str:
        """Return the stack name: ``<stack-prefix>-<environment>``."""
        return f"{self.values.stack_prefix}-{self.values.environment}"

    @property
    def inference_mode(self) -> str:
        """Return "global" with --allow-global-inference, else "regional"."""
        return "global" if self.opts.allow_global_inference else "regional"

    @property
    def model_id(self) -> str:
        """Return the Bedrock inference profile for the model: the global one, or the region's geography one."""
        return inference_profile(self.values.region, self.opts.model, self.opts.allow_global_inference)

    @property
    def auth_mode(self) -> str:
        """Return the authentication mode as the summary prints it."""
        return "Cognito JWT authentication required" if self.opts.enable_auth else "UNAUTHENTICATED PUBLIC ACCESS"


def print_summary(plan: Plan) -> None:
    """Print the pre-deployment summary."""
    rows = [
        ("Environment", plan.values.environment),
        ("Stack", plan.stack_name),
        ("Region", plan.values.region),
        ("Geography", plan.region.geography),
        ("Inference mode", plan.inference_mode),
        ("Bedrock model", f"{plan.opts.model} ({model_tested_note(plan.opts.model)})"),
        ("Bedrock profile", plan.model_id),
        ("AWS profile", plan.opts.profile or "<default credential chain>"),
        ("Caller account", plan.account),
        ("Caller ARN", plan.arn),
        ("Authentication", plan.auth_mode),
        ("Login user", plan.opts.user_email or "<not requested>"),
        ("Raw AI logging", "ON (debug: quotes users' answers)" if plan.opts.log_raw_model_output else "off"),
    ]
    print("=" * 44 + "\n Multicloud Placement Advisor Deployment\n" + "=" * 44)
    for label, value in rows:
        print(f" {label + ':':<17}{value}")
    print("=" * 44)


def confirm_public_access(plan: Plan) -> None:
    """Warn about public mode and require the typed confirmation unless the CI acknowledgement was given."""
    if not plan.opts.allow_public:
        return
    print(
        "\nWARNING: Cognito will be disabled. Anyone who can reach the API URL can invoke the API and incur "
        "Bedrock/AWS charges.",
        file=sys.stderr,
    )
    if not plan.opts.ci_ack_public:
        confirm_exact(
            f"Confirm unauthenticated public access for account {plan.account}.",
            f"ALLOW PUBLIC ACCESS TO {plan.stack_name} IN {plan.account}",
            not_interactive="interactive confirmation is required; use the documented CI acknowledgement for automation",
            mismatch="confirmation did not match; no AWS resources were changed",
        )


def preflight_bedrock(aws: AwsCli, plan: Plan) -> None:
    """Read-only check that the inference profile is usable; the last step before any mutation."""
    print(f"\nVerifying Bedrock inference profile availability in {plan.values.region}...")
    aws.must(
        "bedrock",
        "get-inference-profile",
        "--inference-profile-identifier",
        plan.model_id,
        failure=f"Bedrock inference profile '{plan.model_id}' is unavailable in source region "
        f"'{plan.values.region}' or is not accessible to the selected credentials",
    )


def package_lambda(runner: Runner, tools: Tools) -> None:
    """Step 1: install Linux wheels for the Lambda runtime and copy the app sources into the package dir.

    ``--no-compile``: pip would otherwise write .pyc files for the Python running this script (not the
    Lambda's 3.13), which the runtime ignores and which bloat the package.
    """
    print("\nStep 1/7: Packaging backend Lambda locally...")
    package_dir = APP_DIR / "backend" / "package"
    shutil.rmtree(package_dir, ignore_errors=True)
    package_dir.mkdir(parents=True)
    result = runner(
        [
            tools.python,
            "-m",
            "pip",
            "install",
            "-r",
            str(APP_DIR / "backend" / "requirements.txt"),
            "-t",
            str(package_dir),
            "--quiet",
            "--upgrade",
            "--no-compile",
            *[arg for platform in LAMBDA_WHEEL_PLATFORMS for arg in ("--platform", platform)],
            "--only-binary=:all:",
            "--python-version",
            LAMBDA_PYTHON_VERSION,
        ],
        False,
        dict(os.environ),
    )
    if result.returncode != 0:
        raise LifecycleError("pip could not install the Lambda dependencies")
    for source, name in LAMBDA_SOURCE_DIRS:
        shutil.copytree(source, package_dir / name, ignore=shutil.ignore_patterns("__pycache__"))


def ensure_deploy_bucket(aws: AwsCli, plan: Plan) -> str:
    """Step 2: reuse the artifact bucket if it is ours and in-region, else create it private and encrypted."""
    print("Step 2/7: Preparing the deployment artifact bucket...")
    bucket = deployment_bucket_name(plan.values, plan.region, plan.account)
    if aws.run("s3api", "head-bucket", "--bucket", bucket, "--expected-bucket-owner", plan.account).returncode == 0:
        location = bucket_region(
            aws, bucket, plan.account, failure=f"unable to determine region for existing deployment bucket: {bucket}"
        )
        if location != plan.values.region:
            raise LifecycleError(
                f"existing deployment bucket '{bucket}' is in '{location}', not requested region "
                f"'{plan.values.region}'"
            )
        tag_deploy_bucket(aws, bucket, plan)
        ensure_bucket_versioning(aws, bucket, plan.account)
        return bucket
    print(f"Creating deployment bucket: {bucket}")
    location_args = (
        []
        if plan.values.region == "us-east-1"
        else ["--create-bucket-configuration", f"LocationConstraint={plan.values.region}"]
    )
    aws.must("s3api", "create-bucket", "--bucket", bucket, *location_args, failure=f"unable to create {bucket}")
    # A new bucket can briefly answer NoSuchBucket; the CLI's waiter polls until it exists.
    aws.must(
        "s3api",
        "wait",
        "bucket-exists",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        plan.account,
        failure=f"bucket {bucket} was created but did not become available",
    )
    aws.must(
        "s3api",
        "put-public-access-block",
        "--bucket",
        bucket,
        "--public-access-block-configuration",
        "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true",
        failure=f"unable to block public access on {bucket}",
    )
    aws.must(
        "s3api",
        "put-bucket-encryption",
        "--bucket",
        bucket,
        "--server-side-encryption-configuration",
        '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}',
        failure=f"unable to enable encryption on {bucket}",
    )
    tag_deploy_bucket(aws, bucket, plan)
    ensure_bucket_versioning(aws, bucket, plan.account)
    return bucket


def tag_deploy_bucket(aws: AwsCli, bucket: str, plan: Plan) -> None:
    """Tag the artifact bucket with its stack (``mpa:stack``), keeping any other tags, so cleanup.py can find it.

    Nothing is written when the tag is already right.
    """
    tags = bucket_tags(aws, bucket, plan.account)
    if tags.get(DEPLOYMENT_BUCKET_TAG) == plan.stack_name:
        return
    tags[DEPLOYMENT_BUCKET_TAG] = plan.stack_name
    tagging = json.dumps({"TagSet": [{"Key": k, "Value": v} for k, v in sorted(tags.items())]})
    aws.must(
        "s3api",
        "put-bucket-tagging",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        plan.account,
        "--tagging",
        tagging,
        failure=f"unable to tag {bucket}",
    )


def app_version(runner: Runner) -> str:
    """Return the commit the package is built from (short hash, "-dirty" when tracked files have local changes).

    Returns "unknown" outside a git checkout. The analysis run record carries it (services/run_record.py).
    """
    env = dict(os.environ)
    head = runner(["git", "-C", str(PROJECT_ROOT), "rev-parse", "--short", "HEAD"], True, env)
    if head.returncode != 0 or not head.stdout.strip():
        return "unknown"
    dirty = runner(["git", "-C", str(PROJECT_ROOT), "status", "--porcelain", "--untracked-files=no"], True, env)
    return head.stdout.strip() + ("-dirty" if dirty.returncode == 0 and dirty.stdout.strip() else "")


def deploy_stack(aws: AwsCli, plan: Plan, bucket: str, packaged_template: Path, layer: tuple[str, str, str]) -> None:
    """Step 3: package the template (uploads the Lambda code) and deploy the stack. ``layer`` is the layer
    zip's (bucket, key, S3 version id): a rebuilt zip has a new version id, so CloudFormation attaches it."""
    print("Step 3/7: Packaging and deploying CloudFormation...")
    aws.must(
        "cloudformation",
        "package",
        "--template-file",
        str(APP_DIR / "infrastructure" / "cloudformation.yaml"),
        "--s3-bucket",
        bucket,
        "--s3-prefix",
        "lambda-packages",
        "--output-template-file",
        str(packaged_template),
        failure="CloudFormation package failed",
    )
    aws.must(
        "cloudformation",
        "deploy",
        "--template-file",
        str(packaged_template),
        "--stack-name",
        plan.stack_name,
        "--capabilities",
        "CAPABILITY_NAMED_IAM",
        "--parameter-overrides",
        f"Environment={plan.values.environment}",
        f"StackPrefix={plan.values.stack_prefix}",
        f"EnableAuth={'true' if plan.opts.enable_auth else 'false'}",
        f"InferenceMode={plan.inference_mode}",
        f"GlobalInferenceAcknowledged={'true' if plan.opts.allow_global_inference else 'false'}",
        f"BedrockModel={plan.opts.model}",
        f"AppVersion={app_version(aws.runner)}",
        f"LogRawModelOutput={'true' if plan.opts.log_raw_model_output else 'false'}",
        f"WeasyPrintLayerBucket={layer[0]}",
        f"WeasyPrintLayerKey={layer[1]}",
        f"WeasyPrintLayerObjectVersion={layer[2]}",
        "--no-fail-on-empty-changeset",
        failure="CloudFormation deploy failed",
        capture=False,
    )


def stack_output(aws: AwsCli, plan: Plan, key: str) -> str:
    """Return one stack output value ('' when absent)."""
    value = aws.text(
        "cloudformation",
        "describe-stacks",
        "--stack-name",
        plan.stack_name,
        "--query",
        f"Stacks[0].Outputs[?OutputKey=='{key}'].OutputValue | [0]",
        "--output",
        "text",
        failure=f"unable to read stack output {key}",
    )
    return "" if value == "None" else value


def read_outputs(aws: AwsCli, plan: Plan) -> dict[str, str]:
    """Step 4: read the outputs later steps need; a missing required output fails."""
    print("Step 4/7: Reading exact stack outputs...")
    required = {
        "API_URL": "ApiGatewayURL",
        "FRONTEND_BUCKET": "FrontendBucketName",
        "CLOUDFRONT_DIST_ID": "CloudFrontDistributionId",
        "CLOUDFRONT_URL": "CloudFrontURL",
        "AUTH_OUTPUT": "AuthenticationMode",
    }
    cognito = {
        "VITE_COGNITO_CLIENT_ID": "CognitoClientId",
        "VITE_COGNITO_ISSUER": "CognitoIssuer",
        "COGNITO_USER_POOL_ID": "CognitoUserPoolId",
    }
    outputs = {name: stack_output(aws, plan, key) for name, key in required.items()}
    _require(outputs, required, "required stack output is missing")
    outputs.update({name: "" for name in (*cognito, "VITE_COGNITO_DOMAIN")})
    if plan.opts.enable_auth:
        outputs.update({name: stack_output(aws, plan, key) for name, key in cognito.items()})
        outputs["VITE_COGNITO_DOMAIN"] = stack_output(aws, plan, "CognitoHostedUIDomain")
        _require(outputs, cognito, "required Cognito stack output is missing")
    return outputs


def _require(outputs: dict[str, str], names: dict[str, str], message: str) -> None:
    """Raise LifecycleError naming the first of ``names`` with no value in ``outputs``."""
    for name in names:
        if not outputs.get(name):
            raise LifecycleError(f"{message}: {name}")


def provision_login_user(aws: AwsCli, plan: Plan, pool_id: str) -> None:
    """Step 5: create the Cognito user (or resend an unaccepted invitation); never touch a confirmed user."""
    print("Step 5/7: Provisioning the Cognito login user...")
    email = plan.opts.user_email
    if not email:
        print("No --user-email supplied; no Cognito login user was requested.")
        return
    lookup = aws.run(
        "cognito-idp",
        "admin-get-user",
        "--user-pool-id",
        pool_id,
        "--username",
        email,
        "--query",
        "UserStatus",
        "--output",
        "text",
    )
    if lookup.returncode == 0:
        _report_existing_user(aws, pool_id, email, lookup.stdout.strip())
    elif "UserNotFoundException" in lookup.stderr:
        aws.must(
            "cognito-idp",
            "admin-create-user",
            "--user-pool-id",
            pool_id,
            "--username",
            email,
            "--user-attributes",
            f"Name=email,Value={email}",
            "Name=email_verified,Value=true",
            "--desired-delivery-mediums",
            "EMAIL",
            failure=f"unable to create Cognito user {email}",
        )
        print(f"A Cognito invitation was requested for new user {email}.")
    else:
        print(lookup.stderr, file=sys.stderr, end="")
        raise LifecycleError(f"unable to determine whether Cognito user {email} already exists")


def _report_existing_user(aws: AwsCli, pool_id: str, email: str, status: str) -> None:
    """Resend the invitation to a user who has not set a password yet; report any other existing user."""
    if status == "FORCE_CHANGE_PASSWORD":
        aws.must(
            "cognito-idp",
            "admin-create-user",
            "--user-pool-id",
            pool_id,
            "--username",
            email,
            "--message-action",
            "RESEND",
            "--desired-delivery-mediums",
            "EMAIL",
            failure=f"unable to resend the Cognito invitation to {email}",
        )
        print(f"A fresh Cognito invitation was requested for existing user {email}.")
    elif status == "CONFIRMED":
        print(f"Cognito user {email} is already confirmed; no invitation was sent.")
    else:
        print(f"Cognito user {email} already exists with status {status}; no invitation was sent.")


def build_and_upload_frontend(aws: AwsCli, runner: Runner, tools: Tools, outputs: dict[str, str]) -> None:
    """Step 6: build the frontend against this stack's API and Cognito, and upload it."""
    print("Step 6/7: Building and uploading the frontend...")
    frontend = APP_DIR / "frontend"
    env = {
        **os.environ,
        "VITE_API_URL": outputs["API_URL"],
        "VITE_COGNITO_CLIENT_ID": outputs["VITE_COGNITO_CLIENT_ID"],
        "VITE_COGNITO_ISSUER": outputs["VITE_COGNITO_ISSUER"],
        "VITE_COGNITO_DOMAIN": outputs["VITE_COGNITO_DOMAIN"],
    }
    for npm_args, failure in ((["ci", "--quiet"], "npm ci failed"), (["run", "build"], "frontend build failed")):
        if runner([tools.npm, "--prefix", str(frontend), *npm_args], False, env).returncode != 0:
            raise LifecycleError(failure)
    dist, bucket = frontend / "dist", outputs["FRONTEND_BUCKET"]
    aws.must(
        "s3",
        "sync",
        f"{dist}{os.sep}",
        f"s3://{bucket}/",
        "--delete",
        "--cache-control",
        "public, max-age=31536000, immutable",
        "--exclude",
        "index.html",
        failure="frontend upload failed",
        capture=False,
    )
    aws.must(
        "s3",
        "cp",
        str(dist / "index.html"),
        f"s3://{bucket}/index.html",
        "--cache-control",
        "public, max-age=60",
        failure="index.html upload failed",
        capture=False,
    )


def upload_config_files(aws: AwsCli, config_bucket: str) -> None:
    """Upload the configuration files (CONFIG_UPLOAD_FILES) from data/ to the config bucket under base/.

    They replace the previous deploy's base; the administrators' changes (config-overrides.json) are left as they
    are. Raises LifecycleError when a file is missing from data/ or an upload fails.
    """
    if not config_bucket:
        raise LifecycleError("the stack has no ConfigBucketName output")
    print("Uploading the configuration files to the config bucket...")
    for name in CONFIG_UPLOAD_FILES:
        path = PROJECT_ROOT / "data" / name
        if not path.is_file():
            raise LifecycleError(f"data/{name} is missing")
        aws.must(
            "s3",
            "cp",
            str(path),
            f"s3://{config_bucket}/{CONFIG_BASE_PREFIX}{name}",
            "--content-type",
            "application/json",
            failure=f"unable to upload {name} to the config bucket",
        )


def invalidate_cdn(aws: AwsCli, distribution_id: str) -> None:
    """Step 7: invalidate the CloudFront cache so the new frontend is served."""
    print("Step 7/7: Invalidating CloudFront...")
    aws.must(
        "cloudfront",
        "create-invalidation",
        "--distribution-id",
        distribution_id,
        "--paths",
        "/*",
        failure="CloudFront invalidation failed",
    )


def print_done(plan: Plan, outputs: dict[str, str], bucket: str) -> None:
    """Print the completion summary."""
    rows = [
        ("Application", outputs["CLOUDFRONT_URL"]),
        ("API", outputs["API_URL"]),
        ("Authentication", outputs["AUTH_OUTPUT"]),
        ("Login user", plan.opts.user_email or "<not requested>"),
        ("Deployment S3", f"{bucket} (not stack-managed)"),
    ]
    print("=" * 44 + "\n Deployment complete\n" + "=" * 44)
    for label, value in rows:
        print(f" {label + ':':<17}{value}")
    print("=" * 44)


def prepare(argv: Sequence[str], runner: Runner) -> tuple[Plan, AwsCli, Tools] | None:
    """Run everything up to and including the read-only preflight; return None when only --help was asked for."""
    values, opts = parse_args(argv)
    if opts.show_help:
        print(USAGE, end="")
        return None
    region = validate_target(values)
    validate_options(opts)
    tools = check_tools(runner)
    aws = AwsCli(values.region, opts.profile, runner, tools.aws)
    account, arn = caller_identity(aws)
    plan = Plan(values, opts, region, account, arn)
    print_summary(plan)
    confirm_public_access(plan)
    preflight_bedrock(aws, plan)
    return plan, aws, tools


def main(argv: list[str], runner: Runner = subprocess_runner) -> int:
    """Deploy one stack. No AWS mutation happens before `prepare` returns."""
    prepared = prepare(argv, runner)
    if prepared is None:
        return 0
    plan, aws, tools = prepared
    package_lambda(runner, tools)
    bucket = ensure_deploy_bucket(aws, plan)
    layer_bucket, layer_key = ensure_layer(aws, plan.values, plan.account, bucket)
    layer = (layer_bucket, layer_key, object_version(aws, layer_bucket, layer_key, plan.account))
    with tempfile.TemporaryDirectory() as tmp:
        deploy_stack(aws, plan, bucket, Path(tmp) / f"{plan.stack_name}-packaged.yaml", layer)
    upload_config_files(aws, stack_output(aws, plan, "ConfigBucketName"))
    outputs = read_outputs(aws, plan)
    provision_login_user(aws, plan, outputs["COGNITO_USER_POOL_ID"])
    build_and_upload_frontend(aws, runner, tools, outputs)
    invalidate_cdn(aws, outputs["CLOUDFRONT_DIST_ID"])
    print_done(plan, outputs, bucket)
    return 0


if __name__ == "__main__":
    sys.exit(run_main(main))
