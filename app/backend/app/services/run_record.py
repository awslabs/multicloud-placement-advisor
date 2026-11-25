"""The run record of an analysis: when it ran, which Bedrock model the AI stages used, which app version.

Recorded once, when the review-stage analysis runs, and carried unchanged through Review & Adjust and Accept
(the recompute request sends it back), so the accepted result, the saved report and the audit PDF all state
the run that produced the AI values. ``new_run_record`` is called by analysis_service.run_analysis.
"""

import os
from datetime import UTC, datetime

from src.utils.aws_runtime_config import resolve_bedrock_model_id

APP_VERSION_ENV = "APP_VERSION"  # the stack's AppVersion parameter: deploy.py passes the commit it built from
UNKNOWN = ""  # a field the runtime does not know is left empty, never guessed


def _model_id() -> str:
    """Return the Bedrock model id in use, or UNKNOWN when it cannot be resolved."""
    try:
        return resolve_bedrock_model_id()
    except RuntimeError:
        return UNKNOWN


def new_run_record() -> dict[str, str]:
    """Return the run record for an analysis starting now.

    Returns:
        ``{"analysis_at": ISO 8601 UTC to the second, "bedrock_model_id": str, "app_version": str}``.
    """
    return {
        "analysis_at": datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "bedrock_model_id": _model_id(),
        "app_version": os.getenv(APP_VERSION_ENV, UNKNOWN).strip(),
    }
