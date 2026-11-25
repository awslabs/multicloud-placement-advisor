"""Unit tests for the shared Converse transport (src/engine/converse_transport.py).

Covers the per-model capability probe (forced tool or auto mode, cached), tool and text calls, output
validation and repair, content-filter and truncation errors, the temperature probe (temperature is
omitted for a model that rejects it), guardContent only with a configured guardrail, failure logging,
and the system-prompt cache point. Bedrock is a MagicMock client; no AWS calls are made.
"""

from unittest.mock import MagicMock

import pytest

from src.engine import converse_transport as ct
from src.engine.converse_transport import ConverseTransport, OutputTruncated, StructuredOutputError

TOOL = {
    "name": "t",
    "description": "d",
    "input_schema": {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]},
}


def _tool_resp(tool_input, stop="tool_use", name="t"):
    return {
        "output": {"message": {"content": [{"toolUse": {"name": name, "input": tool_input}}]}},
        "stopReason": stop,
        "usage": {"outputTokens": 5},
    }


def _text_resp(text, stop="end_turn"):
    return {"output": {"message": {"content": [{"text": text}]}}, "stopReason": stop, "usage": {"outputTokens": 5}}


def _is_probe(kwargs):
    tools = (kwargs.get("toolConfig") or {}).get("tools") or []
    return any((t.get("toolSpec") or {}).get("name") == "capability_probe" for t in tools)


def _is_temp_probe(kwargs):
    """Return True for the temperature probe: a plain text converse (no toolConfig) with a temperature set."""
    return "toolConfig" not in kwargs and "temperature" in (kwargs.get("inferenceConfig") or {})


@pytest.fixture(autouse=True)
def _clear_cache():
    ct._capability.clear()
    ct._temp_supported.clear()
    yield
    ct._capability.clear()
    ct._temp_supported.clear()


def _client(real_side_effect, probe_ok=True, temp_ok=True):
    """Return a fake Bedrock client that answers the capability and temperature probes and routes real calls
    to real_side_effect. temp_ok: True=accept temperature, False=reject as deprecated, 'transient'=other error."""
    client = MagicMock()

    def _conv(**kwargs):
        if _is_temp_probe(kwargs) and "toolConfig" not in kwargs:
            if temp_ok is True:
                return _text_resp("ok")
            if temp_ok is False:
                raise RuntimeError("ValidationException: `temperature` is deprecated for this model")
            raise RuntimeError("some transient network error")
        if _is_probe(kwargs):
            if probe_ok:
                return _tool_resp({"ok": True}, name="capability_probe")
            raise RuntimeError("probe boom")
        return real_side_effect(**kwargs)

    client.converse.side_effect = _conv
    return client


def test_tool_mode_returns_validated_json():
    client = _client(lambda **k: _tool_resp({"ok": True}))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    assert t.call_tool("p", TOOL, "stage") == {"ok": True}


def test_capability_probed_once_and_cached():
    client = _client(lambda **k: _tool_resp({"ok": True}))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    t.call_tool("p", TOOL, "s")
    t.call_tool("p", TOOL, "s")
    probes = [c for c in client.converse.call_args_list if _is_probe(c.kwargs)]
    assert len(probes) == 1  # probed once, then cached


def test_capability_steps_down_to_auto_when_forcing_unsupported():
    # probe: tool + any raise 'not supported', auto succeeds
    client = MagicMock()

    def _conv(**kwargs):
        if _is_probe(kwargs):
            tc = kwargs["toolConfig"]["toolChoice"]
            if "tool" in tc or "any" in tc:
                raise Exception("ValidationException: toolChoice type tool not supported for this model")
            return _tool_resp({"ok": True}, name="capability_probe")
        return _tool_resp({"ok": True})

    client.converse.side_effect = _conv
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    t.call_tool("p", TOOL, "s")
    assert ct._capability["m"] == "auto"


def test_truncation_raises_output_truncated():
    client = _client(lambda **k: _tool_resp({"ok": True}, stop="max_tokens"))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    with pytest.raises(OutputTruncated):
        t.call_tool("p", TOOL, "s")


def test_content_filtered_is_named_and_not_repaired():
    """A response the model's own filter stopped (stopReason content_filtered, 0 tokens)
    raises ContentFiltered at once: it is not read as "no tool output" and not re-prompted."""
    calls = {"real": 0}

    def real(**k):
        calls["real"] += 1
        return {"output": {"message": {"content": []}}, "stopReason": "content_filtered", "usage": {"outputTokens": 0}}

    t = ConverseTransport(client=_client(real), model_id="m", max_tokens=100)
    with pytest.raises(ct.ContentFiltered):
        t.call_tool("p", TOOL, "s", repair_attempts=2)
    assert calls["real"] == 1


def test_content_filtered_text_mode():
    client = _client(lambda **k: _text_resp("", stop="content_filtered"))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    with pytest.raises(ct.ContentFiltered):
        t.call_text(system=None, messages=[{"role": "user", "content": [{"text": "hi"}]}], stage="chat")


