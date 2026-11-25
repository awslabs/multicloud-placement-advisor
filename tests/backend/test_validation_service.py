"""Tests for validation_service.py: the answer-check prompts (Pass 1 and Pass 2) and their failure handling.

What is tested:
    - _build_validation_prompt and _platform_text: the question text sits in the guarded (user data) part;
      severity context is present; the platform block names each selected provider by id and workload name
    - validate_answer (Pass 1): throttling or a content filter on every attempt fails the check with a
      named cause (AnalysisFailed); the answer is never accepted unchecked
    - generate_followups (Pass 2): a Bedrock service error fails the check with its cause; follow-up
      questions over the length cap are shortened and recorded
    - logging: malformed output and failed checks log metadata only, unless LOG_RAW_MODEL_OUTPUT is on

Why:
    Validation is the first AI interaction in the assessment flow. Prompt construction
    determines answer quality, and a failed check must surface its cause so the user can retry.

How:
    Helper functions are tested with minimal dicts matching the question schema. Bedrock is a
    MagicMock client. The config_snapshot fixture provides real config data.
"""

import json
from unittest.mock import MagicMock, patch

import pytest
from botocore.exceptions import ClientError

from app.models.requests import AIFollowUpRequest, FollowUpRequest
from app.services.validation_service import (
    _build_validation_prompt,
    _platform_text,
    generate_followups,
    validate_answer,
)
from src.engine.ai_failure import AnalysisFailed


def _question(question_id="WCQ001", text="Does the workload use containers?", affected_drivers=None):
    """Build a minimal question dict matching the config schema."""
    return {
        "id": question_id,
        "text": text,
        "category": "workloadContext",
        "providerGravity": {
            "affected_drivers": {d: {} for d in (affected_drivers or ["DRV001"])},
        },
        "affectedFactors": {"FAC001": {"yes": {"impact": "increase"}, "no": {"impact": "decrease"}}},
    }


def test_build_validation_prompt_includes_question_text():
    """The assembled prompt contains the original question text."""
    question = _question(text="Does the workload use proprietary APIs?")

    _, guarded = _build_validation_prompt(
        question=question,
        answer_json='{"workload_answer": "Yes, we use some proprietary APIs"}',
        platform=_platform_text("aws", ["azure", "gcp"], {}),
        pass1_knowledge="## Severity Test\nTest content here.",
    )

    # The question is user-facing data, so it is in the guarded portion.
    assert "<question>\nDoes the workload use proprietary APIs?\n</question>" in guarded


def test_build_validation_prompt_includes_severity_context():
    """The prompt includes severity tier context for the AI to evaluate."""
    question = _question()

    instructions, guarded = _build_validation_prompt(
        question=question,
        answer_json='{"workload_answer": "We use Docker containers"}',
        platform=_platform_text("azure", ["aws", "gcp"], {}),
        pass1_knowledge="## Severity Test\nLarge/Medium/Small tiers.",
    )

    prompt = instructions + guarded
    assert "severity tier" in prompt.lower() or "severity" in prompt.lower()
    assert "Large" in prompt or "Medium" in prompt or "Small" in prompt


def test_platform_text_names_each_selected_provider_by_its_id_and_workload_name():
    """The <platform> block lists the workload's providers as selected: each id (the key the answer and the
    model's provider_tiers use), with the name chosen on Workload Context when there is one."""
    text = _platform_text(
        "on-premises",
        ["aws", "acme-cloud"],
        {"aws": "Amazon Web Services", "acme-cloud": "Acme Cloud", "on-premises": "On-Premises"},
    )
    assert text == (
        "Current Provider: on-premises (On-Premises)\n"
        "Target Platforms: aws (Amazon Web Services), acme-cloud (Acme Cloud)"
    )


def test_platform_text_assumes_no_targets_when_none_are_given():
    """With no workload context the block says unknown; it never names providers the user did not pick."""
    assert _platform_text("unknown", [], {}) == "Current Provider: unknown\nTarget Platforms: unknown"


