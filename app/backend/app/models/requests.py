"""Pydantic request models and size limits for the Multicloud Placement Advisor API.

Every request body the routes accept is one of these models; ``StrictRequestModel`` refuses unknown fields and
type coercion. Provider names are normalised here (``aws``, ``azure``, ``gcp`` aliases, otherwise a slug), and the
size constants bound what each route accepts. Checks that need the configuration (question ids, answer shapes,
driver ids, priority range) happen in analysis_service.

Driver priorities are a map keyed by driver id. A driver's name, description, weights, priority range and
gravityIsRisk are configured (data/drivers.json); adding or removing a driver needs a code change
(FIXED_DRIVER_IDS in app/backend/app/config_validation.py) and the scenario files, which carry one priority per
driver id.

"Pass 1" and "Pass 2" here are the two steps of the answer check: Pass 1 judges whether an answer is sufficient
and its tier, Pass 2 writes follow-up questions for an insufficient answer (services/validation_service.py).
"""

import json
import re
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel, StringConstraints, field_validator, model_validator

from src.engine.gravity_extractor import SCALE_MAX as GRAVITY_SCALE_MAX

# ── Constants used by request validators ────────────────────────────────────

_TARGET_ALIASES = {
    "aws": "aws",
    "amazon": "aws",
    "amazon web services": "aws",
    "azure": "azure",
    "microsoft": "azure",
    "microsoft azure": "azure",
    "gcp": "gcp",
    "google": "gcp",
    "google cloud": "gcp",
    "google cloud platform": "gcp",
}
_CURRENT_PROVIDER_ALIASES = {
    **_TARGET_ALIASES,
    "on-prem": "on-premises",
    "on premises": "on-premises",
    "on-premises": "on-premises",
    "none": "none",
}
_TARGET_PROVIDER_ID_PATTERN = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")

MAX_TARGET_PROVIDERS = 10
MAX_TARGET_PROVIDER_NAME_LENGTH = 80
MAX_QUESTION_RESPONSES = 100
PER_ANSWER_MAX_CHARS = 2000
# The largest serialized question_responses an analysis accepts: compact JSON, counted in UTF-8 bytes
# (analysis_service._validate_analysis_request). It admits responses that carry their Pass 1 evidence
# (severity_tier, supporting_finding_id and supporting_evidence, up to 5,000 characters each).
TOTAL_ANSWER_MAX_CHARS = 750_000
# The largest analysis result a job may produce. Results are stored in S3, but are delivered in the poll
# response, which is a synchronous Lambda response (6 MB limit, including the response envelope). 5 MB leaves
# room for the envelope; the worker refuses a larger result with a clear error rather than storing one the
# browser could never fetch (job_service._serialize_analysis_result).
MAX_DELIVERABLE_RESULT_BYTES = 5_000_000
# The largest chat analysis_context (compact JSON, UTF-8 bytes). The chat request is not stored, so the limits
# on this path are the API Gateway HTTP API payload (10 MB) and Lambda's synchronous payload (6 MB). 1 MB is a
# defensive bound below both; the context is an accepted result, which carries the configuration snapshot the
# chat uses to explain methods.
MAX_CHAT_CONTEXT_BYTES = 1_000_000
MAX_CHAT_HISTORY_MESSAGES = 20
MAX_CHAT_MESSAGE_CHARS = 2000


def _normalize_target_provider(value: str) -> str:
    """Return the provider id for a typed or selected provider name.

    A known alias (for example "Amazon Web Services") maps to its id (``aws``); any other name becomes a
    lower-case slug of letters, digits and hyphens. Raises ValueError for an empty, too long or unusable name.
    """
    raw = " ".join(value.strip().lower().split())
    if not raw:
        raise ValueError("target platform names must not be empty")
    if len(value.strip()) > MAX_TARGET_PROVIDER_NAME_LENGTH:
        raise ValueError(f"target platform names must be {MAX_TARGET_PROVIDER_NAME_LENGTH} characters or fewer")
    alias_key = re.sub(r"[^a-z0-9]+", " ", raw).strip()
    provider = _TARGET_ALIASES.get(raw) or _TARGET_ALIASES.get(alias_key)
    if provider is None:
        provider = re.sub(r"[^a-z0-9]+", "-", raw).strip("-")
        provider = re.sub(r"-+", "-", provider)
    if not provider or not _TARGET_PROVIDER_ID_PATTERN.fullmatch(provider):
        raise ValueError("target platform names must contain letters or numbers")
    return provider