def test_content_filtered_classified_as_its_own_content_cause():
    from src.engine.ai_failure import classify

    assert classify(ct.ContentFiltered("x")) == ("content_filtered", "content")


def test_missing_required_key_repairs_then_raises():
    client = _client(lambda **k: _tool_resp({}))  # no 'ok' -> fails required
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    with pytest.raises(StructuredOutputError):
        t.call_tool("p", TOOL, "s", repair_attempts=1)
    # 1 probe + 2 real (initial + 1 repair)
    real = [c for c in client.converse.call_args_list if not _is_probe(c.kwargs)]
    assert len(real) == 2


def test_validate_false_accepts_any_dict():
    client = _client(lambda **k: _tool_resp({}))  # missing 'ok' but validate=False
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    assert t.call_tool("p", TOOL, "s", validate=False) == {}


def test_tool_use_found_after_thinking_block():
    def real(**k):
        return {
            "output": {
                "message": {"content": [{"text": "thinking..."}, {"toolUse": {"name": "t", "input": {"ok": True}}}]}
            },
            "stopReason": "tool_use",
            "usage": {},
        }

    client = _client(real)
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    assert t.call_tool("p", TOOL, "s") == {"ok": True}  # did not assume content[0]


def test_text_mode_returns_text():
    client = _client(lambda **k: _text_resp("hello there"))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    assert (
        t.call_text(system="sys", messages=[{"role": "user", "content": [{"text": "hi"}]}], stage="chat")
        == "hello there"
    )


def test_text_mode_empty_raises():
    client = _client(lambda **k: _text_resp("   "))
    t = ConverseTransport(client=client, model_id="m", max_tokens=100)
    with pytest.raises(ValueError):
        t.call_text(system=None, messages=[{"role": "user", "content": [{"text": "hi"}]}], stage="chat")


def test_temperature_omitted_when_none():
    seen = {}

    def real(**k):
        seen.update(k)
        return _tool_resp({"ok": True})

    client = _client(real)
    ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=None).call_tool("p", TOOL, "s")
    assert "temperature" not in seen["inferenceConfig"]


def test_temperature_sent_when_model_accepts_it():
    seen = {}

    def real(**k):
        seen.update(k)
        return _tool_resp({"ok": True})

    client = _client(real, temp_ok=True)
    ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=0.1).call_tool("p", TOOL, "s")
    assert seen["inferenceConfig"]["temperature"] == 0.1


def test_temperature_omitted_when_model_rejects_it_as_deprecated():
    """A model that rejects temperature has it omitted from the call, so the call does not fail."""
    seen = {}

    def real(**k):
        seen.update(k)
        return _tool_resp({"ok": True})

    client = _client(real, temp_ok=False)
    t = ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=0.1)
    result = t.call_tool("p", TOOL, "s")  # must not raise
    assert result == {"ok": True}
    assert "temperature" not in seen["inferenceConfig"]  # stripped for this model
    assert ct._temp_supported["m"] is False  # cached


@pytest.mark.parametrize(
    "message",
    [
        "An error occurred (ValidationException) when calling the Converse operation: `temperature` is deprecated "
        "for this model.",
        # The wording OpenAI models on Bedrock use.
        "An error occurred (ValidationException) when calling the Converse operation: This model doesn't support "
        "the temperature field. Remove temperature and try again.",
    ],
)
def test_temperature_rejection_recognised_for_each_provider_wording(message):
    """Each provider's wording of 'temperature not accepted' strips temperature, instead of the probe
    reading it as transient and sending temperature on every real call (which then fails)."""
    seen = {}

    def _conv(**kwargs):
        if _is_temp_probe(kwargs):
            raise RuntimeError(message)
        if _is_probe(kwargs):
            return _tool_resp({"ok": True}, name="capability_probe")
        seen.update(kwargs)
        return _tool_resp({"ok": True})

    client = MagicMock()
    client.converse.side_effect = _conv
    t = ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=0.1)
    assert t.call_tool("p", TOOL, "s") == {"ok": True}
    assert "temperature" not in seen["inferenceConfig"]
    assert ct._temp_supported["m"] is False


def test_temperature_unrelated_validation_error_is_not_a_rejection():
    """A ValidationException that mentions temperature but is not a rejection stays transient (not cached)."""
    exc = RuntimeError("ValidationException: temperature must be between 0 and 1")
    assert ct._is_temperature_unsupported(exc) is False


def test_temperature_capability_probed_once_and_cached():
    calls = {"temp_probe": 0}

    def _conv(**kwargs):
        if _is_temp_probe(kwargs):
            calls["temp_probe"] += 1
            raise RuntimeError("ValidationException: `temperature` is deprecated for this model")
        if _is_probe(kwargs):
            return _tool_resp({"ok": True}, name="capability_probe")
        return _tool_resp({"ok": True})

    client = MagicMock()
    client.converse.side_effect = _conv
    t = ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=0.1)
    t.call_tool("p", TOOL, "s1")
    t.call_tool("p", TOOL, "s2")
    t.call_tool("p", TOOL, "s3")
    assert calls["temp_probe"] == 1  # probed once, then cached