def test_validate_answer_bedrock_throttle_fails_with_a_transport_cause(monkeypatch, config_snapshot):
    """Throttling that botocore could not retry away fails the check with a transport cause (the API
    returns 503 AI_FAILED and the UI offers Retry check); it is never accepted unchecked."""
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    throttle_error = ClientError(
        {"Error": {"Code": "ThrottlingException", "Message": "Rate exceeded"}},
        "InvokeModel",
    )
    mock_client = MagicMock()
    mock_client.converse.side_effect = throttle_error

    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)

    request = AIFollowUpRequest(
        question_id="WCQ001",
        workload_answer="We use containers extensively for all microservices and run Kubernetes.",
        priorities={"DRV001": 3},
        workload_info=json.dumps(
            {
                "currentProvider": "aws",
                "targetPlatforms": ["azure", "gcp"],
                "providerLabels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
            }
        ),
    )

    with patch("app.services.validation_service._get_bedrock_client", return_value=mock_client):
        with pytest.raises(AnalysisFailed) as exc_info:
            validate_answer(request)

    assert [(c.code, c.kind, c.items) for c in exc_info.value.causes] == [("throttled", "transport", ("WCQ001",))]


def test_pass1_content_filtered_on_every_attempt_names_the_cause(monkeypatch, config_snapshot):
    """When the model's own content filter stops every Pass 1 attempt, the check fails with cause
    content_filtered, not the generic no_tool_output."""
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.filtered-v1")
    mock_client = MagicMock()
    mock_client.converse.return_value = {
        "output": {"message": {"content": []}},
        "stopReason": "content_filtered",
        "usage": {"outputTokens": 0},
    }
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    request = AIFollowUpRequest(
        question_id="WCQ001",
        workload_answer="We use containers extensively for all microservices and run Kubernetes.",
        priorities={"DRV001": 3},
        workload_info=json.dumps(
            {
                "currentProvider": "aws",
                "targetPlatforms": ["azure", "gcp"],
                "providerLabels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
            }
        ),
    )

    with patch("app.services.validation_service._get_bedrock_client", return_value=mock_client):
        with pytest.raises(AnalysisFailed) as exc_info:
            validate_answer(request)

    assert [(c.code, c.kind) for c in exc_info.value.causes] == [("content_filtered", "content")]


def test_followups_bedrock_error_fails_with_a_transport_cause(monkeypatch, config_snapshot):
    """A Bedrock service error during follow-ups fails the check with its cause (no stand-in question)."""
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    generic_error = ClientError(
        {"Error": {"Code": "InternalServerException", "Message": "Service error"}},
        "InvokeModel",
    )
    mock_client = MagicMock()
    mock_client.converse.side_effect = generic_error

    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)

    request = FollowUpRequest(
        question_id="WCQ001",
        workload_answer="We use containers",
        pass1_reasoning="Need more detail about container orchestration",
    )

    with patch("app.services.validation_service._get_bedrock_client", return_value=mock_client):
        with pytest.raises(AnalysisFailed) as exc_info:
            generate_followups(request)

    assert [(c.code, c.kind) for c in exc_info.value.causes] == [("service_error", "transport")]


# ── Follow-up length cap (FOLLOWUP_TARGET_CHARS 400 in the prompt, FOLLOWUP_MAX_CHARS 500 enforced) ──


def test_follow_up_within_cap_is_unchanged_and_not_recorded():
    from app.services.validation_service import _capped_follow_up

    failures: list = []
    question = "Which applies: X, Y, or something else? Please answer in your own words."
    assert _capped_follow_up(question, failures) == question
    assert failures == []


def test_follow_up_over_cap_is_cut_at_a_word_and_recorded():
    from app.services.validation_service import FOLLOWUP_MAX_CHARS, _capped_follow_up

    failures: list = []
    question = ("option, " * 80).strip()
    out = _capped_follow_up(question, failures)
    assert len(out) <= FOLLOWUP_MAX_CHARS
    assert not out.endswith((",", " ")) and out.endswith("option")
    assert len(failures) == 1 and "truncated" in failures[0]


