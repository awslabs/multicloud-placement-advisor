"""Typed backend settings read from environment variables (Pydantic BaseSettings).

``Settings`` lists the backend's own settings; values also load from a ``.env`` file, and unknown variables
are ignored. Some variables are read elsewhere with ``os.getenv`` (for example APP_VERSION in
services/run_record.py). Call ``get_settings()`` for the instance, created once per process.
"""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings

from src.engine.constants import DEFAULT_GUARDRAIL_VERSION


class Settings(BaseSettings):
    """Typed environment configuration for the Multicloud Placement Advisor backend."""

    # Comma-separated browser origins allowed by CORS (main.py); none when empty.
    CORS_ORIGINS: str = ""

    # S3 bucket holding the deployed configuration files (base/) and the saved changes (config-overrides.json);
    # unset means the files in data/ are used.
    CONFIG_BUCKET: str | None = None

    # DynamoDB table of asynchronous analysis jobs (status and progress), how long a finished job is served,
    # and the S3 bucket holding each job's request and result. Without JOBS_TABLE an analysis runs synchronously.
    JOBS_TABLE: str | None = None
    JOB_TTL_SECONDS: int = 3600
    RESULTS_BUCKET: str | None = None

    # Bedrock guardrail id and version; no guardrail when the id is unset. src/engine/converse_transport.py also
    # reads these variables directly.
    BEDROCK_GUARDRAIL_ID: str | None = None
    BEDROCK_GUARDRAIL_VERSION: str = DEFAULT_GUARDRAIL_VERSION

    # Set by the Lambda runtime: the function the analysis job invokes asynchronously; unset means a local run.
    AWS_LAMBDA_FUNCTION_NAME: str | None = None

    # Debug only, off by default: log the raw (truncated) model output when Pass 1 of the answer check returns
    # malformed output or fails its VERIFY checks; the analysis stages read the same variable
    # (src/engine/raw_output_log.py). The output quotes the user's answers, so turn it on only while debugging a
    # stack you control (deploy.py --log-raw-model-output).
    LOG_RAW_MODEL_OUTPUT: bool = False

    # AUTH_ENABLED requires an authenticated API Gateway caller (security.py). ALLOW_PUBLIC_CONFIG_WRITES allows
    # config saves from a remote caller when authentication is off.
    AUTH_ENABLED: bool = False
    ALLOW_PUBLIC_CONFIG_WRITES: bool = False

    model_config = {"env_file": ".env", "extra": "ignore"}


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the Settings instance, created once per process."""
    return Settings()
