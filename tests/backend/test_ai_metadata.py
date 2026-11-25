"""Tests for AI failure handling and AI provenance in analysis results.

What is tested:
    - the requirement analyzer: an empty AI result is a success; a failed call fails the stage with a cause
      and no exception text in logs or metadata; the model id comes from BEDROCK_MODEL_ID
    - run_analysis: a failed requirement stage raises AnalysisFailed; the result carries the configuration
      provenance hash and the model configuration, and stays under 350,000 bytes before and after Accept
    - answer validation: a Bedrock error or output with no tool call fails the check (AnalysisFailed)
      without the error text
    - Accept: AI-set requirement fields and driver difficulty are marked "ai_requirement_analysis"

How: fake analyzers replace _config.AIRequirementAnalyzer and fake Bedrock clients replace boto3.client;
no AWS calls are made.
"""

import asyncio
import json
import logging

import boto3

from app import main
from app.models import requests as requests_models
from app.routes import validation as validation_routes
from app.services import _config, analysis_service
from app.services.accept_service import accept_unchanged
from src.engine.ai_requirement_analyzer import AIRequirementAnalysisResult, AIRequirementAnalyzer


def _analyzer_with_response(monkeypatch, response_or_error):
    """Analyzer whose shared Bedrock caller returns the given tool input, or raises."""
    del monkeypatch

    class FakeCaller:
        def call(self, _prompt, _tool, _stage):
            if isinstance(response_or_error, Exception):
                raise response_or_error
            return response_or_error

    return AIRequirementAnalyzer(caller=FakeCaller())


def test_valid_empty_ai_result_is_not_degraded(monkeypatch, config_snapshot):
    analyzer = _analyzer_with_response(monkeypatch, {"assessments": []})
    result = analyzer.analyze_requirements(
        [],
        [],
        config_snapshot.configs["requirements.json"]["requirements"],
    )
    assert result.outcome == "success_empty"
    assert result.assessments == []
    assert result.degraded is False


def test_ai_failure_fails_the_stage_without_logging_or_reporting_exception_text(monkeypatch, config_snapshot, caplog):
    secret = "secret-answer-must-not-be-logged"  # nosec B105 - test data, proven never logged
    analyzer = _analyzer_with_response(monkeypatch, RuntimeError(secret))
    with caplog.at_level(logging.INFO):
        result = analyzer.analyze_requirements(
            [{"question_id": "WCQ001", "answer": True, "workload_answer": "Yes: compute is tied to GPUs"}],
            [{"id": "WCQ001"}],
            config_snapshot.configs["requirements.json"]["requirements"],
        )
    assert result.outcome == "failed" and result.assessments == []
    assert result.failures and result.failures[0].code == "call_failed"
    assert secret not in caplog.text and secret not in json.dumps(result.metadata)


