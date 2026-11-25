"""Configuration routes: read (GET) and save (PUT) the model configuration under /api/v1/config/.

The seven configuration documents (config_loader.CONFIG_FILES) are read from the configuration snapshot (the
deployed files with the administrators' overrides applied) and saved through ``config_loader.save_config``, which
validates the whole configuration and stores the difference from the deployed files. providers.json is read from
the deployed files on every request (``config_loader.read_providers``) and is not saved through the API. Every
route requires a caller (``security.require_caller``); every save and the prune and reset routes also pass
``security.require_config_write_access``. The severity-tiers route serves a question's Severity Test grid from its
knowledge file.
"""

import logging
import re
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel

from app.config_loader import (
    ConfigPersistenceError,
    get_config_snapshot,
    prune_overrides,
    read_providers,
    reset_overrides,
)
from app.config_validation import (
    ConfigValidationError,
    DriversDocument,
    FactorsDocument,
    ModelConfigDocument,
    QuestionsDocument,
    RequirementsDocument,
    SynergiesDocument,
)
from app.knowledge_loader import load_knowledge
from app.models.responses import ConfigWriteResponse
from app.questions import flatten_questions
from app.security import gateway_claims, require_caller, require_config_write_access

logger = logging.getLogger(__name__)

router = APIRouter(dependencies=[Depends(require_caller)])


_SEVERITY_ORDER = ("Large", "Medium", "Small")


def _parse_severity_tiers(markdown: str) -> list[dict[str, str]]:
    """Extract the three-tier severity grid from a question knowledge file.

    Reads the markdown table under the ``## Severity Test`` heading and returns one entry per tier with the
    second column as ``description`` (what the tier means for this question) and the third as ``resolves``
    (when an answer resolves this tier). Tiers come in Large, Medium, Small order. Returns an empty list when
    no tier row is found.
    """
    lines = markdown.split("\n")
    in_section = False
    rows: dict[str, dict[str, str]] = {}
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("## "):
            # Enter on the Severity Test heading; leave on the next ## heading.
            in_section = stripped.lower().startswith("## severity test")
            continue
        if not in_section or not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        tier = cells[0].strip("* ").strip()
        if tier not in _SEVERITY_ORDER:
            continue
        rows[tier] = {
            "means": cells[1] if len(cells) > 1 else "",
            "resolves": cells[2] if len(cells) > 2 else "",
        }
    return [
        {"tier": tier, "description": rows[tier]["means"], "resolves": rows[tier]["resolves"]}
        for tier in _SEVERITY_ORDER
        if tier in rows
    ]


def _get_config_document(filename: str) -> Any:
    """Return one configuration document from the configuration snapshot (503 when it cannot be read).

    The snapshot is the same source the engine and the save path use, so a GET after a save returns the saved
    value. Config saving has a single writer and the last write wins, so no ETag or concurrency token is sent.
    """
    try:
        return get_config_snapshot().configs[filename]
    except Exception as exc:
        logger.warning("config_read_failed file=%s", filename)
        raise HTTPException(status_code=503, detail="Configuration is unavailable") from exc


def _principal(request: Request) -> str:
    """Return who is saving, for an override's ``changed_by``: the Cognito username, else ``sub`` ("" locally)."""
    claims = gateway_claims(request)
    return str(claims.get("cognito:username") or claims.get("username") or claims.get("sub") or "")


def _save_config_document(filename: str, body: BaseModel, request: Request) -> dict[str, Any]:
    """Save one configuration document after the write-access check.

    Returns ``{"status": "saved", "config_provenance": ...}``. Raises 422 for an invalid document or
    cross-reference, 503 when no config bucket is configured and 500 when S3 refuses the save.
    """
    from app.config_loader import save_config  # noqa: PLC0415

    require_config_write_access(request)
    payload = body.model_dump(by_alias=True, exclude_unset=True)
    try:
        snapshot = save_config(filename, payload, changed_by=_principal(request))
        if not snapshot:
            raise HTTPException(status_code=503, detail="Config persistence is unavailable")
    except ConfigValidationError as exc:
        logger.warning("config_write_validation_failed file=%s", filename)
        raise HTTPException(
            status_code=422,
            detail="Invalid configuration document or cross-reference",
        ) from exc
    except ConfigPersistenceError as exc:
        raise HTTPException(status_code=500, detail="Failed to save config") from exc
    return {"status": "saved", "config_provenance": snapshot.provenance}


# ── GET routes ──────────────────────────────────────────────────────────────


@router.get("/api/v1/config/questions", response_model=None)
async def get_questions_config():
    """Return questions.json from the configuration snapshot."""
    return _get_config_document("questions.json")


@router.get("/api/v1/config/questions/{question_id}/severity-tiers", response_model=None)
async def get_question_severity_tiers(question_id: str):
    """Return the Large, Medium and Small severity grid for one question.

    Reads the question's knowledge file and returns the tier descriptions, so the UI can show the whole grid
    for the user to judge the AI's chosen tier against. Returns 400 for an unsafe id and 404 for an unknown
    question or a knowledge file without a grid.
    """
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", question_id):  # path-safe before it names a knowledge file
        raise HTTPException(status_code=400, detail="Invalid question id")
    if question_id not in {q["id"] for q in flatten_questions(get_config_snapshot().configs["questions.json"])}:
        raise HTTPException(status_code=404, detail="No such question")
    markdown = load_knowledge(question_id)
    if not markdown:
        raise HTTPException(status_code=404, detail="No knowledge for question")
    tiers = _parse_severity_tiers(markdown)
    if not tiers:
        raise HTTPException(status_code=404, detail="No severity grid for question")
    return {"question_id": question_id, "tiers": tiers}


