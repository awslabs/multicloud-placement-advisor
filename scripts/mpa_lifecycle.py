"""Shared pieces of the cross-platform lifecycle scripts: deploy.py, cleanup.py and build_layer.py.

The scripts let the app be installed from Windows as well as macOS and Linux. They use only the Python
standard library and call the AWS CLI, pip and npm as subprocesses with argument lists (never a shell), so
credentials, profiles and credential_process behave exactly as they do from a terminal. This module holds the
supported regions, argument parsing, the ``AwsCli`` wrapper, the deployment bucket's name, tags and
versioning, and the typed confirmation.

Errors are raised as `LifecycleError` and printed as `ERROR: <message>` with exit code 1.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import NamedTuple, TextIO

SUPPORTED_REGIONS = ("us-east-1", "eu-west-1", "ap-southeast-2", "ap-northeast-1")
STACK_PREFIX_PATTERN = re.compile(r"^[a-z][a-z0-9-]{0,30}[a-z0-9]$")
ACCOUNT_PATTERN = re.compile(r"^[0-9]{12}$")


class RegionProfile(NamedTuple):
    """The inference geography, Bedrock inference-profile prefix and bucket suffix for one supported region."""

    geography: str
    profile_prefix: str
    suffix: str


REGIONS: dict[str, RegionProfile] = {
    "us-east-1": RegionProfile("US", "us", "use1"),
    "eu-west-1": RegionProfile("EU", "eu", "euw1"),
    "ap-southeast-2": RegionProfile("AU", "au", "aps2"),
    "ap-northeast-1": RegionProfile("JP", "jp", "apn1"),
}

# The model families the app supports: Claude Sonnet, Claude Opus and GPT, as model ids without an inference-profile
# prefix. The template's BedrockModel AllowedPattern and its Bedrock IAM policy use the same families, so a new
# version in a family deploys with no template change (tests/infrastructure/test_template.py checks they agree).
MODEL_FAMILIES: tuple[str, ...] = ("anthropic.claude-sonnet-", "anthropic.claude-opus-", "openai.gpt-")
# The same text as the template's AllowedPattern, so the scripts and CloudFormation accept the same ids.
MODEL_PATTERN = re.compile(r"^(anthropic\.claude-(sonnet|opus)|openai\.gpt)-[a-z0-9][a-z0-9.:-]*$")

# The models proven with the app's AI evals; the README's "Models tested" table names the same models. A model in a
# supported family that is not listed here deploys, and the scripts say it is untested.
DEFAULT_MODEL = "anthropic.claude-sonnet-4-6"
TESTED_MODELS: tuple[str, ...] = (
    DEFAULT_MODEL,
    "anthropic.claude-sonnet-4-5-20250929-v1:0",
    "anthropic.claude-sonnet-5",
    "anthropic.claude-sonnet-5-5",
    "anthropic.claude-opus-4-6-v1",
    "anthropic.claude-opus-4-7",
    "anthropic.claude-opus-4-8",
    "anthropic.claude-opus-5",
    "openai.gpt-5.4",
    "openai.gpt-5.5",
    "openai.gpt-5.6-luna",
    "openai.gpt-5.6-sol",
    "openai.gpt-5.6-terra",
    "openai.gpt-6-astra",
    "openai.gpt-6-luna",
    "openai.gpt-6-sol",
    "openai.gpt-6.1-sol",
    "openai.gpt-6.1-terra",
)
GLOBAL_PROFILE_PREFIX = "global"


def inference_profile(region: str, model: str, global_inference: bool = False) -> str:
    """Return the Bedrock inference profile id for ``model`` in ``region``.

    Args:
        region: a supported deployment region (a key of REGIONS).
        model: a model id from TESTED_MODELS, without a profile prefix.
        global_inference: use the global profile instead of the region's geography profile.

    Returns:
        ``<prefix>.<model>``, for example ``eu.anthropic.claude-sonnet-4-6`` or ``global.openai.gpt-5.5``.
    """
    prefix = GLOBAL_PROFILE_PREFIX if global_inference else REGIONS[region].profile_prefix
    return f"{prefix}.{model}"


def validate_model(model: str) -> str:
    """Return ``model`` when it is in a supported family; raise LifecycleError otherwise."""
    if not MODEL_PATTERN.match(model):
        raise LifecycleError(
            "--model must be a Claude Sonnet, Claude Opus or GPT model id without an inference-profile prefix, "
            f"for example {DEFAULT_MODEL}"
        )
    return model


def model_tested_note(model: str) -> str:
    """Return how the scripts describe a model: tested, or untested with what to do about it."""
    if model in TESTED_MODELS:
        return "tested"
    return "UNTESTED: not in the README's Models tested table; run the AI evals before relying on its results"


# The Lambda's Python version and the wheel platforms its package is built for, most preferred first. pip takes a
# manylinux2014 wheel when a package has one and falls back to manylinux_2_28 (Pillow publishes only those from 12.3.0);
# the Lambda runs on Amazon Linux 2023. scripts/deploy.py installs with these and scripts/lock_requirements.py
# resolves with them, so the lock lists what a deploy installs.
LAMBDA_PYTHON_VERSION = "3.13"
LAMBDA_WHEEL_PLATFORMS = ("manylinux2014_x86_64", "manylinux_2_28_x86_64")


class LifecycleError(Exception):
    """A lifecycle script failure; the message is shown to the user as `ERROR: <message>`."""


# The oldest Node.js the scripts accept. Vite 8 needs Node.js 20.19 or newer (or 22.12 or newer), and jsdom 31, which
# the frontend tests run in, needs 22.22.2 or newer (or 24.15 or newer), so the scripts require 24.15, the current
# long-term-support line. The Tests workflow runs Node.js 24.
NODE_MINIMUM = (24, 15)
# What the scripts pass to `node -p`: the full version, such as 24.15.0.
NODE_VERSION_EXPRESSION = "process.versions.node"


def require_node_version(version: str) -> None:
    """Raise LifecycleError unless `version` (from `node -p process.versions.node`) is NODE_MINIMUM or newer."""
    found = version.strip()
    parts = found.split(".")
    if len(parts) < 2 or not parts[0].isdigit() or not parts[1].isdigit():
        raise LifecycleError(f"Node.js returned an invalid version: {found}")
    if (int(parts[0]), int(parts[1])) < NODE_MINIMUM:
        raise LifecycleError(f"Node.js {NODE_MINIMUM[0]}.{NODE_MINIMUM[1]} or newer is required; found v{found}")


class CommandResult(NamedTuple):
    """The outcome of one subprocess call."""

    returncode: int
    stdout: str
    stderr: str


# A runner executes one argument list. ``capture`` False streams output to the terminal.
Runner = Callable[[Sequence[str], bool, dict[str, str]], CommandResult]


def subprocess_runner(argv: Sequence[str], capture: bool, env: dict[str, str]) -> CommandResult:
    """Run ``argv`` without a shell; capture stdout/stderr as text when ``capture`` is True."""
    completed = subprocess.run(
        list(argv),
        env=env,
        text=True,
        check=False,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )
    return CommandResult(completed.returncode, completed.stdout or "", completed.stderr or "")


def find_executable(name: str) -> str:
    """Return the full path of a required command (``npm`` resolves to ``npm.cmd`` on Windows)."""
    path = shutil.which(name)
    if not path:
        raise LifecycleError(f"required command not found: {name}")
    return path


@dataclass
class Positionals:
    """The three optional leading positionals shared by deploy and cleanup."""

    environment: str = "dev"
    stack_prefix: str = "mcp-agent"
    region: str = "us-east-1"


def split_positionals(argv: Sequence[str]) -> tuple[Positionals, list[str]]:
    """Take up to three leading non-option arguments (environment, stack-prefix, region)."""
    values = Positionals()
    rest = list(argv)
    for field in ("environment", "stack_prefix", "region"):
        if rest and not rest[0].startswith("--") and rest[0] != "-h":
            setattr(values, field, rest.pop(0))
    return values, rest


def option_value(rest: list[str], flag: str, message: str) -> str:
    """Pop the value that follows ``flag`` (already popped) or fail with ``message``."""
    if not rest:
        raise LifecycleError(message)
    return rest.pop(0)


def validate_target(values: Positionals) -> RegionProfile:
    """Enforce dev-only, the four-region allowlist and the stack-prefix shape; return the region profile."""
    if values.environment != "dev":
        raise LifecycleError("environment must be dev")
    if values.region not in REGIONS:
        raise LifecycleError(f"unsupported region '{values.region}'; supported regions: {', '.join(SUPPORTED_REGIONS)}")
    if not STACK_PREFIX_PATTERN.match(values.stack_prefix):
        raise LifecycleError(
            "stack-prefix must be 2-32 lowercase letters, digits, or hyphens; it must start with a letter "
            "and end with a letter or digit"
        )
    return REGIONS[values.region]


def default_profile() -> str:
    """Return the AWS profile from the environment: AWS_PROFILE, then AWS_DEFAULT_PROFILE, else ""."""
    return os.environ.get("AWS_PROFILE") or os.environ.get("AWS_DEFAULT_PROFILE") or ""


class AwsCli:
    """Runs ``aws`` with the deployment's region, profile and no pager on every call."""

    def __init__(self, region: str, profile: str, runner: Runner, aws_path: str = "aws") -> None:
        self.base = [aws_path, "--region", region, "--no-cli-pager"] + (["--profile", profile] if profile else [])
        self.runner = runner
        self.env = {**os.environ, "AWS_PAGER": ""}

    def run(self, *args: str, capture: bool = True) -> CommandResult:
        """Run one AWS CLI command and return its result (the caller decides what a failure means)."""
        return self.runner(self.base + list(args), capture, self.env)

    def text(self, *args: str, failure: str) -> str:
        """Run a command that must succeed and return its stripped stdout; fail with ``failure`` otherwise."""
        result = self.run(*args)
        if result.returncode != 0:
            if result.stderr.strip():
                print(result.stderr.strip(), file=sys.stderr)
            raise LifecycleError(failure)
        return result.stdout.strip()

    def must(self, *args: str, failure: str, capture: bool = True) -> None:
        """Run a command that must succeed; fail with ``failure`` otherwise."""
        result = self.run(*args, capture=capture)
        if result.returncode != 0:
            if capture and result.stderr.strip():
                print(result.stderr.strip(), file=sys.stderr)
            raise LifecycleError(failure)