def test_a_failed_requirement_stage_fails_the_analysis(monkeypatch):
    """A failed requirement stage gives no result with default difficulty; the analysis raises with the stage's cause."""
    import pytest

    from src.engine.ai_failure import AnalysisFailed, Cause

    class FailedAnalyzer:
        def analyze_requirements(self, *args, **kwargs):
            return AIRequirementAnalysisResult(
                assessments=[],
                outcome="failed",
                degraded=True,
                failures=[Cause("requirement_analysis", "throttled", "transport", "link calls", ("REQ001",))],
            )

    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: FailedAnalyzer())
    request = requests_models.AnalysisRequest(
        workload_context={
            "name": "test",
            "description": "test",
            "current_provider": "aws",
            "target_platforms": ["gcp", "oracle-cloud"],
            "provider_labels": {"gcp": "GCP", "oracle-cloud": "Oracle Cloud", "aws": "AWS"},
        },
        question_responses=[],
        driver_priorities={"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3},
    )
    with pytest.raises(AnalysisFailed) as failed:
        analysis_service.run_analysis(request)
    assert failed.value.kind == "transport"
    assert failed.value.as_dict()["causes"][0]["items"] == ["REQ001"]


def test_analysis_response_carries_config_provenance(monkeypatch):
    class FakeAnalyzer:
        def analyze_requirements(self, *args, **kwargs):
            return AIRequirementAnalysisResult(assessments=[], outcome="success_empty")

    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: FakeAnalyzer())
    request = requests_models.AnalysisRequest(
        workload_context={
            "name": "test",
            "description": "test",
            "current_provider": "aws",
            "target_platforms": ["gcp", "oracle-cloud"],
            "provider_labels": {"gcp": "GCP", "oracle-cloud": "Oracle Cloud", "aws": "AWS"},
        },
        question_responses=[],
        driver_priorities={
            "DRV001": 3,
            "DRV002": 3,
            "DRV003": 3,
            "DRV004": 3,
            "DRV005": 3,
        },
    )
    response = analysis_service.run_analysis(request)
    assert response.ai_metadata["degraded"] is False
    assert len(response.config_provenance["hash"]) == 64
    assert set(response.model_configuration) == {
        "questions",
        "drivers",
        "factors",
        "requirements",
        "model_config",
        "synergies",
    }
    assert response.model_configuration["questions"] == main.get_config_snapshot().configs["questions.json"]
    assert len(response.model_dump_json().encode("utf-8")) < 350_000
    # The provider and driver sections are calculated on Accept.
    accepted = accept_unchanged(request, response)
    assert len(accepted.model_dump_json().encode("utf-8")) < 350_000
    assert accepted.config_provenance["hash"] == response.config_provenance["hash"]
    # No answers, so no gravity: no provider is named (no fallback pick).
    assert accepted.provider_gravity["highest_gravity_provider"] is None
    for assessment in accepted.driver_assessments.values():
        assert assessment["difficulty_provenance"] == {"source": "no_requirements", "requirement_ids": []}
    for details in accepted.driver_details.values():
        assert details["difficulty_provenance"] == {"source": "no_requirements", "requirement_ids": []}


def test_a_failed_answer_check_is_never_accepted_and_hides_the_error_text(monkeypatch):
    """A failed answer check raises with a cause (the UI offers Retry check); the answer is never accepted unchecked."""
    import pytest

    from src.engine.ai_failure import AnalysisFailed

    class FailingBedrock:
        calls = 0

        def converse(self, **kwargs):
            FailingBedrock.calls += 1
            raise RuntimeError("private-bedrock-detail")

    from app.services import validation_service

    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: FailingBedrock())
    monkeypatch.setattr(validation_service, "_bedrock_client", None)
    request = requests_models.AIFollowUpRequest(
        question_id="WCQ001", workload_answer="Enough detail to invoke the validator"
    )
    with pytest.raises(AnalysisFailed) as failed:
        asyncio.run(validation_routes.validate_answer(request))
    # The error came from the Bedrock converse call, not from a missing client method.
    assert FailingBedrock.calls > 0
    assert failed.value.causes[0].stage == "answer_validation" and failed.value.causes[0].items == ("WCQ001",)
    assert "private-bedrock-detail" not in json.dumps(failed.value.as_dict())


