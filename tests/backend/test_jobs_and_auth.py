"""Tests for job ownership and authorisation on the analysis and config routes.

What is tested:
    - submit binds a job to the API Gateway JWT principal (``sub``); with AUTH_ENABLED a submission with no
      trusted principal is refused (401) over HTTP before any job is written or dispatched, on both the async
      and the synchronous path
    - poll: a job id must be well formed (422); another principal's job is 403 with auth off and 404 with
      auth on; an ownerless job is served locally and 404 with auth on; with no JOBS_TABLE a poll is 404
    - config writes: with auth on only the model-admins group may write; with auth off, local writes are
      allowed and remote writes are refused unless ALLOW_PUBLIC_CONFIG_WRITES is set
    - a result larger than the poll can deliver is rejected; the synchronous submit answers 200 over HTTP
      with the result itself; every method and path pair is registered once

How: the route functions are called with the principal ``security.require_caller`` would pass them; the 401
checks go through HTTP with ``conftest.client_as``, which puts an ``aws.event`` authorizer block in the ASGI scope.
Config write checks use a Request built from such a scope. DynamoDB and dispatch are replaced with
monkeypatched functions. No AWS calls are made.
"""

import asyncio

import pytest
from conftest import client_as
from fastapi import HTTPException
from starlette.requests import Request

from app import main
from app.models import requests as requests_models
from app.routes import analysis as analysis_routes
from app.security import require_config_write_access
from app.services import analysis_service, job_service


def _request(claims=None, remote=True):
    scope = {"type": "http", "method": "GET", "path": "/", "headers": []}
    if remote:
        authorizer = {"jwt": {"claims": claims or {}}}
        scope["aws.event"] = {"requestContext": {"authorizer": authorizer}}
    return Request(scope)


def _analysis_request():
    return requests_models.AnalysisRequest(
        workload_context={
            "name": "test",
            "description": "test",
            "target_platforms": ["aws", "azure"],
            "provider_labels": {"aws": "AWS", "azure": "Azure"},
        },
        question_responses=[],
        driver_priorities={
            "DRV001": 3,
            "DRV002": 3,
            "DRV003": 3,
            "DRV004": 3,
            "DRV005": 3,
        },
    )


def test_submit_binds_job_to_gateway_principal(monkeypatch):
    stored = {}
    monkeypatch.setattr(job_service, "JOBS_TABLE", "jobs")
    monkeypatch.setattr(job_service, "_put_job", lambda job_id, status, **extra: stored.update(extra))
    monkeypatch.setattr(job_service, "_dispatch_analysis_job", lambda *args: None)
    response = asyncio.run(analysis_routes.submit_analysis(_analysis_request(), "principal-a"))
    assert response.status_code == 202
    assert stored["owner_sub"] == "principal-a"


def test_poll_without_jobs_table_returns_404_not_500(monkeypatch):
    """Local development has no JOBS_TABLE (submit runs synchronously, so there is nothing to poll).

    Polling a job id returns 404 and never reaches dynamodb.Table(None), which would be a 500.
    """
    monkeypatch.setattr(job_service, "JOBS_TABLE", None)
    # A valid-shaped (32 hex) job id so we pass the format check and reach the table guard.
    job_id = "0" * 32
    with pytest.raises(HTTPException) as exc:
        asyncio.run(analysis_routes.get_analysis(job_id, None))
    assert exc.value.status_code == 404


def test_poll_denies_other_principal_and_validates_job_id(monkeypatch):
    job_id = "a" * 32
    monkeypatch.setattr(
        job_service,
        "_get_job",
        lambda _job_id: {"job_id": job_id, "status": "pending", "owner_sub": "principal-a"},
    )
    with pytest.raises(HTTPException) as denied:
        asyncio.run(analysis_routes.get_analysis(job_id, "principal-b"))
    assert denied.value.status_code == 403
    with pytest.raises(HTTPException) as invalid:
        asyncio.run(analysis_routes.get_analysis("not-a-job", "principal-a"))
    assert invalid.value.status_code == 422


def test_poll_preserves_ownerless_local_behavior(monkeypatch):
    job_id = "b" * 32
    monkeypatch.setattr(job_service, "_get_job", lambda _job_id: {"status": "pending"})
    assert asyncio.run(analysis_routes.get_analysis(job_id, None)) == {"status": "pending"}


def test_config_write_authorization(monkeypatch):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    require_config_write_access(_request({"sub": "admin", "cognito:groups": ["model-admins"]}))
    with pytest.raises(HTTPException) as denied:
        require_config_write_access(_request({"sub": "user", "cognito:groups": ["users"]}))
    assert denied.value.status_code == 403


