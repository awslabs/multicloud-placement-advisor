"""scripts/deploy.py: argument rules, safety ordering and the exact commands each step runs."""

from __future__ import annotations

import json
import re

import pytest
from conftest import ACCOUNT, TTYInput, deploy, lifecycle

OUTPUTS = {
    "ApiGatewayURL": "https://api.example/dev",
    "FrontendBucketName": "fe-bucket",
    "CloudFrontDistributionId": "E123",
    "CloudFrontURL": "https://d.cloudfront.net",
    "AuthenticationMode": "Cognito JWT authentication required",
    "CognitoClientId": "client",
    "CognitoIssuer": "https://issuer",
    "CognitoHostedUIDomain": "auth.example",
    "CognitoUserPoolId": "us-east-1_pool",
    "ConfigBucketName": "cfg-bucket",
}


def _with_stack(runner, missing=()):
    """A runner that answers node, describe-stacks outputs, and a missing artifact bucket (create path)."""
    runner.on("node", out="24.15.0\n").on("s3api", "head-bucket", code=254)
    for key, value in OUTPUTS.items():
        runner.on(
            f"Stacks[0].Outputs[?OutputKey=='{key}'].OutputValue | [0]",
            out="None\n" if key in missing else f"{value}\n",
        )
    runner.on("--query", "VersionId", out="layer-version-1\n")
    return runner


@pytest.fixture
def no_packaging(monkeypatch):
    """Skip the filesystem work of step 1 (tested separately)."""
    calls = []
    monkeypatch.setattr(deploy, "package_lambda", lambda runner, tools: calls.append("packaged"))
    return calls


def _run(argv, runner):
    return lifecycle.run_main(lambda a: deploy.main(a, runner), argv)


# ---- argument rules (all before any command runs) ---------------------------------------------------


@pytest.mark.parametrize(
    "argv,message",
    [
        (["prod"], "environment must be dev"),
        (
            ["dev", "mcp-agent", "us-west-2"],
            "unsupported region 'us-west-2'; supported regions: us-east-1, eu-west-1, "
            "ap-southeast-2, ap-northeast-1",
        ),
        (["dev", "Bad_Prefix"], "stack-prefix must be 2-32"),
        (
            ["dev", "mcp-agent", "us-east-1", "--user-email", "not-an-email"],
            "--user-email is not a valid email address",
        ),
        (
            ["--user-email", "a@b.co", "--allow-unauthenticated-public-access"],
            "--user-email cannot be used with --allow-unauthenticated-public-access",
        ),
        (["--ci-acknowledge-unauthenticated-public-access"], "the CI public-access acknowledgement requires"),
        (["--ci-acknowledge-production-deploy"], "unknown argument: --ci-acknowledge-production-deploy"),
        (["--profile"], "--profile requires a value"),
        (["--model"], "--model requires a value"),
        (["--model", "anthropic.claude-instant-v1"], "--model must be a Claude Sonnet, Claude Opus or GPT model id"),
        (["--model", "us.anthropic.claude-sonnet-4-6"], "--model must be a Claude Sonnet, Claude Opus or GPT model id"),
    ],
)
def test_invalid_arguments_fail_before_any_command(argv, message, runner, capsys):
    assert _run(argv, runner) == 1
    assert message in capsys.readouterr().err
    assert runner.calls == []


def test_help_documents_the_flags_and_runs_nothing(runner, capsys):
    assert _run(["--help"], runner) == 0
    out = capsys.readouterr().out
    assert "--user-email EMAIL" in out and "--allow-global-inference" in out and "--log-raw-model-output" in out
    assert "--model MODEL" in out and f"(default: {lifecycle.DEFAULT_MODEL})" in out
    assert runner.calls == []


@pytest.mark.parametrize("version", ["18.20.4", "20.19.0", "22.22.2", "24.14.1"])
def test_node_older_than_24_15_is_rejected(version, runner, capsys):
    runner.on("node", out=f"{version}\n")
    assert _run([], runner) == 1
    assert f"Node.js 24.15 or newer is required; found v{version}" in capsys.readouterr().err
    assert runner.aws_calls() == []