def test_unusable_answer_validation_output_fails_the_check(monkeypatch):
    class Body:
        def __init__(self, text):
            self.text = text

        def read(self):
            return self.text.encode("utf-8")

    class Bedrock:
        def __init__(self, content):
            self.content = content

        def converse(self, **kwargs):
            # Answer the capability probe with a toolUse so the transport resolves to forced 'tool' mode.
            tools = (kwargs.get("toolConfig") or {}).get("tools") or []
            if any((t.get("toolSpec") or {}).get("name") == "capability_probe" for t in tools):
                return {
                    "output": {
                        "message": {"content": [{"toolUse": {"name": "capability_probe", "input": {"ok": True}}}]}
                    },
                    "stopReason": "tool_use",
                    "usage": {"outputTokens": 1},
                }
            # Real call: text only, NO toolUse -> "unusable output" (the behaviour under test).
            return {
                "output": {"message": {"content": [{"text": self.content}]}},
                "stopReason": "end_turn",
                "usage": {"outputTokens": 5},
            }

    request = requests_models.AIFollowUpRequest(
        question_id="WCQ001",
        workload_answer="Enough detail to invoke the validator",
    )
    import pytest

    from app.services import validation_service
    from src.engine.ai_failure import AnalysisFailed

    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    for content in ("{}", '{"is_sufficient":"yes","follow_up_questions":[]}'):
        monkeypatch.setattr(boto3, "client", lambda *args, _content=content, **kwargs: Bedrock(_content))
        monkeypatch.setattr(validation_service, "_bedrock_client", None)  # the client is cached per process
        with pytest.raises(AnalysisFailed) as failed:
            asyncio.run(validation_routes.validate_answer(request))
        assert (failed.value.causes[0].code, failed.value.kind) == ("no_tool_output", "content")


def test_requirement_analyzer_uses_bedrock_model_environment(monkeypatch):
    """The analyzer's shared caller resolves the model from BEDROCK_MODEL_ID."""
    from src.engine import bedrock_tool

    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    monkeypatch.setattr(bedrock_tool.boto3, "client", lambda **kwargs: object())
    analyzer = AIRequirementAnalyzer()
    assert analyzer.caller.model_id == "test.model-v1"


def test_analysis_response_marks_ai_requirement_and_driver_provenance(monkeypatch):
    class FakeAnalyzer:
        def analyze_requirements(self, _responses, _questions, requirements, **_kwargs):
            requirement = requirements[0]
            driver_id = requirement["affectedDrivers"][0]
            return AIRequirementAnalysisResult(
                assessments=[
                    {
                        "requirement_id": requirement["id"],
                        "applicable": True,
                        "difficulty_level": 7,
                        "difficulty_tier": "Large",
                        "notes": "AI-authored requirement reasoning",
                        # A real AI row always has a verified link (rows without one are dropped).
                        "informing_questions": ["WCQ001"],
                        "informing_question_tiers": {"WCQ001": "Large"},
                        "informing_question_scores": {"WCQ001": 7},
                        "informing_question_rationales": {"WCQ001": "AI-authored link rationale"},
                        "activated_drivers": {driver_id: "AI-authored driver rationale"},
                    }
                ],
                outcome="success_nonempty",
            )

    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: FakeAnalyzer())
    request = requests_models.AnalysisRequest(
        workload_context={
            "name": "test",
            "description": "test",
            "current_provider": "aws",
            "target_platforms": ["gcp", "oracle-cloud"],
            "provider_labels": {"gcp": "GCP", "oracle-cloud": "Oracle Cloud", "aws": "AWS"},
        },
        question_responses=[],
        driver_priorities={
            "DRV001": 3,
            "DRV002": 3,
            "DRV003": 3,
            "DRV004": 3,
            "DRV005": 3,
        },
    )
    response = accept_unchanged(request, analysis_service.run_analysis(request))
    requirement = next(r for r in response.requirement_assessments if r["applicable"])
    assert requirement["field_provenance"] == {
        "difficulty_level": "ai_requirement_analysis",
        "notes": "ai_requirement_analysis",
        "informing_questions": "ai_requirement_analysis",
        "activated_drivers": "ai_requirement_analysis",
        "requirement_text": "configuration",
        "affected_drivers": "configuration",
        "difficulty_max": "configuration",
    }
    affected_driver = requirement["affected_drivers"][0]
    expected = {
        "source": "ai_requirement_analysis",
        "requirement_ids": [requirement["requirement_id"]],
    }
    assert response.driver_assessments[affected_driver]["difficulty_provenance"] == expected
    assert response.driver_details[affected_driver]["difficulty_provenance"] == expected
