"""Schema and cross-reference validation for the model configuration documents.

Each JSON document in data/ (drivers.json, factors.json, questions.json, requirements.json, model_config.json,
synergies.json) has a strict Pydantic model below: unknown keys and type coercion are refused. Entry points:
``validate_config_document`` checks one document, and ``validate_config_bundle`` checks all of them plus the ids
they reference in each other. config_loader calls ``validate_config_bundle`` on every load and save.
``ProvidersDocument`` validates providers.json separately (config_loader.read_providers, scripts/check_config.py).
explanations.json has no model and is not validated here.

A driver's name, description, weights, priority range and gravityIsRisk are configured in drivers.json. Adding
or removing a driver needs a code change (``FIXED_DRIVER_IDS`` below) and the scenario files, which carry one
priority per driver id.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.engine.gravity_extractor import SCALE_MAX as GRAVITY_SCALE_MAX  # the 1 to 10 scale (gravity and factors)


class ConfigValidationError(ValueError):
    """Raised when a configuration document or cross-reference is invalid."""


# The drivers the model is built on: the one place in code that fixes the set. Everything else reads the driver
# ids from drivers.json; an analysis must carry one priority for each of them (analysis_service).
FIXED_DRIVER_IDS = ("DRV001", "DRV002", "DRV003", "DRV004", "DRV005")


class StrictConfigModel(BaseModel):
    """Base model for config documents: unknown keys are refused, types are not coerced, aliases are accepted."""

    model_config = ConfigDict(extra="forbid", strict=True, populate_by_name=True)


class NumericRange(StrictConfigModel):
    """An inclusive integer range; ``min`` may not exceed ``max``."""

    min: int
    max: int

    @model_validator(mode="after")
    def validate_order(self) -> NumericRange:
        """Require min not to exceed max."""
        if self.min > self.max:
            raise ValueError("min must not exceed max")
        return self


class FactorWeight(StrictConfigModel):
    """One driver/factor pair: the weight the factor's score carries in the driver, and why."""

    weight: float
    rationale: str = ""


class Driver(StrictConfigModel):
    """One driver in drivers.json."""

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    # The label tiles, diagrams and tables show (the frontend falls back to name when absent).
    short_label: str | None = Field(default=None, alias="shortLabel", min_length=1)
    type: str = Field(min_length=1)
    description: str
    activation_guidance: str = Field(alias="activationGuidance")
    # The factors that feed this driver are the keys of factorWeights; each holds its weight and the reason for it.
    factor_weights: dict[str, FactorWeight] = Field(alias="factorWeights")
    priority_range: NumericRange = Field(alias="priorityRange")
    # True when gravity on this driver is a risk rather than a benefit: every gravity source on it is listed as a
    # risk for its provider, and it raises no "missing gravity" risk for the other providers
    # (src/engine/provider_scorer.py).
    gravity_is_risk: bool = Field(alias="gravityIsRisk")


class DriversDocument(StrictConfigModel):
    """drivers.json: exactly the five fixed drivers, all on one priority scale."""

    drivers: list[Driver] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_ids(self) -> DriversDocument:
        """Require every driver id to be unique."""
        _require_unique([item.id for item in self.drivers], "driver")
        return self

    @model_validator(mode="after")
    def one_priority_range(self) -> DriversDocument:
        """Require one priority scale for every driver, with min >= 1 and max > min.

        A driver's weight in the overall readiness divides its priority by this scale's max.
        """
        ranges = {(item.priority_range.min, item.priority_range.max) for item in self.drivers}
        if len(ranges) != 1:
            raise ValueError("every driver must have the same priorityRange")
        low, high = next(iter(ranges))
        if low < 1 or high <= low:
            raise ValueError(f"priorityRange must have min >= 1 and max > min (got {low} to {high})")
        return self

    @model_validator(mode="after")
    def the_five_fixed_drivers(self) -> DriversDocument:
        """Require exactly the five drivers in ``FIXED_DRIVER_IDS``.

        The driver priorities and the scenario files carry one priority per driver id, so a driver's name,
        description, weights, priority range and gravityIsRisk can be configured, but adding or removing a driver
        needs a change to ``FIXED_DRIVER_IDS`` and to the scenario files.
        """
        ids = sorted(item.id for item in self.drivers)
        if ids != list(FIXED_DRIVER_IDS):
            raise ValueError(f"drivers must be exactly {', '.join(FIXED_DRIVER_IDS)} (got {', '.join(ids)})")
        return self


