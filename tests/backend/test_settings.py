"""Tests for the Settings configuration model.

Each test instantiates a fresh Settings() to avoid cross-test pollution from
the lru_cache singleton.
"""

from app.settings import Settings

# ── Defaults ────────────────────────────────────────────────────────────────


def test_default_values(monkeypatch):
    """Settings() with no env vars uses documented defaults."""
    # Clear any env vars that could leak from the shell
    for var in (
        "CORS_ORIGINS",
        "CONFIG_BUCKET",
        "JOBS_TABLE",
        "JOB_TTL_SECONDS",
        "BEDROCK_GUARDRAIL_ID",
        "BEDROCK_GUARDRAIL_VERSION",
        "AWS_LAMBDA_FUNCTION_NAME",
        "AUTH_ENABLED",
        "ALLOW_PUBLIC_CONFIG_WRITES",
    ):
        monkeypatch.delenv(var, raising=False)

    s = Settings()

    assert s.CORS_ORIGINS == ""
    assert s.CONFIG_BUCKET is None
    assert s.JOBS_TABLE is None
    assert s.JOB_TTL_SECONDS == 3600
    assert s.BEDROCK_GUARDRAIL_ID is None
    assert s.BEDROCK_GUARDRAIL_VERSION == "DRAFT"
    assert s.AWS_LAMBDA_FUNCTION_NAME is None
    assert s.AUTH_ENABLED is False
    assert s.ALLOW_PUBLIC_CONFIG_WRITES is False


# ── Bool coercion ───────────────────────────────────────────────────────────


def test_bool_coercion(monkeypatch):
    """AUTH_ENABLED='true' (string) is coerced to bool True."""
    monkeypatch.setenv("AUTH_ENABLED", "true")
    s = Settings()
    assert s.AUTH_ENABLED is True


def test_bool_coercion_false(monkeypatch):
    """AUTH_ENABLED='false' (string) is coerced to bool False."""
    monkeypatch.setenv("AUTH_ENABLED", "false")
    s = Settings()
    assert s.AUTH_ENABLED is False


# ── Optional fields ─────────────────────────────────────────────────────────


def test_optional_fields_are_none(monkeypatch):
    """Optional fields default to None when their env vars are unset."""
    for var in (
        "CONFIG_BUCKET",
        "JOBS_TABLE",
        "BEDROCK_GUARDRAIL_ID",
        "AWS_LAMBDA_FUNCTION_NAME",
    ):
        monkeypatch.delenv(var, raising=False)

    s = Settings()

    assert s.CONFIG_BUCKET is None
    assert s.JOBS_TABLE is None
    assert s.BEDROCK_GUARDRAIL_ID is None
    assert s.AWS_LAMBDA_FUNCTION_NAME is None


# ── CORS_ORIGINS ────────────────────────────────────────────────────────────


def test_cors_origins_parsed(monkeypatch):
    """CORS_ORIGINS is stored as a raw string — splitting happens elsewhere."""
    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:3000,http://example.com")
    s = Settings()

    assert s.CORS_ORIGINS == "http://localhost:3000,http://example.com"
    assert isinstance(s.CORS_ORIGINS, str)