# ── Base model ──────────────────────────────────────────────────────────────


class StrictRequestModel(BaseModel):
    """Base model for request bodies: unknown fields are refused and types are not coerced."""

    model_config = ConfigDict(extra="forbid", strict=True)


# ── Request models ──────────────────────────────────────────────────────────


class WorkloadInfoRequest(StrictRequestModel):
    """The workload the user describes on Workload Context, with its current provider and target providers."""

    name: str = Field(min_length=1, max_length=500)
    description: str = Field(max_length=10000)
    current_provider: str | None = None
    target_platforms: list[str] = Field(min_length=2, max_length=MAX_TARGET_PROVIDERS)
    business_objectives: str | None = Field(default=None, max_length=10000)
    operating_model: Literal["primary_secondary", "distributed", "single"] = "distributed"
    services: list[str] = Field(default_factory=list)
    data_volume: str | None = Field(default=None, max_length=1000)
    regions: list[str] = Field(default_factory=list)
    # Display names of the providers the user selected on Workload Context, one for each target and the current
    # provider: the configured name of a listed provider, or the name typed for an "Other" one. Display only:
    # no score reads them. Every screen, text and the PDF names a provider from here.
    provider_labels: dict[str, str]

    @field_validator("target_platforms", mode="before")
    @classmethod
    def normalize_targets(cls, value: Any) -> list[str]:
        """Normalise each target to a provider id and drop duplicates; at least two distinct targets remain."""
        if not isinstance(value, list) or not value:
            raise ValueError("target_platforms must contain at least two distinct providers")
        if len(value) > MAX_TARGET_PROVIDERS:
            raise ValueError(f"target_platforms supports at most {MAX_TARGET_PROVIDERS} providers")
        normalized: list[str] = []
        for item in value:
            if not isinstance(item, str):
                raise ValueError("target_platforms entries must be strings")
            provider = _normalize_target_provider(item)
            if provider not in normalized:
                normalized.append(provider)
        if len(normalized) < 2:
            raise ValueError("target_platforms must contain at least two distinct providers " "after normalization")
        return normalized

    @field_validator("current_provider", mode="before")
    @classmethod
    def normalize_current_provider(cls, value: Any) -> str | None:
        """Normalise the current provider; empty means none given, and "on-prem" and "none" have their own ids."""
        if value is None or value == "":
            return None
        if not isinstance(value, str):
            raise ValueError("current_provider must be a string")
        # Any provider the user selected or typed, normalised like a target ("none" = not deployed).
        provider = _CURRENT_PROVIDER_ALIASES.get(" ".join(value.strip().lower().split()))
        return provider or _normalize_target_provider(value)

    @model_validator(mode="after")
    def validate_provider_labels(self) -> "WorkloadInfoRequest":
        """Require one label for each target and the current provider, and no other, each 1 to 80 characters."""
        selected = set(self.target_platforms) | ({self.current_provider} if self.current_provider else set())
        unknown = sorted(set(self.provider_labels) - selected)
        if unknown:
            raise ValueError(f"provider_labels names providers that are not in this workload: {', '.join(unknown)}")
        missing = sorted(selected - set(self.provider_labels))
        if missing:
            raise ValueError(f"provider_labels has no name for: {', '.join(missing)}")
        for provider, label in self.provider_labels.items():
            if not label.strip() or len(label.strip()) > MAX_TARGET_PROVIDER_NAME_LENGTH:
                raise ValueError(
                    f"provider_labels.{provider} must be 1 to {MAX_TARGET_PROVIDER_NAME_LENGTH} characters"
                )
        return self


def _check_answer_text(question_id: str, provider_answers: dict[str, str] | None, workload_answer: str | None) -> None:
    """Refuse an answer whose text is in both ``provider_answers`` and ``workload_answer``.

    A decision question's text is per provider (``provider_answers``); a workload question's is one text
    (``workload_answer``). Which one a question takes comes from its type in the configuration, and is checked
    by src/engine/answers.py ``answer_shape_error`` when analysis_service validates the request.
    """
    if provider_answers is not None and workload_answer is not None:
        raise ValueError(f"{question_id}: an answer's text goes in provider_answers or workload_answer, not both")