class Factor(StrictConfigModel):
    """One factor in factors.json."""

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    # The label tiles, diagrams and tables show (the frontend falls back to name when absent).
    short_label: str | None = Field(default=None, alias="shortLabel", min_length=1)
    type: str = Field(min_length=1)
    # How the factor stage judges this factor's candidate answers (data/knowledge/factors/<id>.md explains it):
    # cross_provider_balance: an imbalance between the target providers holds the factor back (all targets are
    # compared); workload_coupling: the workload's own coupling facts hold it back.
    assessment_type: Literal["cross_provider_balance", "workload_coupling"] = Field(alias="assessmentType")
    description: str
    positive_impact_description: str = Field(alias="positiveImpactDescription")
    negative_impact_description: str = Field(alias="negativeImpactDescription")
    tier_bands: TierBands = Field(alias="tierBands")

    @model_validator(mode="after")
    def tier_bands_within_scale(self) -> Factor:
        """Require tierBands.Large.max to be at most ``GRAVITY_SCALE_MAX``, the top of the 1 to 10 factor scale."""
        if self.tier_bands.Large.max > GRAVITY_SCALE_MAX:
            raise ValueError(
                f"factor {self.id} tierBands.Large.max ({self.tier_bands.Large.max}) must be at most "
                f"{GRAVITY_SCALE_MAX}"
            )
        return self


class FactorsDocument(StrictConfigModel):
    """factors.json: the factors, with unique ids."""

    factors: list[Factor] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_ids(self) -> FactorsDocument:
        """Require every factor id to be unique."""
        _require_unique([item.id for item in self.factors], "factor")
        return self


class ProviderGravity(StrictConfigModel):
    """A question's ``providerGravity`` block: whether it names a provider, and the drivers it affects."""

    extracts_provider: bool
    affected_drivers: dict[str, str]  # driver id -> the rationale for the gravity (required text)
    inverted: bool = False

    @model_validator(mode="after")
    def every_driver_has_a_rationale(self) -> ProviderGravity:
        """Require non-blank rationale text for every affected driver (Results shows it as the source's explanation)."""
        blank = sorted(driver for driver, rationale in self.affected_drivers.items() if not rationale.strip())
        if blank:
            raise ValueError(f"providerGravity.affected_drivers has no rationale for {', '.join(blank)}")
        return self


class AnswerImpact(StrictConfigModel):
    """What one answer does to one factor's score: increase, decrease or leave it (neutral)."""

    impact: Literal["increase", "decrease", "neutral"]
    rationale: str | None = Field(default=None, min_length=1)


class FactorImpact(StrictConfigModel):
    """A question's link to one factor: the impact of each answer (both yes and no are required)."""

    yes: AnswerImpact
    no: AnswerImpact

    @model_validator(mode="after")
    def validate_no_has_a_size(self) -> FactorImpact:
        """Require a No answer not to decrease a factor."""
        # A "No" is never sized by the AI; one that increases the factor takes the factor's tier maximum.
        # A "No" that decreases it has no size source, so every analysis answering No would fail with the
        # no_magnitude error. The configuration therefore refuses it.
        if self.no.impact == "decrease":
            raise ValueError("a No answer cannot decrease a factor: set it to increase or neutral")
        return self


class Question(StrictConfigModel):
    """One question in questions.json."""

    id: str = Field(min_length=1)
    text: str = Field(min_length=1)
    category: Literal["workload_context", "decision_point"]
    response_type: Literal["yes_no", "multiple_choice", "scale", "text"] = Field(alias="responseType")
    affected_factors: dict[str, FactorImpact] = Field(alias="affectedFactors")
    context: str
    examples: list[str]
    short_label: str = Field(alias="shortLabel")
    provider_gravity: ProviderGravity | None = Field(default=None, alias="providerGravity")
    influences_migration_complexity: bool = Field(default=False, alias="influencesMigrationComplexity")


