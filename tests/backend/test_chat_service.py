"""Tests for chat_service.py: the chat context it builds, the reply sanitiser and Bedrock error handling.

What is tested:
    - the context summaries: Review & Adjust changes (with the AI's and the user's reasons), engine-sized
      magnitudes, the gravity fallback sentence, worked calculations in the system prompt
    - _allowed_numeric_representations: the numeric representations allowed in a reply
    - _sanitize_generated_chat_text: sentences with a decision claim or an ungrounded number are stripped
      (logged as reason codes only); grounded sentences, including ones naming a provider, pass;
      the fallback is returned when nothing is left
    - chat_about_analysis: a recommendation request gets the fixed refusal without a model call; Bedrock
      ClientError mapping (429 throttle, 504 timeout); the system prompt is identical across turns so its
      cache hits; the chat context size limit

Why:
    The sanitiser is the safety layer between Bedrock-generated prose and the
    end user. Incorrect sanitisation either leaks ungrounded claims (false negative)
    or strips every response (false positive). Bedrock error mapping ensures callers
    see appropriate HTTP status codes.

How:
    Unit tests call internal helpers directly with minimal analysis-context dicts.
    Bedrock is replaced with a MagicMock client or a fake ConverseTransport; the sanitiser
    tests need no fakes because they operate on pure data.

What is NOT covered:
    - Bedrock guardrail interaction
"""

import copy
import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from botocore.exceptions import ClientError
from fastapi import HTTPException

from app.models.requests import ChatRequest
from app.services.chat_service import (
    RECOMMENDATION_REFUSAL,
    _allowed_numeric_representations,
    _build_engine_magnitudes,
    _build_user_overrides_summary,
    _gravity_fallback,
    _sanitize_generated_chat_text,
    chat_about_analysis,
)

# The shipped model configuration (data/model_config.json), the snapshot an analysis context carries.
SHIPPED_MODEL_CONFIG = json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())


def test_review_edits_summary_lists_only_changed_items():
    """Only contributions the user changed from the AI original are summarised."""
    review_edits = {
        "factor_edits": [
            # changed (value 5 -> 10)
            {
                "question_id": "WCQ001",
                "factor_id": "F001",
                "tier": "Large",
                "value": 10,
                "ai_tier": "Medium",
                "ai_value": 5,
                "sign": 1,
            },
            # unchanged, so omitted
            {
                "question_id": "WCQ002",
                "factor_id": "F006",
                "tier": "Medium",
                "value": 5,
                "ai_tier": "Medium",
                "ai_value": 5,
                "sign": 1,
            },
        ],
        "requirement_edits": [
            # score changed (9 -> 5)
            {
                "question_id": "DPQ_D002",
                "requirement_id": "REQ016",
                "tier": "Medium",
                "score": 5,
                "ai_tier": "Large",
                "ai_score": 9,
                "linked": True,
                "ai_linked": True,
            },
            # user linked one the AI did not
            {
                "question_id": "DPQ_O001",
                "requirement_id": "REQ016",
                "tier": "Large",
                "score": 10,
                "ai_tier": "Small",
                "ai_score": 0,
                "linked": True,
                "ai_linked": False,
            },
        ],
    }
    out = _build_user_overrides_summary(review_edits)
    assert "USER OVERRIDES" in out
    # changed factor present with both values
    assert "WCQ001" in out and "factor F001" in out and "+5" in out and "+10" in out
    # unchanged factor omitted
    assert "WCQ002" not in out
    # requirement score change present
    assert "REQ016" in out and "AI set 9" in out and "you set 5" in out
    # user-linked (AI did not link) phrased explicitly
    assert "DPQ_O001" in out and "did NOT link" in out


def test_review_edits_summary_empty_when_no_changes_or_missing():
    """No edits, all-unchanged edits, or a missing block yield an empty string."""
    assert _build_user_overrides_summary(None) == ""
    assert _build_user_overrides_summary({}) == ""
    unchanged = {
        "factor_edits": [
            {
                "question_id": "X",
                "factor_id": "F",
                "tier": "Small",
                "value": 2,
                "ai_tier": "Small",
                "ai_value": 2,
                "sign": 1,
            },
        ],
        "requirement_edits": [],
    }
    assert _build_user_overrides_summary(unchanged) == ""