def test_auth_disabled_remote_writes_default_deny_but_local_allowed(monkeypatch):
    from app.settings import get_settings

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    monkeypatch.delenv("ALLOW_PUBLIC_CONFIG_WRITES", raising=False)
    monkeypatch.delenv("AWS_LAMBDA_FUNCTION_NAME", raising=False)
    require_config_write_access(_request(remote=False))
    with pytest.raises(HTTPException) as denied:
        require_config_write_access(_request(remote=True))
    assert denied.value.status_code == 403
    monkeypatch.setenv("ALLOW_PUBLIC_CONFIG_WRITES", "true")
    get_settings.cache_clear()  # env changed mid-test; refresh cached Settings
    require_config_write_access(_request(remote=True))


def test_routes_are_unique():
    method_paths = [(method, route.path) for route in main.app.routes for method in getattr(route, "methods", set())]
    assert len(method_paths) == len(set(method_paths))


def test_auth_enabled_submission_requires_trusted_principal_before_side_effects(monkeypatch):
    calls = []
    monkeypatch.setenv("AUTH_ENABLED", "true")
    monkeypatch.setattr(job_service, "JOBS_TABLE", "jobs")
    monkeypatch.setattr(job_service, "_put_job", lambda *args, **kwargs: calls.append("put"))
    monkeypatch.setattr(job_service, "_dispatch_analysis_job", lambda *args: calls.append("dispatch"))
    response = client_as({}).post("/api/v1/analyses", json=_analysis_request().model_dump(mode="json"))
    assert response.status_code == 401
    assert calls == []


def test_auth_enabled_sync_submission_also_requires_trusted_principal(monkeypatch):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    monkeypatch.setattr(job_service, "JOBS_TABLE", None)
    monkeypatch.setattr(analysis_service, "run_analysis", lambda request: pytest.fail("analysis must not run"))
    response = client_as({}).post("/api/v1/analyses", json=_analysis_request().model_dump(mode="json"))
    assert response.status_code == 401


def test_auth_enabled_poll_fails_closed_for_missing_caller_and_ownerless_row(monkeypatch):
    job_id = "c" * 32
    monkeypatch.setenv("AUTH_ENABLED", "true")
    looked_up = []
    monkeypatch.setattr(job_service, "_get_job", lambda _job_id: looked_up.append(_job_id) or {"status": "pending"})

    assert client_as({}).get(f"/api/v1/analyses/{job_id}").status_code == 401
    assert looked_up == []
    with pytest.raises(HTTPException) as unauthenticated:
        asyncio.run(analysis_routes.get_analysis(job_id, None))
    assert unauthenticated.value.status_code == 401

    with pytest.raises(HTTPException) as ownerless:
        asyncio.run(analysis_routes.get_analysis(job_id, "principal-a"))
    assert ownerless.value.status_code == 404


def test_auth_enabled_poll_allows_same_owner_and_hides_mismatch(monkeypatch):
    job_id = "d" * 32
    monkeypatch.setenv("AUTH_ENABLED", "true")
    monkeypatch.setattr(
        job_service,
        "_get_job",
        lambda _job_id: {"status": "pending", "owner_sub": "principal-a"},
    )
    assert asyncio.run(analysis_routes.get_analysis(job_id, "principal-a")) == {"status": "pending"}
    with pytest.raises(HTTPException) as hidden:
        asyncio.run(analysis_routes.get_analysis(job_id, "principal-b"))
    assert hidden.value.status_code == 404


def test_async_result_size_is_bounded_by_what_the_poll_can_deliver():
    class OversizedResult:
        def model_dump(self):
            return {"payload": "x" * requests_models.MAX_DELIVERABLE_RESULT_BYTES}

    with pytest.raises(job_service.AnalysisResultTooLargeError):
        job_service._serialize_analysis_result(OversizedResult())


def test_sync_submission_returns_the_result_over_http(monkeypatch):
    """Local run (no JOBS_TABLE): POST /api/v1/analyses answers 200 with the analysis result itself.

    Calling the route function directly skips FastAPI's response_model, so this goes through HTTP:
    the 202 job-submit model must not be applied to the synchronous result."""
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    monkeypatch.setattr(job_service, "JOBS_TABLE", None)
    monkeypatch.setattr(analysis_service, "_validate_analysis_request", lambda request: None)
    result = {"stage": "review", "factor_assessments": [], "requirement_assessments": []}
    monkeypatch.setattr(analysis_service, "run_analysis", lambda request: result)

    response = TestClient(main.app).post("/api/v1/analyses", json=_analysis_request().model_dump(mode="json"))

    assert response.status_code == 200
    assert response.json()["data"] == result