@pytest.mark.parametrize("version", ["24.15.0", "24.16.0", "26.0.0"])
def test_node_24_15_or_newer_is_accepted(version):
    lifecycle.require_node_version(f"{version}\n")


@pytest.mark.parametrize("version", ["", "v22", "22", "twenty.two"])
def test_an_unreadable_node_version_is_rejected(version):
    with pytest.raises(lifecycle.LifecycleError, match="Node.js returned an invalid version"):
        lifecycle.require_node_version(version)


# ---- safety ordering ---------------------------------------------------------------------------------


def test_no_mutation_before_identity_and_bedrock_preflight(runner, no_packaging):
    _with_stack(runner)
    assert _run(["dev", "mcp-agent", "us-east-1", "--profile", "genai"], runner) == 0
    calls = runner.aws_calls()
    assert calls[0][:2] == ["sts", "get-caller-identity"]
    assert calls[1][:2] == ["bedrock", "get-inference-profile"]
    assert "us.anthropic.claude-sonnet-4-6" in calls[1]
    assert all(c[0] == "aws" and c[4:6] == ["--profile", "genai"] for c in runner.calls if c[0] == "aws")


def test_failed_bedrock_preflight_changes_nothing(runner, no_packaging, capsys):
    runner.on("node", out="24.15.0\n").on("bedrock", "get-inference-profile", code=255, err="AccessDenied")
    assert _run([], runner) == 1
    assert "Bedrock inference profile 'us.anthropic.claude-sonnet-4-6' is unavailable" in capsys.readouterr().err
    assert no_packaging == [] and [c[:2] for c in runner.aws_calls()] == [
        ["sts", "get-caller-identity"],
        ["bedrock", "get-inference-profile"],
    ]


def test_public_mode_without_a_terminal_fails_closed(runner, no_packaging, monkeypatch, capsys):
    runner.on("node", out="24.15.0\n")
    monkeypatch.setattr("sys.stdin", __import__("io").StringIO(""))
    assert _run(["--allow-unauthenticated-public-access"], runner) == 1
    assert "interactive confirmation is required" in capsys.readouterr().err
    assert [c[:2] for c in runner.aws_calls()] == [["sts", "get-caller-identity"]]


def test_public_mode_with_the_wrong_typed_confirmation_changes_nothing(runner, no_packaging, monkeypatch, capsys):
    runner.on("node", out="24.15.0\n")
    monkeypatch.setattr("sys.stdin", TTYInput("yes\n"))
    assert _run(["--allow-unauthenticated-public-access"], runner) == 1
    assert "confirmation did not match; no AWS resources were changed" in capsys.readouterr().err
    assert no_packaging == []


# ---- what each step runs ------------------------------------------------------------------------------


def test_new_artifact_bucket_is_created_private_and_encrypted(runner, no_packaging):
    _with_stack(runner)
    assert _run(["dev", "mcp-agent", "eu-west-1"], runner) == 0
    bucket = f"mcp-agent-deploy-dev-euw1-{ACCOUNT}"
    create = runner.aws_calls()[runner.index("s3api", "create-bucket")]
    assert bucket in create and "LocationConstraint=eu-west-1" in create
    assert runner.index("s3api", "put-public-access-block") > runner.index("s3api", "create-bucket")
    assert runner.index("s3api", "put-bucket-encryption") > runner.index("s3api", "create-bucket")


def test_existing_bucket_in_another_region_is_refused(runner, no_packaging, capsys):
    runner.on("node", out="24.15.0\n").on("get-bucket-location", out="None\n")
    assert _run(["dev", "mcp-agent", "eu-west-1"], runner) == 1
    assert "is in 'us-east-1', not requested region 'eu-west-1'" in capsys.readouterr().err
    assert runner.index("cloudformation", "deploy") == -1