def test_engine_magnitudes_summarise_tier_max_no_and_roc_unvalidated():
    """A No credited at the tier maximum shows that maximum; an unvalidated Yes shows its ROC working."""
    factor_assessments = {
        "F001": {
            "name": "Portability",
            "score": 4.0,
            "contributing_questions": [
                {
                    "question_id": "WCQ002",
                    "impact": 10,
                    "source": "tier_max_no",
                    "magnitude_breakdown": {"method": "tier_maximum", "tier_max": 10, "result": 10},
                },
                {
                    "question_id": "WCQ001",
                    "impact": -6,
                    "source": "roc_unvalidated",
                    "magnitude_breakdown": {
                        "counts": {"Small": 1, "Medium": 2, "Large": 1},
                        "equation": "0.611x5 + 0.278x8 + 0.111x2 = 5.50 -> 6",
                        "result": 6,
                    },
                },
            ],
        },
    }
    out = _build_engine_magnitudes(factor_assessments)
    assert "ENGINE-SIZED CONTRIBUTIONS" in out
    assert "WCQ002 → Portability: answered No; credited with the factor's configured tier maximum (10)" in out
    assert "WCQ001 → Portability: answered Yes, not validated" in out
    assert "Small 1" in out and "Medium 2" in out and "Large 1" in out
    assert "-> 6" in out  # the ROC equation is surfaced


def test_engine_magnitudes_ignore_ai_and_user_sources():
    """Only engine-sized contributions are summarised; ai, user and not_linked are skipped."""
    factor_assessments = {
        "F006": {
            "name": "Cloud Dependencies",
            "contributing_questions": [
                {"question_id": "WCQ003", "impact": -7, "source": "ai"},
                {"question_id": "WCQ004", "impact": 9, "source": "user"},
                {"question_id": "WCQ005", "impact": 0, "source": "not_linked"},
            ],
        },
    }
    assert _build_engine_magnitudes(factor_assessments) == ""


def test_engine_magnitudes_empty_when_no_factors():
    """Missing/empty factor assessments yield an empty string."""
    assert _build_engine_magnitudes(None) == ""
    assert _build_engine_magnitudes({}) == ""


def _minimal_analysis_context(
    highest_gravity_provider="aws",
    current_provider="azure",
    overall_score=72.5,
    driver_score=65.3,
):
    """Build a minimal analysis context with known provider names and scores."""
    return {
        "overall_score": overall_score,
        "category": "multicloud",
        "interpretation": "Good alignment",
        "provider_gravity": {
            "highest_gravity_provider": highest_gravity_provider,
            "current_provider": current_provider,
            "equivalent_candidates": [],
            "provider_rankings": [
                {
                    "provider": "aws",
                    "gravity_score": 45.0,
                    "gravity_details": {},
                },
                {
                    "provider": "azure",
                    "gravity_score": 30.0,
                    "gravity_details": {},
                },
            ],
        },
        "driver_details": {
            "DRV001": {
                "name": "Performance",
                "final_score": driver_score,
                "priority": 4,
                "contributing_factors": {
                    "FAC001": {
                        "name": "Architecture Portability",
                        "factor_score": 3.0,
                        "weight": 0.4,
                        "contribution": 1.2,
                    }
                },
            },
        },
        "factor_assessments": {
            "FAC001": {"name": "Architecture Portability", "score": 3.0},
        },
        "requirement_assessments": [],
        "question_impacts": {},
        "model_configuration": {
            "model_config": copy.deepcopy(SHIPPED_MODEL_CONFIG),
            "drivers": {
                "drivers": [
                    {"id": "DRV001", "name": "Performance", "priorityRange": {"min": 1, "max": 5}},
                ]
            },
            "factors": [
                {"id": "FAC001", "name": "Architecture Portability"},
            ],
        },
    }


