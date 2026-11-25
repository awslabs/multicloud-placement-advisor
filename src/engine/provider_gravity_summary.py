"""Provider gravity summary (``summarise_provider_gravity``, called by provider_analyzer).

Assembles what the Findings Summary shows about provider gravity: the highest-gravity provider (or the
providers tied on top), every provider's ranking with its benefits and risks, how solid the lead is
(src/engine/lead_robustness.py), how gravity is spread, and the migration complexity of moving off the
current provider.
"""

import logging
from typing import Any

from src.engine.gravity_extractor import _require_target_platforms, gravity_config, tier_bands, top_score
from src.engine.lead_robustness import analyse_lead, draw_seed, firm_lead_threshold, gravity_spread
from src.engine.provider_models import ProviderFitScore, ProviderGravitySummary

logger = logging.getLogger(__name__)


def leaving_cost_maximum_breakdown(
    questions: list[dict[str, Any]] | None,
    driver_priorities: dict[str, int],
    model_config: dict[str, Any] | None,
) -> list[dict[str, Any]]:
    """Return each leaving-cost question's largest possible contribution, for the "how is it calculated" panel.

    A question flagged influencesMigrationComplexity contributes, at most, the top score on every driver
    it affects: top_score x (sum of those drivers' priorities / total priority) x scale (the gravity link
    formula). The rows sum to the result's ``max_leaving_cost``.
    """
    top = top_score(tier_bands(model_config))
    scale = gravity_config(model_config)["scale"]
    total_priority = sum(driver_priorities.values()) or 1
    rows = []
    for question in questions or []:
        if not question.get("influencesMigrationComplexity"):
            continue
        drivers = list(question.get("providerGravity", {}).get("affected_drivers", {}))
        priority_sum = sum(driver_priorities[d] for d in drivers)
        rows.append(
            {
                "question_id": question["id"],
                "short_label": question.get("shortLabel", question["id"]),
                "drivers": drivers,
                "priority_sum": priority_sum,
                "top_score": top,
                "maximum": top * scale * priority_sum / total_priority,
            }
        )
    return rows


def _calculate_migration_complexity(
    current_provider_lower: str,
    overall_score: float,
    provider_gravity: dict[str, dict[str, Any]],
    driver_priorities: dict[str, int],
    questions: list[dict[str, Any]] | None,
    model_config: dict[str, Any] | None,
) -> dict[str, Any]:
    """Calculate the migration complexity of moving off the current provider.

    score = (100 - readiness) x portability_weight + normalised leaving cost x gravity_weight, banded
    low / medium / high by ``model_config.migration_complexity`` (its weights and bands).
    The leaving cost is the current provider's gravity from questions flagged
    influencesMigrationComplexity.

    Returns a dict with keys: migration_complexity (str), complexity_details (dict).
    """
    # The overall readiness score is the portability measure (0-100; clamped to be safe).
    portability_score = max(0.0, min(100.0, overall_score))

    mc_config = _migration_complexity_config(model_config)
    portability_weight = mc_config["portability_weight"]
    gravity_weight = mc_config["gravity_weight"]
    band_low = mc_config["bands"]["low"]
    band_medium = mc_config["bands"]["medium"]

    flagged_questions = set()
    if questions:
        for q in questions:
            if q.get("influencesMigrationComplexity"):
                flagged_questions.add(q["id"])

    # Only the current provider's gravity from flagged questions counts.
    leaving_cost_sources = []
    filtered_gravity = 0.0
    current_provider_gravity_data = provider_gravity.get(current_provider_lower, {})
    for driver_id, driver_data in current_provider_gravity_data.get("gravity_by_driver", {}).items():
        for source in driver_data.get("sources", []):
            if source.get("question_id") in flagged_questions:
                filtered_gravity += source.get("weighted_gravity", 0)
                leaving_cost_sources.append(
                    {
                        "question_id": source.get("question_id"),
                        "question_text": source.get("question_text", ""),
                        "short_label": source.get("short_label", source.get("question_id", "")),
                        "driver": driver_id,
                        "driver_name": driver_data.get("driver_name", driver_id),
                        "gravity": round(source.get("weighted_gravity", 0), 1),
                        # The working behind "gravity": score x (priority / total priority) x scale.
                        "score": source.get("score"),
                        "tier": source.get("tier"),
                        "priority": source.get("priority"),
                        # Where the score came from and why (ai_provider_score / user / roc_unvalidated), so the
                        # leaving cost can be reviewed and judged like any other gravity score.
                        "score_source": source.get("score_source"),
                        "score_rationale": source.get("score_rationale", ""),
                        "scored_provider": source.get("scored_provider", current_provider_lower),
                    }
                )

    # Min-max normalisation against a fixed maximum (min 0): every flagged question answered for the current
    # provider at the top score, fixed for a question set and priorities (leaving_cost_maximum_breakdown).
    maximum_rows = leaving_cost_maximum_breakdown(questions, driver_priorities, model_config)
    leaving_max = sum(row["maximum"] for row in maximum_rows)
    normalized_gravity = min(100.0, filtered_gravity / leaving_max * 100.0) if leaving_max > 0 else 0.0
    complexity_score = (100 - portability_score) * portability_weight + normalized_gravity * gravity_weight

    complexity_details = {
        "score": round(complexity_score, 1),
        "alignment_score": round(portability_score, 1),
        "alignment_contribution": round((100 - portability_score) * portability_weight, 1),
        "portability_weight": portability_weight,
        "current_gravity": round(filtered_gravity, 1),
        "normalized_gravity": round(normalized_gravity, 1),
        "max_leaving_cost": round(leaving_max, 1),
        "gravity_contribution": round(normalized_gravity * gravity_weight, 1),
        "gravity_weight": gravity_weight,
        "leaving_cost_sources": leaving_cost_sources,
        # The working for the "How are leaving costs calculated?" panel.
        "leaving_cost_maximum": [{**row, "maximum": round(row["maximum"], 1)} for row in maximum_rows],
        "total_priority": sum(driver_priorities.values()) or 1,
        "gravity_scale": gravity_config(model_config)["scale"],
        "formula": f"(100 - alignment {portability_score:.1f}) × {portability_weight} + leaving_cost {normalized_gravity:.1f} × {gravity_weight} = {complexity_score:.1f}",
        "bands": {"low": f"0–{band_low}", "medium": f"over {band_low} to {band_medium}", "high": f"over {band_medium}"},
    }

    if complexity_score > band_medium:
        migration_complexity = "high"
    elif complexity_score > band_low:
        migration_complexity = "medium"
    else:
        migration_complexity = "low"

    return {
        "migration_complexity": migration_complexity,
        "complexity_details": complexity_details,
    }


