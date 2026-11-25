"""Tests for the response envelope middleware.

Verifies that /api/* routes get wrapped in {data, meta} envelopes and that
non-API routes are returned bare.  Error handlers produce {error, meta}.
"""

import uuid
from datetime import datetime

from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


# ── Success envelope ────────────────────────────────────────────────────────


def test_api_response_wrapped_in_envelope():
    """GET /api/v1/health returns {data: {status: ...}, meta: {...}}."""
    resp = client.get("/api/v1/health")
    assert resp.status_code == 200

    body = resp.json()
    assert "data" in body
    assert "meta" in body
    assert body["data"]["status"] == "healthy"


def test_meta_has_request_id_and_timestamp():
    """meta contains requestId (str) and timestamp (ISO-8601 str)."""
    body = client.get("/api/v1/health").json()
    meta = body["meta"]

    assert isinstance(meta["requestId"], str)
    assert isinstance(meta["timestamp"], str)

    # timestamp must be parseable as ISO-8601
    datetime.fromisoformat(meta["timestamp"])


def test_request_id_is_uuid():
    """requestId in meta is a valid UUID4 format."""
    body = client.get("/api/v1/health").json()
    request_id = body["meta"]["requestId"]

    parsed = uuid.UUID(request_id, version=4)
    assert str(parsed) == request_id


# ── Non-API routes bypass envelope ──────────────────────────────────────────


def test_root_not_wrapped():
    """GET / returns bare JSON, with no data/meta envelope."""
    resp = client.get("/")
    assert resp.status_code == 200

    body = resp.json()
    # Root response should have top-level keys directly, not nested under data
    assert "data" not in body
    assert "meta" not in body
    assert body["status"] == "healthy"


# ── Error responses ─────────────────────────────────────────────────────────


def test_error_response_has_error_envelope():
    """HTTP 404 returns {error: {code, message}, meta: {...}}."""
    resp = client.get("/api/v1/analyses/nonexistent-job-id")

    body = resp.json()
    assert "error" in body
    assert "meta" in body
    assert "code" in body["error"]
    assert "message" in body["error"]
    assert isinstance(body["meta"]["requestId"], str)
    assert isinstance(body["meta"]["timestamp"], str)


def test_validation_error_returns_400():
    """POST invalid data returns 400 with VALIDATION_ERROR code."""
    resp = client.post("/api/v1/analyses", json={"invalid": "payload"})
    assert resp.status_code == 400

    body = resp.json()
    assert body["error"]["code"] == "VALIDATION_ERROR"
    assert "meta" in body
    assert isinstance(body["meta"]["requestId"], str)


# ── Unparseable JSON body ───────────────────────────────────────────────────


def test_unparseable_json_body_is_passed_through_whole():
    """A 2xx JSON-typed body that does not parse is returned unwrapped, with its bytes, status and headers."""
    from fastapi import FastAPI
    from starlette.responses import Response

    from app.middleware.envelope import ResponseEnvelopeMiddleware

    app = FastAPI()
    app.add_middleware(ResponseEnvelopeMiddleware)

    @app.get("/api/broken")
    def broken():
        return Response(
            content=b"{not json",
            status_code=201,
            media_type="application/json",
            headers={"x-probe": "kept"},
        )

    resp = TestClient(app).get("/api/broken")

    assert resp.status_code == 201
    assert resp.content == b"{not json"
    assert resp.headers["content-type"] == "application/json"
    assert resp.headers["x-probe"] == "kept"