def test_allowed_numeric_representations_extracts_numeric_values():
    """Numeric values from the analysis context are collected as allowed representations."""
    ctx = _minimal_analysis_context(overall_score=72.5, driver_score=65.3)

    numerics = _allowed_numeric_representations(ctx)

    # A float is allowed at more than one number of decimal places ("72.5", "72.50", ...).
    assert "72.5" in numerics or "72.50" in numerics
    assert "65.3" in numerics or "65.30" in numerics
    # An int (the driver priority 4) is allowed with 0 to 4 decimal places.
    assert {"4", "4.0", "4.0000"} <= numerics


def test_sanitize_removes_decision_claims():
    """Sentences containing decision-claim language are rejected entirely."""
    allowed_numerics = {"72", "72.5", "72.50"}
    reply = "You should migrate to AWS for better performance."

    # "should" is a decision-claim word, so the only sentence is stripped and the fallback returned.
    result = _sanitize_generated_chat_text(reply, "Fallback text.", allowed_numerics)

    assert result == "Fallback text."


def test_sanitize_preserves_grounded_sentences():
    """A sentence with no decision claim whose numbers are all grounded passes."""
    # Every number in the sentence ("72.5" and "100") must be in the allowed set.
    allowed_numerics = {"72.5", "72.50", "72.500", "72.5000", "100", "100.0"}
    # No decision claim and every number grounded, so the sentence passes.
    reply = "The Performance score = 72.5 out of 100."

    result = _sanitize_generated_chat_text(reply, "Fallback.", allowed_numerics)

    assert "Performance" in result
    assert "72.5" in result


def test_sanitize_allows_grounded_provider_references():
    """A sentence naming a provider with grounded data is allowed."""
    allowed_numerics = {"72.5"}
    # Naming a provider is allowed: the sentence makes no decision claim and its number is grounded.
    reply = "AWS has the infrastructure for this 72.5 Performance case."

    result = _sanitize_generated_chat_text(reply, "Deterministic fallback.", allowed_numerics)

    assert result == "AWS has the infrastructure for this 72.5 Performance case."


def test_sanitize_returns_fallback_when_all_stripped():
    """When every sentence fails checks, the fallback text is returned."""
    allowed_numerics = {"72.5"}
    # Both sentences are decision claims ("should", "better").
    reply = "You should migrate now. AWS is clearly better."

    result = _sanitize_generated_chat_text(reply, "Safe fallback text.", allowed_numerics)

    assert result == "Safe fallback text."


def test_sanitize_logs_reason_codes_not_text(caplog):
    """A stripped sentence is logged as a reason code and sentence count only, with none of its words."""
    # Sentence 1 is a decision claim, sentence 2 has an ungrounded number, sentence 3 passes.
    reply = "You should pick Contoso. Spend is 9137 a month. The Performance score is 72.5."

    with caplog.at_level("INFO", logger="app.services.chat_service"):
        result = _sanitize_generated_chat_text(reply, "Fallback.", {"72.5"})

    stripped = [r.getMessage() for r in caplog.records if r.getMessage().startswith("chat_sentence_stripped")]
    assert stripped == [
        "chat_sentence_stripped reason=decision_claim sentence_count=1",
        "chat_sentence_stripped reason=ungrounded_number sentence_count=2",
    ]
    logged = " ".join(r.getMessage() for r in caplog.records)
    assert "Contoso" not in logged and "9137" not in logged
    assert result == "The Performance score is 72.5."


def test_bedrock_throttling_returns_429(monkeypatch):
    """Bedrock ThrottlingException maps to HTTP 429."""
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    throttle_error = ClientError(
        {"Error": {"Code": "ThrottlingException", "Message": "Rate exceeded"}},
        "InvokeModel",
    )
    mock_client = MagicMock()
    mock_client.converse.side_effect = throttle_error

    # Replace the prompt file read so the test does not depend on the prompt file.
    mock_read_text = MagicMock(return_value="System prompt: {analysis_summary}")

    request = ChatRequest(
        message="Tell me about the results",
        analysis_context=_minimal_analysis_context(),
    )

    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=mock_client),
        patch.object(Path, "read_text", mock_read_text),
    ):
        with pytest.raises(HTTPException) as exc_info:
            chat_about_analysis(request)

    assert exc_info.value.status_code == 429


