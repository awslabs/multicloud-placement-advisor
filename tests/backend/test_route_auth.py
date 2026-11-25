"""Tests that every /api/v1 route requires a caller (security.require_caller) and the open routes stay open.

What is tested:
    - every registered route under /api/v1, except the health check, has ``require_caller`` in its dependency
      tree; ``/`` and ``/api/v1/health`` do not;
    - with AUTH_ENABLED and no authorizer claims, chat, both answer-validation routes, a config read and
      recompute answer 401 and their services are never called;
    - with AUTH_ENABLED and a principal in the authorizer claims, the same routes reach their services;
    - with authentication off, the same routes reach their services without any claims (a local server).

How: requests go through the FastAPI TestClient; ``conftest.client_as`` puts authorizer claims in the ASGI
scope as API Gateway's ``aws.event``. Each route's service is replaced by a stub that records the call and
answers 418, so a 418 proves the request got past the auth check. No AWS calls are made.
"""

import pytest
from conftest import client_as
from fastapi import HTTPException
from fastapi.routing import APIRoute

from app import main
from app.routes import chat, config, recompute, validation
from app.security import require_caller

API_PREFIX = "/api/v1"
OPEN_PATHS = {"/", "/api/v1/health"}
REACHED = 418
RUN_RECORD = {
    "analysis_at": "2026-11-14T10:00:00Z",
    "bedrock_model_id": "us.anthropic.claude-sonnet-4-6",
    "app_version": "abc1234",
}
RECOMPUTE_BODY = {
    "workload_context": {
        "name": "wl",
        "description": "d",
        "current_provider": "aws",
        "target_platforms": ["azure", "gcp"],
        "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
    },
    "question_responses": [{"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound training"}],
    "driver_priorities": {"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3},
    "run_record": RUN_RECORD,
}
CHAT_BODY = {"message": "Why is Azure ranked first?", "analysis_context": {"overall_score": 50}}
PASS1_BODY = {"question_id": "WCQ001", "workload_answer": "We use Docker containers"}
PASS2_BODY = {**PASS1_BODY, "pass1_reasoning": "Not enough detail"}

# (method, path, JSON body) for each route checked over HTTP.
GUARDED_CALLS = [
    ("post", "/api/v1/chat-messages", CHAT_BODY),
    ("post", "/api/v1/answer-validations", PASS1_BODY),
    ("post", "/api/v1/answer-validations/follow-ups", PASS2_BODY),
    ("get", "/api/v1/config/drivers", None),
    ("post", "/api/v1/recompute", RECOMPUTE_BODY),
]


def _calls_require_caller(dependant) -> bool:
    """Return True when ``require_caller`` is anywhere in the dependency tree below ``dependant``."""
    return any(sub.call is require_caller or _calls_require_caller(sub) for sub in dependant.dependencies)


def _api_routes(routes=None):
    """Return every APIRoute registered on the app, including those inside included routers.

    FastAPI lists an included router as one entry that holds the router as ``original_router``, so the walk
    descends into it.
    """
    found = []
    for route in main.app.routes if routes is None else routes:
        if isinstance(route, APIRoute):
            found.append(route)
        elif getattr(route, "original_router", None) is not None:
            found.extend(_api_routes(route.original_router.routes))
    return found


def test_the_route_walk_finds_every_documented_route():
    """The walk must see every path the OpenAPI schema lists, or a missed route would pass unchecked."""
    assert set(main.app.openapi()["paths"]) <= {route.path for route in _api_routes()}


@pytest.fixture
def service_calls(monkeypatch):
    """Replace each checked route's service with a stub that records its name and answers 418."""
    calls = []

    def stub(name):
        def reached(*_args, **_kwargs):
            calls.append(name)
            raise HTTPException(status_code=REACHED, detail="service reached")

        return reached

    monkeypatch.setattr(chat, "_chat_about_analysis", stub("chat"))
    monkeypatch.setattr(validation, "_validate_answer", stub("pass1"))
    monkeypatch.setattr(validation, "_generate_followups", stub("pass2"))
    monkeypatch.setattr(config, "_get_config_document", stub("config"))
    monkeypatch.setattr(recompute, "_recompute", stub("recompute"))
    return calls


def _send(client, method, path, body):
    """Send one request and return its status code."""
    if body is None:
        return getattr(client, method)(path).status_code
    return getattr(client, method)(path, json=body).status_code


def test_every_api_route_requires_a_caller():
    guarded = [r for r in _api_routes() if r.path.startswith(API_PREFIX) and r.path not in OPEN_PATHS]
    assert guarded, "no /api/v1 routes are registered"
    missing = sorted(f"{sorted(r.methods)} {r.path}" for r in guarded if not _calls_require_caller(r.dependant))
    assert missing == []


def test_root_and_health_stay_open():
    open_routes = [r for r in _api_routes() if r.path in OPEN_PATHS]
    assert {r.path for r in open_routes} == OPEN_PATHS
    assert not any(_calls_require_caller(r.dependant) for r in open_routes)


@pytest.mark.parametrize("method,path,body", GUARDED_CALLS)
@pytest.mark.parametrize("claims", [None, {}, {"sub": "  "}], ids=["no-event", "no-claims", "blank-sub"])
def test_auth_on_without_a_principal_is_refused_before_the_service(
    monkeypatch, service_calls, claims, method, path, body
):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    assert _send(client_as(claims), method, path, body) == 401
    assert service_calls == []


def test_a_principal_in_a_request_header_is_not_trusted(monkeypatch, service_calls):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    response = client_as({}).get("/api/v1/config/drivers", headers={"x-amzn-oidc-identity": "user-1", "sub": "user-1"})
    assert response.status_code == 401
    assert service_calls == []


@pytest.mark.parametrize("method,path,body", GUARDED_CALLS)
def test_auth_on_with_a_principal_reaches_the_service(monkeypatch, service_calls, method, path, body):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    assert _send(client_as({"sub": "user-1"}), method, path, body) == REACHED
    assert len(service_calls) == 1


@pytest.mark.parametrize("method,path,body", GUARDED_CALLS)
def test_auth_off_reaches_the_service_without_claims(monkeypatch, service_calls, method, path, body):
    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    assert _send(client_as(None), method, path, body) == REACHED
    assert len(service_calls) == 1


def test_health_answers_without_a_principal_when_auth_is_on(monkeypatch):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    client = client_as({})
    assert client.get("/").status_code == 200
    assert client.get("/api/v1/health").status_code == 200