def caller_identity(aws: AwsCli) -> tuple[str, str]:
    """Return (account, arn) of the caller; the scripts' first AWS call, read-only."""
    raw = aws.text(
        "sts",
        "get-caller-identity",
        "--query",
        "[Account,Arn]",
        "--output",
        "text",
        failure="unable to resolve AWS caller identity",
    )
    account, _, arn = raw.partition("\t")
    if not ACCOUNT_PATTERN.match(account):
        raise LifecycleError("AWS CLI returned an invalid account ID")
    return account, arn


def deployment_bucket_name(values: Positionals, region: RegionProfile, account: str) -> str:
    """Return the name of the deployment artifact bucket (outside the stack); us-east-1 has no region suffix."""
    if values.region == "us-east-1":
        return f"{values.stack_prefix}-deploy-{values.environment}-{account}"
    return f"{values.stack_prefix}-deploy-{values.environment}-{region.suffix}-{account}"


# The deployment artifact bucket is created outside the stack, so deploy.py tags it with the stack it belongs
# to and cleanup.py deletes it only when the tag matches.
DEPLOYMENT_BUCKET_TAG = "mpa:stack"


def bucket_tags(aws: AwsCli, bucket: str, account: str) -> dict[str, str]:
    """Return the bucket's tags ({} when it has none: S3 answers NoSuchTagSet)."""
    result = aws.run(
        "s3api", "get-bucket-tagging", "--bucket", bucket, "--expected-bucket-owner", account, "--output", "json"
    )
    if result.returncode != 0:
        if "NoSuchTagSet" in result.stderr:
            return {}
        raise LifecycleError(f"unable to read the tags of {bucket}: {result.stderr.strip()[:200]}")
    tag_set = (json.loads(result.stdout) if result.stdout.strip() else {}).get("TagSet") or []
    return {t["Key"]: t["Value"] for t in tag_set}