def test_bedrock_timeout_returns_504(monkeypatch):
    """Bedrock ModelTimeoutException maps to HTTP 504."""
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    timeout_error = ClientError(
        {"Error": {"Code": "ModelTimeoutException", "Message": "Timeout"}},
        "InvokeModel",
    )
    mock_client = MagicMock()
    mock_client.converse.side_effect = timeout_error

    mock_read_text = MagicMock(return_value="System prompt: {analysis_summary}")

    request = ChatRequest(
        message="Explain the scores",
        analysis_context=_minimal_analysis_context(),
    )

    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=mock_client),
        patch.object(Path, "read_text", mock_read_text),
    ):
        with pytest.raises(HTTPException) as exc_info:
            chat_about_analysis(request)

    assert exc_info.value.status_code == 504


def test_user_overrides_summary_includes_gravity_score_changes():
    """Changed provider gravity scores reach the chat context; unchanged ones do not."""
    out = _build_user_overrides_summary(
        {
            "factor_edits": [],
            "requirement_edits": [],
            "gravity_edits": [
                {
                    "question_id": "DPQ_G001",
                    "provider": "aws",
                    "tier": "Small",
                    "score": 2,
                    "ai_tier": "Large",
                    "ai_score": 8,
                    "rationale": "only 8TB",
                },
                {
                    "question_id": "DPQ_G001",
                    "provider": "azure",
                    "tier": "Medium",
                    "score": 5,
                    "ai_tier": "Medium",
                    "ai_score": 5,
                    "rationale": "",
                },
            ],
        },
        provider_labels={"aws": "Amazon Web Services", "azure": "Azure"},
    )
    assert "Provider gravity score changes" in out
    assert "DPQ_G001 → Amazon Web Services: AI scored 8 (Large), you set 2 (Small). Your reason: only 8TB" in out
    assert "Azure" not in out


def test_override_lines_carry_the_ai_reason_and_the_users_reason():
    """Each changed value states what the AI set and why, and what the user set and why."""
    review_edits = {
        "factor_edits": [
            {
                "question_id": "WCQ001",
                "factor_id": "F001",
                "tier": "Small",
                "value": 2,
                "ai_tier": "Medium",
                "ai_value": 5,
                "sign": -1,
                "ai_rationale": "Partial coupling to one queue.",
                "rationale": "The queue is behind an adapter.",
            },
        ],
        "requirement_edits": [
            {
                "question_id": "DPQ_D002",
                "requirement_id": "REQ016",
                "tier": "Medium",
                "score": 5,
                "ai_tier": "Large",
                "ai_score": 9,
                "linked": True,
                "ai_linked": True,
                "ai_rationale": "Two regulators named.",
                "rationale": "Only one applies here.",
            },
        ],
        "gravity_edits": [
            {
                "question_id": "DPQ_G001",
                "provider": "aws",
                "tier": "Small",
                "score": 2,
                "ai_tier": "Large",
                "ai_score": 8,
                "ai_rationale": "Primary data store is S3.",
                "rationale": "Only archives are in S3.",
            },
        ],
    }
    out = _build_user_overrides_summary(review_edits)
    for ai_reason, user_reason in [
        ("Partial coupling to one queue.", "The queue is behind an adapter."),
        ("Two regulators named.", "Only one applies here."),
        ("Primary data store is S3.", "Only archives are in S3."),
    ]:
        assert f"AI's reason: {ai_reason}" in out
        assert f"Your reason: {user_reason}" in out


def _captured_system_prompt(context):
    """Run chat_about_analysis with Bedrock replaced, returning the system prompt it built."""
    captured = {}

    class _Transport:
        def __init__(self, **_kwargs):
            pass

        def call_text(self, system, messages, stage):
            captured["system"] = system
            return "Ok."

    request = ChatRequest(message="Explain the overall score", analysis_context=context)
    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=MagicMock()),
        patch("app.services.chat_service.ConverseTransport", _Transport),
        patch("app.services.chat_service.resolve_bedrock_model_id", return_value="test.model"),
    ):
        chat_about_analysis(request)
    return captured["system"]