class QuestionsDocument(StrictConfigModel):
    """questions.json: workload context questions and decision point questions grouped by category."""

    workload_context_questions: list[Question] = Field(alias="workloadContextQuestions")
    decision_point_questions: dict[str, list[Question]] = Field(alias="decisionPointQuestions")

    @model_validator(mode="after")
    def validate_questions(self) -> QuestionsDocument:
        """Check the decision point categories, each question's category field, and that ids are unique."""
        questions = list(self.workload_context_questions)
        for category, items in self.decision_point_questions.items():
            if category not in {"gravity", "differentiation", "commercial", "organizational"}:
                raise ValueError(f"unknown decision point category: {category}")
            questions.extend(items)
        # A question's type is the list it sits in; its category field must say the same (the engine reads it).
        for item in self.workload_context_questions:
            if item.category != "workload_context":
                raise ValueError(f"{item.id} is a workload context question: category must be workload_context")
        for items in self.decision_point_questions.values():
            for item in items:
                if item.category != "decision_point":
                    raise ValueError(f"{item.id} is a decision point question: category must be decision_point")
        _require_unique([item.id for item in questions], "question")
        return self


class TierBands(StrictConfigModel):
    """Three bands (Large, Medium, Small) that cover 1 to Large.max with no gaps or overlaps."""

    Large: NumericRange  # noqa: N815
    Medium: NumericRange  # noqa: N815
    Small: NumericRange  # noqa: N815

    @model_validator(mode="after")
    def contiguous_coverage(self) -> TierBands:
        """Require Small to start at 1 and each band to start one above the previous band's max."""
        if self.Small.min != 1:
            raise ValueError("Small.min must be 1")
        if self.Medium.min != self.Small.max + 1:
            raise ValueError("Medium.min must be Small.max + 1")
        if self.Large.min != self.Medium.max + 1:
            raise ValueError("Large.min must be Medium.max + 1")
        return self


class Requirement(StrictConfigModel):
    """One requirement in requirements.json."""

    id: str = Field(min_length=1)
    text: str = Field(min_length=1)
    category: str = Field(min_length=1)
    affected_drivers: list[str] = Field(alias="affectedDrivers", min_length=1)
    difficulty_level: int = Field(alias="difficultyLevel", ge=1, le=10)
    # Required: the requirement analysis (src/engine/ai_requirement_analyzer.py) sizes every link inside these
    # bands.
    tier_bands: TierBands = Field(alias="tierBands")
    justification: str
    examples: list[str]
    # Descriptive: how the requirement would be verified. Not read by code.
    verification_method: str = Field(alias="verificationMethod")
    activation_criteria: str = Field(default="", alias="activationCriteria")

    @model_validator(mode="after")
    def tier_bands_match_difficulty(self) -> Requirement:
        """Require tierBands.Large.max to equal difficultyLevel."""
        if self.tier_bands.Large.max != self.difficulty_level:
            raise ValueError(
                f"tierBands.Large.max ({self.tier_bands.Large.max}) "
                f"must equal difficultyLevel ({self.difficulty_level})"
            )
        return self


class RequirementsDocument(StrictConfigModel):
    """requirements.json: the requirements, with unique ids."""

    requirements: list[Requirement] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_ids(self) -> RequirementsDocument:
        """Require every requirement id to be unique."""
        _require_unique([item.id for item in self.requirements], "requirement")
        return self


class GravityConfig(StrictConfigModel):
    """model_config.json ``gravity``: the gravity scale, its tier bands and the firm-lead threshold."""

    scale: float = Field(gt=0)
    tier_bands: TierBands
    firm_lead_threshold: float = Field(gt=0, le=1)
    firm_lead_threshold_rationale: str = Field(alias="_firm_lead_threshold_rationale")
    rationale: str = Field(alias="_rationale")

    @model_validator(mode="after")
    def tier_bands_within_scale(self) -> GravityConfig:
        """Require tier_bands.Large.max to be at most ``GRAVITY_SCALE_MAX`` (the 1 to 10 scale)."""
        if self.tier_bands.Large.max > GRAVITY_SCALE_MAX:
            raise ValueError(
                f"gravity.tier_bands.Large.max ({self.tier_bands.Large.max}) must be at most " f"{GRAVITY_SCALE_MAX}"
            )
        return self


