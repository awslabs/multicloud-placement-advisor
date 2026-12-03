"""Shared Bedrock tool-use call for the analysis AI stages.

Each analysis stage sends one prompt and forces one tool, then reads the tool's
JSON input. ``BedrockToolCaller`` owns the client, timeouts and retries; the
Converse transport (converse_transport.py) owns the guardrail and response parsing.
So every stage behaves the same way and a stage module only owns its prompt,
schema and validation. ``chunk_by_question`` and ``halves`` size the batches.
"""

from __future__ import annotations

import logging
import threading
from collections.abc import Sequence
from typing import Any, TypeVar

import boto3
from botocore.config import Config

from src.engine.constants import output_token_limit
from src.engine.converse_transport import ConverseTransport, OutputTruncated, StructuredOutputError
from src.utils.aws_runtime_config import resolve_aws_region, resolve_bedrock_model_id

# OutputTruncated and StructuredOutputError are re-exported so callers can import them from here.
__all__ = [
    "BedrockToolCaller",
    "OutputTruncated",
    "StructuredOutputError",
    "throttle_count",
    "chunk_by_question",
    "halves",
    "MAX_ITEMS_PER_CALL",
]

logger = logging.getLogger(__name__)

# Per-call read timeout: well inside the analysis stage budget (src/utils/analysis_budget.py), so a hung
# call fails its own stage instead of the whole analysis job being killed.
STAGE_READ_TIMEOUT_S = 120
# Requested near-determinism for structured stages. Sent only to models that accept `temperature`
# (the Converse transport omits it for a model that rejects it).
STAGE_TEMPERATURE = 0.1


THROTTLE_CODES = {"ThrottlingException", "TooManyRequestsException", "ServiceUnavailableException"}
_throttles = {"count": 0}
_throttle_lock = threading.Lock()


def throttle_count() -> int:
    """Return the Bedrock throttling responses seen by every BedrockToolCaller in this process (botocore retries them)."""
    with _throttle_lock:
        return _throttles["count"]


def _count_throttle(response=None, **_kwargs) -> None:
    """botocore needs-retry hook: count a throttling response (the retry itself is botocore's)."""
    if response and isinstance(response, tuple) and len(response) > 1 and isinstance(response[1], dict):
        if (response[1].get("Error") or {}).get("Code") in THROTTLE_CODES:
            with _throttle_lock:
                _throttles["count"] += 1


class BedrockToolCaller:
    """Calls a Bedrock model with one forced tool and returns the tool input (via the Converse transport)."""

    def __init__(
        self,
        model_id: str | None = None,
        region_name: str | None = None,
        client: Any = None,
        max_tokens: int | None = None,
        read_timeout: int = STAGE_READ_TIMEOUT_S,
    ):
        """Create the caller: the model (``BEDROCK_MODEL_ID`` unless given), the output token limit, and a
        bedrock-runtime client with adaptive retries unless ``client`` is given."""
        self.model_id = resolve_bedrock_model_id(model_id)
        self.max_tokens = max_tokens or output_token_limit()
        self.client = client or boto3.client(
            service_name="bedrock-runtime",
            region_name=resolve_aws_region(region_name),
            config=Config(read_timeout=read_timeout, retries={"max_attempts": 3, "mode": "adaptive"}),
        )
        events = getattr(getattr(self.client, "meta", None), "events", None)
        if client is None and events is not None:
            # The transport calls Converse only, so a throttle on Converse is what is counted.
            events.register("needs-retry.bedrock-runtime.Converse", _count_throttle)
        self._transport = ConverseTransport(
            client=self.client,
            model_id=self.model_id,
            max_tokens=self.max_tokens,
            temperature=STAGE_TEMPERATURE,
        )

    def call(self, prompt: str, tool: dict[str, Any], stage: str, guarded: str | None = None) -> dict[str, Any]:
        """Send the prompt, force ``tool``, and return its validated input dict (Converse tool mode).

        ``prompt`` is the app's trusted instruction text (plain); ``guarded`` is the untrusted or user-derived
        data (answers, knowledge). The transport wraps it as guardContent so the guardrail scans only that, and
        the instruction templates do not trip the guardrail's PROMPT_ATTACK filter themselves.

        Raises OutputTruncated when the model stopped at max_tokens, and ValueError
        (StructuredOutputError) when valid tool JSON cannot be obtained, so the caller can
        split the work or record a failure for its stage.
        """
        return self._transport.call_tool(prompt, tool, stage, guarded=guarded)


T = TypeVar("T")
# Items per call for the batched stages: keeps each call's output far under the token ceiling
# (and the call short), so a cut-off is a fault, not an expected event.
MAX_ITEMS_PER_CALL = 12


def chunk_by_question(items: Sequence[T], max_items: int = MAX_ITEMS_PER_CALL) -> list[list[T]]:
    """Return consecutive chunks of at most ``max_items`` that never split one question's items.

    A single question with more than ``max_items`` items is its own chunk.
    """
    groups: dict[str, list[T]] = {}
    for item in items:
        groups.setdefault(item.question_id, []).append(item)
    chunks: list[list[T]] = []
    for group in groups.values():
        if chunks and len(chunks[-1]) + len(group) <= max_items:
            chunks[-1].extend(group)
        else:
            chunks.append(list(group))
    return chunks


def halves(items: Sequence[T]) -> list[list[T]]:
    """Split a batch in two at a question boundary (for a retry after a cut-off); return [] when it cannot split."""
    questions = list(dict.fromkeys(i.question_id for i in items))
    if len(questions) < 2:
        return []
    first = set(questions[: len(questions) // 2])
    return [[i for i in items if i.question_id in first], [i for i in items if i.question_id not in first]]
