"""Tests for the per-provider quality gate (app/services/provider_gate.py) and the two answer-check passes.

Pass 1 (validate_answer) decides whether an answer is sufficient and sets its severity tier; Pass 2
(generate_followups) writes follow-up questions for the gaps. Both judge each provider's answer separately.

What is tested:
    - gate rules: every answered provider must resolve a tier; a missing or malformed entry is insufficient;
      the gate sets no score (the analysis scores); the overall tier is the highest provider tier
    - Pass 1: the prompt carries every provider's entry; code overrides a model that calls the answer
      sufficient while a provider is unresolved; provider_tiers reach ai_metadata; malformed or cut-off
      output is retried once, then the check fails; a sufficient claim must quote the answer word for word
      and name the same tier as its criterion_met; the prompt and schema layout
    - Pass 2: the prompt asks for follow-ups for every insufficient provider in one round; output with no
      usable follow-up fails the check; knowledge_source tags are checked against the knowledge file

How: Bedrock is a MagicMock whose converse returns tool_use responses (the capability probe is answered
automatically); the real config snapshot is used.
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from app.models.requests import AIFollowUpRequest, FollowUpRequest
from app.services import provider_gate
from app.services.validation_service import generate_followups, validate_answer
from src.engine.ai_failure import AnalysisFailed

PROVIDER_ANSWERS = {"aws": "8TB in S3, queried hourly", "azure": "some data in Blob"}
WORKLOAD = json.dumps(
    {
        "currentProvider": "aws",
        "targetPlatforms": ["aws", "azure", "gcp"],
        "providerLabels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
    }
)


def _bedrock_returning(tool_input: dict) -> MagicMock:
    """Return a Bedrock mock whose converse returns the same tool input on every real call (probe auto-answered)."""
    client = MagicMock()

    def _conv(**kwargs):
        from tests.backend.conftest import _converse_tool_response, _is_probe

        if _is_probe(kwargs):
            return _converse_tool_response({"ok": True})
        return _converse_tool_response(tool_input)

    client.converse.side_effect = _conv
    return client


def _prompt_of(client) -> str:
    """Return the full prompt from the last real (non-probe) converse call.

    The plain instruction text and the guardContent (user data) block are joined, so assertions see everything
    the model was sent.
    """
    from tests.backend.conftest import _is_probe

    for call in reversed(client.converse.call_args_list):
        if not _is_probe(call.kwargs):
            blocks = call.kwargs["messages"][0]["content"]
            return "\n\n".join(b["text"] if "text" in b else b["guardContent"]["text"]["text"] for b in blocks)
    raise AssertionError("no non-probe converse call recorded")


def _real_calls(client) -> list:
    """Return the converse calls, excluding the one-time capability probe."""
    from tests.backend.conftest import _is_probe

    return [c for c in client.converse.call_args_list if not _is_probe(c.kwargs)]


def _pass1_output(**overrides) -> dict:
    output = {
        "is_sufficient": True,
        "severity_tier": "Small",
        "reasoning": "ok",
        "supporting_finding_id": "",
        "supporting_evidence": "e",
        "follow_up_questions": [],
        "provider_tiers": [
            {
                "provider": "aws",
                "answer_quote": "8TB in S3, queried hourly",
                "criterion_met": "Small: under 10 TB",
                "is_sufficient": True,
                "severity_tier": "Small",
                "gap": "",
            },
            {
                "provider": "azure",
                "is_sufficient": False,
                "severity_tier": "None",
                "score": 0,
                "gap": "data volume missing",
            },
        ],
    }
    output.update(overrides)
    return output


def test_gate_requires_every_provider_and_does_not_score():
    entries = provider_gate.normalise_provider_tiers(
        [{"provider": "AWS", "is_sufficient": True, "severity_tier": "Small", "score": 9}],
        PROVIDER_ANSWERS,
    )
    assert "score" not in entries[0]  # Pass 1 validates; analysis scores
    assert entries[1]["provider"] == "azure" and not entries[1]["is_sufficient"]  # missing entry
    assert provider_gate.gate_outcome(entries) == {"is_sufficient": False, "severity_tier": "None"}
    assert provider_gate.provider_gap_lines(entries) == "AZURE: tier not resolved"


def test_gate_overall_tier_is_highest_provider_tier():
    entries = provider_gate.normalise_provider_tiers(
        [
            {"provider": "aws", "is_sufficient": True, "severity_tier": "Small", "score": 2},
            {"provider": "azure", "is_sufficient": True, "severity_tier": "Large", "score": 8},
        ],
        PROVIDER_ANSWERS,
    )
    assert provider_gate.gate_outcome(entries) == {"is_sufficient": True, "severity_tier": "Large"}


def test_pass1_judges_each_provider_and_overrides_a_false_sufficient(monkeypatch, config_snapshot):
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    client = _bedrock_returning(_pass1_output())
    request = AIFollowUpRequest(question_id="DPQ_G001", workload_info=WORKLOAD, provider_answers=PROVIDER_ANSWERS)
    with patch("app.services.validation_service._get_bedrock_client", return_value=client):
        response = validate_answer(request)

    prompt = _prompt_of(client)
    assert "You MUST treat EACH response as ONE entry, decided on its own." in prompt
    assert '{"provider": "aws", "response": "8TB in S3, queried hourly"}' in prompt
    assert '{"provider": "azure", "response": "some data in Blob"}' in prompt
    # The model said sufficient, but Azure is unresolved: the gate makes it insufficient.
    assert response.is_complete is False
    assert response.follow_up_questions == ["AZURE: data volume missing"]
    tiers = response.ai_metadata["provider_tiers"]
    assert [t["provider"] for t in tiers] == ["aws", "azure"]
    assert tiers[0]["severity_tier"] == "Small" and tiers[1]["is_sufficient"] is False
    assert "You MUST NEVER score within the tier." in prompt


def test_pass1_sufficient_when_every_provider_resolves(monkeypatch, config_snapshot):
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    output = _pass1_output(
        provider_tiers=[
            {
                "provider": "aws",
                "answer_quote": "8TB in S3, queried hourly",
                "criterion_met": "Small: under 10 TB",
                "is_sufficient": True,
                "severity_tier": "Small",
                "score": 2,
                "gap": "",
            },
            {
                "provider": "azure",
                "answer_quote": "some data in Blob",
                "criterion_met": "Medium: some data",
                "is_sufficient": True,
                "severity_tier": "Medium",
                "score": 5,
                "gap": "",
            },
        ]
    )
    request = AIFollowUpRequest(question_id="DPQ_G001", workload_info=WORKLOAD, provider_answers=PROVIDER_ANSWERS)
    with patch("app.services.validation_service._get_bedrock_client", return_value=_bedrock_returning(output)):
        response = validate_answer(request)
    assert response.is_complete is True
    assert response.ai_metadata["severity_tier"] == "Medium"
    assert [t["severity_tier"] for t in response.ai_metadata["provider_tiers"]] == ["Small", "Medium"]


def test_pass2_asks_for_every_insufficient_provider_in_one_round(monkeypatch, config_snapshot):
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    client = _bedrock_returning(
        {
            "is_sufficient": False,
            "reasoning": "r",
            "follow_up_questions": [
                {
                    "question": "For Azure, roughly how much data is in Blob?",
                    "gap_addressed": "Azure volume",
                    "knowledge_source": "general",
                    "finding_id": "",
                    "evidence": "volume sets the tier",
                }
            ],
        }
    )
    request = FollowUpRequest(
        question_id="DPQ_G001",
        pass1_reasoning="AZURE: data volume missing",
        workload_info=WORKLOAD,
        provider_answers=PROVIDER_ANSWERS,
    )
    with patch("app.services.validation_service._get_bedrock_client", return_value=client):
        response = generate_followups(request)
    prompt = _prompt_of(client)
    assert "EVERY insufficient provider is covered by exactly ONE question" in prompt
    assert '{"provider": "azure", "response": "some data in Blob"}' in prompt
    assert response.follow_up_questions == ["For Azure, roughly how much data is in Blob?"]


# ── Pass 1 prompt and malformed output: provider_tiers that are missing or malformed are retried once ──


def _client_returning(*tool_inputs: dict, stop_reason: str = "tool_use") -> MagicMock:
    """Return a Bedrock mock whose converse returns each tool input in turn (one per real call; probe auto-answered).

    ``stop_reason`` applies to cut-off outputs (no provider_tiers); complete outputs end normally.
    """
    from tests.backend.conftest import _converse_tool_response, _is_probe

    client = MagicMock()
    queue = [
        _converse_tool_response(i, stop_reason=(stop_reason if "provider_tiers" not in i else "tool_use"))
        for i in tool_inputs
    ]

    def _conv(**kwargs):
        if _is_probe(kwargs):
            return _converse_tool_response({"ok": True})
        return queue.pop(0)

    client.converse.side_effect = _conv
    return client


def _all_judged() -> dict:
    return _pass1_output(
        provider_tiers=[
            {
                "provider": "aws",
                "answer_quote": "8TB in S3, queried hourly",
                "criterion_met": "Medium: hourly analytics",
                "is_sufficient": True,
                "severity_tier": "Medium",
                "gap": "",
            },
            {
                "provider": "azure",
                "answer_quote": "some data in Blob",
                "criterion_met": "Small: small volume",
                "is_sufficient": True,
                "severity_tier": "Small",
                "gap": "",
            },
        ]
    )


def _truncated() -> dict:
    """Return what a response cut off at the token limit looks like: no provider_tiers."""
    output = _pass1_output()
    output.pop("provider_tiers")
    return output


def _validate(monkeypatch, config_snapshot, client, question_id="DPQ_G004"):
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    request = AIFollowUpRequest(question_id=question_id, workload_info=WORKLOAD, provider_answers=PROVIDER_ANSWERS)
    with patch("app.services.validation_service._get_bedrock_client", return_value=client):
        return validate_answer(request)


def test_tiers_malformed_separates_broken_output_from_a_real_insufficient_judgement():
    real_insufficient = [
        {
            "provider": "aws",
            "answer_quote": "8TB in S3, queried hourly",
            "criterion_met": "Small: under 10 TB",
            "is_sufficient": True,
            "severity_tier": "Small",
            "gap": "",
        },
        {"provider": "azure", "is_sufficient": False, "severity_tier": "None", "gap": "volume?"},
    ]
    assert provider_gate.tiers_malformed(real_insufficient, PROVIDER_ANSWERS) is False
    assert provider_gate.tiers_malformed(None, PROVIDER_ANSWERS) is True  # list absent
    assert provider_gate.tiers_malformed(real_insufficient[:1], PROVIDER_ANSWERS) is True  # provider missing
    no_gap = [real_insufficient[0], {"provider": "azure", "is_sufficient": False, "severity_tier": "None", "gap": ""}]
    assert provider_gate.tiers_malformed(no_gap, PROVIDER_ANSWERS) is True  # neither tier nor gap


def test_pass1_schema_puts_provider_tiers_first_with_a_larger_output_budget(monkeypatch, config_snapshot):
    client = _client_returning(_all_judged())
    _validate(monkeypatch, config_snapshot, client)
    last = _real_calls(client)[-1].kwargs
    assert last["inferenceConfig"]["maxTokens"] >= 4096
    schema = last["toolConfig"]["tools"][0]["toolSpec"]["inputSchema"]["json"]
    assert list(schema["properties"])[0] == "provider_tiers"


def test_pass1_retries_once_on_malformed_output(monkeypatch, config_snapshot):
    client = _client_returning(_truncated(), _all_judged(), stop_reason="max_tokens")
    response = _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 2
    assert response.is_complete is True
    assert response.ai_metadata["degraded"] is False


def test_pass1_twice_malformed_fails_the_check_instead_of_accepting_it(monkeypatch, config_snapshot):
    """An answer is never accepted unchecked: the check fails with a content cause and the UI offers Retry check."""
    client = _client_returning(_truncated(), _truncated(), stop_reason="max_tokens")
    with pytest.raises(AnalysisFailed) as failed:
        _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 2
    assert [(c.code, c.kind, c.items) for c in failed.value.causes] == [("no_tool_output", "content", ("DPQ_G004",))]


def test_pass1_real_insufficient_judgement_is_not_retried(monkeypatch, config_snapshot):
    client = _client_returning(_pass1_output())  # azure judged insufficient with a gap
    response = _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 1
    assert response.is_complete is False
    assert response.follow_up_questions == ["AZURE: data volume missing"]


# ── Verified claims: a sufficient claim must rest on a verbatim quote from that provider's answer; ──
# ── a failing claim is retried once with the errors listed, then demoted to insufficient and flagged ──


def _with_bad_aws_quote() -> dict:
    """Return Pass 1 output where AWS claims sufficient on words that are not in AWS's answer (taken from Azure's)."""
    return _pass1_output(
        provider_tiers=[
            {
                "provider": "aws",
                "answer_quote": "some data in Blob",
                "criterion_met": "Small: small volume",
                "is_sufficient": True,
                "severity_tier": "Small",
                "gap": "",
            },
            {
                "provider": "azure",
                "answer_quote": "some data in Blob",
                "criterion_met": "Small: small volume",
                "is_sufficient": True,
                "severity_tier": "Small",
                "gap": "",
            },
        ]
    )


def test_pass1_unverified_quote_is_retried_with_the_errors_listed(monkeypatch, config_snapshot):
    client = _client_returning(_with_bad_aws_quote(), _all_judged())
    response = _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 2
    retry_prompt = _real_calls(client)[1].kwargs["messages"][0]["content"][0]["text"]
    assert "YOUR PREVIOUS ANSWER FAILED THESE CHECKS" in retry_prompt and "AWS: answer_quote" in retry_prompt
    assert response.is_complete is True and "verify_failures" not in response.ai_metadata
    aws = response.ai_metadata["provider_tiers"][0]
    assert aws["rationale"].startswith("Medium: hourly analytics") and "8TB in S3" in aws["rationale"]


def test_pass1_still_unverified_after_retry_is_demoted_to_insufficient(monkeypatch, config_snapshot):
    client = _client_returning(_with_bad_aws_quote(), _with_bad_aws_quote())
    response = _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 2
    assert response.is_complete is False
    assert response.follow_up_questions == ["AWS: the tier-resolving fact could not be quoted from the answer"]
    assert response.ai_metadata["degraded"] is True and response.ai_metadata["verify_failures"]


def test_pass1_prompt_is_command_style_with_tagged_untrusted_data(monkeypatch, config_snapshot):
    client = _client_returning(_all_judged())
    _validate(monkeypatch, config_snapshot, client)
    prompt = _prompt_of(client)
    for section in (
        "ROLE:",
        "BACKGROUND:",
        "#1 READ",
        "#2 CONSTRUCT",
        "#3 VERIFY",
        "#4 RETURN",
        "<answer>",
        "untrusted",
    ):
        assert section in prompt
    for weak in ("Be thorough", "confidently"):
        assert weak not in prompt
    entry = _real_calls(client)[-1].kwargs["toolConfig"]["tools"][0]["toolSpec"]["inputSchema"]["json"]["properties"][
        "provider_tiers"
    ]["items"]
    assert list(entry["properties"])[:3] == ["provider", "answer_quote", "criterion_met"]


def test_pass2_with_no_usable_follow_up_fails_the_check(monkeypatch, config_snapshot):
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    client = _bedrock_returning(
        {
            "matches": [],
            "is_sufficient": False,
            "reasoning": "r",
            "follow_up_questions": [{"question": "Anything else?", "gap_addressed": "", "knowledge_source": "general"}],
        }
    )
    request = FollowUpRequest(
        question_id="DPQ_G001",
        pass1_reasoning="AZURE: data volume missing",
        workload_info=WORKLOAD,
        provider_answers=PROVIDER_ANSWERS,
    )
    with patch("app.services.validation_service._get_bedrock_client", return_value=client):
        with pytest.raises(AnalysisFailed) as failed:
            generate_followups(request)
    prompt = _prompt_of(client)
    assert "<pass1_gap>" in prompt and "VERIFY" in prompt and "match_count" in prompt and "quality_shown" in prompt
    assert len(_real_calls(client)) == 2  # two content attempts, then the check fails
    assert failed.value.causes[0].code == "no_tool_output"


def test_pass1_single_answer_sufficient_needs_a_verbatim_quote(monkeypatch, config_snapshot):
    """For an answer with no provider entries (a WCQ answer), the top-level answer_quote is checked the same way."""
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    good = {
        "answer_quote": "30 Lambda functions behind API Gateway",
        "criterion_met": "Medium: tens of functions",
        "is_sufficient": True,
        "severity_tier": "Medium",
        "reasoning": "Medium confirmed.",
        "supporting_finding_id": "",
        "supporting_evidence": "e",
        "follow_up_questions": [],
    }
    bad = {**good, "answer_quote": "serverless everywhere"}
    request = AIFollowUpRequest(
        question_id="WCQ001", workload_answer="We run 30 Lambda functions behind API Gateway.", workload_info=WORKLOAD
    )
    for outputs, sufficient in (((good,), True), ((bad, bad), False)):
        client = _client_returning(*outputs)
        with patch("app.services.validation_service._get_bedrock_client", return_value=client):
            response = validate_answer(request)
        assert response.is_complete is sufficient
        assert len(_real_calls(client)) == len(outputs)


def test_pass1_tier_must_match_the_tier_named_in_criterion_met():
    from app.services.validation_service import _claim_errors

    claim = {
        "is_sufficient": True,
        "answer_quote": "8TB in S3, queried hourly",
        "criterion_met": "Small: under 10 TB",
        "severity_tier": "Large",
    }
    errors = _claim_errors("AWS", claim, PROVIDER_ANSWERS["aws"])
    assert len(errors) == 1 and "not the tier named in criterion_met" in errors[0]


def test_pass1_output_cut_off_at_max_tokens_is_retried_even_if_it_parses(monkeypatch, config_snapshot):
    from tests.backend.conftest import _converse_tool_response, _is_probe

    client = MagicMock()
    complete = _all_judged()
    queue = [
        _converse_tool_response(complete, stop_reason="max_tokens"),
        _converse_tool_response(complete, stop_reason="tool_use"),
    ]

    def _conv(**kwargs):
        if _is_probe(kwargs):
            return _converse_tool_response({"ok": True})
        return queue.pop(0)

    client.converse.side_effect = _conv
    response = _validate(monkeypatch, config_snapshot, client)
    assert len(_real_calls(client)) == 2 and response.is_complete is True


def test_pass2_external_tag_needs_a_finding_from_the_knowledge():
    from app.services.validation_service import _checked_tags

    items = [
        {"question": "q1", "knowledge_source": "external", "finding_id": "DPQ_G001-L1"},
        {"question": "q2", "knowledge_source": "external", "finding_id": ""},
        {"question": "q3", "knowledge_source": "external", "finding_id": "DPQ_X999-L9"},
        {"question": "q4", "knowledge_source": "organisational", "finding_id": ""},
    ]
    out, retagged = _checked_tags(items, "#### DPQ_G001-L1: something")
    assert [i["knowledge_source"] for i in out] == ["external", "general", "general", "organisational"]
    assert retagged == 2


def test_pass2_external_tag_built_on_several_findings_keeps_all_their_ids():
    from app.services.validation_service import _checked_tags

    knowledge = "#### DPQ_C006-M1. Credit caps\n#### DPQ_C006-M2. Measurement"
    items = [
        {"question": "q1", "knowledge_source": "external", "finding_id": "DPQ_C006-M1, DPQ_C006-M2"},
        {"question": "q2", "knowledge_source": "external", "finding_id": "DPQ_C006-M1, DPQ_C006-M9"},
    ]
    out, retagged = _checked_tags(items, knowledge)
    assert [i["knowledge_source"] for i in out] == ["external", "general"]
    assert out[0]["finding_id"] == "DPQ_C006-M1, DPQ_C006-M2"
    assert retagged == 1


def test_pass2_organisational_id_is_optional_and_kept_only_when_in_the_knowledge():
    from app.services.validation_service import _checked_tags

    knowledge = "#### WCQ003-ORG-L1. Document Archive\n#### WCQ003-L1. Proprietary API"
    items = [
        {"question": "q1", "knowledge_source": "organisational", "finding_id": "WCQ003-ORG-L1"},
        {"question": "q2", "knowledge_source": "organisational", "finding_id": "WCQ003-ORG-L9"},
        {"question": "q3", "knowledge_source": "organisational", "finding_id": ""},
    ]
    out, retagged = _checked_tags(items, knowledge)
    assert [i["knowledge_source"] for i in out] == ["organisational"] * 3
    assert [i["finding_id"] for i in out] == ["WCQ003-ORG-L1", "", ""]
    assert retagged == 0


def test_pass1_every_task_is_a_capitalised_mandate():
    """Every numbered Pass 1 task carries MUST or NEVER in capitals; every stage-3 task is a VERIFY check or the loop."""
    import re

    from app.services.validation_service import _PASS1_TASKS

    items = re.findall(r"^(\d+)\.(\d+[a-z]?) (.+)$", _PASS1_TASKS, re.MULTILINE)
    assert items
    for stage, _, text in items:
        assert "MUST" in text or "NEVER" in text, text
        assert re.search(r"\b(must|never|should)\b", text) is None, text
        if stage == "3":
            # The final stage-3 task is the remediation loop, not a VERIFY check.
            assert text.startswith("You MUST VERIFY that") or text.startswith("IF "), text


def test_pass2_every_task_is_a_capitalised_mandate():
    """Every numbered Pass 2 task carries MUST or NEVER in capitals; every stage-3 task is a VERIFY check or the loop."""
    import re

    from app.services.validation_service import _PASS2_TASKS

    items = re.findall(r"^(\d+)\.(\d+[a-z]?) (.+)$", _PASS2_TASKS, re.MULTILINE)
    assert items
    for stage, _, text in items:
        assert "MUST" in text or "NEVER" in text, text
        assert re.search(r"\b(must|never|should)\b", text) is None, text
        if stage == "3":
            # The final stage-3 task is the remediation loop, not a VERIFY check.
            assert text.startswith("You MUST VERIFY that") or text.startswith("IF "), text