def test_prompt_asks_for_target_below_hard_cap():
    from app.services import validation_service as vs

    assert vs.FOLLOWUP_TARGET_CHARS < vs.FOLLOWUP_MAX_CHARS
    assert f"at most {vs.FOLLOWUP_TARGET_CHARS} characters" in vs._PASS2_TASKS
    assert f"at most {vs.FOLLOWUP_MAX_CHARS} characters." not in vs._PASS2_TASKS


# ── Malformed Pass 1 logging: metadata by default, raw only behind the debug switch ──

_MALFORMED = {"reasoning": "the user said ACME-SECRET-WORKLOAD runs on-prem", "severity_tier": None}


def _malformed_log_lines(caplog, raw_switch: bool):
    from app.services import validation_service as vs

    settings = MagicMock(LOG_RAW_MODEL_OUTPUT=raw_switch)
    with patch.object(vs, "get_settings", return_value=settings), caplog.at_level("WARNING", logger=vs.logger.name):
        vs._log_pass1_malformed("WCQ001", 1, "end_turn", _MALFORMED)
    return [r.getMessage() for r in caplog.records]


def test_malformed_pass1_logs_metadata_only_by_default(caplog):
    """Default: the stop reason, size and keys are logged; none of the output's (user-derived) text is."""
    lines = _malformed_log_lines(caplog, raw_switch=False)
    assert len(lines) == 1
    assert "stop_reason=end_turn" in lines[0] and "keys=['reasoning', 'severity_tier']" in lines[0]
    assert "ACME-SECRET-WORKLOAD" not in " ".join(lines)


def test_malformed_pass1_logs_truncated_raw_when_debug_switch_on(caplog):
    """LOG_RAW_MODEL_OUTPUT on: a second line carries the raw output, capped at RAW_OUTPUT_LOG_CHARS."""
    from app.services import validation_service as vs

    lines = _malformed_log_lines(caplog, raw_switch=True)
    assert len(lines) == 2
    assert "ACME-SECRET-WORKLOAD" in lines[1]
    assert len(lines[1]) < vs.RAW_OUTPUT_LOG_CHARS + 100


def test_raw_model_output_switch_defaults_off(monkeypatch):
    """The debug switch is off unless the environment turns it on."""
    from app.settings import Settings

    monkeypatch.delenv("LOG_RAW_MODEL_OUTPUT", raising=False)
    assert Settings(_env_file=None).LOG_RAW_MODEL_OUTPUT is False


def _verify_log_lines(caplog, raw_switch: bool):
    from app.services import validation_service as vs

    errors = [
        "AWS: answer_quote 'ACME-SECRET-WORKLOAD runs here' is not words copied from AWS's answer",
        "AWS: sufficient but criterion_met is empty",
        "ANSWER: sufficient but criterion_met is empty",
    ]
    with (
        patch.object(vs, "get_settings", return_value=MagicMock(LOG_RAW_MODEL_OUTPUT=raw_switch)),
        caplog.at_level("WARNING", logger=vs.logger.name),
    ):
        vs._log_pass1_verify_failed("WCQ001", 2, errors)
    return [r.getMessage() for r in caplog.records]


def test_verify_failures_log_count_and_entries_only_by_default(caplog):
    """Default: error count and which answer entries failed; the quoted answer text is not logged."""
    lines = _verify_log_lines(caplog, raw_switch=False)
    assert lines == [
        "answer_validation_pass1_verify_failed question=WCQ001 attempt=2 error_count=3 " "entries=['ANSWER', 'AWS']"
    ]


def test_verify_failures_log_raw_errors_only_with_debug_switch(caplog):
    """LOG_RAW_MODEL_OUTPUT on: a second line carries the full error text."""
    lines = _verify_log_lines(caplog, raw_switch=True)
    assert len(lines) == 2 and "ACME-SECRET-WORKLOAD" in lines[1]