def test_stack_is_deployed_with_the_same_parameters(runner, no_packaging):
    _with_stack(runner)
    assert _run(["--allow-global-inference"], runner) == 0
    call = runner.aws_calls()[runner.index("cloudformation", "deploy")]
    for expected in (
        "--stack-name",
        "mcp-agent-dev",
        "CAPABILITY_NAMED_IAM",
        "Environment=dev",
        "StackPrefix=mcp-agent",
        "EnableAuth=true",
        "InferenceMode=global",
        "GlobalInferenceAcknowledged=true",
        "LogRawModelOutput=false",
        "--no-fail-on-empty-changeset",
    ):
        assert expected in call
    assert any(arg.startswith("AppVersion=") for arg in call)
    preflight = runner.aws_calls()[runner.index("bedrock", "get-inference-profile")]
    assert "global.anthropic.claude-sonnet-4-6" in preflight
    assert "BedrockModel=anthropic.claude-sonnet-4-6" in call


def test_model_flag_selects_the_model_and_its_regional_profile(runner, no_packaging, capsys):
    """--model passes BedrockModel and preflights that model's profile in the region's geography."""
    _with_stack(runner)
    assert _run(["dev", "mcp-agent", "eu-west-1", "--model", "openai.gpt-5.5"], runner) == 0
    preflight = runner.aws_calls()[runner.index("bedrock", "get-inference-profile")]
    assert "eu.openai.gpt-5.5" in preflight
    assert "BedrockModel=openai.gpt-5.5" in runner.aws_calls()[runner.index("cloudformation", "deploy")]
    assert "openai.gpt-5.5 (tested)" in capsys.readouterr().out


def test_an_untested_model_in_a_supported_family_deploys_and_is_flagged(runner, no_packaging, capsys):
    """A new version in a supported family deploys with no template change; the summary says it is untested."""
    _with_stack(runner)
    assert _run(["--model", "anthropic.claude-opus-9"], runner) == 0
    assert "BedrockModel=anthropic.claude-opus-9" in runner.aws_calls()[runner.index("cloudformation", "deploy")]
    assert "anthropic.claude-opus-9 (UNTESTED" in capsys.readouterr().out


def test_raw_ai_output_logging_is_on_only_with_its_flag(runner, no_packaging, capsys):
    """--log-raw-model-output turns the debug log on for this deploy; every deploy without it turns it off."""
    _with_stack(runner)
    assert _run(["--log-raw-model-output"], runner) == 0
    assert "LogRawModelOutput=true" in runner.aws_calls()[runner.index("cloudformation", "deploy")]
    assert re.search(r"Raw AI logging: +ON \(debug", capsys.readouterr().out)


def test_the_weasyprint_layer_is_attached_from_the_deployment_bucket(runner, no_packaging):
    _with_stack(runner)
    assert _run([], runner) == 0
    call = runner.aws_calls()[runner.index("cloudformation", "deploy")]
    bucket = f"mcp-agent-deploy-dev-{ACCOUNT}"
    assert f"WeasyPrintLayerBucket={bucket}" in call
    key = next(a for a in call if a.startswith("WeasyPrintLayerKey="))
    assert re.fullmatch(r"WeasyPrintLayerKey=layers/weasyprint-[0-9a-f]{12}\.zip", key)
    assert runner.index("s3api", "head-object") < runner.index("cloudformation", "deploy")
    assert runner.index("codebuild", "start-build") == -1  # already built: no build


def test_the_artifact_bucket_is_versioned_with_old_versions_expired(runner, no_packaging):
    """Versioning gives a rebuilt layer zip a new version id; old versions expire after 30 days."""
    _with_stack(runner)
    assert _run([], runner) == 0
    versioning = runner.aws_calls()[runner.index("s3api", "put-bucket-versioning")]
    assert "Status=Enabled" in versioning
    lifecycle_call = runner.aws_calls()[runner.index("s3api", "put-bucket-lifecycle-configuration")]
    rules = json.loads(lifecycle_call[lifecycle_call.index("--lifecycle-configuration") + 1])["Rules"]
    assert rules[0]["NoncurrentVersionExpiration"] == {"NoncurrentDays": 30}
    assert runner.index("s3api", "put-bucket-versioning") < runner.index("cloudformation", "deploy")


