"""S3 store for analysis job payloads (the "claim check" pattern: the job carries only a key to its data).

An analysis job runs for minutes, so the submit route answers at once and the browser polls (the API Gateway
HTTP API cuts a request off at 30 s). The request and the result are too large to travel with the job: the
async Lambda invoke payload is capped at 1 MB and a DynamoDB item at 400 KB. So both live in the results
bucket, and the job carries only its id; the keys are derived from the id and never read from an event
(AWS pattern: store large values in S3, keep the pointer in DynamoDB).

Retention: the worker deletes the request as soon as it has read it; a result is served for JOB_TTL_SECONDS
after the job completes and is then deleted by the poll; the bucket's lifecycle rule removes anything left.
Callers: job_service (put/take the request, put the result) and routes/analysis.py (get/delete the result).
"""

import logging

import boto3
from botocore.exceptions import ClientError

from app.settings import get_settings
from src.utils.aws_runtime_config import resolve_aws_region

logger = logging.getLogger(__name__)

REQUEST_PREFIX = "requests/"
RESULT_PREFIX = "results/"
_MISSING_CODES = {"NoSuchKey", "404"}

_s3 = None


class PayloadStoreUnavailable(RuntimeError):
    """Raised when no results bucket is configured, or S3 refused the operation."""


class PayloadMissing(LookupError):
    """Raised when the object for this job is not in the bucket (never written, already read, or expired)."""


def request_key(job_id: str) -> str:
    """Return the S3 key of the analysis request for ``job_id``."""
    return f"{REQUEST_PREFIX}{job_id}.json"


def result_key(job_id: str) -> str:
    """Return the S3 key of the analysis result for ``job_id``."""
    return f"{RESULT_PREFIX}{job_id}.json"


def _bucket() -> str:
    """Return the RESULTS_BUCKET setting; raise PayloadStoreUnavailable when it is not set."""
    bucket = get_settings().RESULTS_BUCKET
    if not bucket:
        raise PayloadStoreUnavailable("RESULTS_BUCKET is not configured")
    return bucket


def _s3_client():
    """Return the S3 client (created once per process)."""
    global _s3
    if _s3 is None:
        _s3 = boto3.client("s3", region_name=resolve_aws_region())
    return _s3


def _put(key: str, body: str) -> int:
    """Write ``body`` (JSON text) under ``key``; return the size in bytes."""
    data = body.encode("utf-8")
    try:
        _s3_client().put_object(Bucket=_bucket(), Key=key, Body=data, ContentType="application/json")
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "unknown")
        logger.error("job_payload_put_failed key=%s code=%s", key, code)
        raise PayloadStoreUnavailable(f"could not store {key}") from exc
    return len(data)


def _get(key: str) -> str:
    """Read the JSON text under ``key``; raise PayloadMissing when there is none."""
    try:
        response = _s3_client().get_object(Bucket=_bucket(), Key=key)
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "unknown")
        if code in _MISSING_CODES:
            raise PayloadMissing(key) from exc
        logger.error("job_payload_get_failed key=%s code=%s", key, code)
        raise PayloadStoreUnavailable(f"could not read {key}") from exc
    return response["Body"].read().decode("utf-8")


def _delete(key: str) -> bool:
    """Delete ``key``; return False (logged) when S3 refuses. The bucket's lifecycle rule is the backstop."""
    try:
        _s3_client().delete_object(Bucket=_bucket(), Key=key)
        return True
    except (ClientError, PayloadStoreUnavailable) as exc:
        logger.warning("job_payload_delete_failed key=%s failure_type=%s", key, type(exc).__name__)
        return False


def put_request(job_id: str, request_json: str) -> int:
    """Store the analysis request for ``job_id``; return its size in bytes."""
    return _put(request_key(job_id), request_json)


def take_request(job_id: str) -> str:
    """Read the analysis request for ``job_id`` and delete it: nothing needs it once the worker has it."""
    body = _get(request_key(job_id))
    _delete(request_key(job_id))
    return body


def put_result(job_id: str, result_json: str) -> int:
    """Store the analysis result for ``job_id``; return its size in bytes."""
    return _put(result_key(job_id), result_json)


def get_result(job_id: str) -> str:
    """Read the analysis result for ``job_id``; raise PayloadMissing when it is not there."""
    return _get(result_key(job_id))


def delete_result(job_id: str) -> bool:
    """Delete the analysis result for ``job_id`` (expired, or its outcome was discarded)."""
    return _delete(result_key(job_id))


def delete_request(job_id: str) -> bool:
    """Delete the analysis request for ``job_id`` (dispatch failed, so no worker will read it)."""
    return _delete(request_key(job_id))
