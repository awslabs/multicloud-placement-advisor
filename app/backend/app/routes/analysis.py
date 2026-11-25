"""Analysis routes: submit an analysis (POST /api/v1/analyses) and poll its job (GET /api/v1/analyses/{job_id}).

With a jobs table configured, the analysis runs as an asynchronous job (services/job_service.py) and the
browser polls for its stage and result; without one (a local run), the submit answers with the result.
Both routes require a caller (security.require_caller): with authentication on, a request without a principal
answers 401 before the handler runs.
"""

import json
import logging
import time
import uuid

from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from app.models.requests import AnalysisRequest
from app.models.responses import AnalysisPollResponse, AnalysisSubmitResponse
from app.security import enforce_job_owner, require_caller
from app.services import analysis_service, job_service

logger = logging.getLogger(__name__)

router = APIRouter(dependencies=[Depends(require_caller)])


@router.post("/api/v1/analyses", response_model=AnalysisSubmitResponse, status_code=202)
async def submit_analysis(request: AnalysisRequest, principal: str | None = Depends(require_caller)):
    """Start an analysis job and return a job id to poll.

    Returns 202 with {job_id, status}. When no jobs table is configured (a local run), the analysis runs
    in this request and the result is returned with 200. The job's ``owner_sub`` is the caller's principal.
    Returns 500 when the job cannot be started.
    """
    analysis_service._validate_analysis_request(request)
    if not job_service.JOBS_TABLE:
        # Local run: answer with the result itself (200). Returned as a Response so the 202
        # job-submit response_model is not applied to it.
        return JSONResponse(status_code=200, content=jsonable_encoder(analysis_service.run_analysis(request)))
    job_id = uuid.uuid4().hex
    job_fields = {**job_service.new_job_fields(), **({"owner_sub": principal} if principal else {})}
    job_service._put_job(job_id, "pending", **job_fields)
    try:
        job_service._dispatch_analysis_job(job_id, request)
    except Exception as exc:
        logger.error(
            "analysis_dispatch_failed job_id=%s failure_type=%s",
            job_id,
            type(exc).__name__,
        )
        try:
            from app.services.job_service import _update_job

            _update_job(job_id, "error", error="Analysis failed to start")
        except Exception:
            logger.error("analysis_dispatch_status_failed job_id=%s", job_id)
        raise HTTPException(status_code=500, detail="Failed to start analysis") from exc
    return JSONResponse(status_code=202, content={"job_id": job_id, "status": "pending"})


def _expired(item: dict) -> bool:
    """Return True once the job is past its ``ttl`` (epoch seconds): a done job is served for JOB_TTL_SECONDS."""
    ttl = item.get("ttl")
    return ttl is not None and time.time() > float(ttl)


@router.get("/api/v1/analyses/{job_id}", response_model=AnalysisPollResponse)
async def get_analysis(job_id: str, principal: str | None = Depends(require_caller)):
    """Return an analysis job's status: its stage while pending, the result when done, or the error.

    Only the job's owner may read it (security.enforce_job_owner). An expired job answers 404, and its
    result is deleted. A pending job that can no longer finish (past its deadline or without a heartbeat) is
    failed here.
    """
    if len(job_id) != 32 or any(ch not in "0123456789abcdef" for ch in job_id):
        raise HTTPException(status_code=422, detail="Invalid analysis job id")
    item = job_service._get_job(job_id)
    if not item:
        raise HTTPException(status_code=404, detail="Analysis job not found or expired")
    enforce_job_owner(item, principal)
    from app.services import job_payload_store as payloads

    if _expired(item):
        # DynamoDB deletes expired items lazily (typically within days), so the TTL is enforced here.
        if item.get("status") == "done":
            payloads.delete_result(job_id)
        raise HTTPException(status_code=404, detail="Analysis job not found or expired")
    status = item.get("status", "pending")
    if status == "done":
        try:
            result = json.loads(payloads.get_result(job_id))
        except payloads.PayloadMissing:
            logger.error("analysis_result_missing job_id=%s", job_id)
            return {
                "status": "error",
                "detail": "Analysis result is no longer available; please run the analysis again",
            }
        except payloads.PayloadStoreUnavailable as exc:
            raise HTTPException(status_code=503, detail="Analysis storage is unavailable; please try again") from exc
        return {"status": "done", "result": job_service._json_safe(result)}
    if status == "error":
        response = {"status": "error", "detail": item.get("error", "Analysis failed")}
        if item.get("failure_json"):
            response["failure"] = json.loads(item["failure_json"])
        return response
    # Pending: the server decides when a job can no longer finish, so the browser never guesses.
    from app.services.job_service import fail_if_pending, overdue_reason

    reason = overdue_reason(item)
    if reason:
        if fail_if_pending(job_id, reason):
            logger.warning("analysis_job_overdue job_id=%s reason=%s", job_id, reason)
            return {"status": "error", "detail": reason}
        return await get_analysis(job_id, principal)  # the worker recorded its outcome meanwhile: report it
    response = {"status": status}
    if item.get("stage"):
        response["stage"] = item["stage"]
    if item.get("deadline_at") is not None:
        response["deadline_in_s"] = max(0, int(float(item["deadline_at"]) - time.time()))
    return response
