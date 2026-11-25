"""Tests for analysis_service.py: input preparation, the review pipeline and response assembly.

What is tested:
    - _prepare_analysis_inputs: dict responses are converted to engine QuestionResponse models
    - _run_review_pipeline: only Review & Adjust's inputs (factors, requirements, gravity); no driver,
      readiness or provider calculation
    - _build_question_impacts: each impact entry has a rationale string; neutral links are listed in neutral_factors
    - run_analysis: a review-stage result with every configured requirement and gravity per target
    - AI failure: when the requirement analyzer raises, run_analysis raises AnalysisFailed with a cause

Why:
    The analysis service orchestrates the scoring pipeline and response assembly. Each
    stage must produce the correct shape for downstream consumers (frontend, chat).
    An AI failure must fail the analysis with a cause rather than produce default numbers.

How:
    Uses the config_snapshot fixture for real config data. The AI requirement analyzer is replaced
    through a _config.AIRequirementAnalyzer monkeypatch. The scoring engine runs with real
    calculations; only the Bedrock boundary is faked.

What is NOT covered:
    - Request validation edge cases (tested in test_request_validation.py)
    - Bedrock prompt construction (tested via AI requirement analyzer tests)
    - DynamoDB persistence (tested in test_job_service.py)
"""

import pytest

from app.models.requests import AnalysisRequest
from app.questions import flatten_questions
from app.services import _config, analysis_service
from app.services.analysis_service import (
    _build_question_impacts,
    _prepare_analysis_inputs,
    _run_review_pipeline,
)
from src.engine.ai_requirement_analyzer import AIRequirementAnalysisResult


def _analysis_request(**overrides):
    """Build a minimal AnalysisRequest for testing."""
    defaults = {
        "workload_context": {
            "name": "test-workload",
            "description": "A test workload for unit tests",
            "current_provider": "aws",
            "target_platforms": ["azure", "gcp"],
            "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
        },
        "question_responses": [],
        "driver_priorities": {
            "DRV001": 3,
            "DRV002": 3,
            "DRV003": 3,
            "DRV004": 3,
            "DRV005": 3,
        },
    }
    defaults.update(overrides)
    return AnalysisRequest(**defaults)


class _SuccessAnalyzer:
    """Fake analyzer that returns an empty success result."""

    def analyze_requirements(self, *args, **kwargs):
        return AIRequirementAnalysisResult(
            assessments=[],
            outcome="success_empty",
            degraded=False,
        )


class _FailingAnalyzer:
    """Fake analyzer that always raises (simulating Bedrock failure)."""

    def analyze_requirements(self, *args, **kwargs):
        raise RuntimeError("Bedrock unavailable")


@pytest.mark.filterwarnings("ignore::DeprecationWarning")
def test_prepare_inputs_converts_responses(config_snapshot, monkeypatch):
    """Dict-based request responses are converted to engine QuestionResponse objects."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    request = _analysis_request(
        question_responses=[
            {"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound compute", "confidence": "high"},
        ]
    )

    (
        workload_context,
        responses,
        priorities,
        questions,
        requirements,
        factors,
        drivers,
        synergies,
        model_config,
    ) = _prepare_analysis_inputs(request, config_snapshot)

    assert len(responses) == 1
    assert responses[0].question_id == "WCQ001"
    assert responses[0].answer is True
    assert responses[0].workload_answer == "GPU-bound compute"


def test_review_pipeline_produces_only_review_inputs(config_snapshot, monkeypatch):
    """The review pipeline returns Review's inputs only: nothing is calculated beyond them."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: _SuccessAnalyzer())
    request = _analysis_request()
    (
        workload_context,
        responses,
        priorities,
        questions,
        requirements,
        factors,
        drivers,
        synergies,
        model_config,
    ) = _prepare_analysis_inputs(request, config_snapshot)

    (
        factor_assessments,
        requirement_assessments,
        review_gravity,
        ai_metadata,
        ai_degraded,
    ) = _run_review_pipeline(
        request,
        workload_context,
        responses,
        priorities,
        questions,
        requirements,
        factors,
        drivers,
        synergies,
        model_config,
    )

    assert len(factor_assessments) > 0
    # The fake analyzer activates nothing: every configured requirement is present, none linked, each with its
    # (here empty) link assessments for Review & Adjust.
    assert requirement_assessments and all(not a["informing_questions"] for a in requirement_assessments)
    assert all(a["link_assessments"] == {} for a in requirement_assessments)
    assert list(review_gravity) == ["azure", "gcp"]
    assert ai_degraded is False


