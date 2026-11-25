"""The eval's outer retry, shared by the analysis and questioning evals (``call_with_eval_retry``).

A batch eval runs for hours, so a run that fails for a reason a retry can fix is retried, bounded:

- ``<PREFIX>_EVAL_MAX_RETRIES`` (default 4, so 5 tries) and ``<PREFIX>_EVAL_INITIAL_BACKOFF_S``
  (default 60). Each wait after a transport failure doubles the previous one, plus up to 10% jitter:
  1, 2, 4, 8 minutes. Each try re-runs the whole call, so its AI calls again get botocore's own retries.
- A content failure (the AI answered, the output failed a check) is retried immediately: waiting
  does not change what the model writes. It uses the same retry count and is counted.
- A config failure (credentials, access, model, invalid request) stops the whole run at once:
  re-authenticating is the user's step (``StopRun``).
- When the retries run out: ``CouldNotComplete`` ("could not complete", with the failure kind and
  cause). The caller decides whether that halts the sweep; ``write_stop_marker`` records it for the
  driver (tests/ai/shared/sweep.py), which then starts no further scenario.
- Anything else (a bug in the code under test) is not retried: it fails that run.

Nothing here makes up a result: every outcome is either the real response or a failure.
"""

from __future__ import annotations

import logging
import os
import random
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TypeVar

logger = logging.getLogger(__name__)

T = TypeVar("T")

TRANSPORT, CONTENT, CONFIG, ERROR = "transport", "content", "config", "error"
DEFAULT_MAX_RETRIES = 4
DEFAULT_INITIAL_BACKOFF_S = 60.0
JITTER_FRACTION = 0.1  # jitter: up to 10% of the wait
STOP_FILE_ENV = "EVAL_STOP_FILE"  # set by sweep.run_sweep; a worker writes the file to stop the sweep

_TRANSIENT_HTTP = {429, 503, 504}
_CONFIG_HTTP = {401, 403}
_CREDENTIAL_ERRORS = {
    "NoCredentialsError",
    "PartialCredentialsError",
    "CredentialRetrievalError",
    "TokenRetrievalError",
    "SSOTokenLoadError",
    "UnauthorizedSSOTokenError",
}
_TRANSIENT_NAMES = {
    "ThrottlingException",
    "TooManyRequestsException",
    "ModelTimeoutException",
    "ReadTimeoutError",
    "ConnectTimeoutError",
    "EndpointConnectionError",
}


class StopRun(Exception):
    """A config/credential failure: retrying cannot help, so the whole eval run stops."""


class CouldNotComplete(Exception):
    """The retries ran out: RUN FAILED - could not complete."""

    def __init__(self, kind: str, cause: str, tries: int):
        self.kind, self.cause, self.tries = kind, cause, tries
        super().__init__(f"could not complete after {tries} tries ({kind}): {cause}")


@dataclass
class RetryCounts:
    """Retries one eval run needed, by kind (the report shows them)."""

    transport: int = 0
    content: int = 0
    causes: dict[str, int] = field(default_factory=dict)  # "kind:summary" -> times retried

    def add(self, kind: str, cause: str) -> None:
        """Count one retry."""
        if kind == TRANSPORT:
            self.transport += 1
        else:
            self.content += 1
        key = f"{kind}:{cause}"[:200]
        self.causes[key] = self.causes.get(key, 0) + 1

    def as_dict(self) -> dict[str, object]:
        """JSON-safe form for the sidecar."""
        return {"transport": self.transport, "content": self.content, "causes": dict(self.causes)}


def _env_number(name: str, default: float, cast: Callable[[str], float]) -> float:
    try:
        value = cast(os.environ.get(name, ""))
    except ValueError:
        return default
    return value if value >= 0 else default


def max_retries(prefix: str) -> int:
    """``<PREFIX>_EVAL_MAX_RETRIES`` if a non-negative int, else 4."""
    return int(_env_number(f"{prefix}_EVAL_MAX_RETRIES", DEFAULT_MAX_RETRIES, int))


