"""Shared constants for the engine and the backend.

``DEFAULT_GUARDRAIL_VERSION`` is the Bedrock guardrail version used when ``BEDROCK_GUARDRAIL_VERSION`` is unset
(converse_transport, app settings). ``output_token_limit`` gives the ``max_tokens`` sent with every structured AI
call (bedrock_tool, the answer validation service).
"""

import os as _os

DEFAULT_GUARDRAIL_VERSION = "DRAFT"


# Output budget for every structured AI call. It is a ceiling for genuine faults, not a guess at typical
# output: each call is sized (batch chunking, length targets) to need far less, so a cut-off means something
# went wrong and is raised, never read as a short answer.
# The Bedrock model must support at least this many output tokens. Bedrock rejects a max_tokens above the
# model's maximum with a validation error, so a model that allows fewer fails every call and is not supported.
# BEDROCK_MAX_OUTPUT_TOKENS can raise the ceiling, never lower it.
MIN_OUTPUT_TOKEN_LIMIT = 32000


def output_token_limit() -> int:
    """max_tokens for an AI call: BEDROCK_MAX_OUTPUT_TOKENS when it is an int above the minimum, else the minimum."""
    try:
        value = int(_os.getenv("BEDROCK_MAX_OUTPUT_TOKENS", "").strip())
    except ValueError:
        return MIN_OUTPUT_TOKEN_LIMIT
    return max(value, MIN_OUTPUT_TOKEN_LIMIT)
