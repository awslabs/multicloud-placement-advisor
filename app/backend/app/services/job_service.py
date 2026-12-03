"""Asynchronous analysis jobs: the DynamoDB job record, dispatch and the worker.

The job record (JOBS_TABLE) holds status and progress only; the request and result live in the results
bucket (job_payload_store), because a DynamoDB item is capped at 400 KB and an asynchronous Lambda invoke
payload at 1 MB. routes/analysis.py creates the job and calls ``_dispatch_analysis_job``; the worker
``_run_analysis_job`` runs in the Lambda's own asynchronous invocation (main.handler) or, locally, in a
background thread. The poll route uses ``overdue_reason`` and ``fail_if_pending`` to fail a job that can no
longer finish.
"""

import json
import logging
import math
import threading
import time
from typing import Any

import boto3
from botocore.exceptions import ClientError
from pydantic import BaseModel

from app.models.requests import MAX_DELIVERABLE_RESULT_BYTES
from app.services import job_payload_store as payloads
from app.settings import get_settings
from src.engine.ai_failure import AnalysisFailed
from src.utils.analysis_budget import AnalysisRun, analysis_timeout_s, job_deadline_s
from src.utils.aws_runtime_config import resolve_aws_region

logger = logging.getLogger(__name__)

# ── Constants ───────────────────────────────────────────────────────────────

JOBS_TABLE = get_settings().JOBS_TABLE
JOB_TTL_SECONDS = get_settings().JOB_TTL_SECONDS
# The running worker refreshes the job every HEARTBEAT_INTERVAL_S; a started job with no heartbeat for
# HEARTBEAT_STALE_S has stopped (crashed, killed, out of memory) and the poller fails it.
HEARTBEAT_INTERVAL_S = 30
HEARTBEAT_STALE_S = 3 * HEARTBEAT_INTERVAL_S

# ── Module-level state ──────────────────────────────────────────────────────

_dynamodb_resource = None
_lambda_client = None


# ── Helpers ─────────────────────────────────────────────────────────────────


def _json_safe(obj: Any) -> Any:
    """Return ``obj`` with every non-finite float (NaN, Infinity) replaced by None, so it is valid JSON.

    The scoring maths can yield NaN for some inputs; Starlette's JSONResponse serialises with
    allow_nan=False, so a NaN left in the result would fail the poll response with a 500.
    """
    if isinstance(obj, float):
        return obj if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list | tuple):
        return [_json_safe(v) for v in obj]
    return obj


class AnalysisResultTooLargeError(RuntimeError):
    """Raised when a serialized result is larger than the poll response can deliver."""


def _serialize_analysis_result(result: BaseModel) -> str:
    """Return the result as compact JSON; raise AnalysisResultTooLargeError above MAX_DELIVERABLE_RESULT_BYTES."""
    serialized = json.dumps(
        _json_safe(result.model_dump()),
        allow_nan=False,
        default=str,
        separators=(",", ":"),
    )
    size = len(serialized.encode("utf-8"))
    if size > MAX_DELIVERABLE_RESULT_BYTES:
        logger.error(
            "analysis_result_too_large bytes=%d max_bytes=%d",
            size,
            MAX_DELIVERABLE_RESULT_BYTES,
        )
        raise AnalysisResultTooLargeError("analysis result exceeds the deliverable size")
    return serialized


# ── DynamoDB table access ───────────────────────────────────────────────────


def _jobs_table():
    """Return the DynamoDB jobs table, or None when JOBS_TABLE is not configured."""
    if not JOBS_TABLE:
        return None
    global _dynamodb_resource
    if _dynamodb_resource is None:
        _dynamodb_resource = boto3.resource("dynamodb", region_name=resolve_aws_region())
    return _dynamodb_resource.Table(JOBS_TABLE)


def _put_job(job_id: str, status: str, **extra):
    """Create the job record with ``status``, ``updated_at``, a ``ttl`` JOB_TTL_SECONDS ahead and ``extra``."""
    table = _jobs_table()
    if table is None:
        return  # no async jobs table configured (local dev): submit runs synchronously, nothing to store
    now = int(time.time())
    item = {"job_id": job_id, "status": status, "updated_at": now, "ttl": now + JOB_TTL_SECONDS}
    item.update(extra)
    table.put_item(Item=item)


