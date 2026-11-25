"""Caller identity from API Gateway, and the backend's authorisation rules.

Identity comes only from the API Gateway authorizer claims in the Lambda event that Mangum puts in the request
scope (``aws.event``); request headers are never trusted. Every router under /api/v1 depends on ``require_caller``,
which refuses a request without a principal when authentication is on. The routes also call ``enforce_job_owner``
when an analysis job is polled and ``require_config_write_access`` before a config save. Authentication is on when
the AUTH_ENABLED setting is true. API Gateway's JWT authorizer guards the same routes; these checks are the second
layer.
"""

from __future__ import annotations

from typing import Any

from fastapi import HTTPException, Request

from app.settings import get_settings


def auth_enabled() -> bool:
    """Return True when the AUTH_ENABLED setting requires an authenticated caller."""
    return get_settings().AUTH_ENABLED


def gateway_claims(request: Request) -> dict[str, Any]:
    """Return the authorizer claims from the API Gateway event, or an empty dict when there are none.

    JWT authorizer claims (``authorizer.jwt.claims``) are read first, then ``authorizer.claims``.
    """
    event = request.scope.get("aws.event")
    if not isinstance(event, dict):
        return {}
    request_context = event.get("requestContext")
    if not isinstance(request_context, dict):
        return {}
    authorizer = request_context.get("authorizer")
    if not isinstance(authorizer, dict):
        return {}
    jwt = authorizer.get("jwt")
    if isinstance(jwt, dict) and isinstance(jwt.get("claims"), dict):
        return dict(jwt["claims"])
    claims = authorizer.get("claims")
    return dict(claims) if isinstance(claims, dict) else {}


def principal_from_request(request: Request) -> str | None:
    """Return the caller's ``sub`` claim, or None when there is no authenticated caller."""
    principal = gateway_claims(request).get("sub")
    if isinstance(principal, str) and principal.strip():
        return principal.strip()
    return None


def require_caller(request: Request) -> str | None:
    """FastAPI dependency that admits only an authenticated caller when authentication is on.

    Returns the caller's principal (``sub``), or None when authentication is off and there is no principal.
    Raises HTTPException 401 when authentication is on and the request carries no principal.
    """
    principal = principal_from_request(request)
    if auth_enabled() and principal is None:
        raise HTTPException(status_code=401, detail="Authentication required")
    return principal


def _groups(claims: dict[str, Any]) -> set[str]:
    """Return the ``cognito:groups`` claim as a set; it arrives as a list or as a string such as "[a, b]"."""
    raw = claims.get("cognito:groups", [])
    if isinstance(raw, str):
        value = raw.strip().strip("[]")
        return {item.strip().strip("\"'") for item in value.split(",") if item.strip()}
    if isinstance(raw, list | tuple | set):
        return {str(item).strip() for item in raw if str(item).strip()}
    return set()


def is_remote_request(request: Request) -> bool:
    """Return True when running in Lambda or serving an API Gateway event; False for a local server."""
    event = request.scope.get("aws.event")
    if isinstance(event, dict) and isinstance(event.get("requestContext"), dict):
        return True
    return bool(get_settings().AWS_LAMBDA_FUNCTION_NAME)


def require_config_write_access(request: Request) -> None:
    """Allow a config save only to a permitted caller; raise HTTPException otherwise.

    With authentication on, the caller must be signed in (401) and in the ``model-admins`` group (403). With
    authentication off, a remote request is refused (403) unless ALLOW_PUBLIC_CONFIG_WRITES is true; a local
    server allows the save.
    """
    if get_settings().AUTH_ENABLED:
        claims = gateway_claims(request)
        if not claims.get("sub"):
            raise HTTPException(status_code=401, detail="Authentication required")
        if "model-admins" not in _groups(claims):
            raise HTTPException(status_code=403, detail="Model administrator access required")
        return

    if is_remote_request(request) and not get_settings().ALLOW_PUBLIC_CONFIG_WRITES:
        raise HTTPException(status_code=403, detail="Remote config writes are disabled")


def enforce_job_owner(item: dict[str, Any], principal: str | None) -> None:
    """Allow only the job's owner to read an analysis job; raise HTTPException otherwise.

    ``principal`` is the caller ``require_caller`` returned. With authentication on, the caller must be signed
    in (401) and be the job's ``owner_sub``; any other job, including one with no owner, answers 404. With
    authentication off, a job that has an owner answers 403 to any other caller, and a job without one is open.
    """
    owner = item.get("owner_sub")
    if auth_enabled():
        if principal is None:
            raise HTTPException(status_code=401, detail="Authentication required")
        if not isinstance(owner, str) or not owner.strip() or principal != owner.strip():
            # Do not reveal whether a known job belongs to another principal or carries no owner.
            raise HTTPException(status_code=404, detail="Analysis job not found or expired")
        return
    if owner and principal != owner:
        raise HTTPException(status_code=403, detail="Analysis job access denied")
