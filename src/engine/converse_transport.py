"""Shared Bedrock Converse transport (provider-agnostic) for every AI call in the app.

``ConverseTransport`` has two modes:
  - tool mode (``call_tool``): the analysis stages (through BedrockToolCaller) and answer validation
    Pass 1 / Pass 2 (app/backend/app/services/validation_service.py);
  - text mode (``call_text``): chat (app/backend/app/services/chat_service.py).

Why Converse rather than InvokeModel: InvokeModel needs each provider's native request body, and some models
reject the Anthropic body (forced tool_choice, `temperature`, OpenAI schema). Converse gives one request
shape for tool use and parameters across providers, so one code path serves every model.

How it works:
  - Capability probes, cached per model id for the process: on first use of a model, a tiny Converse call
    finds which toolChoice mode it supports (tool -> any -> auto), and another whether it accepts
    `temperature`. A probe-only lock stops parallel first calls all probing; real calls never take it.
  - Validation decides, forcing the tool only helps. Tool-mode responses are parsed (every content block is
    scanned for toolUse, never assuming its position), checked against the tool schema's required keys, and
    on missing or invalid JSON re-prompted up to REPAIR_ATTEMPTS times; after that StructuredOutputError is
    raised. There is never a silent default.
  - Real calls take no lock and run fully in parallel (no batching or queue).
"""

from __future__ import annotations

import json
import logging
import os
import threading
from typing import Any

from src.engine.constants import DEFAULT_GUARDRAIL_VERSION

logger = logging.getLogger(__name__)

# Bounded repair loop for tool mode: small, because each repair is an extra call, multiplied by the
# parallel fan-out and each caller's own retry.
REPAIR_ATTEMPTS = 2

# toolChoice modes in capability-preference order.
_MODE_TOOL = "tool"
_MODE_ANY = "any"
_MODE_AUTO = "auto"

# Per-process capability cache: model_id -> working toolChoice mode. One probe per model id (lazy).
_capability: dict[str, str] = {}
_capability_lock = threading.Lock()

# Per-process temperature-support cache: model_id -> bool (does this model accept `temperature`?).
# Some models reject `temperature` with a ValidationException (see _is_temperature_unsupported). Probed once
# per model id, lazily, under a lock; a transient probe failure is not cached.
_temp_supported: dict[str, bool] = {}
_temp_lock = threading.Lock()


class OutputTruncated(ValueError):
    """The model stopped at max_tokens: its output is incomplete and must not be used."""


class ContentFiltered(ValueError):
    """The model's own content filter stopped the response (stopReason ``content_filtered``).

    Nothing usable came back. It is a separate class from malformed output, so the cause is named
    (ai_failure code ``content_filtered``) instead of read as "no tool output".
    """


class StructuredOutputError(ValueError):
    """Tool mode could not obtain schema-valid JSON after the bounded repair loop."""


def _tool_choice(mode: str, tool_name: str) -> dict[str, Any]:
    """Return the Converse toolChoice for ``mode``: force the named tool, force any tool, or let the model choose."""
    return {_MODE_TOOL: {"tool": {"name": tool_name}}, _MODE_ANY: {"any": {}}, _MODE_AUTO: {"auto": {}}}[mode]


def _tool_config(tool: dict[str, Any], mode: str) -> dict[str, Any]:
    """Build Converse toolConfig from an Anthropic-style tool dict ({name, description, input_schema})."""
    return {
        "tools": [
            {
                "toolSpec": {
                    "name": tool["name"],
                    "description": tool.get("description", tool["name"]),
                    "inputSchema": {"json": tool["input_schema"]},
                }
            }
        ],
        "toolChoice": _tool_choice(mode, tool["name"]),
    }


def _guardrail_config() -> dict[str, Any] | None:
    """Return the Converse guardrailConfig from BEDROCK_GUARDRAIL_ID and BEDROCK_GUARDRAIL_VERSION, or None without an id."""
    gid = os.getenv("BEDROCK_GUARDRAIL_ID")
    if not gid:
        return None
    return {
        "guardrailIdentifier": gid,
        "guardrailVersion": os.getenv("BEDROCK_GUARDRAIL_VERSION", DEFAULT_GUARDRAIL_VERSION),
    }


