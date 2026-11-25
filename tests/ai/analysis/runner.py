"""Drive the production analysis flow in-process and classify each run.

Calls the real ``app.services.analysis_service.run_analysis``, the code the deployed API runs, directly (no
HTTP, no job layer, no Cognito), then Accept with no edits (``accept_service.accept_unchanged``). The eval tests
the AI analysis behaviour, not the transport. Entry point: ``run_scenario_n_times``.

The eval tests AI responses, so a run where the AI did not genuinely respond is a failed run, never a result.
There are no fallback numbers: an AI failure raises AnalysisFailed with its causes, and the call is retried by
tests/ai/shared/eval_retry.py (transport failures wait 1, 2, 4, 8 minutes; content failures are retried at once
and counted; config failures stop the run). A run whose retries run out is "could not complete" and carries a
stop reason. A result that comes back is still checked: ai_metadata present, outcome starting "success",
degraded exactly False. Nothing here makes up a result from a non-response.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from tests.ai.shared.eval_retry import (
    CouldNotComplete,
    RetryCounts,
    StopRun,
    call_with_eval_retry,
)

PREFIX = "ANALYSIS"


@dataclass(frozen=True)
class AnalysisRunResult:
    """One in-process run of run_analysis for a scenario.

    live=False means the AI did not genuinely respond (error set) — excluded from the
    scored result and counted as an error so an all-failed sweep fails loudly.
    stop is set when the sweep must stop: the run could not complete, or a config failure.
    """

    run_index: int
    live: bool
    error: str | None = None
    result: dict | None = None  # the AnalysisResponse as a dict, when live
    retries: dict = field(default_factory=dict)  # RetryCounts.as_dict()
    stop: str | None = None


def _as_dict(resp: Any) -> dict:
    if hasattr(resp, "model_dump"):
        return resp.model_dump(mode="json")
    if hasattr(resp, "dict"):
        return resp.dict()
    return dict(resp)


def _liveness_error(result: dict) -> str | None:
    """Return an error string if the AI did not genuinely respond, else None.

    Degraded, failed, missing or null metadata means a failed run. (An AI failure raises before a
    result exists; this guards a result that comes back without its proof.) ``success_empty`` is a
    valid "AI ran, found nothing" outcome, not a failure.

    Independently of the ``outcome`` and ``degraded`` flags, a stage asked to score work
    (requested > 0) that produced nothing (result_count == 0) fails the run, so a run mislabelled
    as a success with an empty stage is still caught.
    """
    md = result.get("ai_metadata")
    if not md or not isinstance(md, dict):
        return "ai_metadata_missing_or_null"
    outcome = md.get("outcome")
    if not isinstance(outcome, str) or not outcome.startswith("success"):
        return f"ai_outcome_not_success:{outcome!r}"
    if md.get("degraded") is not False:
        return f"ai_degraded:{md.get('degraded')!r}"
    for stage in md.get("stages", []) or []:
        if not isinstance(stage, dict):
            continue
        requested = stage.get("requested") or 0
        produced = stage.get("result_count") or 0
        if requested > 0 and produced == 0:
            return (
                f"gate_produced_nothing:{stage.get('component', '?')}"
                f"(requested={requested} result_count={produced})"
            )
    return None


EVAL_SIZES_KEY = "_eval_sizes"  # eval-only bookkeeping on the accepted dict; never part of the app's result


def compact_bytes(value) -> int:
    """Size of a value as the app serialises it (compact JSON, UTF-8)."""
    return len(json.dumps(value, default=str, separators=(",", ":")).encode("utf-8"))


def _analyse_and_accept(request_model, run_analysis, accept_unchanged) -> dict:
    """The accepted result of one analysis, carrying the analysis's ai_metadata.

    The Accept calculation makes no AI calls (its own metadata says "recomputed"), so the proof the AI
    responded, and the per-stage attempts and verify-drop counters the report reads, come from the
    review-stage analysis result.
    """
    review_result = run_analysis(request_model)
    review = _as_dict(review_result)
    accepted = _as_dict(accept_unchanged(request_model, review_result))
    accepted["ai_metadata"] = review["ai_metadata"]
    # The review result is what the async job stores and the poll delivers (job_service._serialize_analysis_result):
    # its size is checked against the delivery limit by the guardrails (items.guardrail_violations).
    accepted[EVAL_SIZES_KEY] = {"review_result_bytes": compact_bytes(review)}
    return accepted


def run_scenario_once(request_model, run_index: int) -> AnalysisRunResult:
    """Run run_analysis then Accept (no edits) under the eval retry, and classify whether the AI responded.

    request_model is an app.models.requests.AnalysisRequest (imported by the caller to
    avoid import-time coupling here). A run that could not complete, or hit a config failure,
    has ``stop`` set.
    """
    from app.services.accept_service import accept_unchanged  # local imports: real production fns
    from app.services.analysis_service import run_analysis

    counts = RetryCounts()
    try:
        # As in the app, the analysis returns the inputs Review & Adjust shows; Accept with no edits runs
        # the full calculation. The eval judges that accepted result.
        result = call_with_eval_retry(
            lambda: _analyse_and_accept(request_model, run_analysis, accept_unchanged), PREFIX, counts
        )
    except CouldNotComplete as exc:
        reason = f"could_not_complete:{exc.kind}:{exc.cause}"
        return AnalysisRunResult(run_index, live=False, error=reason, retries=counts.as_dict(), stop=reason)
    except StopRun as exc:
        reason = f"stopped_config:{exc}"
        return AnalysisRunResult(run_index, live=False, error=reason, retries=counts.as_dict(), stop=reason)
    except Exception as exc:  # noqa: BLE001 - a bug in the code under test: that run failed
        return AnalysisRunResult(
            run_index, live=False, error=f"run_analysis_raised:{type(exc).__name__}", retries=counts.as_dict()
        )
    err = _liveness_error(result)
    if err is not None:
        return AnalysisRunResult(run_index, live=False, error=err, result=result, retries=counts.as_dict())
    return AnalysisRunResult(run_index, live=True, result=result, retries=counts.as_dict())


def run_scenario_n_times(request_model, n: int) -> list[AnalysisRunResult]:
    """Run a scenario n times for a reliability distribution; stops at the first run that must stop the sweep."""
    runs: list[AnalysisRunResult] = []
    for i in range(n):
        runs.append(run_scenario_once(request_model, i))
        if runs[-1].stop:
            break
    return runs