class MigrationBands(StrictConfigModel):
    """Migration complexity band thresholds (0 to 100); ``low`` must be below ``medium``."""

    low: float = Field(ge=0, le=100)
    medium: float = Field(ge=0, le=100)

    @model_validator(mode="after")
    def validate_order(self) -> MigrationBands:
        """Require the low band's top to be below the medium band's top."""
        if self.low >= self.medium:
            raise ValueError("low migration band must be below medium")
        return self


class MigrationComplexityConfig(StrictConfigModel):
    """model_config.json ``migration_complexity``: the two weights (they must sum to 1) and the bands."""

    portability_weight: float = Field(ge=0, le=1)
    gravity_weight: float = Field(ge=0, le=1)
    bands: MigrationBands
    rationale: str = Field(alias="_rationale")

    @model_validator(mode="after")
    def validate_weights(self) -> MigrationComplexityConfig:
        """Require the portability and gravity weights to sum to 1."""
        if abs((self.portability_weight + self.gravity_weight) - 1.0) > 1e-9:
            raise ValueError("migration complexity weights must sum to 1")
        return self


class DriverAssessmentConfig(StrictConfigModel):
    """model_config.json ``driver_assessment``: the constants of the driver score formula, each with a rationale."""

    difficulty_divisor: float = Field(gt=0)
    difficulty_divisor_rationale: str = Field(alias="_difficulty_divisor_rationale")
    priority_exponent: float = Field(gt=0)
    priority_exponent_rationale: str = Field(alias="_priority_exponent_rationale")
    compounding_difficulty_k: float = Field(default=0.0, ge=0, le=1)
    compounding_difficulty_k_rationale: str = Field(default="", alias="_compounding_difficulty_k_rationale")


class ReadinessBand(StrictConfigModel):
    """One Workload Readiness band: the lowest score in it, its name and its display status."""

    min: float = Field(ge=0, le=100)
    category: str = Field(min_length=1)
    status: Literal["success", "warning", "error"]


class ReadinessConfig(StrictConfigModel):
    """model_config.json ``readiness``: the Workload Readiness bands, the one source of band thresholds and names."""

    rationale: str = Field(alias="_rationale")
    bands: list[ReadinessBand] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_bands(self) -> ReadinessConfig:
        """Require bands in descending order of ``min``, the last starting at 0, with unique names."""
        mins = [band.min for band in self.bands]
        if any(a <= b for a, b in zip(mins, mins[1:], strict=False)):
            raise ValueError("readiness bands must be listed from the highest min down, with no duplicates")
        if mins[-1] != 0:
            raise ValueError("the last readiness band must start at 0 so every score has a band")
        names = [band.category for band in self.bands]
        if len(set(names)) != len(names):
            raise ValueError("readiness band categories must be unique")
        return self


class ModelConfigDocument(StrictConfigModel):
    """model_config.json: the scoring constants."""

    description_text: str = Field(alias="_description")
    gravity: GravityConfig
    migration_complexity: MigrationComplexityConfig
    driver_assessment: DriverAssessmentConfig
    readiness: ReadinessConfig


class SynergyCondition(StrictConfigModel):
    """One condition of a synergy: a factor's score compared with a threshold."""

    factor_id: str = Field(alias="factorId")
    factor_name: str = Field(alias="factorName")
    threshold: float
    operator: Literal[">", ">=", "<", "<=", "=="]


class Synergy(StrictConfigModel):
    """One synergy in synergies.json: a bonus applied to its drivers when all its conditions hold."""

    id: str
    name: str
    description: str
    conditions: list[SynergyCondition] = Field(min_length=1)
    bonus: float
    # A synergy applies to the drivers it names: at least one.
    affected_drivers: list[str] = Field(alias="affectedDrivers", min_length=1)
    rationale: str


class SynergiesDocument(StrictConfigModel):
    """synergies.json: the synergies, with unique ids (the list may be empty)."""

    synergies: list[Synergy]

    @model_validator(mode="after")
    def unique_ids(self) -> SynergiesDocument:
        """Require every synergy id to be unique."""
        _require_unique([item.id for item in self.synergies], "synergy")
        return self