def test_worked_overall_mean_uses_the_configured_priority_exponent():
    """The chat's worked overall score weights drivers as the engine does: (priority / 5) ** exponent."""
    context = _minimal_analysis_context()
    context["driver_details"] = {
        "DRV001": {"name": "Performance", "final_score": 80.0, "priority": 5},
        "DRV002": {"name": "Cost", "final_score": 40.0, "priority": 1},
    }
    context["driver_priorities"] = {"DRV001": 5, "DRV002": 1}
    context["model_configuration"]["model_config"]["driver_assessment"]["priority_exponent"] = 2.0

    system = _captured_system_prompt(context)

    # exponent 2: weights 1.0 and 0.04 -> (80 + 1.6) / 1.04 = 78.5 (exponent 1 would give 73.3)
    assert "= 78.5" in system
    assert "weight 0.04" in system


def test_chat_prompt_has_no_unused_summary_sections():
    """The prompt is the results data plus worked calculations, with no separate readiness or provider summary."""
    system = _captured_system_prompt(_minimal_analysis_context())
    assert "Driver Readiness Scores:" not in system
    assert "Provider Analysis Details:" not in system


# ── Recommendation requests ──────────────────────────────────────────────────


@pytest.mark.parametrize(
    "message",
    [
        "Which provider do you recommend?",
        "Can you give me a recommendation?",
        "Should we migrate to Azure?",
        "Should I stay on AWS or move?",
        "Which cloud should we go with?",
        "Which one is best for this workload?",
        "What is the best provider for us?",
        "I think we should move to GCP, agree?",
    ],
)
def test_a_recommendation_request_is_refused_without_calling_the_model(message):
    """The analysis reports findings, not decisions: a request for a recommendation gets the fixed
    refusal (which offers help with the results and data) and Bedrock is never called."""
    client = MagicMock()
    request = ChatRequest(message=message, analysis_context=_minimal_analysis_context())
    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=client),
        patch("app.services.chat_service.ConverseTransport") as transport,
    ):
        response = chat_about_analysis(request)
    assert response.response == RECOMMENDATION_REFUSAL
    transport.assert_not_called()
    client.converse.assert_not_called()


def test_the_refusal_says_it_cannot_recommend_and_offers_help_with_the_results():
    assert "can't provide a recommendation" in RECOMMENDATION_REFUSAL
    assert "I can help you understand your analysis results and data" in RECOMMENDATION_REFUSAL


@pytest.mark.parametrize(
    "message",
    [
        "Explain the overall score",
        "Why does AWS have the most gravity?",
        "How solid is the lead?",
        "What would change if I answered No to the data question?",
    ],
)
def test_a_question_about_the_findings_goes_to_the_model(message):
    captured = {}

    class _Transport:
        def __init__(self, **_kwargs):
            pass

        def call_text(self, system, messages, stage):
            captured["called"] = True
            return "Ok."

    request = ChatRequest(message=message, analysis_context=_minimal_analysis_context())
    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=MagicMock()),
        patch("app.services.chat_service.ConverseTransport", _Transport),
        patch("app.services.chat_service.resolve_bedrock_model_id", return_value="test.model"),
    ):
        chat_about_analysis(request)
    assert captured.get("called") is True


def test_the_prompt_carries_the_refusal_and_a_model_refusal_is_not_sanitized_away():
    """Requests the pattern misses: the prompt tells the model to reply with the same refusal, and that
    exact reply is returned whole (the sanitizer would otherwise strip the 'recommendation' sentence)."""
    captured = {}

    class _Transport:
        def __init__(self, **_kwargs):
            pass

        def call_text(self, system, messages, stage):
            captured["system"] = system
            return RECOMMENDATION_REFUSAL

    request = ChatRequest(message="Where would you put this workload?", analysis_context=_minimal_analysis_context())
    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=MagicMock()),
        patch("app.services.chat_service.ConverseTransport", _Transport),
        patch("app.services.chat_service.resolve_bedrock_model_id", return_value="test.model"),
    ):
        response = chat_about_analysis(request)
    assert RECOMMENDATION_REFUSAL in captured["system"]
    assert "{recommendation_refusal}" not in captured["system"]
    assert response.response == RECOMMENDATION_REFUSAL