_STOP_CONTENT_FILTERED = "content_filtered"


def _content_filtered(stage: str, model_id: str) -> ContentFiltered:
    """Log and build the error for a response the model's content filter stopped.

    There is no repair attempt: the same input would be filtered again.
    """
    logger.warning("converse_content_filtered stage=%s model=%s", stage, model_id)
    return ContentFiltered(f"{stage}: the model's content filter stopped the response (model={model_id})")


def _is_tool_choice_unsupported(exc: Exception) -> bool:
    """Return True only for the specific 'this model does not support this toolChoice' ValidationException.

    It must not match auth, throttle or network errors, or a wrong mode would be cached.
    """
    s = str(exc)
    return "ValidationException" in s and "not supported" in s and "tool" in s.lower()


_TEMPERATURE_REJECTIONS = ("deprecated", "not supported", "doesn't support", "does not support")


def _is_temperature_unsupported(exc: Exception) -> bool:
    """Return True only for the specific 'this model does not accept temperature' ValidationException.

    Providers word it differently: Anthropic "`temperature` is deprecated for this model", OpenAI on Bedrock
    "This model doesn't support the temperature field. Remove temperature and try again." It must not match
    auth, throttle or network errors, or a wrong answer would be cached.
    """
    s = str(exc)
    return "ValidationException" in s and "temperature" in s and any(w in s for w in _TEMPERATURE_REJECTIONS)