# Old object versions in the deployment artifact bucket are deleted after this many days. A Lambda layer
# version keeps its own copy of the zip once created, so expiring an old S3 version never breaks a stack.
NONCURRENT_VERSION_DAYS = 30


def ensure_bucket_versioning(aws: AwsCli, bucket: str, account: str) -> None:
    """Turn on versioning in the deployment artifact bucket and expire old versions after NONCURRENT_VERSION_DAYS.

    Both calls are idempotent, so every deployment makes them. Versioning gives a rebuilt layer zip a new
    version id, which is what makes CloudFormation attach it.
    """
    aws.must(
        "s3api",
        "put-bucket-versioning",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        account,
        "--versioning-configuration",
        "Status=Enabled",
        failure=f"unable to enable versioning on {bucket}",
    )
    lifecycle = json.dumps(
        {
            "Rules": [
                {
                    "ID": "expire-noncurrent-versions",
                    "Status": "Enabled",
                    "Filter": {"Prefix": ""},
                    "NoncurrentVersionExpiration": {"NoncurrentDays": NONCURRENT_VERSION_DAYS},
                }
            ]
        }
    )
    aws.must(
        "s3api",
        "put-bucket-lifecycle-configuration",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        account,
        "--lifecycle-configuration",
        lifecycle,
        failure=f"unable to set the lifecycle on {bucket}",
    )