class AnswerTextRequest(StrictRequestModel):
    """The text the answer check judges: per provider (decision question) or one text (workload question)."""

    question_id: str = Field(min_length=1, max_length=100)
    priorities: dict[str, int] | None = None
    workload_info: str | None = None  # JSON string with currentProvider and targetPlatforms
    # Per-provider answer ({provider_id: text}), so Pass 1 and Pass 2 judge each provider on its own facts.
    provider_answers: dict[str, str] | None = Field(default=None, max_length=MAX_TARGET_PROVIDERS + 4)
    workload_answer: str | None = Field(default=None, max_length=PER_ANSWER_MAX_CHARS)

    @field_validator("provider_answers")
    @classmethod
    def check_provider_answers(cls, value: dict[str, str] | None) -> dict[str, str] | None:
        """Check the provider ids and the length of each provider's text."""
        return _validate_provider_answers(value)

    @model_validator(mode="after")
    def check_text_object(self) -> "AnswerTextRequest":
        """Require the answer's text in exactly one of ``provider_answers`` and ``workload_answer``."""
        _check_answer_text(self.question_id, self.provider_answers, self.workload_answer)
        if not (self.provider_answers or (self.workload_answer or "").strip()):
            raise ValueError(f"{self.question_id}: the answer check needs the answer's text")
        return self


class AIFollowUpRequest(AnswerTextRequest):
    """Pass 1 request (POST /api/v1/answer-validations): is the answer sufficient, and what is its tier."""


MAX_PROVIDER_ID_LENGTH = 64
PROVIDER_SCORE_MIN = 0
PROVIDER_SCORE_MAX = GRAVITY_SCALE_MAX  # outer bound; recompute clamps to the configured Large max


class ProviderTierRequest(StrictRequestModel):
    """The answer check's judgement of one provider's entry in a gravity answer."""

    provider: str = Field(min_length=1, max_length=MAX_PROVIDER_ID_LENGTH)
    severity_tier: Literal["Large", "Medium", "Small", "None"] | None = None
    is_sufficient: bool | None = None
    rationale: str = Field(default="", max_length=2000)


def _validate_provider_answers(value: dict[str, str] | None) -> dict[str, str] | None:
    """Require provider keys of at most MAX_PROVIDER_ID_LENGTH characters and texts within PER_ANSWER_MAX_CHARS."""
    if value is None:
        return value
    for provider, text in value.items():
        if not provider or len(provider) > MAX_PROVIDER_ID_LENGTH:
            raise ValueError("provider_answers keys must be provider ids")
        if len(text) > PER_ANSWER_MAX_CHARS:
            raise ValueError(f"provider answer must contain at most {PER_ANSWER_MAX_CHARS} characters")
    return value


class QuestionResponseRequest(StrictRequestModel):
    """One answered question: the definitive Yes/No and, for a Yes, its text in the named object."""

    question_id: str = Field(min_length=1, max_length=100)
    answer: bool
    confidence: Literal["high", "medium", "low"] = "high"
    workload_answer: str | None = Field(default=None, max_length=PER_ANSWER_MAX_CHARS)
    severity_tier: str | None = Field(default=None, max_length=20)
    supporting_finding_id: str | None = Field(default=None, max_length=50)
    supporting_evidence: str | None = Field(default=None, max_length=5000)
    # The per-provider answer and the answer check's judgement of each provider.
    # Gravity links come from the provider_answers keys.
    provider_answers: dict[str, str] | None = Field(default=None, max_length=MAX_TARGET_PROVIDERS + 4)
    provider_tiers: list[ProviderTierRequest] | None = Field(default=None, max_length=MAX_TARGET_PROVIDERS + 4)

    @field_validator("provider_answers")
    @classmethod
    def check_provider_answers(cls, value: dict[str, str] | None) -> dict[str, str] | None:
        """Check the provider ids and the length of each provider's text."""
        return _validate_provider_answers(value)

    @model_validator(mode="after")
    def check_answer_text(self) -> "QuestionResponseRequest":
        """Require the text in at most one object, and no text on a No answer."""
        _check_answer_text(self.question_id, self.provider_answers, self.workload_answer)
        if not self.answer and (self.provider_answers or self.workload_answer):
            raise ValueError(f"{self.question_id}: a No answer carries no text")
        return self


# Outer bounds only: the analysis and recompute check each priority against the configured
# drivers[].priorityRange (src/engine/priority_scale.py) and the ids against the configured drivers.
PRIORITY_OUTER_MIN, PRIORITY_OUTER_MAX = 1, 10
MAX_DRIVER_PRIORITIES = 20
DRIVER_ID_PATTERN = r"^[A-Za-z0-9_-]{1,20}$"