def test_gravity_fallback_states_the_finding_or_the_tie():
    labels = {"aws": "AWS", "azure": "Azure", "gcp": "GCP"}
    assert _gravity_fallback({"highest_gravity_provider": "aws"}, labels) == (
        "AWS has the highest provider gravity from your answers."
    )
    assert _gravity_fallback({"highest_gravity_provider": None, "equivalent_candidates": ["azure", "gcp"]}, labels) == (
        "Azure and GCP are tied on provider gravity from your answers."
    )
    assert _gravity_fallback({}) == "Your answers give no provider gravity."


def test_gravity_fallback_names_providers_by_the_workload_names():
    """The workload's names (Workload Context, sent as provider_labels) name each provider."""
    labels = {"aws": "Amazon Web Services", "acme-cloud": "Acme Cloud"}
    assert _gravity_fallback({"highest_gravity_provider": "acme-cloud"}, labels) == (
        "Acme Cloud has the highest provider gravity from your answers."
    )
    assert _gravity_fallback({"equivalent_candidates": ["aws", "acme-cloud"]}, labels) == (
        "Amazon Web Services and Acme Cloud are tied on provider gravity from your answers."
    )


def test_chat_context_cap_is_the_chat_limit_not_the_job_storage_limit():
    """The chat request is never stored, so it is bounded by MAX_CHAT_CONTEXT_BYTES (1 MB): a 404 KB accepted
    result (the largest scenario, configuration snapshot included) is accepted; more than 1 MB is rejected."""
    from pydantic import ValidationError

    from app.models.requests import MAX_CHAT_CONTEXT_BYTES

    assert MAX_CHAT_CONTEXT_BYTES == 1_000_000
    large = {**_minimal_analysis_context(), "model_configuration": {"questions": {"text": "q" * 404_000}}}
    assert ChatRequest(message="Why?", analysis_context=large).analysis_context == large
    oversized = {
        **_minimal_analysis_context(),
        "model_configuration": {"questions": {"text": "q" * MAX_CHAT_CONTEXT_BYTES}},
    }
    with pytest.raises(ValidationError, match="chat context limit"):
        ChatRequest(message="Why?", analysis_context=oversized)


def test_chat_prompt_caches_a_system_prompt_that_is_identical_across_turns():
    """The chat caches its system prompt for 1 hour; a cache only hits when the prompt is byte-identical,
    so two turns of one conversation over the same analysis must build the same prompt."""
    from app.services import chat_service

    seen = []

    class _Transport:
        def __init__(self, **kwargs):
            seen.append({"init": kwargs})

        def call_text(self, system, messages, stage):
            seen.append({"system": system, "messages": messages})
            return "Ok."

    context = _minimal_analysis_context()
    first = ChatRequest(message="Explain the overall score", analysis_context=context)
    second = ChatRequest(
        message="And the gravity?",
        analysis_context=json.loads(json.dumps(context)),
        conversation_history=[
            {"role": "user", "content": "Explain the overall score"},
            {"role": "assistant", "content": "Ok."},
        ],
    )
    with (
        patch("app.services.chat_service._get_bedrock_client", return_value=MagicMock()),
        patch("app.services.chat_service.ConverseTransport", _Transport),
        patch("app.services.chat_service.resolve_bedrock_model_id", return_value="test.model"),
    ):
        chat_about_analysis(first)
        chat_about_analysis(second)
    inits = [s["init"] for s in seen if "init" in s]
    systems = [s["system"] for s in seen if "system" in s]
    assert all(i["system_cache_ttl"] == chat_service.CHAT_SYSTEM_CACHE_TTL == "1h" for i in inits)
    assert len(systems) == 2 and systems[0] == systems[1]


def test_gravity_score_range_in_chat_text_follows_the_configured_bands():
    """The chat prompt states the gravity scale's top from gravity.tier_bands, not a fixed 10."""
    edits = {
        "gravity_edits": [
            {
                "question_id": "DPQ_G001",
                "provider": "aws",
                "score": 5,
                "source": "user",
                "ai_score": 7,
                "rationale": "r",
            }
        ]
    }
    assert "score 1-8 " in _build_user_overrides_summary(edits, 8)
    assert "score 1-10 " in _build_user_overrides_summary(edits)