def object_version(aws: AwsCli, bucket: str, key: str, account: str) -> str:
    """Return the S3 version id of ``key``.

    Raises LifecycleError when the object has none (it was written while the bucket's versioning was off).
    """
    version = aws.text(
        "s3api",
        "head-object",
        "--bucket",
        bucket,
        "--key",
        key,
        "--expected-bucket-owner",
        account,
        "--query",
        "VersionId",
        "--output",
        "text",
        failure=f"unable to read the version of s3://{bucket}/{key}",
    ).strip()
    if version in ("", "None", "null"):
        raise LifecycleError(
            f"s3://{bucket}/{key} has no S3 version id (it was uploaded while the bucket was not versioned); "
            "rebuild it with `python scripts/build_layer.py [environment] [stack-prefix] [region] --profile "
            "PROFILE --force`, then deploy again"
        )
    return version


def bucket_region(aws: AwsCli, bucket: str, account: str, failure: str) -> str:
    """Return the bucket's region; S3 answers an empty LocationConstraint for us-east-1 and "EU" for eu-west-1."""
    location = aws.text(
        "s3api",
        "get-bucket-location",
        "--bucket",
        bucket,
        "--expected-bucket-owner",
        account,
        "--query",
        "LocationConstraint",
        "--output",
        "text",
        failure=failure,
    )
    if location in ("", "None", "null"):
        return "us-east-1"
    return "eu-west-1" if location == "EU" else location


def confirm_exact(
    prompt: str,
    expected: str,
    *,
    not_interactive: str,
    mismatch: str,
    stdin: TextIO | None = None,
    stderr_prompt: bool = False,
) -> None:
    """Require the user to type ``expected`` exactly; refuse when not attached to a terminal."""
    stream = stdin or sys.stdin
    if not stream.isatty():
        raise LifecycleError(not_interactive)
    print(file=sys.stderr if stderr_prompt else sys.stdout)
    print(prompt, file=sys.stderr if stderr_prompt else sys.stdout)
    print(f'Type exactly "{expected}": ', end="", flush=True)
    if stream.readline().rstrip("\r\n") != expected:
        raise LifecycleError(mismatch)


def run_main(main: Callable[[list[str]], int], argv: list[str] | None = None) -> int:
    """Run an entry point, turning a LifecycleError into `ERROR: <message>` on stderr and exit code 1.

    Ctrl+C prints `ERROR: interrupted` and returns 130.
    """
    try:
        return main(list(sys.argv[1:] if argv is None else argv))
    except LifecycleError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nERROR: interrupted", file=sys.stderr)
        return 130
