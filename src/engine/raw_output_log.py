"""Debug-only logging of the raw AI output behind a failed check (LOG_RAW_MODEL_OUTPUT).

When an analysis stage's output fails a check, the stage logs the failure reasons as metadata. With
LOG_RAW_MODEL_OUTPUT on, it also logs what the model returned on that attempt, so a failure can be read
exactly. The output quotes the user's answers, so the switch is off by default and is meant for a
debugging session on a non-shared stack. The engine reads the variable here because it does not import the
backend; the backend's Settings (app/backend/app/settings.py) declares the same variable for answer validation.
"""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Iterable
from typing import Any

logger = logging.getLogger(__name__)

# The values pydantic's BaseSettings reads as true, so the engine and the backend agree on the switch.
TRUE_VALUES = frozenset({"1", "true", "yes", "on", "y", "t"})
# Cap on one logged output: large enough for a whole stage response, well under CloudWatch's 256 KB event limit.
RAW_OUTPUT_LOG_CHARS = 20_000


def raw_output_logging_on() -> bool:
    """Return True when LOG_RAW_MODEL_OUTPUT is set to a true value."""
    return os.getenv("LOG_RAW_MODEL_OUTPUT", "").strip().lower() in TRUE_VALUES


def log_raw_output(stage: str, attempt: int, raw: Any, failures: Iterable[str]) -> None:
    """Log one attempt's raw model output and the checks it failed, when LOG_RAW_MODEL_OUTPUT is on.

    Args:
        stage: The call's stage name as the transport logs it (for example ``factor_tiering:F003#1``).
        attempt: The attempt number, 1 for the first call.
        raw: The tool input the model returned.
        failures: The failed checks of this attempt.
    """
    if not raw_output_logging_on():
        return
    text = json.dumps(raw, ensure_ascii=False, default=str)
    logger.warning(
        "ai_raw_output stage=%s attempt=%d output_chars=%d failures=%s raw=%s",
        stage,
        attempt,
        len(text),
        json.dumps(list(failures), ensure_ascii=False),
        text[:RAW_OUTPUT_LOG_CHARS],
    )