def _update_job(job_id: str, status: str, **extra):
    """Set the job's status, ``updated_at`` and ``extra`` fields unconditionally."""
    table = _jobs_table()
    if table is None:
        return  # no async jobs table configured (local dev)
    expr_names = {"#s": "status"}
    expr_vals = {":s": status, ":u": int(time.time())}
    set_parts = ["#s = :s", "updated_at = :u"]
    for k, v in extra.items():
        expr_names[f"#{k}"] = k
        expr_vals[f":{k}"] = v
        set_parts.append(f"#{k} = :{k}")
    table.update_item(
        Key={"job_id": job_id},
        UpdateExpression="SET " + ", ".join(set_parts),
        ExpressionAttributeNames=expr_names,
        ExpressionAttributeValues=expr_vals,
    )


def _get_job(job_id: str) -> dict | None:
    """Return the job record, or None when it does not exist or no table is configured."""
    table = _jobs_table()
    if table is None:
        return None  # no async jobs table configured (local dev): nothing to poll -> treated as 404
    return table.get_item(Key={"job_id": job_id}).get("Item")


def new_job_fields() -> dict:
    """Return the fields a new job starts with: ``deadline_at``, the epoch second by which it must finish."""
    return {"deadline_at": int(time.time()) + job_deadline_s()}


def _update_if_pending(job_id: str, **fields) -> bool:
    """Set ``fields`` (and updated_at) only while the job is still pending.

    A conditional update, so a heartbeat or a late worker never overwrites an outcome already recorded (done,
    or failed by the poller). Returns False when the job was no longer pending.
    """
    names = {"#s": "status", **{f"#{k}": k for k in fields}}
    values = {":pending": "pending", ":u": int(time.time()), **{f":{k}": v for k, v in fields.items()}}
    sets = ["updated_at = :u", *(f"#{k} = :{k}" for k in fields)]
    try:
        _jobs_table().update_item(
            Key={"job_id": job_id},
            UpdateExpression="SET " + ", ".join(sets),
            ConditionExpression="#s = :pending",
            ExpressionAttributeNames=names,
            ExpressionAttributeValues=values,
        )
        return True
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") == "ConditionalCheckFailedException":
            return False
        raise


def fail_if_pending(job_id: str, error: str) -> bool:
    """Record a pending job as failed with ``error``; return False when it already has an outcome."""
    return _update_if_pending(job_id, status="error", error=error)


def overdue_reason(item: dict, now: float | None = None) -> str | None:
    """Return why a pending job can no longer finish, or None while it still can.

    Past its deadline: the worker never reported (killed at the Lambda timeout, or never started).
    Started but silent for HEARTBEAT_STALE_S: the worker stopped (crash, out of memory).
    """
    now = time.time() if now is None else now
    deadline = item.get("deadline_at")
    if deadline is not None and now > float(deadline):
        return f"Analysis did not complete within {analysis_timeout_s()} seconds"
    if item.get("started_at") is not None and now - float(item.get("updated_at") or 0) > HEARTBEAT_STALE_S:
        return f"Analysis stopped responding (no progress for {HEARTBEAT_STALE_S} seconds)"
    return None


class _Heartbeat:
    """Keeps the job's stage and updated_at current while the worker runs (every HEARTBEAT_INTERVAL_S).

    A failed heartbeat write is logged and never fails the job.
    """

    def __init__(self, job_id: str):
        """Prepare the heartbeat for ``job_id``, at stage "starting". The thread starts when the ``with`` block is entered."""
        self.job_id, self.stage = job_id, "starting"
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._beat, name=f"heartbeat-{job_id[:8]}", daemon=True)

    def report(self, stage: str) -> None:
        """Record ``stage`` on the job now (the progress callback AnalysisRun calls)."""
        self.stage = stage
        self._write()

    def _write(self) -> None:
        """Write the current stage while the job is still pending; a failed write is logged and ignored."""
        try:
            _update_if_pending(self.job_id, stage=self.stage)
        except Exception as exc:  # noqa: BLE001 - a missed heartbeat must not fail the analysis
            logger.warning("analysis_job_heartbeat_failed job_id=%s failure_type=%s", self.job_id, type(exc).__name__)

    def _beat(self) -> None:
        """Write the stage every HEARTBEAT_INTERVAL_S until the ``with`` block exits."""
        while not self._stop.wait(HEARTBEAT_INTERVAL_S):
            self._write()

    def __enter__(self) -> "_Heartbeat":
        """Start the heartbeat thread."""
        self._thread.start()
        return self

    def __exit__(self, *_exc) -> None:
        """Stop the heartbeat thread."""
        self._stop.set()


# ── Dispatch + worker ───────────────────────────────────────────────────────


