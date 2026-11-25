"""Core dataclasses the scoring engine works with.

``analysis_service`` builds ``WorkloadContext``, ``ExistingCloudFootprint`` and ``QuestionResponse`` from the API
request; ``src/engine/calculator.py`` returns ``FactorAssessment``, ``DriverAssessment`` and
``AlignmentCalculationResult``.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Literal

# ── Enumerations ──


class OperatingModel(str, Enum):
    """The multicloud operating model the user chose for the workload."""

    PRIMARY_SECONDARY = "primary_secondary"  # one primary provider plus one or more secondary providers
    DISTRIBUTED = "distributed"  # no primary, spread across several cloud service providers
    SINGLE = "single"  # a single cloud provider


# ── Questions ──


@dataclass
class QuestionResponse:
    """The user's response to one question, with the answer check's results."""

    question_id: str
    answer: bool  # the definitive Yes/No; never text (src/engine/answers.py)
    timestamp: datetime
    confidence: Literal["high", "medium", "low"]
    selected_option_id: str | None = None
    workload_answer: str | None = None  # a workload context question's text (Yes only)
    # Gravity inputs: the answer check's tier for the whole answer, the structured
    # per-provider answer, and the answer check's judgement per provider (tier, sufficiency, rationale).
    severity_tier: str | None = None
    provider_answers: dict[str, str] | None = None
    provider_tiers: list[dict[str, Any]] | None = None


# ── Factors ──


@dataclass
class FactorAssessment:
    """A factor's score, the question contributions that make it up, and its interpretation text."""

    factor_id: str
    score: float
    contributing_questions: list[dict[str, str | int | float]]
    interpretation: str


# ── Drivers ──


@dataclass
class DriverAssessment:
    """Assessment result for a strategic driver."""

    driver_id: str
    difficulty: int  # from the activated requirements (calculate_driver_difficulty); 0 when none applies
    priority: int  # customer priority, on the drivers' configured priorityRange (1 to 5 shipped)
    factor_adjustment: float  # sum of factor score x weight, plus synergy bonuses
    alignment_score: float  # the driver score after the difficulty penalty (0-100)
    # Exact scoring intermediates (shown as the working on Results).
    base_score: float
    difficulty_impact: float
    difficulty_divisor: float
    driver_min: float
    driver_max: float
    synergy_bonus: float


# ── Workload context ──


@dataclass
class ExistingCloudFootprint:
    """The workload's existing deployment on its current provider."""

    provider: str  # the provider id the user selected on Workload Context
    services: list[str]
    data_volume: str | None = None
    region_coverage: list[str] | None = None


@dataclass
class WorkloadContext:
    """The workload as described on Workload Context."""

    name: str
    description: str
    business_objectives: list[str]
    operating_model: OperatingModel
    current_provider: str | None = None  # the provider id the user selected as current ("none" = not deployed)
    providers: list[str] | None = None  # target provider ids, built-in or typed by the user
    existing_cloud_footprint: list[ExistingCloudFootprint] | None = None


# ── Calculation results ──


@dataclass
class DriverContribution:
    """One driver's score, weight and weighted contribution to the overall readiness score."""

    score: float
    weight: float
    contribution: float


@dataclass
class AlignmentCalculationResult:
    """The overall readiness score, each driver's contribution, and the band name."""

    overall_score: float
    driver_contributions: dict[str, DriverContribution]
    interpretation: str