DriverId = Annotated[str, StringConstraints(pattern=DRIVER_ID_PATTERN)]
DriverPriority = Annotated[int, Field(ge=PRIORITY_OUTER_MIN, le=PRIORITY_OUTER_MAX)]


class DriverPrioritiesRequest(RootModel[dict[DriverId, DriverPriority]]):
    """The user's priority for each driver: a map of driver id to a whole number (no coercion).

    The ids must be exactly the configured drivers (analysis_service._validate_analysis_request checks them).
    """

    model_config = ConfigDict(strict=True)
    root: dict[DriverId, DriverPriority] = Field(min_length=1, max_length=MAX_DRIVER_PRIORITIES)


class AnalysisRequest(StrictRequestModel):
    """Body of POST /api/v1/analyses: the workload, the answered questions and the driver priorities."""

    workload_context: WorkloadInfoRequest
    question_responses: list[QuestionResponseRequest] = Field(max_length=MAX_QUESTION_RESPONSES)
    driver_priorities: DriverPrioritiesRequest


class ChatHistoryMessage(StrictRequestModel):
    """One earlier message in the chat conversation."""

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=MAX_CHAT_MESSAGE_CHARS)


class ChatRequest(StrictRequestModel):
    """Body of POST /api/v1/chat-messages: a message about an analysis, the conversation so far and the analysis."""

    message: str = Field(min_length=1, max_length=MAX_CHAT_MESSAGE_CHARS)
    conversation_history: list[ChatHistoryMessage] = Field(
        default_factory=list,
        max_length=MAX_CHAT_HISTORY_MESSAGES,
    )
    analysis_context: dict[str, Any]

    @field_validator("analysis_context")
    @classmethod
    def bound_serialized_analysis_context(cls, value: dict[str, Any]) -> dict[str, Any]:
        """Require analysis_context to be valid JSON of at most MAX_CHAT_CONTEXT_BYTES."""
        try:
            serialized = json.dumps(
                value,
                allow_nan=False,
                default=str,
                separators=(",", ":"),
            )
        except (TypeError, ValueError) as exc:
            raise ValueError("analysis_context must be valid JSON") from exc
        if len(serialized.encode("utf-8")) > MAX_CHAT_CONTEXT_BYTES:
            raise ValueError(f"analysis_context exceeds the chat context limit ({MAX_CHAT_CONTEXT_BYTES} bytes)")
        return value


class FollowUpRequest(AnswerTextRequest):
    """Pass 2 request (POST /api/v1/answer-validations/follow-ups): follow-up questions for an insufficient answer.

    One round covers every insufficient provider.
    """

    pass1_reasoning: str = Field(max_length=2000)


# ── Recompute (scores from the reviewed numbers, no AI) ─────────────────────

MAX_RECOMPUTE_CONTRIB = 2000
MAX_RECOMPUTE_REQS = 100


class FactorContributionOverride(StrictRequestModel):
    """One reviewed (question, factor) factor contribution.

    ``value`` is the chosen magnitude within the factor's tier band; ``tier`` is the band it sits in. These are
    the final numbers the user accepted on the Review & Adjust screen; recompute uses them directly, with no AI.
    """

    question_id: str = Field(min_length=1, max_length=100)
    factor_id: str = Field(min_length=1, max_length=20)
    tier: Literal["Large", "Medium", "Small"]
    value: int = Field(ge=0, le=10)
    # Why the impact exists: for source "user", the reason the user wrote in Review & Adjust; for "ai" and
    # "not_linked", the analysis's rationale carried through.
    rationale: str = Field(default="", max_length=5000)
    # Why the analysis linked this pair (its link decision), carried through unchanged for source "ai".
    link_rationale: str = Field(default="", max_length=5000)
    # "ai" for an analysis AI value carried through unchanged (so recompute, which makes no AI calls, keeps it);
    # "user" for a value the user changed; "not_linked" for a candidate the factor stage found no plausible
    # link for, carried through unchanged (impact 0).
    source: Literal["ai", "user", "not_linked"] = "user"


class RequirementLinkAssessment(StrictRequestModel):
    """Why the analysis linked, or did not link, one Yes answer to a requirement.

    ``decided_by`` names the step that made the decision (src/engine/requirement_critique.py).
    """

    linked: bool
    reason: str = Field(default="", max_length=5000)
    decided_by: Literal["link", "critique", "check"]


