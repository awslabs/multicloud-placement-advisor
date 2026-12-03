"""Tests for the Pass 1 model request that validate_answer sends (app/services/validation_service.py).

What is tested:
    - the Converse request for a Pass 1 call: the model id, the forced validation tool, the guarded user data and,
      when BEDROCK_GUARDRAIL_ID is set, the guardrail with its id and version (from BEDROCK_GUARDRAIL_VERSION);
      with no guardrail id the request carries no guardrail

Why:
    The guardrail reaches a Pass 1 call only through the Converse transport, which reads its settings from the
    environment. These tests keep that the one path, so a Pass 1 request is the same whatever the service passes
    around it.

How:
    Bedrock is a fake Converse client that records every call, and it returns a sufficient answer whose quote is
    copied from the user's answer. The config_snapshot fixture provides real configuration.
"""

import json
from unittest.mock import patch

import pytest
from conftest import _converse_tool_response, _is_probe, make_converse_client

from app.models.requests import AIFollowUpRequest
from app.services.validation_service import validate_answer

ANSWER = "Our batch services use hand-written x86 AVX2 intrinsics in native C++, so they need recompiling for ARM."


def _request() -> AIFollowUpRequest:
    return AIFollowUpRequest(
        question_id="WCQ001",
        workload_answer=ANSWER,
        priorities={"DRV001": 3},
        workload_info=json.dumps(
            {
                "currentProvider": "aws",
                "targetPlatforms": ["azure", "gcp"],
                "providerLabels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
            }
        ),
    )


def _sufficient_answer() -> dict:
    return _converse_tool_response(
        {
            "is_sufficient": True,
            "severity_tier": "Medium",
            "answer_quote": "x86 AVX2 intrinsics in native C++",
            "criterion_met": "Medium: names x86 intrinsics in native code",
            "reasoning": "Medium",
            "supporting_finding_id": "",
            "supporting_evidence": "The answer names x86 intrinsics in native code.",
            "follow_up_questions": [],
        }
    )


def _pass1_calls(monkeypatch, config_snapshot) -> list[dict]:
    """Run validate_answer against the fake client and return its Pass 1 Converse requests (not the probe)."""
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    client = make_converse_client(_sufficient_answer())
    with patch("app.services.validation_service._get_bedrock_client", return_value=client):
        response = validate_answer(_request())
    assert response.is_complete is True
    return [call.kwargs for call in client.converse.call_args_list if not _is_probe(call.kwargs)]


@pytest.fixture(autouse=True)
def _model(monkeypatch):
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")


def test_a_pass1_request_carries_the_guardrail_from_the_environment(monkeypatch, config_snapshot):
    monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", "gr-test")
    monkeypatch.setenv("BEDROCK_GUARDRAIL_VERSION", "7")
    calls = _pass1_calls(monkeypatch, config_snapshot)
    assert len(calls) == 1
    assert calls[0]["modelId"] == "test.model-v1"
    assert calls[0]["guardrailConfig"] == {"guardrailIdentifier": "gr-test", "guardrailVersion": "7"}
    assert calls[0]["toolConfig"]["tools"][0]["toolSpec"]["name"] == "validation_result"


def test_a_pass1_request_has_no_guardrail_without_an_id(monkeypatch, config_snapshot):
    monkeypatch.delenv("BEDROCK_GUARDRAIL_ID", raising=False)
    calls = _pass1_calls(monkeypatch, config_snapshot)
    assert len(calls) == 1
    assert "guardrailConfig" not in calls[0]