def initial_backoff_s(prefix: str) -> float:
    """``<PREFIX>_EVAL_INITIAL_BACKOFF_S`` if a non-negative number, else 60."""
    return _env_number(f"{prefix}_EVAL_INITIAL_BACKOFF_S", DEFAULT_INITIAL_BACKOFF_S, float)


def backoff_s(initial: float, transport_waits: int, jitter: Callable[[float, float], float] = random.uniform) -> float:
    """The wait before the next try after ``transport_waits`` earlier waits: initial x 2^n, plus jitter."""
    wait = initial * (2**transport_waits)
    return wait + jitter(0.0, wait * JITTER_FRACTION)


def classify(exc: BaseException) -> tuple[str, str]:
    """(kind, one-line cause) for an exception from the code under test."""
    from src.engine.ai_failure import AnalysisFailed  # local: test-only import path
    from src.engine.ai_failure import classify as classify_ai

    if isinstance(exc, AnalysisFailed):
        return exc.kind, exc.summary()
    name = type(exc).__name__
    status = getattr(exc, "status_code", None)
    if status in _TRANSIENT_HTTP:
        return TRANSPORT, f"HTTP {status}"
    if status in _CONFIG_HTTP or name in _CREDENTIAL_ERRORS:
        return CONFIG, name if status is None else f"HTTP {status}"
    if getattr(exc, "response", None) is not None and isinstance(exc.response, dict):  # botocore ClientError
        code, kind = classify_ai(exc)
        return kind, code
    if name in _TRANSIENT_NAMES:
        return TRANSPORT, name
    return ERROR, name


def call_with_eval_retry(
    fn: Callable[[], T], prefix: str, counts: RetryCounts, sleep: Callable[[float], None] = time.sleep
) -> T:
    """Run ``fn`` under the retry policy above; return its result or raise StopRun, CouldNotComplete or the error.

    Args:
        fn: one try (re-runs the whole call).
        prefix: env prefix, ``ANALYSIS`` or ``QUESTIONING``.
        counts: incremented for every retry, by kind.
        sleep: injectable for tests.
    """
    retries, initial = max_retries(prefix), initial_backoff_s(prefix)
    transport_waits = 0
    for attempt in range(retries + 1):
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001 - classified: retried, stopped or re-raised
            kind, cause = classify(exc)
            if kind == CONFIG:
                raise StopRun(f"{cause} - retrying cannot help; check credentials/access, then re-run") from exc
            if kind == ERROR:
                raise
            if attempt == retries:
                if kind == TRANSPORT:
                    logger.error(
                        "eval retry exhausted: extended backoff exhausted after %d tries (%s: %s) — "
                        "model not responding",
                        attempt + 1,
                        kind,
                        cause,
                    )
                else:
                    logger.error("eval retry exhausted after %d tries (%s: %s)", attempt + 1, kind, cause)
                raise CouldNotComplete(kind, cause, attempt + 1) from exc
            counts.add(kind, cause)
            if kind == TRANSPORT:
                wait = backoff_s(initial, transport_waits)
                transport_waits += 1
                logger.warning(
                    "eval retry %d/%d after %s failure (%s); waiting %.0fs", attempt + 1, retries, kind, cause, wait
                )
                sleep(wait)
            else:
                logger.warning("eval retry %d/%d after content failure (%s); retrying now", attempt + 1, retries, cause)
    raise AssertionError("unreachable")


def write_stop_marker(reason: str, path: str | None = None) -> Path | None:
    """Record why the sweep must stop, where the driver looks (``$EVAL_STOP_FILE``); first reason wins."""
    target = path or os.environ.get(STOP_FILE_ENV)
    if not target:
        return None
    marker = Path(target)
    marker.parent.mkdir(parents=True, exist_ok=True)
    if not marker.exists():
        marker.write_text(reason.strip() + "\n", encoding="utf-8")
    return marker
