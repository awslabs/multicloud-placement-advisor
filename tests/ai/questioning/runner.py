"""Drive the production questioning gate and adapt its output for analysis.

This module connects the real services (validate_answer and generate_followups in
app.services.validation_service, under app/backend) to the mechanical analysis types. It makes the
same two calls the frontend makes (Pass 1, then Pass 2 only when Pass 1 says
insufficient), so the eval exercises the production flow.

Entry points: ``run_rung_once`` and ``run_rung_n_times``, each returning RunResult
records (mechanical.py). Nothing here builds a Bedrock call: the service functions
own the prompts, tool schema and guardrail settings. Each call runs under the
eval's bounded retry (tests/ai/shared/eval_retry.py).
"""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from typing import TypeVar

from fastapi import HTTPException

from app.models.requests import AIFollowUpRequest, FollowUpRequest
from app.services.validation_service import generate_followups, validate_answer
from tests.ai.shared.eval_retry import (
    CONFIG,
    TRANSPORT,
    CouldNotComplete,
    RetryCounts,
    StopRun,
    call_with_eval_retry,
    write_stop_marker,
)
from tests.ai.shared.workload_info import workload_info_json

from .mechanical import FollowUp, RunResult
from .staircase import Rung, Scenario

logger = logging.getLogger(__name__)

_T = TypeVar("_T")

PREFIX = "QUESTIONING"

# Retries this worker process needed, by kind; the reliability test reports the running totals per rung.
RETRIES = RetryCounts()


def _call_with_retry(fn: Callable[[], _T], what: str) -> _T:
    """Call one gate pass under the eval's bounded retry (tests/ai/shared/eval_retry.py).

    A failed check (AnalysisFailed) or a transient fault is retried: a transport failure
    after waits of 1, 2, 4 and 8 minutes by default, a content failure at once. What stops
    the whole sweep and what fails only this scenario:
      - transport retries exhausted (the model is not responding), or a config failure
        (CouldNotComplete of kind CONFIG, or StopRun): write the stop marker so the driver
        launches no more scenarios, then re-raise;
      - content retries exhausted (the model answered but its output kept failing a check):
        no stop marker; re-raise so this scenario fails and the sweep moves on.
    Any other error propagates to the caller, which records it as an errored run.
    """
    try:
        return call_with_eval_retry(fn, PREFIX, RETRIES)
    except CouldNotComplete as exc:
        if exc.kind in (TRANSPORT, CONFIG):
            logger.error("sweep halt: questioning %s: %s", what, exc)
            write_stop_marker(f"RUN FAILED — could not complete: questioning {what}: {exc}")
        else:
            logger.error("scenario content failure: questioning %s: %s (sweep continues)", what, exc)
        raise
    except StopRun as exc:
        logger.error("sweep halt (config): questioning %s: %s", what, exc)
        write_stop_marker(f"RUN FAILED — could not complete: questioning {what}: {exc}")
        raise


@dataclass(frozen=True)
class _PassOutcome:
    """Normalised result of the two-pass sequence for one call."""

    is_sufficient: bool
    severity_tier: str | None
    follow_ups: tuple[FollowUp, ...]
    error: str | None


def _workload_info(scenario: Scenario) -> str:
    """Build the workload_info JSON string the services expect, naming the current and target providers."""
    return workload_info_json(scenario.current_provider, scenario.target_platforms)


def _adapt_follow_ups(attributions: list[dict], questions: list[str]) -> tuple[FollowUp, ...]:
    """Pair each follow-up question with its knowledge attribution.

    The service returns follow_up_questions (list[str]) and knowledge_attributions
    (list[dict]) as parallel lists, so they are paired by position. A question with
    no matching attribution gets an empty one.
    """
    out: list[FollowUp] = []
    for index, question in enumerate(questions):
        attribution = attributions[index] if index < len(attributions) else {}
        out.append(
            FollowUp(
                question=question,
                knowledge_source=str(attribution.get("knowledge_source", "")),
                finding_id=attribution.get("finding_id"),
                evidence=attribution.get("evidence"),
            )
        )
    return tuple(out)


