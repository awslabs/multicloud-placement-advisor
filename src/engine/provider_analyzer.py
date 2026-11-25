"""Provider analysis: ``analyze_provider_fit`` runs gravity extraction, ranking and the provider gravity summary.

recompute_service calls it after the readiness score is known. Modules it uses:
    provider_models       — ProviderGravitySummary
    gravity_extractor     — gravity extraction from question responses
    provider_scorer       — provider fit ranking
    provider_gravity_summary — highest-gravity provider, lead robustness, gravity spread, migration complexity
"""

import logging
from typing import Any

from src.engine.gravity_extractor import (
    _require_target_platforms,
    extract_comprehensive_gravity,
    max_possible_gravity,
)
from src.engine.provider_gravity_summary import summarise_provider_gravity
from src.engine.provider_models import ProviderGravitySummary
from src.engine.provider_scorer import calculate_provider_fit

logger = logging.getLogger(__name__)


def analyze_provider_fit(
    question_responses: list[Any],
    questions: list[dict[str, Any]],
    current_provider: str | None,
    overall_score: float,
    driver_priorities: dict[str, int],
    drivers: list[dict[str, Any]],
    factor_assessments: dict[str, Any] | None = None,
    model_config: dict[str, Any] | None = None,
    target_platforms: list[str] | None = None,
    gravity_overrides: dict[Any, dict[str, Any]] | None = None,
    ai_scores: dict[Any, dict[str, Any]] | None = None,
    question_knowledge: dict[str, str] | None = None,
    provider_labels: dict[str, str] | None = None,
    *,
    workload_name: str,
) -> ProviderGravitySummary:
    """Analyse question responses into provider gravity and summarise it.

    Gravity is weighted by driver priority. The summary holds the highest-gravity provider,
    how solid its lead is, how gravity is spread, migration complexity, and the largest
    gravity total any provider could reach (``gravity_max_possible``).

    Args:
        question_responses: User responses to questions
        questions: Question definitions with providerGravity metadata
        current_provider: Current cloud provider
        overall_score: Overall readiness score (0-100), used for migration complexity
        driver_priorities: Customer's driver priorities (on the configured priorityRange)
        drivers: Driver definitions for names
        target_platforms: The target provider ids (required; ValueError when missing)
        gravity_overrides: User-reviewed gravity scores from Review & Adjust (recompute)
        ai_scores: The provider scoring stage's AI scores
        question_knowledge: Question knowledge markdown by question id (ROC for unvalidated answers)
        provider_labels: The workload's provider names (Workload Context), for the text
        workload_name: The workload's name (Workload Context); it seeds the lead's draws

    Returns:
        ProviderGravitySummary
    """
    candidates = _require_target_platforms(target_platforms)
    logger.info("provider_fit_started target_count=%d", len(candidates))

    provider_gravity = extract_comprehensive_gravity(
        question_responses,
        questions,
        driver_priorities,
        drivers,
        model_config,
        candidates,
        gravity_overrides=gravity_overrides,
        ai_scores=ai_scores,
        question_knowledge=question_knowledge,
        current_provider=current_provider,
    )

    logger.info("Detected weighted gravity for %d providers", len(provider_gravity))

    for provider, gravity_data in provider_gravity.items():
        logger.info(
            "%s: Total gravity = %.1f points",
            provider.upper(),
            gravity_data["total_gravity"],
        )
        for driver_id, driver_data in gravity_data["gravity_by_driver"].items():
            logger.info(
                "  %s: %.1f points from %d sources",
                driver_id,
                driver_data["score"],
                len(driver_data["sources"]),
            )

    provider_scores = calculate_provider_fit(
        provider_gravity,
        drivers,
        candidates,
        provider_labels,
    )
    logger.info("Calculated fit scores for %d providers", len(provider_scores))

    summary = summarise_provider_gravity(
        provider_scores,
        provider_gravity,
        current_provider,
        overall_score,
        driver_priorities,
        model_config,
        questions,
        candidates,
        workload_name=workload_name,
    )
    summary.gravity_max_possible = max_possible_gravity(
        question_responses,
        questions,
        driver_priorities,
        model_config,
        candidates,
        current_provider=current_provider,
    )
    logger.info("Highest gravity provider: %s", summary.highest_gravity_provider)

    return summary