def test_a_reused_artifact_bucket_is_versioned_too(runner, no_packaging):
    _with_stack(runner)
    runner.responders.insert(0, lambda argv: (0, "", "") if "head-bucket" in argv else None)
    runner.on("LocationConstraint", out="None\n")
    assert _run([], runner) == 0
    assert runner.index("s3api", "create-bucket") == -1
    assert runner.index("s3api", "put-bucket-versioning") > -1


def test_the_layer_zip_version_is_passed_to_the_stack(runner, no_packaging):
    """A rebuilt zip keeps its name but gets a new version id, which makes CloudFormation attach it."""
    _with_stack(runner)
    runner.responders.insert(
        0,
        lambda argv: (0, "3HL4kqtJlcpXroDTDmJ.rmSpXd3dIbrHY\n", "")
        if "head-object" in argv and "VersionId" in argv
        else None,
    )
    assert _run([], runner) == 0
    call = runner.aws_calls()[runner.index("cloudformation", "deploy")]
    assert "WeasyPrintLayerObjectVersion=3HL4kqtJlcpXroDTDmJ.rmSpXd3dIbrHY" in call


def test_a_layer_zip_without_a_version_stops_the_deployment(runner, no_packaging, capsys):
    """A zip uploaded before the bucket was versioned has no version id: deploy stops and says to rebuild it."""
    _with_stack(runner)
    runner.responders.insert(
        0, lambda argv: (0, "None\n", "") if "head-object" in argv and "VersionId" in argv else None
    )
    assert _run([], runner) == 1
    err = capsys.readouterr().err
    assert "has no S3 version id" in err and "build_layer.py" in err and "--force" in err
    assert runner.index("cloudformation", "deploy") == -1


def test_the_template_attaches_the_layer_by_its_object_version():
    template = (deploy.APP_DIR / "infrastructure" / "cloudformation.yaml").read_text()
    assert "  WeasyPrintLayerObjectVersion:\n    Type: String\n    MinLength: 1" in template
    assert "HasLayerObjectVersion" not in template
    assert "S3ObjectVersion: !Ref WeasyPrintLayerObjectVersion" in template


def test_a_missing_layer_is_built_before_the_stack_is_deployed(runner, no_packaging, monkeypatch):
    monkeypatch.setattr("time.sleep", lambda _seconds: None)
    _with_stack(runner)
    checks = []  # the existence check finds no layer; the check after the build finds it

    def head_object(argv):
        if "head-object" not in argv:
            return None
        checks.append(argv)
        return (254, "", "Not Found") if len(checks) == 1 else (0, "7500000\n", "")

    runner.responders.insert(0, head_object)
    runner.on("builds[0].buildStatus", out="SUCCEEDED\n")
    runner.on("length(projects)", out="0\n").on("iam", "get-role", code=254)
    assert _run([], runner) == 0
    assert (
        -1
        < runner.index("codebuild", "create-project")
        < runner.index("codebuild", "start-build")
        < runner.index("cloudformation", "deploy")
    )


def test_a_new_deployment_bucket_is_waited_for_before_it_is_configured(runner, no_packaging):
    """A new bucket can briefly answer NoSuchBucket, so the CLI's waiter runs before the bucket is configured."""
    _with_stack(runner)
    assert _run([], runner) == 0
    wait = runner.index("s3api", "wait", "bucket-exists")
    assert runner.index("s3api", "create-bucket") < wait < runner.index("s3api", "put-public-access-block")


def test_a_new_deployment_bucket_is_tagged_with_its_stack(runner, no_packaging):
    _with_stack(runner).on("get-bucket-tagging", code=254, err="An error occurred (NoSuchTagSet)")
    assert _run([], runner) == 0
    tagging = runner.aws_calls()[runner.index("s3api", "put-bucket-tagging")]
    assert json.loads(tagging[tagging.index("--tagging") + 1]) == {
        "TagSet": [{"Key": "mpa:stack", "Value": "mcp-agent-dev"}]
    }
    assert runner.index("s3api", "create-bucket") < runner.index("s3api", "put-bucket-tagging")