def test_build_question_impacts_has_rationale(config_snapshot, monkeypatch):
    """Each question impact entry includes a rationale string per affected factor."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    questions = flatten_questions(config_snapshot.configs["questions.json"])
    factors = config_snapshot.configs["factors.json"]["factors"]

    # WCQ001 lists affected factors in questions.json.
    request = _analysis_request(
        question_responses=[
            {"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound compute", "confidence": "high"},
        ]
    )

    impacts = _build_question_impacts(request, questions, factors)

    assert "WCQ001" in impacts
    entry = impacts["WCQ001"]
    assert "impact_rationales" in entry
    # Every rationale value should be a non-empty string
    for _factor_id, rationale in entry["impact_rationales"].items():
        assert isinstance(rationale, str)
        assert len(rationale) > 0
    # The answer is the boolean; its text travels in the named object for display and chat.
    assert entry["answer"] is True and entry["workload_answer"] == "GPU-bound compute"


def test_build_question_impacts_lists_neutral_factors(config_snapshot, monkeypatch):
    """A factor the question is configured for, whose impact for the given answer is neutral, is listed in
    neutral_factors and not in linked_factors; a factor the answer moves is in linked_factors only."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    questions = flatten_questions(config_snapshot.configs["questions.json"])
    factors = config_snapshot.configs["factors.json"]["factors"]
    # WCQ009 is configured for F001 and F006, neutral for No on both; WCQ001's No increases F001 and F007.
    request = _analysis_request(
        question_responses=[
            {"question_id": "WCQ009", "answer": False, "confidence": "high"},
            {"question_id": "WCQ001", "answer": False, "confidence": "high"},
        ]
    )

    impacts = _build_question_impacts(request, questions, factors)

    assert impacts["WCQ009"]["linked_factors"] == []
    assert impacts["WCQ009"]["neutral_factors"] == ["F001", "F006"]
    assert impacts["WCQ001"]["linked_factors"] == ["F001", "F007"]
    assert impacts["WCQ001"]["neutral_factors"] == []


def test_run_analysis_returns_the_review_stage(config_snapshot, monkeypatch):
    """run_analysis returns a review-stage result: every configured requirement, gravity per target,
    and no overall score, driver, readiness or provider section."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: _SuccessAnalyzer())
    configured = [r["id"] for r in config_snapshot.configs["requirements.json"]["requirements"]]

    response = analysis_service.run_analysis(_analysis_request())

    # Only Review's inputs
    assert response.stage == "review"
    assert len(response.factor_assessments) > 0
    assert set(response.review_gravity) == {"azure", "gcp"}
    # Nothing calculated beyond Review's needs
    assert response.overall_score is None and response.interpretation == ""
    assert response.driver_assessments == {} and response.driver_details == {}
    assert response.provider_gravity == {}
    assert response.readiness == {}
    # Every configured requirement, in config order; the ones not activated are grey at 0
    assert [r["requirement_id"] for r in response.requirement_assessments] == configured
    for r in response.requirement_assessments:
        assert r["applicable"] is False and r["difficulty_level"] == 0 and r["informing_questions"] == []
        assert r["requirement_text"] and r["affected_drivers"]


def test_ai_failure_fails_the_analysis_with_a_cause(config_snapshot, monkeypatch):
    """When Bedrock fails, the analysis fails with a cause (no fallback numbers; the user retries)."""
    from src.engine.ai_failure import AnalysisFailed

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", lambda: _FailingAnalyzer())

    with pytest.raises(AnalysisFailed) as failed:
        analysis_service.run_analysis(_analysis_request())

    assert failed.value.causes and failed.value.causes[0].stage == "requirement_analysis"
    assert failed.value.as_dict()["summary"]
