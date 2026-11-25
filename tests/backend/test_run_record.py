"""Tests for the analysis run record (app/services/run_record.py): when the analysis ran, the Bedrock model id
and the app version.

What is tested:
    - new_run_record: ISO 8601 UTC to the second, the model id from BEDROCK_MODEL_ID, the app version from
      APP_VERSION; an unknown value is empty, never guessed.
    - the review-stage analysis carries it; recompute echoes it back unchanged (no AI call can change it);
      accept_unchanged carries it from the review result; a recompute without one has an empty record.
    - the recompute request validates it (format, length; no extra keys).

Why:
    The audit PDF and the saved report state which run produced the AI values. Recompute and Accept make no
    AI calls, so the record must survive them exactly.
"""

import re

import pytest
from pydantic import ValidationError

from app.models.requests import AnalysisRequest, RecomputeRequest, RunRecordRequest
from app.services import _config, analysis_service
from app.services.accept_service import accept_unchanged
from app.services.recompute_service import recompute
from app.services.run_record import new_run_record
from src.engine.ai_requirement_analyzer import AIRequirementAnalysisResult

RECORD = {
    "analysis_at": "2026-11-14T10:00:00Z",
    "bedrock_model_id": "us.anthropic.claude-sonnet-4-6",
    "app_version": "abc1234",
}
WORKLOAD = {
    "name": "w",
    "description": "d",
    "current_provider": "aws",
    "target_platforms": ["azure", "gcp"],
    "provider_labels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
}
PRIORITIES = {f"DRV00{i}": 3 for i in range(1, 6)}


def test_new_run_record_reads_the_environment(monkeypatch):
    monkeypatch.setenv("BEDROCK_MODEL_ID", "us.anthropic.claude-sonnet-4-6")
    monkeypatch.setenv("APP_VERSION", " abc1234 ")
    record = new_run_record()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", record["analysis_at"])
    assert record["bedrock_model_id"] == "us.anthropic.claude-sonnet-4-6" and record["app_version"] == "abc1234"


def test_an_unknown_model_or_version_is_empty_not_guessed(monkeypatch):
    monkeypatch.delenv("BEDROCK_MODEL_ID", raising=False)
    monkeypatch.delenv("APP_VERSION", raising=False)
    record = new_run_record()
    assert record["bedrock_model_id"] == "" and record["app_version"] == ""


class _NoRequirements:
    def analyze_requirements(self, *_args, **_kwargs):
        return AIRequirementAnalysisResult(assessments=[], outcome="success_empty")


def _review(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: _NoRequirements())
    monkeypatch.setenv("BEDROCK_MODEL_ID", RECORD["bedrock_model_id"])
    monkeypatch.setenv("APP_VERSION", RECORD["app_version"])
    request = AnalysisRequest(workload_context=WORKLOAD, question_responses=[], driver_priorities=PRIORITIES)
    return request, analysis_service.run_analysis(request)


def test_the_review_result_carries_the_run_record(config_snapshot, monkeypatch):
    _, review = _review(config_snapshot, monkeypatch)
    assert review.run_record["bedrock_model_id"] == RECORD["bedrock_model_id"]
    assert review.run_record["app_version"] == RECORD["app_version"] and review.run_record["analysis_at"]


def test_accept_carries_the_review_run_record_unchanged(config_snapshot, monkeypatch):
    request, review = _review(config_snapshot, monkeypatch)
    monkeypatch.setenv("APP_VERSION", "a-later-deploy")  # a later deploy must not rewrite the record
    assert accept_unchanged(request, review).run_record == review.run_record


def test_recompute_echoes_the_record_and_requires_one(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    base = {"workload_context": WORKLOAD, "question_responses": [], "driver_priorities": PRIORITIES}
    assert recompute(RecomputeRequest(**base, run_record=RECORD)).run_record == RECORD
    with pytest.raises(ValidationError):
        RecomputeRequest(**base)


@pytest.mark.parametrize(
    "bad",
    [
        {"analysis_at": "14/11/2026"},
        {"analysis_at": ""},
        {"analysis_at": "2026-11-14T10:00:00+01:00"},
        {"bedrock_model_id": "m" * 201},
        {"app_version": "v" * 81},
        {"unexpected": "x"},
    ],
)
def test_the_recompute_request_validates_the_record(bad):
    with pytest.raises(ValidationError):
        RunRecordRequest(**{**RECORD, **bad})
