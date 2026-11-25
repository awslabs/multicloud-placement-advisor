"""Provider analysis data models.

Dataclasses used across the provider placement pipeline: gravity extraction,
fit scoring (provider_scorer) and the provider gravity summary (provider_gravity_summary, provider_analyzer).
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ProviderGravity:
    """Data and workload gravity toward one provider."""

    provider: str
    gravity_score: float
    question_count: int
    reasons: list[str]


@dataclass
class ProviderFitScore:
    """How well one provider fits the workload requirements."""

    provider: str
    gravity_bonus: float
    total_score: float
    strengths: list[str]
    considerations: list[str]
    gravity_score: float = 0.0
    gravity_details: dict[str, Any] = field(default_factory=dict)
    # Driver-keyed risks, each naming its question (provider_scorer._risk_record).
    risk_sources: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class ProviderGravitySummary:
    """What the Findings Summary shows about provider gravity."""

    highest_gravity_provider: str | None  # None when no provider has gravity or providers tie on top
    current_provider: str | None
    migration_complexity: str | None  # "low", "medium", "high"; None without a current provider
    migration_complexity_details: dict[str, Any] | None  # formula breakdown
    provider_rankings: list[ProviderFitScore]
    equivalent_candidates: list[str] = field(default_factory=list)  # providers tied on top
    lead_robustness: dict[str, Any] = field(default_factory=dict)  # src/engine/lead_robustness.analyse_lead
    gravity_spread: dict[str, Any] = field(default_factory=dict)  # src/engine/lead_robustness.gravity_spread
    # Largest total any one provider could reach from the answered gravity questions (set by
    # provider_analyzer); display-only denominator for the 0-100 gravity strength index.
    gravity_max_possible: float = 0.0
