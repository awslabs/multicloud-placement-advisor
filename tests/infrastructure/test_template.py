"""Security and region properties of the CloudFormation template (app/infrastructure/cloudformation.yaml).

Read as text, with no AWS call: sign-in on by default with a model-admins group, dev as the only environment,
exactly the four supported regions with their inference profiles, regional inference by default with global
inference only on acknowledgement, a Content Security Policy built from the stack's region, and the Cognito
Essentials tier. The runtime code must not fall back to a US region or model either.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / "app" / "infrastructure" / "cloudformation.yaml").read_text()

# The regions the template supports, with each one's geography, regional inference profile and name suffix
# (the same list as scripts/mpa_lifecycle.py REGIONS).
EXPECTED_REGIONS = {
    "us-east-1": ("US", "us.anthropic.claude-sonnet-4-6", "use1"),
    "eu-west-1": ("EU", "eu.anthropic.claude-sonnet-4-6", "euw1"),
    "ap-southeast-2": ("AU", "au.anthropic.claude-sonnet-4-6", "aps2"),
    "ap-northeast-1": ("JP", "jp.anthropic.claude-sonnet-4-6", "apn1"),
}
GLOBAL_PROFILE = "global.anthropic.claude-sonnet-4-6"


def _block(start: str, end: str) -> str:
    """The template text from the line ``start`` up to the line that begins ``end``."""
    match = re.search(rf"(?ms)^{re.escape(start)}\n(?P<body>.*?)(?=^{re.escape(end)})", TEMPLATE)
    assert match, f"{start.strip()} block not found"
    return match.group("body")


@pytest.mark.parametrize(
    "required",
    [
        "AWSTemplateFormatVersion:",
        "Resources:",
        "Outputs:",
        "Default: 'true'",
        "AuthModelAdminsGroup:",
        "AUTH_ENABLED: !Ref EnableAuth",
        "AuthenticationMode:",
        "RegionConfiguration:",
        "InferenceMode:",
        "GlobalInferenceAcknowledged:",
        "GlobalInferenceRequiresAcknowledgement:",
        "Global inference requires GlobalInferenceAcknowledged=true.",
        GLOBAL_PROFILE,
    ],
)
def test_template_has_the_required_sections_and_secure_defaults(required):
    assert required in TEMPLATE


def test_dev_is_the_only_environment():
    environment = _block("  Environment:", "  StackPrefix:")
    assert re.search(r"(?m)^    Default: dev\s*$", environment)
    values = re.search(r"(?ms)^    AllowedValues:\n(?P<values>(?:      - .+\n)+)", environment)
    assert values and re.findall(r"(?m)^      - (.+)\s*$", values.group("values")) == ["dev"]


def test_exactly_the_four_supported_regions_with_their_profiles():
    mapping = _block("  RegionConfiguration:", "Rules:")
    assert re.findall(r"(?m)^    ([a-z0-9-]+):\s*$", mapping) == list(EXPECTED_REGIONS)
    for region, (geography, profile, suffix) in EXPECTED_REGIONS.items():
        assert (
            f"    {region}:\n      Geography: {geography}\n      RegionalProfile: {profile}\n" f"      Suffix: {suffix}"
        ) in mapping, region


def test_inference_is_regional_by_default_and_global_needs_acknowledgement():
    parameter = _block("  InferenceMode:", "  GlobalInferenceAcknowledged:")
    assert "Default: regional" in parameter and "AllowedValues: [regional, global]" in parameter
    rule = _block("  GlobalInferenceRequiresAcknowledgement:", "Conditions:")
    assert "!Ref InferenceMode, global" in rule and "!Ref GlobalInferenceAcknowledged, 'true'" in rule


def test_lambda_model_switches_between_the_global_and_the_mapped_regional_profile():
    assert re.search(
        r"(?ms)^          BEDROCK_MODEL_ID: !If\n.*?GlobalInference.*?"
        r"global\.anthropic\.claude-sonnet-4-6.*?RegionConfiguration.*?RegionalProfile",
        TEMPLATE,
    )


def test_content_security_policy_uses_the_stacks_region_not_literal_endpoints():
    assert not re.search(r"https://(?:\*\.execute-api|cognito-idp)\.us-east-1\.", TEMPLATE)
    for endpoint in (
        "https://*.execute-api.${AWS::Region}.${AWS::URLSuffix}",
        "https://cognito-idp.${AWS::Region}.${AWS::URLSuffix}",
        "https://*.auth.${AWS::Region}.amazoncognito.com",
    ):
        assert endpoint in TEMPLATE, endpoint


def test_outputs_report_the_region_and_inference_settings():
    outputs = TEMPLATE.split("\nOutputs:\n", 1)[1]
    for value in (
        "!Ref 'AWS::Region'",
        "!Ref InferenceMode",
        "!FindInMap [RegionConfiguration, !Ref 'AWS::Region', Geography]",
        "RegionalProfile",
    ):
        assert value in outputs, value


def test_user_pool_uses_the_essentials_tier_without_plus_only_features():
    user_pool = _block("  AuthUserPool:", "  AuthUserPoolDomain:")
    assert re.search(r"(?m)^      UserPoolTier: ESSENTIALS\s*$", user_pool)
    assert "UserPoolAddOns:" not in user_pool and "AdvancedSecurityMode:" not in user_pool


@pytest.mark.parametrize("path", ["app/backend/app/main.py", "src/engine/ai_requirement_analyzer.py"])
def test_runtime_code_does_not_fall_back_to_a_us_region_or_model(path):
    """The region and model come from the deployment (the Lambda's environment), never from a literal."""
    source = (ROOT / path).read_text()
    assert not re.search(r"(['\"])us-east-1\1", source)
    assert "us.anthropic.claude-sonnet-4-6" not in source


def test_the_api_reads_the_deployed_configuration_and_writes_only_the_overrides():
    """The Lambda reads base/*.json and config-overrides.json and may write only config-overrides.json; the
    deploy, not the API, writes base/ (app/backend/app/config_loader.py, scripts/deploy.py)."""
    policy = _block("        - PolicyName: ConfigBucketAccess", "        - PolicyName: ResultsBucketAccess")
    read = _block("              - Sid: ConfigRead", "              # The deployed files")
    write = policy.split("- Sid: ConfigWrite", 1)[1]
    assert re.findall(r"\$\{ConfigBucket\.Arn\}/([^']+)'", read) == ["base/*.json", "config-overrides.json"]
    assert re.findall(r"\$\{ConfigBucket\.Arn\}/([^']+)'", write) == ["config-overrides.json"]


def test_raw_ai_output_logging_is_off_by_default_and_reaches_the_lambda():
    """LogRawModelOutput defaults to false and sets the API Lambda's LOG_RAW_MODEL_OUTPUT."""
    parameter = _block("  LogRawModelOutput:", "  AnalysisTimeoutSeconds:")
    assert "Default: 'false'" in parameter and "AllowedValues: ['true', 'false']" in parameter
    assert "LOG_RAW_MODEL_OUTPUT: !Ref LogRawModelOutput" in TEMPLATE
