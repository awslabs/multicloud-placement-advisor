"""Every retry of the answer check tells the model what was wrong with the attempt before it.

What is tested:
    - Pass 1: a retry after an output that could not be used (cut off, no tool output, a required field
      missing) says so and why, where it used to resend the same request.
    - Pass 2: a retry after unusable follow-ups, or an output that did not match the tool schema, says why.

How: Pass 1's model call (_invoke_pass1) and Pass 2's transport are replaced with fakes that record each
prompt. No Bedrock calls.
"""

import json
from unittest.mock import patch

import pytest

from app.models.requests import FollowUpRequest
from app.services import validation_service as vs
from src.engine.ai_failure import AnalysisFailed
from src.engine.converse_transport import StructuredOutputError

PARAMS = {"body": json.dumps({"messages": [{"content": "PROMPT"}], "tools": [{}]})}


def _pass1_prompts(*outputs):
    """Run Pass 1 against scripted (data, stop_reason) outputs; return the prompt of every attempt."""
    prompts, script = [], list(outputs)

    def invoke(_bedrock, params):
        prompts.append(json.loads(params["body"])["messages"][0]["content"])
        return script.pop(0)

    with patch.object(vs, "_invoke_pass1", invoke):
        vs._run_pass1(None, PARAMS, "WCQ001", None)
    return prompts


def test_pass1_retry_after_a_cut_off_output_says_it_was_cut_off():
    prompts = _pass1_prompts(({}, "max_tokens"), ({}, "max_tokens"))
    assert prompts[0] == "PROMPT"
    assert "YOUR PREVIOUS ANSWER COULD NOT BE USED: it was cut off at the output limit" in prompts[1]


def test_pass1_retry_after_a_malformed_output_names_the_missing_field_problem():
    prompts = _pass1_prompts(({"is_sufficient": "yes"}, "tool_use"), ({}, "max_tokens"))
    assert vs.PASS1_MALFORMED in prompts[1]


class _Transport:
    """A Pass 2 transport that records the instructions of every call and plays a script."""

    script: list = []
    instructions: list[str] = []

    def __init__(self, **_kwargs):
        pass

    def call_tool(self, instructions, *_args, **_kwargs):
        _Transport.instructions.append(instructions)
        out = _Transport.script.pop(0)
        if isinstance(out, BaseException):
            raise out
        return out


def _pass2_instructions(monkeypatch, config_snapshot, script):
    """Run Pass 2 against a scripted transport until it fails; return the instructions of every attempt."""
    import app.main as _main

    monkeypatch.setattr(_main, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setenv("BEDROCK_MODEL_ID", "test.model-v1")
    _Transport.instructions, _Transport.script = [], list(script)
    request = FollowUpRequest(question_id="WCQ001", workload_answer="We use containers", pass1_reasoning="detail")
    with (
        patch.object(vs, "ConverseTransport", _Transport),
        patch.object(vs, "_get_bedrock_client", return_value=None),
        pytest.raises(AnalysisFailed),
    ):
        vs.generate_followups(request)
    return _Transport.instructions


def test_pass2_retry_after_a_schema_failure_says_so(monkeypatch, config_snapshot):
    first, second = _pass2_instructions(
        monkeypatch, config_snapshot, [StructuredOutputError("bad"), {"follow_up_questions": []}]
    )
    assert "COULD NOT BE USED" not in first
    assert vs.PASS2_UNUSABLE["StructuredOutputError"] in second


def test_pass2_retry_after_unusable_follow_ups_says_why(monkeypatch, config_snapshot):
    _, second = _pass2_instructions(
        monkeypatch, config_snapshot, [{"follow_up_questions": [{"question": "q"}]}, {"follow_up_questions": []}]
    )
    assert vs.PASS2_NO_USABLE_FOLLOWUP in second