class RequirementAssessmentOverride(StrictRequestModel):
    """One reviewed requirement difficulty assessment (the final numbers)."""

    requirement_id: str = Field(min_length=1, max_length=50)
    applicable: bool = True
    # The reviewed difficulty as the UI shows it (0 when not activated). The calculation does not read it: it
    # derives the difficulty from informing_question_scores (src/engine/calculator.py).
    difficulty_level: int = Field(ge=0, le=10)
    difficulty_tier: Literal["Large", "Medium", "Small"] | None = None
    informing_questions: list[str] = Field(default_factory=list, max_length=MAX_QUESTION_RESPONSES)
    activated_drivers: dict[str, str] = Field(default_factory=dict)
    notes: str = Field(default="", max_length=5000)
    # Per linked question, the tier, score and rationale the user accepted, and which links are
    # unvalidated (ROC). Recompute carries them into its result so a later Review & Adjust seeds
    # from real values (src/engine/ai_requirement_analyzer.py writes the same maps).
    informing_question_tiers: dict[str, Literal["Large", "Medium", "Small"]] = Field(
        default_factory=dict, max_length=MAX_QUESTION_RESPONSES
    )
    informing_question_scores: dict[str, int] = Field(default_factory=dict, max_length=MAX_QUESTION_RESPONSES)
    informing_question_rationales: dict[str, str] = Field(default_factory=dict, max_length=MAX_QUESTION_RESPONSES)
    # The AI's evidence for each link it made: the user's words that activate the requirement and the
    # criterion they meet. Passed through Accept unchanged, also when the user changed the tier, score or
    # rationale (it stays the evidence for the AI's link); a link the user added has none.
    informing_question_quotes: dict[str, str] = Field(default_factory=dict, max_length=MAX_QUESTION_RESPONSES)
    informing_question_conditions: dict[str, str] = Field(default_factory=dict, max_length=MAX_QUESTION_RESPONSES)
    informing_question_unvalidated: list[str] = Field(default_factory=list, max_length=MAX_QUESTION_RESPONSES)
    # The analysis's judgement of each Yes answer for this requirement, linked or not, with its reason. Keys are
    # not limited to informing_questions: an answer the analysis did not link (or the user unlinked) keeps it.
    link_assessments: dict[str, RequirementLinkAssessment] = Field(
        default_factory=dict, max_length=MAX_QUESTION_RESPONSES
    )
    # "user" when the user changed this requirement in Review & Adjust; absent for an untouched AI-assessed
    # requirement. Carries that provenance into the result.
    source: Literal["user"] | None = None

    @model_validator(mode="after")
    def check_per_question_maps(self) -> "RequirementAssessmentOverride":
        """Require the per-question maps to name only linked questions, scores of 1 to 10 and bounded texts."""
        linked = set(self.informing_questions)
        for name in (
            "informing_question_tiers",
            "informing_question_scores",
            "informing_question_rationales",
            "informing_question_quotes",
            "informing_question_conditions",
        ):
            extra = set(getattr(self, name)) - linked
            if extra:
                raise ValueError(f"{self.requirement_id}: {name} has unlinked questions {sorted(extra)}")
        if any(not 1 <= score <= 10 for score in self.informing_question_scores.values()):
            raise ValueError(f"{self.requirement_id}: informing_question_scores must be 1-10")
        if any(len(text) > 5000 for text in self.informing_question_rationales.values()):
            raise ValueError(f"{self.requirement_id}: a rationale has more than 5000 characters")
        for name in ("informing_question_quotes", "informing_question_conditions"):
            if any(len(text) > 5000 for text in getattr(self, name).values()):
                raise ValueError(f"{self.requirement_id}: {name} has an entry over 5000 characters")
        return self


class GravityScoreOverride(StrictRequestModel):
    """A user-reviewed score for one (question, named provider) gravity link.

    Set in Review & Adjust; recompute uses it in place of the AI's score. A score of 0 removes the link. On a
    concentration-risk question the provider is the one the answer names; the score is sent to the other
    candidates.
    """

    question_id: str = Field(min_length=1, max_length=100)
    provider: str = Field(min_length=1, max_length=MAX_PROVIDER_ID_LENGTH)
    tier: Literal["Large", "Medium", "Small"] | None = None
    score: int = Field(ge=PROVIDER_SCORE_MIN, le=PROVIDER_SCORE_MAX)
    rationale: str = Field(default="", max_length=5000)
    # "ai" for the analysis AI score carried through unchanged; "user" for a change.
    source: Literal["ai", "user"] = "user"