def _find_tool_use(content: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the toolUse block among Converse content blocks (there may be text/reasoning blocks first)."""
    for block in content:
        if "toolUse" in block:
            return block["toolUse"]
    return None


def _find_text(content: list[dict[str, Any]]) -> str:
    """Concatenate the text blocks, skipping any other block (a reasoning block may precede the text)."""
    return "".join(b["text"] for b in content if "text" in b)


class ConverseTransport:
    """Provider-agnostic Converse caller: tool mode returns validated JSON, text mode returns a string.

    ``temperature`` is sent only to a model that accepts it. ``system_cache_ttl`` enables Bedrock prompt
    caching of the system prompt (text mode).
    """

    def __init__(
        self,
        client: Any,
        model_id: str,
        max_tokens: int,
        temperature: float | None = None,
        system_cache_ttl: str | None = None,
    ):
        """Keep the Bedrock runtime client, the model id and the output token limit that every call uses."""
        self.client = client
        self.model_id = model_id
        self.max_tokens = max_tokens
        self.temperature = temperature  # sent only to models that accept it (probed)
        # Bedrock prompt caching: when set ("5m" / "1h"), a cachePoint closes the system prompt so a prompt
        # repeated across calls (the chat's analysis, the same for a whole conversation) is read from the
        # cache at the cache-read rate. Only for a system prompt that is byte-identical between calls.
        self.system_cache_ttl = system_cache_ttl

    # ── toolChoice capability (cached per model id) ──
    def _resolve_mode(self) -> str:
        """Return the toolChoice mode this model supports: cached per model id; probed once (lazy, locked)."""
        mode = _capability.get(self.model_id)
        if mode is not None:
            return mode
        with _capability_lock:
            mode = _capability.get(self.model_id)  # another thread may have probed while this one waited
            if mode is not None:
                return mode
            mode = self._probe_mode()
            if mode is not None:
                _capability[self.model_id] = mode  # cache only a real capability result
                logger.info("converse_capability model=%s mode=%s", self.model_id, mode)
                return mode
            # Transient probe failure: not cached; this call uses auto and the next call probes again.
            logger.warning("converse_capability_probe_transient model=%s -> using auto for this call", self.model_id)
            return _MODE_AUTO

    def _probe_mode(self) -> str | None:
        """Probe with a tiny call, stepping tool -> any -> auto; return the working mode, or None on a transient error."""
        probe_tool = {
            "name": "capability_probe",
            "description": "probe",
            "input_schema": {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]},
        }
        msgs = [{"role": "user", "content": [{"text": "Call capability_probe with ok=true."}]}]
        for mode in (_MODE_TOOL, _MODE_ANY, _MODE_AUTO):
            try:
                self.client.converse(
                    modelId=self.model_id,
                    messages=msgs,
                    toolConfig=_tool_config(probe_tool, mode),
                    inferenceConfig={"maxTokens": 16},
                )
                return mode
            except Exception as exc:  # noqa: BLE001 - must classify, see below
                if _is_tool_choice_unsupported(exc):
                    continue  # this mode unsupported -> step down
                return None  # transient, auth or throttle error: not cached; the caller uses auto for this call
        return _MODE_AUTO

    # ── temperature capability (cached per model id) ──
    def _temperature_supported(self) -> bool:
        """Return whether this model accepts `temperature`; cached per model id, probed once (lazy, locked).

        Only called when self.temperature is set. On a transient probe error nothing is cached and
        temperature is sent for this call (a genuine rejection then surfaces from the real call); the
        next call probes again, as with the toolChoice probe.
        """
        supported = _temp_supported.get(self.model_id)
        if supported is not None:
            return supported
        with _temp_lock:
            supported = _temp_supported.get(self.model_id)  # another thread may have probed while this one waited
            if supported is not None:
                return supported
            supported = self._probe_temperature()
            if supported is not None:
                _temp_supported[self.model_id] = supported  # cache only a real capability result
                logger.info("converse_temperature_capability model=%s supported=%s", self.model_id, supported)
                return supported
            logger.warning(
                "converse_temperature_probe_transient model=%s -> sending temperature this call", self.model_id
            )
            return True

    def _probe_temperature(self) -> bool | None:
        """Probe with a tiny call that sends temperature: True accepted, False rejected, None a transient error."""
        try:
            self.client.converse(
                modelId=self.model_id,
                messages=[{"role": "user", "content": [{"text": "ok"}]}],
                inferenceConfig={"maxTokens": 16, "temperature": self.temperature},
            )
            return True
        except Exception as exc:  # noqa: BLE001 - classify: only the temperature rejection is a hard False
            if _is_temperature_unsupported(exc):
                return False
            return None  # transient, auth or throttle error: not cached

    # ── request ──
    def _inference_config(self) -> dict[str, Any]:
        """Return the Converse inferenceConfig: maxTokens, and temperature only when set and the model accepts it."""
        cfg: dict[str, Any] = {"maxTokens": self.max_tokens}
        if self.temperature is not None and self._temperature_supported():
            cfg["temperature"] = self.temperature
        return cfg

    def _converse(
        self, messages: list[dict[str, Any]], *, system: str | None = None, tool_config: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Send one Converse request and return its response.

        Adds the system prompt (closed by a cache point when ``system_cache_ttl`` is set), the tool config and the
        guardrail config when there is one. A failure is logged with the model, the error type and a short message,
        never the request (it carries user content), and raised again unchanged.
        """
        kwargs: dict[str, Any] = {
            "modelId": self.model_id,
            "messages": messages,
            "inferenceConfig": self._inference_config(),
        }
        if system:
            kwargs["system"] = [{"text": system}]
            if self.system_cache_ttl:
                kwargs["system"].append({"cachePoint": {"type": "default", "ttl": self.system_cache_ttl}})
        if tool_config:
            kwargs["toolConfig"] = tool_config
        gc = _guardrail_config()
        if gc:
            kwargs["guardrailConfig"] = gc
        try:
            return self.client.converse(**kwargs)
        except Exception as exc:  # noqa: BLE001 - log the cause, then re-raise unchanged
            # A response is logged by call_tool / call_text (converse_response). Here the model, error type and
            # message are logged so a transport, throttle or guardrail failure can be diagnosed from the logs.
            # The request body is not logged (it carries user content).
            logger.warning(
                "converse_call_failed model=%s error=%s detail=%s", self.model_id, type(exc).__name__, str(exc)[:300]
            )
            raise

    @staticmethod
    def _text_messages(prompt: str, guarded: str | None = None) -> list[dict[str, Any]]:
        """Build the user message content.

        ``prompt`` is the app's own (trusted) instruction text and is sent as plain text, not scanned by the
        guardrail. ``guarded`` is the untrusted, user-derived part (for example the assessment answer and data
        blocks). When a guardrail is configured (BEDROCK_GUARDRAIL_ID) it is wrapped in a ``guardContent``
        block so the guardrail scans only it; the instruction templates read as prompt injection to the
        PROMPT_ATTACK filter and would otherwise trip it. Without a guardrail, Bedrock rejects a guardContent
        block ("guardrail configuration is missing"), so the guarded text is appended as plain text instead.
        """
        if guarded and _guardrail_config() is not None:
            return [
                {
                    "role": "user",
                    "content": [
                        {"text": prompt},
                        {"guardContent": {"text": {"text": guarded, "qualifiers": ["guard_content"]}}},
                    ],
                }
            ]
        text = f"{prompt}\n\n{guarded}" if guarded else prompt
        return [{"role": "user", "content": [{"text": text}]}]

    # ── tool mode (analysis stages, answer validation): validated JSON or a raised failure ──
    def call_tool(
        self,
        prompt: str,
        tool: dict[str, Any],
        stage: str,
        repair_attempts: int = REPAIR_ATTEMPTS,
        validate: bool = True,
        guarded: str | None = None,
    ) -> dict[str, Any]:
        """Force ``tool`` (in the model's supported toolChoice mode) and return its JSON input dict.

        Raises OutputTruncated on max_tokens, ContentFiltered when the model's filter stopped the response,
        and StructuredOutputError if usable JSON cannot be obtained after ``repair_attempts`` repairs. It
        never returns a silent default.

        - ``repair_attempts=0``: for callers that run their own retry loop (answer validation), so a
          failure is not repaired twice.
        - ``validate=False``: return any dict tool input without enforcing the tool schema's ``required``
          keys. Answer validation shares one tool schema across Pass 1 and Pass 2 and runs its own
          usability checks, so the required-key check here would reject a valid Pass 2 output. A dict
          input is still required (a toolUse block, or JSON salvaged from text in auto mode).
        """
        mode = self._resolve_mode()
        messages = self._text_messages(prompt, guarded)
        logger.info(
            "converse_request stage=%s mode=%s prompt_length=%d guarded=%s",
            stage,
            mode,
            len(prompt),
            len(guarded) if guarded else 0,
        )
        last_err = ""
        for attempt in range(repair_attempts + 1):
            resp = self._converse(messages, tool_config=_tool_config(tool, mode))
            stop = resp.get("stopReason")
            usage = resp.get("usage") or {}
            # nosemgrep: python-logger-credential-disclosure - LLM token counts, not credentials
            logger.info(
                "converse_response stage=%s stop=%s output_tokens=%s attempt=%d",
                stage,
                stop,
                usage.get("outputTokens"),
                attempt,
            )
            if stop == "max_tokens":
                raise OutputTruncated(f"{stage}: output cut off at max_tokens={self.max_tokens}")
            if stop == _STOP_CONTENT_FILTERED:
                raise _content_filtered(stage, self.model_id)
            content = resp.get("output", {}).get("message", {}).get("content", [])
            block = _find_tool_use(content)
            if block and isinstance(block.get("input"), dict):
                data = block["input"]
                ok, why = (True, "") if not validate else _validate_against_schema(data, tool["input_schema"])
                if ok:
                    return data
                last_err = why
            else:
                # Only auto mode is expected to answer in text, so JSON is salvaged from text only there.
                # In forced (tool / any) mode a text-only response means "no tool output" and is treated
                # as missing (validate=False callers then run their own usability check and retry).
                data = _extract_json(_find_text(content)) if mode == _MODE_AUTO else None
                if data is not None:
                    ok, why = (True, "") if not validate else _validate_against_schema(data, tool["input_schema"])
                    if ok:
                        logger.info("converse_salvaged_json stage=%s (text block, not toolUse)", stage)
                        return data
                    last_err = why
                else:
                    last_err = "no toolUse block and no parseable JSON in text"
            # Repair: re-prompt with the validation error appended (bounded). The guarded (user) content
            # is unchanged; only the instruction text gains the error note.
            if attempt < repair_attempts:
                logger.warning("converse_repair stage=%s attempt=%d reason=%s", stage, attempt, last_err)
                messages = self._text_messages(
                    prompt + f"\n\nYour previous response was not valid for the tool: {last_err}. "
                    f"Call the tool `{tool['name']}` with arguments matching its schema exactly.",
                    guarded,
                )
        logger.warning(
            "converse_output_invalid stage=%s model=%s detail=%s after %d repairs",
            stage,
            self.model_id,
            last_err,
            repair_attempts,
        )
        raise StructuredOutputError(
            f"{stage}: no schema-valid tool output after {repair_attempts} repairs ({last_err})"
        )

    # ── text mode (chat): a string or a raised failure ──
    def call_text(self, *, system: str | None, messages: list[dict[str, Any]], stage: str) -> str:
        """Return the model's text for a Converse-shaped multi-turn ``messages`` list.

        Raises OutputTruncated on max_tokens, ContentFiltered when the model's filter stopped the
        response, and ValueError on empty text.
        """
        logger.info("converse_request stage=%s mode=text turns=%d", stage, len(messages))
        resp = self._converse(messages, system=system)
        stop = resp.get("stopReason")
        usage = resp.get("usage") or {}
        # nosemgrep: python-logger-credential-disclosure - LLM token counts, not credentials
        logger.info(
            "converse_response stage=%s stop=%s input_tokens=%s cache_read_tokens=%s cache_write_tokens=%s "
            "output_tokens=%s",
            stage,
            stop,
            usage.get("inputTokens"),
            usage.get("cacheReadInputTokens", 0),
            usage.get("cacheWriteInputTokens", 0),
            usage.get("outputTokens"),
        )
        if stop == "max_tokens":
            raise OutputTruncated(f"{stage}: text output cut off at max_tokens={self.max_tokens}")
        if stop == _STOP_CONTENT_FILTERED:
            raise _content_filtered(stage, self.model_id)
        text = _find_text(resp.get("output", {}).get("message", {}).get("content", []))
        if not text.strip():
            raise ValueError(f"{stage}: model returned empty text (stop_reason={stop})")
        return text


def _validate_against_schema(data: Any, schema: dict[str, Any]) -> tuple[bool, str]:
    """Check that ``data`` is an object with every required key of ``schema``; return (ok, reason when not)."""
    if not isinstance(data, dict):
        return False, "output is not a JSON object"
    required = schema.get("required", [])
    missing = [k for k in required if k not in data]
    if missing:
        return False, f"missing required keys: {missing}"
    return True, ""


def _extract_json(text: str) -> dict[str, Any] | None:
    """Extract a JSON object from text as a last resort: a fenced block, then the first balanced object.

    Returns None when neither parses. Braces inside JSON strings are not treated specially.
    """
    if not text:
        return None
    t = text.strip()
    # A fenced ```json ... ``` block.
    if "```" in t:
        import re

        m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", t, re.S)
        if m:
            t2 = m.group(1)
            try:
                return json.loads(t2)
            except Exception:  # noqa: BLE001
                pass
    # The first balanced {...}.
    start = t.find("{")
    if start >= 0:
        depth = 0
        for i in range(start, len(t)):
            if t[i] == "{":
                depth += 1
            elif t[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(t[start : i + 1])
                    except Exception:  # noqa: BLE001
                        return None
    return None