def _migration_complexity_config(model_config: dict[str, Any] | None) -> dict[str, Any]:
    """Return the ``migration_complexity`` section of the model configuration in use: its two weights and bands.

    Raises:
        ValueError: when the configuration has no migration complexity weights and bands (config validation
            requires them).
    """
    section = (model_config or {}).get("migration_complexity")
    if not isinstance(section, dict) or not {"portability_weight", "gravity_weight", "bands"} <= set(section):
        raise ValueError("model_config.json has no migration complexity weights and bands (migration_complexity)")
    return section


def summarise_provider_gravity(
    provider_scores: list[ProviderFitScore],
    provider_gravity: dict[str, dict[str, Any]],
    current_provider: str | None,
    overall_score: float,
    driver_priorities: dict[str, int],
    model_config: dict[str, Any] | None = None,
    questions: list[dict[str, Any]] | None = None,
    target_platforms: list[str] | None = None,
    *,
    workload_name: str,
) -> ProviderGravitySummary:
    """Summarise provider gravity for the Findings Summary.

    Args:
        provider_scores: Ranked fit scores for each target (gravity order, provider name breaks ties).
        provider_gravity: Gravity from extract_comprehensive_gravity.
        current_provider: The workload's current provider, if any.
        overall_score: Multicloud readiness (0-100), used by migration complexity.
        driver_priorities: Customer driver priorities (on the configured priorityRange).
        model_config: Supplies gravity tier bands, scale, firm-lead threshold and migration complexity.
        questions: Question definitions (leaving-cost flags).
        target_platforms: The target platforms.
        workload_name: The workload's name; it seeds the lead's draws (``lead_robustness.draw_seed``).

    Returns:
        ProviderGravitySummary. ``highest_gravity_provider`` is None when no provider has gravity or
        when providers are tied on top (``equivalent_candidates`` then lists them). Migration
        complexity is None when there is no current provider (or it is "none").

    Raises:
        ValueError: when there are no target platforms or no provider scores.
    """
    candidates = _require_target_platforms(target_platforms)
    if not provider_scores:
        raise ValueError("no provider scores were produced for selected targets")
    lead = analyse_lead(
        provider_gravity,
        candidates,
        tier_bands(model_config),
        firm_lead_threshold(model_config),
        seed=draw_seed(workload_name),
    )
    leaders = lead["leaders"]
    current = current_provider.lower() if current_provider else None
    complexity = None
    if current and current != "none":
        complexity = _calculate_migration_complexity(
            current, overall_score, provider_gravity, driver_priorities, questions, model_config
        )
    logger.info("provider_gravity_summary leaders=%s firm=%s", leaders, lead["firm"])
    return ProviderGravitySummary(
        highest_gravity_provider=leaders[0] if len(leaders) == 1 else None,
        current_provider=current_provider,
        migration_complexity=complexity["migration_complexity"] if complexity else None,
        migration_complexity_details=complexity["complexity_details"] if complexity else None,
        provider_rankings=provider_scores,
        equivalent_candidates=leaders if len(leaders) > 1 else [],
        lead_robustness=lead,
        gravity_spread=gravity_spread(provider_gravity, candidates),
    )
