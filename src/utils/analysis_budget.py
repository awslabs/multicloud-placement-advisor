"""Time budget for one analysis, derived from one setting: the worker Lambda timeout.

``ANALYSIS_TIMEOUT_S`` (set in app/infrastructure/cloudformation.yaml from ``AnalysisTimeoutSeconds``, the
same parameter as the Lambda ``Timeout``) is the only number configured. Everything else follows from it:

- the AI stages must finish ``FINISH_RESERVE_S`` before the worker would be killed, so the worker
  can still build the response and record the outcome itself (done, or failed with a cause);
- in the worker (job_service) the budget is measured from the Lambda's own remaining time; anywhere
  else (the eval, the synchronous local path) from the configured timeout, so they behave the same way;
- the job's deadline (``job_deadline_s``) adds a dispatch grace, so the poller can declare a job
  dead that never reported (worker killed or never started).
"""

from __future__ import annotations

import os
import time
from collections.abc import Callable
from dataclasses import dataclass, field

DEFAULT_ANALYSIS_TIMEOUT_S = 600
# After the AI stages: deterministic engine, building the response, storing the job (well under
# 10 s); generous so the worker always reports its own outcome.
FINISH_RESERVE_S = 60
# Between submit and the worker starting (async dispatch, cold start).
DISPATCH_GRACE_S = 60


def analysis_timeout_s() -> int:
    """Return ANALYSIS_TIMEOUT_S when it is a positive int, else DEFAULT_ANALYSIS_TIMEOUT_S."""
    try:
        value = int(os.getenv("ANALYSIS_TIMEOUT_S", ""))
    except ValueError:
        return DEFAULT_ANALYSIS_TIMEOUT_S
    return value if value > 0 else DEFAULT_ANALYSIS_TIMEOUT_S


def default_stage_budget_s() -> float:
    """Return the AI-stage budget when there is no Lambda context: the timeout minus the finish reserve."""
    return float(analysis_timeout_s() - FINISH_RESERVE_S)


def job_deadline_s() -> int:
    """Return the seconds after submit by which a job must have reported done or failed."""
    return analysis_timeout_s() + DISPATCH_GRACE_S


def _no_progress(_stage: str) -> None:
    """Default progress sink: nothing to report outside a job."""


@dataclass(frozen=True)
class AnalysisRun:
    """One analysis's deadline for its AI stages, and where to report the stage it is in."""

    deadline: float  # time.monotonic() by which the AI stages must have finished
    progress: Callable[[str], None] = field(default=_no_progress)

    @classmethod
    def starting_now(
        cls, remaining_s: float | None = None, progress: Callable[[str], None] | None = None
    ) -> AnalysisRun:
        """Create a run whose AI stages end FINISH_RESERVE_S before ``remaining_s`` runs out.

        ``remaining_s`` is the Lambda's remaining time; with none given, the configured timeout is used.
        """
        total = analysis_timeout_s() if remaining_s is None else remaining_s
        return cls(deadline=time.monotonic() + total - FINISH_RESERVE_S, progress=progress or _no_progress)

    def stage_budget_s(self) -> float:
        """Return the seconds left for the AI stages (never negative)."""
        return max(0.0, self.deadline - time.monotonic())
