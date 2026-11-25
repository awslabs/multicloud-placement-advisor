"""Parallel AI stages for one analysis run.

Three independent AI judgements run at the same time in the worker Lambda,
each split into calls that run in parallel (capped):

- requirements      : applicability, tier and score per (requirement, question)
- factor tiering    : tier and value per (validated Yes answer, factor), one call per factor
- provider scoring  : score 1-10 per (gravity answer, provider), one call per category

The calls wait on Bedrock (I/O), so threads give full parallelism. There are no fallback values: a unit that
fails or does not finish within the budget records its causes, and ``StagesOutcome.failures()`` collects them
so the analysis fails and can be retried. The entry point is ``run_stages`` (called by analysis_service).
"""

from __future__ import annotations

import logging
import os as _os
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from typing import Any

from app.knowledge_loader import load_knowledge
from src.engine import factor_tiering, provider_scoring
from src.engine.ai_failure import TRANSPORT, Cause, cause_from
from src.engine.gravity_extractor import recognised_providers
from src.utils.analysis_budget import default_stage_budget_s

logger = logging.getLogger(__name__)


# Calls in flight at once across the factor and gravity batches and the requirement unit; override with
# ANALYSIS_PARALLEL.
DEFAULT_PARALLEL_AI_CALLS = 8


def parallel_ai_calls() -> int:
    """Return ANALYSIS_PARALLEL when it is a positive integer, else DEFAULT_PARALLEL_AI_CALLS."""
    try:
        value = int(_os.getenv("ANALYSIS_PARALLEL", ""))
    except ValueError:
        return DEFAULT_PARALLEL_AI_CALLS
    return value if value > 0 else DEFAULT_PARALLEL_AI_CALLS


# Whole-stage wall clock budget when the caller gives none (src/utils/analysis_budget.py): the analysis
# timeout minus the finish reserve. The worker passes the budget left on its Lambda clock instead.
STAGES_TIMEOUT_S = default_stage_budget_s()


@dataclass
class StagesOutcome:
    """Validated results of all AI stages for one analysis."""

    requirement_assessments: list[dict[str, Any]]
    requirement_metadata: dict[str, Any]
    factor_contributions: dict[str, dict[str, dict[str, Any]]]
    factor_metadata: dict[str, Any]
    provider_scores: dict[tuple[str, str], dict[str, Any]]
    provider_metadata: dict[str, Any]
    factor_failures: list[Cause] = field(default_factory=list)
    provider_failures: list[Cause] = field(default_factory=list)
    requirement_failures: list[Cause] = field(default_factory=list)

    def failures(self) -> list[Cause]:
        """Return every cause from every stage; a non-empty list means the analysis must fail (no fallback)."""
        requirement = list(self.requirement_failures)
        if self.requirement_metadata.get("outcome") == "failed" and not requirement:
            requirement = [Cause("requirement_analysis", "call_failed", TRANSPORT, "requirement analysis failed")]
        return requirement + list(self.factor_failures) + list(self.provider_failures)

    def ai_metadata(self) -> dict[str, Any]:
        """Return the requirement metadata at the top level, plus ``degraded`` (any stage) and each stage's metadata."""
        stages = [self.requirement_metadata, self.factor_metadata, self.provider_metadata]
        return {
            **self.requirement_metadata,
            "degraded": any(stage.get("degraded") for stage in stages),
            "stages": stages,
        }


@dataclass(frozen=True)
class StageInputs:
    """Everything the AI stages read for one analysis."""

    responses: list[Any]
    questions: list[dict[str, Any]]
    factors: list[dict[str, Any]]
    factor_knowledge: dict[str, str]
    target_platforms: list[str]
    run_requirements: Callable[[], tuple[list[dict[str, Any]], dict[str, Any]]]
    caller_factory: Callable[[], Any]
    gravity_tier_bands: dict[str, dict[str, int]]  # configured gravity.tier_bands
    budget_s: float | None = None  # seconds the stages may take; None = STAGES_TIMEOUT_S
    current_provider: str = ""  # the workload's current provider (cross-provider factors compare it too)


def _question_knowledge(items: list[provider_scoring.ProviderItem]) -> dict[str, str]:
    """Return the knowledge markdown of each question the provider scoring items come from."""
    return {qid: load_knowledge(qid) or "" for qid in {item.question_id for item in items}}


def _failed_requirements(cause: Cause) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Return the requirement unit's result when it failed or did not finish: no assessments, and the cause."""
    return [], {
        "component": "requirement_analysis",
        "outcome": "failed",
        "degraded": True,
        "result_count": 0,
        "failures": [cause.as_dict()],
    }


