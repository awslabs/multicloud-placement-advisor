"""AI failures as data: what failed, why, and whether retrying can help.

There are no fallback numbers: when an AI call cannot produce a usable result, the analysis or the
answer check fails with these causes (``AnalysisFailed``), and the user (Retry) or the eval
(bounded retry) tries again. ``classify`` and ``cause_from`` turn an exception into a cause;
``MESSAGES`` holds the text the user sees for each cause code.

Every cause has a ``kind`` that tells a retrier what to do:

- ``transport`` - throttling, timeouts, service errors, the stage running out of time. botocore has
  already retried the request; waiting and re-running the whole analysis may succeed.
- ``content``   - the AI answered, but the output failed a check (no usable score, a quote not in
  the answer, a broken output contract) after every content attempt (``content_attempts``). Re-running may succeed;
  waiting does not help.
- ``config``    - access denied, model not found, invalid request, or a configuration problem the
  engine finds itself (``roc_unavailable``, ``no_magnitude``). Retrying cannot help.

Causes carry ids and codes only, never answer text (answers can hold customer data).
"""

from __future__ import annotations

import os
from dataclasses import asdict, dataclass, field
from typing import Any

TRANSPORT, CONTENT, CONFIG = "transport", "content", "config"

DEFAULT_CONTENT_ATTEMPTS = 3

_THROTTLE_CODES = {"ThrottlingException", "TooManyRequestsException", "ServiceUnavailableException"}
_TIMEOUT_CODES = {"ModelTimeoutException", "RequestTimeout", "RequestTimeoutException"}

# What the user is told, per cause code (the UI and the eval report use the same text).
MESSAGES: dict[str, str] = {
    "throttled": "The AI service was busy (throttled) and did not respond",
    "timeout": "The AI service did not respond in time",
    "service_error": "The AI service returned an error",
    "stage_timeout": "This part of the analysis did not finish in time",
    "call_failed": "The AI call failed",
    "access_denied": "The application is not allowed to call the AI model (configuration)",
    "model_unavailable": "The AI model is not available (configuration)",
    "invalid_request": "The AI service rejected the request (configuration)",
    "output_truncated": "The AI response was cut off before it was complete",
    "content_filtered": "The AI model's own content filter blocked the response",
    "no_tool_output": "The AI did not return a usable response",
    "checks_failed": "The AI response failed its evidence checks",
    "missing_results": "The AI did not return a result for every item",
    "link_call_failed": "A requirement could not be checked",
    "no_ai_score": "A gravity link has no AI score",
    "roc_unavailable": "An unvalidated answer could not be scored: its knowledge has no tiered examples (configuration)",
    "no_magnitude": "A factor contribution has no magnitude: no user, ROC, tier-maximum or AI value applies",
}


def content_attempts() -> int:
    """Return the attempts per call when the output fails a check: AI_CONTENT_ATTEMPTS if a positive int, else 3."""
    try:
        value = int(os.getenv("AI_CONTENT_ATTEMPTS", ""))
    except ValueError:
        return DEFAULT_CONTENT_ATTEMPTS
    return value if value > 0 else DEFAULT_CONTENT_ATTEMPTS


@dataclass(frozen=True)
class Cause:
    """One reason an AI stage could not produce a usable result."""

    stage: str  # requirement_analysis | factor_tiering | factor_scoring | provider_scoring | answer_validation
    code: str  # a MESSAGES key
    kind: str  # transport | content | config
    detail: str = ""  # ids and check names only
    items: tuple[str, ...] = field(default_factory=tuple)

    def as_dict(self) -> dict[str, Any]:
        """Return the JSON-safe form for metadata, the job record and the API, with the user message added."""
        out = asdict(self)
        out["items"] = list(self.items)
        out["message"] = MESSAGES.get(self.code, self.code)
        return out


def unusable_output_feedback(exc: BaseException) -> str:
    """Return the retry line for an attempt whose output could not be used at all (no checks could run).

    Names what went wrong (``MESSAGES`` for the exception's code) and what to return instead, so the retry
    is not the same request again. Carries no answer text.
    """
    code, _ = classify(exc)
    reason = MESSAGES.get(code, code).rstrip(".")
    return f"your previous response could not be used ({reason}): return the complete tool output, every required field filled in"


def classify(exc: BaseException) -> tuple[str, str]:
    """Return (code, kind) for an exception raised by an AI call (botocore has already retried it).

    A ValueError (including StructuredOutputError) means no usable tool output. A botocore error is
    classified by its error code; an exception without one by its class name.
    """
    # Imported here, not at module level, so importing this module does not load boto3 (bedrock_tool imports it).
    from src.engine.bedrock_tool import OutputTruncated
    from src.engine.converse_transport import ContentFiltered

    if isinstance(exc, OutputTruncated):
        return "output_truncated", CONTENT
    if isinstance(exc, ContentFiltered):
        return "content_filtered", CONTENT
    if isinstance(exc, ValueError):
        return "no_tool_output", CONTENT
    response = getattr(exc, "response", None)
    code = (response or {}).get("Error", {}).get("Code") if isinstance(response, dict) else None
    if code in _THROTTLE_CODES:
        return "throttled", TRANSPORT
    if code in _TIMEOUT_CODES:
        return "timeout", TRANSPORT
    if code in {
        "AccessDeniedException",
        "UnrecognizedClientException",
        "ExpiredTokenException",
        "InvalidSignatureException",
    }:
        return "access_denied", CONFIG
    if code == "ResourceNotFoundException":
        return "model_unavailable", CONFIG
    if code == "ValidationException":
        return "invalid_request", CONFIG
    if code:
        return "service_error", TRANSPORT
    name = type(exc).__name__
    if "Timeout" in name:
        return "timeout", TRANSPORT
    if name in {"EndpointConnectionError", "ConnectionClosedError", "ConnectTimeoutError"}:
        return "service_error", TRANSPORT
    return "call_failed", TRANSPORT


def cause_from(stage: str, exc: BaseException, detail: str = "", items: tuple[str, ...] = ()) -> Cause:
    """Build the Cause for an exception from one AI call (``detail`` defaults to the exception's class name)."""
    code, kind = classify(exc)
    return Cause(stage, code, kind, detail or type(exc).__name__, tuple(items))


class AnalysisFailed(Exception):
    """An analysis could not be completed because an AI stage failed (no fallback numbers)."""

    def __init__(self, causes: list[Cause]):
        """Keep the causes; the exception's message is their summary."""
        self.causes = list(causes)
        super().__init__(self.summary())

    def summary(self) -> str:
        """Return one line for logs and the job record (ids and codes only, at most five items per cause)."""
        return (
            "; ".join(
                f"{c.stage}: {MESSAGES.get(c.code, c.code)}" + (f" ({', '.join(c.items[:5])})" if c.items else "")
                for c in self.causes
            )
            or "Analysis failed"
        )

    @property
    def kind(self) -> str:
        """The kind a retrier should act on: config beats transport beats content."""
        kinds = {c.kind for c in self.causes}
        return CONFIG if CONFIG in kinds else TRANSPORT if TRANSPORT in kinds else CONTENT

    def as_dict(self) -> dict[str, Any]:
        """Return the structured failure for the API, the job record and the eval."""
        return {"kind": self.kind, "summary": self.summary(), "causes": [c.as_dict() for c in self.causes]}