class RunRecordRequest(StrictRequestModel):
    """The run record of the review-stage analysis, sent back on recompute (services/run_record.py)."""

    analysis_at: str = Field(max_length=40, pattern=r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    bedrock_model_id: str = Field(max_length=200)
    app_version: str = Field(max_length=80)


class RecomputeRequest(StrictRequestModel):
    """Body of POST /api/v1/recompute: the analysis request plus the user's final, reviewed numbers.

    Recompute runs the deterministic scoring over these numbers and makes no AI calls.
    """

    workload_context: WorkloadInfoRequest
    question_responses: list[QuestionResponseRequest] = Field(max_length=MAX_QUESTION_RESPONSES)
    driver_priorities: DriverPrioritiesRequest
    factor_contributions: list[FactorContributionOverride] = Field(
        default_factory=list, max_length=MAX_RECOMPUTE_CONTRIB
    )
    requirement_assessments: list[RequirementAssessmentOverride] = Field(
        default_factory=list, max_length=MAX_RECOMPUTE_REQS
    )
    gravity_scores: list[GravityScoreOverride] = Field(default_factory=list, max_length=MAX_RECOMPUTE_CONTRIB)
    run_record: RunRecordRequest


# ── Audit PDF (POST /api/v1/reports/audit-pdf) ───────────────────────────────

# The model configuration snapshot attached to a saved report; 2 MB bounds it with wide room.
MAX_MODEL_CONFIGURATION_BYTES = 2_000_000
# review_edits / question_completion / analysis_metadata: frontend provenance carried in the attached file.
MAX_REPORT_EXTRA_BYTES = 1_000_000


def _bounded_json(value: Any, limit: int, name: str) -> Any:
    """Return ``value`` unchanged when its compact JSON is at most ``limit`` bytes; raise ValueError otherwise."""
    try:
        size = len(json.dumps(value, allow_nan=False, separators=(",", ":")).encode("utf-8"))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be valid JSON") from exc
    if size > limit:
        raise ValueError(f"{name} exceeds its size limit ({limit} bytes)")
    return value


class AuditReportRequest(StrictRequestModel):
    """Body of POST /api/v1/reports/audit-pdf: the saved report (the object Results' "Download Full Report"
    writes) to print as the audit PDF.

    The scenario parts are validated with the analysis request's own models; ``analysis_results`` must be
    an accepted result. The whole report, as sent, is attached to the PDF as ``report.json``.
    """

    report_version: str = Field(max_length=20)
    exported_at: str | None = Field(default=None, max_length=40)
    workload_context: WorkloadInfoRequest
    question_responses: list[QuestionResponseRequest] = Field(max_length=MAX_QUESTION_RESPONSES)
    driver_priorities: DriverPrioritiesRequest
    analysis_results: dict[str, Any]
    model_configuration: dict[str, Any] | None = None
    analysis_metadata: dict[str, Any] | None = None
    review_edits: dict[str, Any] | None = None
    question_completion: dict[str, Any] | None = None

    @field_validator("analysis_results")
    @classmethod
    def bound_analysis_results(cls, value: dict[str, Any]) -> dict[str, Any]:
        """Require an accepted result (a missing ``stage`` counts as accepted) within the deliverable size."""
        if value.get("stage", "accepted") != "accepted":
            raise ValueError("analysis_results must be an accepted result (finish Review & Adjust first)")
        return _bounded_json(value, MAX_DELIVERABLE_RESULT_BYTES, "analysis_results")

    @field_validator("model_configuration")
    @classmethod
    def bound_model_configuration(cls, value: dict[str, Any] | None) -> dict[str, Any] | None:
        """Bound the attached model configuration to MAX_MODEL_CONFIGURATION_BYTES."""
        return value if value is None else _bounded_json(value, MAX_MODEL_CONFIGURATION_BYTES, "model_configuration")

    @field_validator("analysis_metadata", "review_edits", "question_completion")
    @classmethod
    def bound_provenance(cls, value: dict[str, Any] | None) -> dict[str, Any] | None:
        """Bound each frontend provenance field to MAX_REPORT_EXTRA_BYTES."""
        return value if value is None else _bounded_json(value, MAX_REPORT_EXTRA_BYTES, "report field")
