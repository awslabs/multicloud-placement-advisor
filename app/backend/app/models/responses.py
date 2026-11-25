"""Pydantic response models for the Multicloud Placement Advisor API.

The routes use these as their ``response_model``. Successful /api/ responses are then wrapped in ``{data, meta}``
by app/middleware/envelope.py.
"""

from typing import Any, Literal

from pydantic import BaseModel, Field

# ── Health ──────────────────────────────────────────────────────────────────


class HealthResponse(BaseModel):
    """Response for ``GET /`` and ``GET /api/v1/health``."""

    name: str | None = None
    version: str | None = None
    status: str
    timestamp: str | None = None


# ── Analysis ────────────────────────────────────────────────────────────────


class AnalysisSubmitResponse(BaseModel):
    """Response for ``POST /api/v1/analyses`` when the analysis runs as an asynchronous job (status 202)."""

    job_id: str
    status: str


class AnalysisPollResponse(BaseModel):
    """Response for ``GET /api/v1/analyses/{job_id}``."""

    status: str
    result: dict[str, Any] | None = None
    detail: str | None = None
    stage: str | None = None  # pending: the stage the worker last reported
    deadline_in_s: int | None = None  # pending: seconds until the server fails the job
    failure: dict[str, Any] | None = None  # error from an AI failure: {kind, summary, causes[]}


class AnalysisResponse(BaseModel):
    """An analysis result, at one of two stages.

    - ``stage="review"`` (POST /api/v1/analyses): only what Review & Adjust needs: the AI's factor
      contributions, all requirements with their linked question scores, and the per-question,
      per-provider gravity (``review_gravity``). Nothing is calculated beyond that, so the driver,
      readiness and provider sections are empty.
    - ``stage="accepted"`` (POST /api/v1/recompute, on Accept and continue): the full calculation from the
      reviewed result.
    """

    stage: Literal["review", "accepted"]
    overall_score: float | None = None
    interpretation: str = ""
    category: str = "multicloud"
    driver_assessments: dict[str, Any] = Field(default_factory=dict)
    factor_assessments: dict[str, Any] = Field(default_factory=dict)
    provider_gravity: dict[str, Any] = Field(default_factory=dict)
    # {provider: {driver_id: {score, sources: [...]}}} for each target platform (review stage only)
    review_gravity: dict[str, Any] = Field(default_factory=dict)
    # Per-question, factor-weight and driver detail for the results views.
    question_impacts: dict[str, Any] = Field(default_factory=dict)
    factor_driver_weights: dict[str, Any] = Field(default_factory=dict)
    driver_details: dict[str, Any] = Field(default_factory=dict)
    driver_priorities: dict[str, int] = Field(default_factory=dict)
    requirement_assessments: list[dict[str, Any]] = Field(default_factory=list)
    ai_metadata: dict[str, Any] = Field(default_factory=dict)
    config_provenance: dict[str, Any] = Field(default_factory=dict)
    # {band: {min, category, status}, bands: [...]} from model_config readiness
    readiness: dict[str, Any] = Field(default_factory=dict)
    # The configuration documents the result was produced with, keyed by name without ".json".
    model_configuration: dict[str, Any] = Field(default_factory=dict)
    # {analysis_at, bedrock_model_id, app_version}: recorded when the analysis ran (services/run_record.py)
    # and carried unchanged through Review & Adjust and Accept.
    run_record: dict[str, str] = Field(default_factory=dict)


# ── Validation ──────────────────────────────────────────────────────────────


class AIFollowUpResponse(BaseModel):
    """Response for answer validation (Pass 1) and follow-up generation (Pass 2)."""

    is_complete: bool
    needs_clarification: bool
    follow_up_questions: list[str] = Field(default_factory=list)
    knowledge_attributions: list[dict[str, Any]] = Field(default_factory=list)
    enriched_notes: str | None = None
    ai_metadata: dict[str, Any] = Field(default_factory=dict)
    config_provenance: dict[str, Any] = Field(default_factory=dict)


# ── Chat ────────────────────────────────────────────────────────────────────


class ChatResponse(BaseModel):
    """Response for ``POST /api/v1/chat-messages``."""

    response: str


# ── Config ──────────────────────────────────────────────────────────────────


class ConfigWriteResponse(BaseModel):
    """Response for the ``PUT /api/v1/config/*`` routes that save a config document."""

    status: Literal["saved"]
    config_provenance: dict[str, Any]