def test_temperature_transient_probe_not_cached_and_sent_this_call():
    """A transient probe error is not cached: temperature is sent on this call and probed again next time."""
    client = _client(lambda **k: _tool_resp({"ok": True}), temp_ok="transient")
    t = ConverseTransport(client=client, model_id="m", max_tokens=100, temperature=0.1)
    t.call_tool("p", TOOL, "s")
    assert "m" not in ct._temp_supported  # transient -> not cached, will re-probe


def test_guardcontent_only_emitted_when_a_guardrail_is_configured(monkeypatch):
    """guardContent is sent only when a guardrail is configured (BEDROCK_GUARDRAIL_ID).

    A guardContent block requires guardrailConfig: with no guardrail (eval, local development) Bedrock
    rejects the call ('guardrail configuration is missing'). So the guarded text is plain text when no
    guardrail is set, and a guardContent block only when one is.
    """
    # No guardrail configured -> guarded text folded into one plain text block, no guardContent.
    monkeypatch.delenv("BEDROCK_GUARDRAIL_ID", raising=False)
    msgs = ConverseTransport._text_messages("INSTRUCTIONS", "USER DATA")
    blocks = [list(b.keys()) for b in msgs[0]["content"]]
    assert blocks == [["text"]]
    assert "USER DATA" in msgs[0]["content"][0]["text"]

    # Guardrail configured -> instructions plain + user data in a guardContent block.
    monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", "gr-test")
    msgs2 = ConverseTransport._text_messages("INSTRUCTIONS", "USER DATA")
    blocks2 = [list(b.keys()) for b in msgs2[0]["content"]]
    assert blocks2 == [["text"], ["guardContent"]]
    assert msgs2[0]["content"][1]["guardContent"]["text"]["qualifiers"] == ["guard_content"]

    # No guarded content at all -> single plain text block either way.
    assert [list(b.keys()) for b in ConverseTransport._text_messages("ONLY")[0]["content"]] == [["text"]]


def test_converse_call_failure_is_logged_with_model_and_error_then_reraised(caplog):
    """On the exception path the transport logs the model and the error (on failure only) and re-raises
    unchanged, so a transport, throttle or guardrail failure can be traced from the logs."""
    boom = RuntimeError("ThrottlingException: slow down")
    client = _client(lambda **k: (_ for _ in ()).throw(boom))
    t = ConverseTransport(client=client, model_id="model-x", max_tokens=100)
    with caplog.at_level("WARNING", logger="src.engine.converse_transport"):
        with pytest.raises(RuntimeError, match="ThrottlingException"):
            t.call_tool("p", TOOL, "stage")
    msgs = [r.getMessage() for r in caplog.records]
    assert any("converse_call_failed" in m and "model-x" in m and "ThrottlingException" in m for m in msgs), msgs


def test_invalid_output_after_repairs_is_logged_then_raises(caplog):
    """When the model's output never validates, the terminal raise is logged (failure-only) with the stage."""
    client = _client(lambda **k: _tool_resp({"wrong": 1}))  # missing required key -> never valid
    t = ConverseTransport(client=client, model_id="model-y", max_tokens=100)
    with caplog.at_level("WARNING", logger="src.engine.converse_transport"):
        with pytest.raises(StructuredOutputError):
            t.call_tool("p", TOOL, "mystage")
    msgs = [r.getMessage() for r in caplog.records]
    assert any("converse_output_invalid" in m and "mystage" in m for m in msgs), msgs


# ── Prompt caching: a cachePoint closes the system prompt only when a TTL is set ──


def test_system_cache_point_is_sent_only_when_a_ttl_is_set():
    seen = []

    def _real(**kwargs):
        seen.append(kwargs)
        return {**_text_resp("hello"), "usage": {"inputTokens": 12, "cacheReadInputTokens": 141250, "outputTokens": 5}}

    msgs = [{"role": "user", "content": [{"text": "hi"}]}]
    ConverseTransport(client=_client(_real), model_id="m", max_tokens=100, system_cache_ttl="1h").call_text(
        system="the analysis", messages=msgs, stage="chat"
    )
    ConverseTransport(client=_client(_real), model_id="m", max_tokens=100).call_text(
        system="the analysis", messages=msgs, stage="chat"
    )
    cached, plain = [k for k in seen if k.get("messages") == msgs]
    assert cached["system"] == [{"text": "the analysis"}, {"cachePoint": {"type": "default", "ttl": "1h"}}]
    assert plain["system"] == [{"text": "the analysis"}]


def test_no_cache_point_without_a_system_prompt():
    seen = []

    def _real(**kwargs):
        seen.append(kwargs)
        return _text_resp("hello")

    msgs = [{"role": "user", "content": [{"text": "hi"}]}]
    ConverseTransport(client=_client(_real), model_id="m", max_tokens=100, system_cache_ttl="1h").call_text(
        system=None, messages=msgs, stage="chat"
    )
    assert all("system" not in k for k in seen if k.get("messages") == msgs)