def run_rung_once(scenario: Scenario, rung: Rung) -> RunResult:
    """Run Pass 1, and Pass 2 when Pass 1 says insufficient, for one rung.

    Follows the frontend sequence in app/frontend/src/api/client.ts (validateAnswer):
    Pass 1 decides sufficiency; when insufficient, Pass 2 writes follow-ups from
    Pass 1's stated gap.

    Returns a RunResult with error set (so the run is excluded from the rates) when a
    pass raises, for example an HTTPException, or when the response does not prove
    the AI genuinely answered.

    Raises:
        CouldNotComplete, StopRun: when the eval retry gives up (see _call_with_retry).
    """
    rung_index = scenario.rungs.index(rung)
    workload_info = _workload_info(scenario)

    try:
        pass1 = _call_with_retry(
            lambda: validate_answer(
                AIFollowUpRequest(
                    question_id=scenario.question_id,
                    priorities=scenario.priorities or None,
                    workload_info=workload_info,
                    **rung.request_fields(),
                )
            ),
            f"{scenario.question_id} rung {rung_index + 1} pass1",
        )
    except (CouldNotComplete, StopRun):
        raise  # the scenario fails; _call_with_retry decides whether the sweep stops
    except HTTPException as exc:
        return RunResult(rung_index, False, None, error=f"pass1_http_{exc.status_code}")
    except Exception as exc:  # noqa: BLE001 - record the error as a failed run, do not crash the sweep
        return RunResult(rung_index, False, None, error=f"pass1_{type(exc).__name__}")

    # AI liveness: the eval tests AI responses, so a run where the AI did not genuinely
    # respond is a failed run, never a result. validate_answer raises AnalysisFailed when
    # the check cannot be completed; this guards a response that comes back without proof
    # that the AI answered. The run counts only when ai_metadata is present, its outcome is
    # a known real-path value and degraded is exactly False (the one exception, a demoted
    # claim, is below). So a broken environment (for example no AWS credentials) cannot
    # record a false 100%-sufficient rung or get past the all-errored assertion in the
    # reliability test.
    md = pass1.ai_metadata if isinstance(pass1.ai_metadata, dict) else None
    if not md:
        return RunResult(rung_index, False, None, error="pass1_ai_metadata_missing_or_null")
    outcome = md.get("outcome")
    # Real paths set outcome to success, local_validation or requested (prefix match); any
    # other value is treated as a non-response.
    if not isinstance(outcome, str) or not outcome.startswith(("success", "local", "requested")):
        return RunResult(rung_index, False, md.get("severity_tier"), error=f"pass1_ai_outcome_not_success_{outcome}")
    # A claim the evidence check demoted to insufficient (ai_metadata.verify_failures) is a real
    # decision the gate made, not an outage: grade it. Any other degradation is a non-response.
    if md.get("degraded") is not False and not md.get("verify_failures"):
        return RunResult(rung_index, False, md.get("severity_tier"), error="pass1_degraded")

    severity_tier = pass1.ai_metadata.get("severity_tier")
    is_sufficient = bool(pass1.is_complete) and not pass1.needs_clarification

    if is_sufficient:
        # Keep Pass 1's rationale (supporting_evidence) and finding so the panel can judge
        # whether the sufficient call was well reasoned, not only that it was made.
        evidence = str(pass1.ai_metadata.get("supporting_evidence", ""))
        finding = pass1.ai_metadata.get("supporting_finding_id") or None
        return RunResult(
            rung_index,
            True,
            severity_tier,
            follow_ups=(),
            pass1_rationale=evidence,
            pass1_finding_id=finding,
        )

    # Insufficient: run Pass 2 as the frontend does.
    pass1_reasoning = pass1.ai_metadata.get("pass1_reasoning") or (
        pass1.follow_up_questions[0] if pass1.follow_up_questions else ""
    )
    pass1_reasoning = str(pass1_reasoning)
    # The Pass 1 judges grade the gate's full reasoning, so supporting_evidence is kept as
    # the rationale, not the short gap. The gap (pass1_reasoning) is what Pass 2 consumes;
    # graded on the gap alone, a judge can misread a deliberate deferral as a contradiction.
    pass1_evidence = str(pass1.ai_metadata.get("supporting_evidence", "")) or pass1_reasoning
    pass1_finding = pass1.ai_metadata.get("supporting_finding_id") or None
    try:
        pass2 = _call_with_retry(
            lambda: generate_followups(
                FollowUpRequest(
                    question_id=scenario.question_id,
                    pass1_reasoning=pass1_reasoning,
                    priorities=scenario.priorities or None,
                    workload_info=workload_info,
                    **rung.request_fields(),
                )
            ),
            f"{scenario.question_id} rung {rung_index + 1} pass2",
        )
    except (CouldNotComplete, StopRun):
        raise
    except HTTPException as exc:
        return RunResult(
            rung_index,
            False,
            severity_tier,
            error=f"pass2_http_{exc.status_code}",
            pass1_rationale=pass1_evidence,
            pass1_gap=pass1_reasoning,
            pass1_finding_id=pass1_finding,
        )
    except Exception as exc:  # noqa: BLE001
        return RunResult(
            rung_index,
            False,
            severity_tier,
            error=f"pass2_{type(exc).__name__}",
            pass1_rationale=pass1_evidence,
            pass1_gap=pass1_reasoning,
            pass1_finding_id=pass1_finding,
        )

    follow_ups = _adapt_follow_ups(pass2.knowledge_attributions, pass2.follow_up_questions)
    # A Pass 2 response marked degraded is also a failed run, never a result.
    if pass2.ai_metadata.get("degraded"):
        return RunResult(
            rung_index,
            False,
            severity_tier,
            error="pass2_degraded",
            pass1_rationale=pass1_evidence,
            pass1_gap=pass1_reasoning,
            pass1_finding_id=pass1_finding,
        )
    return RunResult(
        rung_index,
        False,
        severity_tier,
        follow_ups=follow_ups,
        pass1_rationale=pass1_evidence,
        pass1_gap=pass1_reasoning,
        pass1_finding_id=pass1_finding,
    )


def run_rung_n_times(scenario: Scenario, rung: Rung, n: int) -> list[RunResult]:
    """Run one rung n times for a reliability distribution."""
    return [run_rung_once(scenario, rung) for _ in range(n)]