@router.get("/api/v1/config/drivers", response_model=None)
async def get_drivers_config():
    """Return drivers.json from the configuration snapshot."""
    return _get_config_document("drivers.json")


@router.get("/api/v1/config/factors", response_model=None)
async def get_factors_config():
    """Return factors.json from the configuration snapshot."""
    return _get_config_document("factors.json")


@router.get("/api/v1/config/requirements", response_model=None)
async def get_requirements_config():
    """Return requirements.json from the configuration snapshot."""
    return _get_config_document("requirements.json")


@router.get("/api/v1/config/explanations", response_model=None)
async def get_explanations_config():
    """Return explanations.json (UI explanation texts) from the configuration snapshot."""
    return _get_config_document("explanations.json")


@router.get("/api/v1/config/synergies", response_model=None)
async def get_synergies_config():
    """Return synergies.json from the configuration snapshot."""
    return _get_config_document("synergies.json")


@router.put("/api/v1/config/synergies", response_model=ConfigWriteResponse)
async def put_synergies_config(body: SynergiesDocument, request: Request):
    """Save synergies.json (validated with the rest of the configuration)."""
    return _save_config_document("synergies.json", body, request)


@router.get("/api/v1/config/providers", response_model=None)
async def get_providers_config():
    """Return providers.json, read from the deployed files on every request (503 when it cannot be read)."""
    try:
        return read_providers()
    except Exception as exc:
        logger.warning("config_read_failed file=providers.json")
        raise HTTPException(status_code=503, detail="Configuration is unavailable") from exc


@router.post("/api/v1/config/overrides/prune", response_model=None)
async def prune_config_overrides(request: Request):
    """Delete the administrators' changes that no longer apply to the deployed configuration, and list them.

    The Configure Model page calls it when it opens. A change no longer applies when what it changes is gone from
    the deployed files, or when it would make the configuration break a rule. Returns ``{"removed": [...]}``, each
    entry the stored change (document, path, op, value, base, changed_at, changed_by). Raises 403 without write
    access, 503 when no config bucket is configured and 500 when the bucket cannot be read or written.
    """
    require_config_write_access(request)
    try:
        removed = prune_overrides()
    except (ConfigValidationError, ConfigPersistenceError) as exc:
        logger.error("config_overrides_prune_failed")
        raise HTTPException(status_code=500, detail="Failed to check the configuration changes") from exc
    if removed is None:
        raise HTTPException(status_code=503, detail="Config persistence is unavailable")
    return {"removed": list(removed)}


@router.delete("/api/v1/config/overrides", response_model=None)
async def reset_config_overrides(request: Request):
    """Remove every change administrators have saved, so the configuration is the deployed files again.

    Returns ``{"removed": <number of saved changes removed>}``. Raises 403 without write access, 503 when no config
    bucket is configured and 500 when the bucket cannot be read or written.
    """
    require_config_write_access(request)
    try:
        removed = reset_overrides()
    except (ConfigValidationError, ConfigPersistenceError) as exc:
        logger.error("config_overrides_reset_failed")
        raise HTTPException(status_code=500, detail="Failed to reset the configuration") from exc
    if removed is None:
        raise HTTPException(status_code=503, detail="Config persistence is unavailable")
    return {"removed": removed}


@router.get("/api/v1/config/model", response_model=None)
async def get_model_config():
    """Return model_config.json (the scoring constants) from the configuration snapshot."""
    return _get_config_document("model_config.json")


@router.get("/api/v1/config/provenance", response_model=None)
async def get_config_provenance():
    """Return the live configuration's fingerprint (the SHA-256 hash of the seven documents), read again from its source.

    Review & Adjust compares it with the fingerprint a result carries (``config_provenance.hash``) to tell
    whether the configuration has changed since the analysis ran.
    """
    try:
        snapshot = get_config_snapshot(force_refresh=True)
    except Exception as exc:
        logger.warning("config_provenance_read_failed")
        raise HTTPException(status_code=503, detail="Configuration is unavailable") from exc
    return {"hash": snapshot.config_hash, "generation": snapshot.generation}


# ── PUT routes ──────────────────────────────────────────────────────────────


@router.put("/api/v1/config/drivers", response_model=ConfigWriteResponse)
async def put_drivers_config(body: DriversDocument, request: Request):
    """Save drivers.json."""
    return _save_config_document("drivers.json", body, request)


@router.put("/api/v1/config/questions", response_model=ConfigWriteResponse)
async def put_questions_config(body: QuestionsDocument, request: Request):
    """Save questions.json."""
    return _save_config_document("questions.json", body, request)


@router.put("/api/v1/config/model", response_model=ConfigWriteResponse)
async def put_model_config(body: ModelConfigDocument, request: Request):
    """Save model_config.json."""
    return _save_config_document("model_config.json", body, request)


@router.put("/api/v1/config/requirements", response_model=ConfigWriteResponse)
async def put_requirements_config(body: RequirementsDocument, request: Request):
    """Save requirements.json."""
    return _save_config_document("requirements.json", body, request)


@router.put("/api/v1/config/factors", response_model=ConfigWriteResponse)
async def put_factors_config(body: FactorsDocument, request: Request):
    """Save factors.json."""
    return _save_config_document("factors.json", body, request)