def test_a_reused_bucket_gets_the_tag_and_keeps_its_other_tags(runner, no_packaging):
    runner.on("node", out="24.15.0\n").on("get-bucket-location", out="None\n")
    runner.on("get-bucket-tagging", out=json.dumps({"TagSet": [{"Key": "team", "Value": "x"}]}))
    runner.on("--query", "VersionId", out="layer-version-1\n")
    for key, value in OUTPUTS.items():
        runner.on(f"Stacks[0].Outputs[?OutputKey=='{key}'].OutputValue | [0]", out=f"{value}\n")
    assert _run([], runner) == 0
    tagging = runner.aws_calls()[runner.index("s3api", "put-bucket-tagging")]
    assert json.loads(tagging[tagging.index("--tagging") + 1])["TagSet"] == [
        {"Key": "mpa:stack", "Value": "mcp-agent-dev"},
        {"Key": "team", "Value": "x"},
    ]
    assert runner.index("s3api", "create-bucket") == -1


def test_an_already_tagged_bucket_is_not_rewritten(runner, no_packaging):
    runner.on("node", out="24.15.0\n").on("get-bucket-location", out="None\n")
    runner.on("get-bucket-tagging", out=json.dumps({"TagSet": [{"Key": "mpa:stack", "Value": "mcp-agent-dev"}]}))
    runner.on("--query", "VersionId", out="layer-version-1\n")
    for key, value in OUTPUTS.items():
        runner.on(f"Stacks[0].Outputs[?OutputKey=='{key}'].OutputValue | [0]", out=f"{value}\n")
    assert _run([], runner) == 0
    assert runner.index("s3api", "put-bucket-tagging") == -1


def test_an_unreadable_tag_set_stops_the_deploy(runner, no_packaging, capsys):
    _with_stack(runner).on("get-bucket-tagging", code=254, err="AccessDenied")
    assert _run([], runner) == 1
    assert "unable to read the tags of" in capsys.readouterr().err
    assert runner.index("cloudformation", "deploy") == -1


def test_app_version_is_the_short_commit_marked_dirty_with_local_changes(runner):
    runner.on("rev-parse", out="abc1234\n").on("status", "--porcelain", out=" M scripts/deploy.py\n")
    assert deploy.app_version(runner) == "abc1234-dirty"


def test_app_version_is_unknown_outside_a_git_checkout(runner):
    runner.on("rev-parse", code=128, err="not a git repository")
    assert deploy.app_version(runner) == "unknown"


def test_missing_required_output_fails(runner, no_packaging, capsys):
    _with_stack(runner, missing=("CloudFrontURL",))
    assert _run([], runner) == 1
    assert "required stack output is missing: CLOUDFRONT_URL" in capsys.readouterr().err


def test_new_cognito_user_is_created_and_invited(runner, no_packaging):
    _with_stack(runner).on("admin-get-user", code=254, err="An error occurred (UserNotFoundException)")
    assert _run(["--user-email", "owner@example.com"], runner) == 0
    create = runner.aws_calls()[runner.index("cognito-idp", "admin-create-user")]
    assert "Name=email,Value=owner@example.com" in create and "Name=email_verified,Value=true" in create


def test_unaccepted_invitation_is_resent_and_confirmed_user_left_alone(runner, no_packaging, capsys):
    _with_stack(runner).on("admin-get-user", out="FORCE_CHANGE_PASSWORD\n")
    assert _run(["--user-email", "owner@example.com"], runner) == 0
    assert "RESEND" in runner.aws_calls()[runner.index("cognito-idp", "admin-create-user")]
    confirmed = _with_stack(type(runner)().on("sts", "get-caller-identity", out=f"{ACCOUNT}\tarn\n")).on(
        "admin-get-user", out="CONFIRMED\n"
    )
    assert _run(["--user-email", "owner@example.com"], confirmed) == 0
    assert confirmed.index("cognito-idp", "admin-create-user") == -1
    assert "already confirmed; no invitation was sent" in capsys.readouterr().out