def _dispatch_analysis_job(job_id: str, request: "Any"):
    """Start the analysis outside the request.

    The request is stored in the results bucket first and the job carries only its id. In Lambda, the
    function invokes itself asynchronously; locally, the worker runs in a background thread. When the invoke
    fails, the stored request is deleted and the error is raised.
    """
    request_json = json.dumps(_json_safe(request.model_dump()), allow_nan=False, default=str, separators=(",", ":"))
    size = payloads.put_request(job_id, request_json)
    logger.info("analysis_request_stored job_id=%s bytes=%d", job_id, size)
    payload = {"_analysis_job": {"job_id": job_id}}
    fn = get_settings().AWS_LAMBDA_FUNCTION_NAME
    if fn:
        global _lambda_client
        if _lambda_client is None:
            _lambda_client = boto3.client("lambda", region_name=resolve_aws_region())
        try:
            _lambda_client.invoke(
                FunctionName=fn,
                InvocationType="Event",  # asynchronous: returns at once
                Payload=json.dumps(payload).encode("utf-8"),
            )
        except Exception:
            payloads.delete_request(job_id)  # no worker will read it
            raise
    else:
        import threading

        threading.Thread(target=_run_analysis_job, args=(payload["_analysis_job"],), daemon=True).start()


def _run_analysis_job(job: dict, context: Any = None):
    """Run the analysis for a job and record its outcome (the worker).

    Invoked by the Lambda's asynchronous self-invocation (``context`` is the Lambda context) or the local
    background thread. The request is read from the results bucket (and deleted there); the result is
    written there first and only then is the job marked done with its size, so a done job always has a
    result to fetch. A done job is served for JOB_TTL_SECONDS from completion. The AI stages get the Lambda's
    remaining time minus the finish reserve, so the worker records its own outcome before it could be
    killed. A heartbeat keeps the job's stage current. A job that is not pending (the poller already failed
    it) is not run.
    """
    job_id = job["job_id"]
    remaining_s = context.get_remaining_time_in_millis() / 1000 if context is not None else None
    if not _update_if_pending(job_id, stage="starting", started_at=int(time.time())):
        logger.warning("analysis_job_skipped_not_pending job_id=%s", job_id)
        return {"job_id": job_id, "status": "skipped"}
    with _Heartbeat(job_id) as heartbeat:
        outcome = _compute_outcome(job_id, remaining_s, heartbeat)
    try:
        if not _update_if_pending(job_id, **outcome):
            logger.warning(
                "analysis_job_outcome_discarded job_id=%s status=%s (job already closed)", job_id, outcome["status"]
            )
            if outcome["status"] == "done":
                payloads.delete_result(job_id)
    except Exception:
        logger.error("analysis_job_error_persist_failed job_id=%s", job_id)
    return {"job_id": job_id, "status": "completed"}


def _compute_outcome(job_id: str, remaining_s: float | None, heartbeat: "_Heartbeat") -> dict:
    """Run the analysis for ``job_id`` and return the job fields recording its outcome (done or error)."""
    # Imported here: analysis_service imports this module.
    from app.models.requests import AnalysisRequest
    from app.services.analysis_service import run_analysis

    try:
        req = AnalysisRequest(**json.loads(payloads.take_request(job_id)))
        result = run_analysis(req, AnalysisRun.starting_now(remaining_s, progress=heartbeat.report))
        size = payloads.put_result(job_id, _serialize_analysis_result(result))
        logger.info("analysis_result_stored job_id=%s bytes=%d", job_id, size)
        return {"status": "done", "result_bytes": size, "ttl": int(time.time()) + JOB_TTL_SECONDS}
    except AnalysisFailed as failed:  # an AI stage failed: record its causes for the UI's Retry
        return {
            "status": "error",
            "error": failed.summary(),
            "failure_json": json.dumps(failed.as_dict(), separators=(",", ":")),
        }
    except AnalysisResultTooLargeError:
        return {
            "status": "error",
            "error": "Analysis result is too large to deliver; reduce input or model configuration size",
        }
    except payloads.PayloadMissing:
        logger.error("analysis_request_missing job_id=%s", job_id)
        return {"status": "error", "error": "Analysis request not found; please run the analysis again"}
    except payloads.PayloadStoreUnavailable:
        return {"status": "error", "error": "Analysis storage is unavailable; please try again"}
    except Exception as exc:  # noqa: BLE001 - persist any failure for the poller
        logger.error("analysis_job_failed job_id=%s failure_type=%s", job_id, type(exc).__name__)
        return {"status": "error", "error": "Analysis failed"}