class ProviderEntry(StrictConfigModel):
    """One provider in providers.json and the Workload Context lists it appears in.

    ``isCurrent`` puts it in the current-provider list and ``isTarget`` in the target list. The flags only shape
    those two lists: no route checks a workload's providers against them.
    """

    id: str = Field(min_length=1, max_length=64, pattern=r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
    name: str = Field(min_length=1, max_length=80)
    is_current: bool = Field(alias="isCurrent")
    is_target: bool = Field(alias="isTarget")


class ProvidersDocument(StrictConfigModel):
    """providers.json: the cloud providers a user can choose from in an assessment, with unique ids."""

    providers: list[ProviderEntry] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_ids(self) -> ProvidersDocument:
        """Require every provider id to be unique."""
        _require_unique([item.id for item in self.providers], "provider")
        return self


DOCUMENT_MODELS: dict[str, type[BaseModel]] = {
    "drivers.json": DriversDocument,
    "factors.json": FactorsDocument,
    "questions.json": QuestionsDocument,
    "requirements.json": RequirementsDocument,
    "model_config.json": ModelConfigDocument,
    "synergies.json": SynergiesDocument,
}


def _require_unique(values: list[str], label: str) -> None:
    """Raise ValueError listing the ids in ``values`` that appear more than once."""
    duplicates = sorted({value for value in values if values.count(value) > 1})
    if duplicates:
        raise ValueError(f"duplicate {label} IDs: {', '.join(duplicates)}")


def validate_config_document(filename: str, data: Any) -> BaseModel:
    """Validate one config document against its model and return the parsed model.

    Raises:
        ConfigValidationError: The filename has no model, or the document is invalid.
    """
    model = DOCUMENT_MODELS.get(filename)
    if model is None:
        raise ConfigValidationError(f"unsupported config document: {filename}")
    try:
        return model.model_validate(data)
    except ValueError as exc:
        raise ConfigValidationError(f"invalid {filename}") from exc


def validate_config_bundle(configs: Mapping[str, Any]) -> None:
    """Validate every document in ``DOCUMENT_MODELS`` and the ids they reference in each other.

    Checked references: driver factorWeights, question affectedFactors and providerGravity drivers,
    requirement affectedDrivers and synergy condition factors. Synergy affectedDrivers are not checked.

    Raises:
        ConfigValidationError: A document is missing or invalid, or a reference names an unknown id.
    """
    missing = sorted(set(DOCUMENT_MODELS) - set(configs))
    if missing:
        raise ConfigValidationError(f"missing config documents: {', '.join(missing)}")

    parsed = {name: validate_config_document(name, configs[name]) for name in DOCUMENT_MODELS}
    drivers_doc = parsed["drivers.json"]
    factors_doc = parsed["factors.json"]
    questions_doc = parsed["questions.json"]
    requirements_doc = parsed["requirements.json"]
    synergies_doc = parsed["synergies.json"]

    driver_ids = {item.id for item in drivers_doc.drivers}
    factor_ids = {item.id for item in factors_doc.factors}
    all_questions = list(questions_doc.workload_context_questions)
    for items in questions_doc.decision_point_questions.values():
        all_questions.extend(items)

    for driver in drivers_doc.drivers:
        _require_refs(driver.factor_weights, factor_ids, f"driver {driver.id} factorWeights")

    for question in all_questions:
        _require_refs(question.affected_factors, factor_ids, f"question {question.id} affectedFactors")
        if question.provider_gravity:
            _require_refs(
                question.provider_gravity.affected_drivers,
                driver_ids,
                f"question {question.id} providerGravity.affected_drivers",
            )
    for requirement in requirements_doc.requirements:
        _require_refs(requirement.affected_drivers, driver_ids, f"requirement {requirement.id} affectedDrivers")
    for synergy in synergies_doc.synergies:
        _require_refs(
            [condition.factor_id for condition in synergy.conditions],
            factor_ids,
            f"synergy {synergy.id} conditions",
        )


def _require_refs(values: Any, valid: set[str], label: str) -> None:
    """Raise ConfigValidationError when the ids in ``values`` (a mapping's keys, or a list) are not all in ``valid``."""
    refs = set(values.keys() if isinstance(values, Mapping) else values)
    invalid = sorted(refs - valid)
    if invalid:
        raise ConfigValidationError(f"{label} references unknown IDs: {', '.join(invalid)}")