def test_frontend_is_built_with_the_stack_endpoints_and_uploaded(runner, no_packaging):
    _with_stack(runner)
    assert _run([], runner) == 0
    build = next(i for i, c in enumerate(runner.calls) if c[0] == "npm" and c[-2:] == ["run", "build"])
    assert runner.envs[build]["VITE_API_URL"] == OUTPUTS["ApiGatewayURL"]
    assert runner.envs[build]["VITE_COGNITO_CLIENT_ID"] == OUTPUTS["CognitoClientId"]
    assert runner.index("s3", "sync") < runner.index("cloudfront", "create-invalidation")


def test_config_upload_list_is_the_base_the_api_reads():
    """Drift guard: deploy uploads exactly the files the API reads as the base (config_loader.BASE_FILES), each
    present in data/, and never the administrators' overrides."""
    from app import config_loader

    assert list(deploy.CONFIG_UPLOAD_FILES) == config_loader.BASE_FILES
    assert deploy.CONFIG_BASE_PREFIX == config_loader.BASE_PREFIX
    assert config_loader.OVERRIDES_KEY not in deploy.CONFIG_UPLOAD_FILES
    assert all((deploy.PROJECT_ROOT / "data" / name).is_file() for name in deploy.CONFIG_UPLOAD_FILES)
    assert sorted(p.name for p in (deploy.PROJECT_ROOT / "data").glob("*.json")) == sorted(deploy.CONFIG_UPLOAD_FILES)


def test_config_files_are_uploaded_under_base_right_after_the_stack_deploys(runner, no_packaging):
    _with_stack(runner)
    assert _run([], runner) == 0
    uploaded = [c for c in runner.aws_calls() if c[:2] == ["s3", "cp"] and "s3://cfg-bucket/" in c[3]]
    assert [c[3] for c in uploaded] == [f"s3://cfg-bucket/base/{name}" for name in deploy.CONFIG_UPLOAD_FILES]
    first = runner.index("s3", "cp")
    assert runner.index("cloudformation", "deploy") < first < runner.index("s3", "sync")


def test_lambda_is_packaged_with_linux_wheels_and_the_app_sources(tmp_path, monkeypatch, runner):
    for name in ("app", "prompts", "src", "data"):
        (tmp_path / "in" / name).mkdir(parents=True)
        (tmp_path / "in" / name / "x.txt").write_text(name)
    monkeypatch.setattr(deploy, "APP_DIR", tmp_path)
    monkeypatch.setattr(
        deploy, "LAMBDA_SOURCE_DIRS", tuple((tmp_path / "in" / n, n) for n in ("app", "prompts", "src", "data"))
    )
    deploy.package_lambda(runner, deploy.Tools(aws="aws", npm="npm", python="python"))
    pip = runner.calls[0]
    assert pip[:4] == ["python", "-m", "pip", "install"]
    platforms = [pip[i + 1] for i, arg in enumerate(pip) if arg == "--platform"]
    assert platforms == ["manylinux2014_x86_64", "manylinux_2_28_x86_64"]  # the preferred platform first
    assert "--only-binary=:all:" in pip and "3.13" in pip
    assert "--no-compile" in pip  # no .pyc for the build machine's Python in the Lambda package
    assert sorted(p.name for p in (tmp_path / "backend" / "package").iterdir()) == ["app", "data", "prompts", "src"]


def test_a_forced_layer_rebuild_versions_the_bucket_first(runner, monkeypatch):
    """build_layer.py --force: the bucket is versioned before the rebuild, so the rebuilt zip gets a new version
    id and the next deploy attaches it."""
    import build_layer

    monkeypatch.setattr(build_layer, "subprocess_runner", runner)
    monkeypatch.setattr(build_layer, "_ensure_role", lambda *a: "arn:aws:iam::123456789012:role/r")
    monkeypatch.setattr(build_layer, "_ensure_project", lambda *a: None)
    monkeypatch.setattr(build_layer, "_run_build", lambda *a: "SUCCEEDED")
    runner.on("ContentLength", out="7500000\n")
    assert lifecycle.run_main(build_layer.main, ["dev", "mcp-agent", "us-east-1", "--force"]) == 0
    assert -1 < runner.index("s3api", "put-bucket-versioning") < runner.index("s3api", "head-object")
