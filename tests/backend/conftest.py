"""Shared fixtures and fakes for the backend tests (tests/backend).

Autouse fixtures give every test a fresh settings and configuration cache, clear the Converse transport's
per-model capability cache, and replace the analysis-stage Bedrock caller with one that always fails, so no
test reaches Bedrock by accident. Helpers build fake Converse clients (``make_converse_client``) and an
in-memory S3 for the job payload store (``fake_s3``), and ``client_as`` builds an HTTP test client whose requests
carry API Gateway authorizer claims. Imports resolve through ``pythonpath`` in pyproject.toml.
"""

import pytest

from app import config_loader
from app.settings import get_settings


@pytest.fixture(autouse=True)
def _clear_settings_cache():
    """Ensure every test gets a fresh Settings from current env vars.

    Production code calls ``get_settings()`` which is ``@lru_cache``-wrapped.
    Tests that ``monkeypatch.setenv`` would see stale values without this.
    """
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


@pytest.fixture(autouse=True)
def isolated_config_cache():
    """Clear the configuration loader's cache before and after every test."""
    config_loader.clear_cache()
    yield
    config_loader.clear_cache()


@pytest.fixture
def config_snapshot():
    """Return the configuration snapshot loaded from the files in data/ (no configuration bucket)."""
    return config_loader.get_config_snapshot()


class _NoBedrockStageCaller:
    """Default stand-in for the analysis-stage Bedrock caller in tests.

    Any call fails, so the stages fail loudly (there is no fallback number) and no test
    can make a real Bedrock call. Tests that exercise the stages patch in their own fake.
    """

    def call(self, prompt, tool, stage, guarded=None):
        raise RuntimeError(f"no Bedrock in tests ({stage})")


@pytest.fixture(autouse=True)
def _reset_converse_capability_cache():
    """Clear the Converse transport's per-model capability caches around every test.

    The transport caches, per model id at module level, which toolChoice mode works and whether temperature
    is accepted. Clearing both means one test's probe result never leaks into another and each fake client
    is probed afresh.
    """
    from src.engine import converse_transport

    converse_transport._capability.clear()
    converse_transport._temp_supported.clear()
    yield
    converse_transport._capability.clear()
    converse_transport._temp_supported.clear()


@pytest.fixture(autouse=True)
def _no_bedrock_analysis_stages(monkeypatch):
    """Replace the analysis-stage Bedrock caller with ``_NoBedrockStageCaller`` for every test."""
    from app.services import _config

    monkeypatch.setattr(_config, "BedrockToolCaller", _NoBedrockStageCaller)


# ── Converse fake, shared by the backend tests ──
from io import BytesIO  # noqa: E402  (imported next to the helpers that use it)
from unittest.mock import MagicMock  # noqa: E402


def _converse_tool_response(tool_input: dict, stop_reason: str = "tool_use") -> dict:
    """A Converse response carrying one toolUse block (the gate/validation success shape)."""
    return {
        "output": {"message": {"role": "assistant", "content": [{"toolUse": {"name": "t", "input": tool_input}}]}},
        "stopReason": stop_reason,
        "usage": {"inputTokens": 10, "outputTokens": 20},
    }


def _converse_text_response(text: str, stop_reason: str = "end_turn") -> dict:
    """A Converse response carrying a text block (the chat success shape)."""
    return {
        "output": {"message": {"role": "assistant", "content": [{"text": text}]}},
        "stopReason": stop_reason,
        "usage": {"inputTokens": 10, "outputTokens": 20},
    }


def _is_probe(kwargs) -> bool:
    """Return True when a Converse call is the transport's capability probe (it forces the 'capability_probe' tool)."""
    tc = kwargs.get("toolConfig") or {}
    tools = tc.get("tools") or []
    return any((t.get("toolSpec") or {}).get("name") == "capability_probe" for t in tools)


def make_converse_client(*responses: dict) -> MagicMock:
    """Build a MagicMock Bedrock client whose ``converse`` returns ``responses`` in order.

    The capability probe is answered automatically and never consumes a queued response. Build entries with
    ``_converse_tool_response`` or ``_converse_text_response``. A call beyond the queue fails the test.
    """
    client = MagicMock()
    queue = list(responses)

    def _converse(**kwargs):
        if _is_probe(kwargs):
            return _converse_tool_response({"ok": True})
        if not queue:
            raise AssertionError("converse called more times than queued responses")
        return queue.pop(0)

    client.converse.side_effect = _converse
    return client


# ── S3 fake for the job payload store (request and result claim-check) ──
class FakeS3:
    """In-memory S3 with just enough of the API for app.services.job_payload_store.

    Supports put, get and delete; a get of a missing key raises ``NoSuchKey``. ``fail`` maps an operation
    name ("put_object", "get_object", "delete_object") to an error code that operation raises.
    """

    def __init__(self):
        self.objects = {}
        self.fail = {}

    def _maybe_fail(self, op):
        from botocore.exceptions import ClientError

        if op in self.fail:
            raise ClientError({"Error": {"Code": self.fail[op]}}, op)

    def put_object(self, Bucket, Key, Body, ContentType=None):
        self._maybe_fail("put_object")
        self.objects[(Bucket, Key)] = bytes(Body)
        return {}

    def get_object(self, Bucket, Key):
        from botocore.exceptions import ClientError

        self._maybe_fail("get_object")
        if (Bucket, Key) not in self.objects:
            raise ClientError({"Error": {"Code": "NoSuchKey"}}, "GetObject")
        return {"Body": BytesIO(self.objects[(Bucket, Key)])}

    def delete_object(self, Bucket, Key):
        self._maybe_fail("delete_object")
        self.objects.pop((Bucket, Key), None)
        return {}

    def keys(self):
        """Return the stored object keys, sorted."""
        return sorted(key for _bucket, key in self.objects)


@pytest.fixture
def fake_s3(monkeypatch):
    """Back the job payload store with an in-memory ``FakeS3`` and set RESULTS_BUCKET; return the fake."""
    from app.services import job_payload_store

    fake = FakeS3()
    monkeypatch.setenv("RESULTS_BUCKET", "results-bucket")
    monkeypatch.setattr(job_payload_store, "_s3_client", lambda: fake)
    return fake


# ── HTTP client with API Gateway authorizer claims ──
def client_as(claims=None):
    """Return a TestClient for the app whose requests carry ``claims`` as API Gateway JWT authorizer claims.

    The claims are put in the ASGI scope as ``aws.event`` (requestContext.authorizer.jwt.claims), where Mangum
    puts the Lambda event, so ``security.principal_from_request`` reads them. ``claims=None`` adds no event,
    as a local server sees a request.
    """
    from fastapi.testclient import TestClient

    from app import main

    if claims is None:
        return TestClient(main.app)

    async def with_event(scope, receive, send):
        if scope["type"] == "http":
            authorizer = {"jwt": {"claims": dict(claims)}}
            scope = {**scope, "aws.event": {"requestContext": {"authorizer": authorizer}}}
        await main.app(scope, receive, send)

    return TestClient(with_event)
