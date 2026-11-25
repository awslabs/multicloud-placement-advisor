"""Resolve the AWS region and Bedrock model id the app runs with.

Neither has a built-in default: when nothing is configured, a RuntimeError names what to set.
"""

from __future__ import annotations

import os

import boto3


def resolve_aws_region(explicit_region: str | None = None) -> str:
    """Return the AWS region: the explicit value, then AWS_REGION, AWS_DEFAULT_REGION, then the boto3 session."""
    candidates = (
        explicit_region,
        os.getenv("AWS_REGION"),
        os.getenv("AWS_DEFAULT_REGION"),
        boto3.Session().region_name,
    )
    for region in candidates:
        if region and region.strip():
            return region
    raise RuntimeError(
        "AWS region is not configured; provide an explicit region, set AWS_REGION "
        "or AWS_DEFAULT_REGION, or configure a boto3 Session region"
    )


def resolve_bedrock_model_id(explicit_model_id: str | None = None) -> str:
    """Return the explicit Bedrock model id, else BEDROCK_MODEL_ID; raise RuntimeError when neither is set."""
    model_id = explicit_model_id if explicit_model_id is not None else os.getenv("BEDROCK_MODEL_ID")
    if model_id and model_id.strip():
        return model_id
    raise RuntimeError("Bedrock model ID is not configured; provide an explicit model ID or set " "BEDROCK_MODEL_ID")