def run_stages(inputs: StageInputs) -> StagesOutcome:
    """Run every AI call in parallel, within the budget, and collect the validated results and failures."""
    factors_by_id = {f["id"]: f for f in inputs.factors}
    factor_batches = factor_tiering.batch_by_factor(
        factor_tiering.collect_pairs(
            inputs.responses,
            inputs.questions,
            inputs.target_platforms,
            inputs.current_provider,
            factor_tiering.balance_factor_ids(inputs.factors),
        )
    )
    recognized = recognised_providers(inputs.target_platforms, inputs.current_provider)
    provider_items = provider_scoring.collect_items(inputs.responses, inputs.questions, recognized)
    provider_batches = provider_scoring.batch_by_category(provider_items)
    question_knowledge = _question_knowledge(provider_items)
    caller = inputs.caller_factory() if (factor_batches or provider_batches) else None

    factor_result, provider_result = factor_tiering.StageResult(), provider_scoring.ScoringResult()
    requirements: tuple[list[dict[str, Any]], dict[str, Any]] | None = None
    # No ``with`` block: leaving one waits for every running thread, so a hung call could outlast the Lambda.
    # Instead, wait up to the budget, then shut down without waiting; unfinished calls are abandoned and
    # count as timed out.
    from src.engine.bedrock_tool import throttle_count

    throttles_before, started = throttle_count(), __import__("time").monotonic()
    pool = ThreadPoolExecutor(max_workers=parallel_ai_calls(), thread_name_prefix="ai-stage")
    try:
        futures = {pool.submit(inputs.run_requirements): ("requirements", None)}
        for name, batch in factor_batches.items():
            futures[
                pool.submit(factor_tiering.run_batch, caller, name, batch, factors_by_id, inputs.factor_knowledge)
            ] = ("factor", (name, batch))
        for name, batch in provider_batches.items():
            futures[
                pool.submit(
                    provider_scoring.run_batch, caller, name, batch, question_knowledge, inputs.gravity_tier_bands
                )
            ] = ("provider", (name, batch))
        done, _ = wait(futures, timeout=STAGES_TIMEOUT_S if inputs.budget_s is None else inputs.budget_s)
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    for future, (kind, unit) in futures.items():
        outcome = _collect(future, kind, unit, future in done)
        if kind == "requirements":
            requirements = outcome
        elif kind == "factor":
            factor_result.merge(outcome)
        else:
            provider_result.merge(outcome)
    requirements = requirements or _failed_requirements(
        Cause("requirement_analysis", "stage_timeout", TRANSPORT, "did not finish within the stage budget")
    )
    throttled = throttle_count() - throttles_before
    logger.info(
        "analysis_stages_completed factor_calls=%d provider_calls=%d parallel=%d wall_s=%.1f throttle_retries=%d",
        len(factor_batches),
        len(provider_batches),
        parallel_ai_calls(),
        __import__("time").monotonic() - started,
        throttled,
    )
    return StagesOutcome(
        requirement_assessments=requirements[0],
        requirement_metadata=requirements[1],
        factor_contributions=factor_result.values,
        factor_metadata=factor_tiering.metadata(factor_result),
        provider_scores=provider_result.scores,
        provider_metadata=provider_scoring.metadata(provider_result),
        factor_failures=factor_result.failures,
        provider_failures=provider_result.failures,
        requirement_failures=[_cause_from_dict(c) for c in requirements[1].get("failures") or []],
    )


def _cause_from_dict(c: dict[str, Any]) -> Cause:
    """Rebuild a Cause from its metadata form (the requirement unit reports causes in its metadata)."""
    return Cause(c["stage"], c["code"], c["kind"], c.get("detail", ""), tuple(c.get("items") or ()))


def _collect(future: Any, kind: str, unit: Any, finished: bool) -> Any:
    """Return a unit's result, or a failed unit carrying its cause when it raised or timed out."""
    exc = None
    if finished:
        try:
            return future.result()
        except Exception as error:  # noqa: BLE001 - any failure is a cause; type only is logged
            exc = error
            logger.warning("analysis_stage_failed kind=%s failure_type=%s", kind, type(error).__name__)
    else:
        logger.warning("analysis_stage_timeout kind=%s", kind)
    stage = {"requirements": "requirement_analysis", "factor": "factor_tiering", "provider": "provider_scoring"}[kind]
    if kind == "requirements":
        cause = (
            cause_from(stage, exc)
            if exc
            else Cause(stage, "stage_timeout", TRANSPORT, "did not finish within the stage budget")
        )
        return _failed_requirements(cause)
    name, batch = unit
    items = tuple(f"{i.question_id}/{getattr(i, 'factor_id', None) or getattr(i, 'provider', '')}" for i in batch)
    cause = (
        cause_from(stage, exc, f"batch {name}", items)
        if exc
        else Cause(stage, "stage_timeout", TRANSPORT, f"batch {name} did not finish within the stage budget", items)
    )
    if kind == "factor":
        return factor_tiering.StageResult(degraded_batches=[name], requested=len(batch), failures=[cause])
    return provider_scoring.ScoringResult(degraded_batches=[name], requested=len(batch), failures=[cause])
