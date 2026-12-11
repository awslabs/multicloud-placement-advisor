"""Multicloud Placement Advisor FastAPI backend: the application entry point.

The API serves the scoring engine, Bedrock answer validation and requirement analysis, asynchronous analysis
jobs (status in DynamoDB) and the model configuration (the configuration bucket, or data/ in a local run).

This module creates the FastAPI ``app``, adds CORS and the response envelope middleware, installs the error
handlers, loads the configuration at import time, registers the routes from ``app.routes`` and exposes the
Lambda ``handler``. Business logic lives in ``app.services`` and the Pydantic request and response models in
``app.models``.
"""

import logging
import sys
import uuid
from datetime import UTC, datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from mangum import Mangum

logger = logging.getLogger()
logger.setLevel(logging.INFO)
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Make the scoring engine (src/) importable. In the Lambda package, src/ sits next to app/
# (app/backend/package); in a repository checkout it is at the repository root, so that is added too
# when it exists, and `python -m uvicorn app.main:app` works from app/backend without PYTHONPATH.
sys.path.insert(0, str(Path(__file__).parent.parent))
_REPOSITORY_ROOT = Path(__file__).resolve().parents[3] if len(Path(__file__).resolve().parents) > 3 else None
if _REPOSITORY_ROOT is not None and (_REPOSITORY_ROOT / "src" / "engine").is_dir():
    sys.path.insert(1, str(_REPOSITORY_ROOT))

from app.config_loader import get_config_snapshot  # noqa: E402
from app.questions import flatten_questions  # noqa: E402
from app.settings import get_settings  # noqa: E402
from src.engine.ai_failure import AnalysisFailed  # noqa: E402

# ── FastAPI app ─────────────────────────────────────────────────────────────

app = FastAPI(
    title="Multicloud Placement Advisor API",
    description="Multicloud Workload Placement Analysis API",
    version="1.0.0",
)

# Allowed browser origins: the comma-separated CORS_ORIGINS setting (none when empty).
CORS_ORIGINS = [o for o in get_settings().CORS_ORIGINS.split(",") if o]
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "If-Match", "X-Requested-With"],
    expose_headers=["ETag", "X-Config-Generation"],
)

# Wraps /api/* JSON responses in {data, meta} (see app/middleware/envelope.py).
from app.middleware.envelope import ResponseEnvelopeMiddleware  # noqa: E402

app.add_middleware(ResponseEnvelopeMiddleware)


# ── Error meta helper ───────────────────────────────────────────────────────


def _error_meta() -> dict:
    """Return the ``meta`` block of an error response: a new request id and the current UTC time."""
    return {
        "requestId": str(uuid.uuid4()),
        "timestamp": datetime.now(UTC).isoformat(),
    }


# ── Standardised error handlers ────────────────────────────────────────────


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Return 400 with structured validation errors."""
    error_details = []
    for error in exc.errors():
        error_details.append({"loc": error["loc"], "msg": error["msg"], "type": error["type"]})
    logger.warning(
        "request_validation_failed path=%s error_count=%d",
        request.url.path,
        len(error_details),
    )
    return JSONResponse(
        status_code=400,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": error_details,
            },
            "meta": _error_meta(),
        },
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Return the structured error body for an HTTPException, with a code named after its status."""
    code = {
        400: "BAD_REQUEST",
        401: "UNAUTHORIZED",
        403: "FORBIDDEN",
        404: "NOT_FOUND",
        409: "CONFLICT",
        422: "VALIDATION_ERROR",
        428: "PRECONDITION_REQUIRED",
        429: "TOO_MANY_REQUESTS",
        500: "INTERNAL_ERROR",
        503: "SERVICE_UNAVAILABLE",
    }.get(exc.status_code, f"HTTP_{exc.status_code}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": code,
                "message": str(exc.detail),
            },
            "meta": _error_meta(),
        },
    )


@app.exception_handler(AnalysisFailed)
async def ai_failed_exception_handler(request: Request, exc: AnalysisFailed):
    """Return 503 when an AI stage failed, with the causes, so the UI can show them and offer Retry.

    There are no fallback numbers: a failed AI stage fails the request.
    """
    logger.warning("ai_failed path=%s kind=%s causes=%s", request.url.path, exc.kind, exc.summary())
    return JSONResponse(
        status_code=503,
        content={
            "error": {"code": "AI_FAILED", "message": exc.summary(), "failure": exc.as_dict()},
            "meta": _error_meta(),
        },
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    """Return 500 for any other exception, without exposing internals (the details are logged)."""
    logger.error(
        "unhandled_exception path=%s type=%s message=%s",
        request.url.path,
        type(exc).__name__,
        str(exc),
    )
    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "An internal error occurred",
            },
            "meta": _error_meta(),
        },
    )


# ── Configuration ──────────────────────────────────────────────────────────
# Loaded once at import time, so a cold start reads and validates the configuration before the first request.


def _load_configuration() -> None:
    """Load the configuration snapshot and log how many questions, requirements, factors and drivers it has."""
    configs = get_config_snapshot().configs
    logger.info(
        "config_loaded questions=%d requirements=%d factors=%d drivers=%d",
        len(flatten_questions(configs["questions.json"])),
        len(configs["requirements.json"].get("requirements", [])),
        len(configs["factors.json"].get("factors", [])),
        len(configs["drivers.json"].get("drivers", [])),
    )


_load_configuration()

# ── Health routes ───────────────────────────────────────────────────────────


from app.models.responses import HealthResponse  # noqa: E402


@app.get("/", response_model=HealthResponse)
async def root():
    """Return the API name, version and a healthy status."""
    return {"name": "Multicloud Placement Advisor API", "version": "1.0.0", "status": "healthy"}


@app.get("/api/v1/health", response_model=HealthResponse)
async def health_check():
    """Return a healthy status and the current UTC time."""
    return {"status": "healthy", "timestamp": datetime.now(UTC).isoformat()}


# ── Register route modules ─────────────────────────────────────────────────

from app.routes import register_routes  # noqa: E402

register_routes(app)

# ── Lambda handler ──────────────────────────────────────────────────────────

# The API is served on the "dev" stage; Mangum removes the stage from a request path that starts with it.
_mangum_handler = Mangum(app, lifespan="off", api_gateway_base_path="/dev")


def handler(event, context=None):
    """Handle a Lambda invocation.

    An asynchronous analysis job, which the Lambda sends to itself, carries an ``_analysis_job`` marker and is
    run by the job worker. Every other event (an API Gateway HTTP request) goes to the Mangum ASGI adapter.
    """
    if isinstance(event, dict) and "_analysis_job" in event:
        from app.services.job_service import _run_analysis_job

        return _run_analysis_job(event["_analysis_job"], context)
    return _mangum_handler(event, context)


# ── Local development (python -m app.main; serves on 127.0.0.1:8000) ──────

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
