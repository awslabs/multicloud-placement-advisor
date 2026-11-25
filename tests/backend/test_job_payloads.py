"""Tests for the S3 claim-check of analysis job payloads (app/services/job_payload_store.py, job_service, poll route).

What is tested:
    - dispatch stores the request in the results bucket and the async invoke carries only the job id;
      a failed invoke deletes the stored request; a failed store fails the dispatch.
    - the worker reads the request (and deletes it), writes the result to S3 before marking the job done,
      records only the size, and refreshes the job's ttl so the result is served for JOB_TTL_SECONDS.
    - a 2 MB result, far above the DynamoDB item limit, is stored and served by the poll.
    - failures: a failed result write marks the job error with no pointer and no object; a missing request
      is a clear error; a late worker whose outcome is discarded deletes its result object.
    - the poll: serves the result from S3; a missing object is a clear error; an expired job is refused (404)
      and its result object deleted; keys come only from the job id.

Why:
    The async invoke payload (1 MB) and a DynamoDB item (400 KB) are too small for real requests and
    results, so both are stored in S3 and neither travels in the invoke payload or the job record.

How:
    In-memory DynamoDB (FakeTable from test_job_deadline) and S3 (fake_s3 fixture in conftest). The analysis
    itself and AnalysisRequest are replaced; no AWS calls.
"""

import asyncio
import json
import time

import pytest
from fastapi import HTTPException

from app.routes import analysis as analysis_routes
from app.services import job_payload_store as payloads
from app.services import job_service
from tests.backend.test_job_deadline import FakeContext, FakeTable, _local_request

JOB = "d" * 32
BUCKET = "results-bucket"
REQUEST_KEY = f"requests/{JOB}.json"
RESULT_KEY = f"results/{JOB}.json"


class _Request:
    """Stands in for AnalysisRequest at dispatch: only model_dump is used."""

    def __init__(self, data):
        self.data = data

    def model_dump(self):
        return self.data


class _Result:
    def __init__(self, payload):
        self.payload = payload

    def model_dump(self):
        return self.payload


@pytest.fixture
def table(monkeypatch):
    fake = FakeTable()
    monkeypatch.setattr(job_service, "_jobs_table", lambda: fake)
    monkeypatch.setattr(job_service, "_get_job", lambda job_id: fake.get_item({"job_id": job_id}).get("Item"))
    return fake


@pytest.fixture
def run_worker(monkeypatch, table, fake_s3):
    """Run the worker for JOB with ``run_analysis`` returning ``payload``; returns the request the analysis saw."""
    seen = {}

    def _run(payload, *, before=None):
        def fake_run(request, run):
            seen["request"] = request
            if before:
                before()
            return _Result(payload)

        monkeypatch.setattr("app.services.analysis_service.run_analysis", fake_run)
        monkeypatch.setattr("app.models.requests.AnalysisRequest", lambda **kw: kw)
        job_service._run_analysis_job({"job_id": JOB}, FakeContext(remaining_ms=600_000))
        return seen.get("request")

    return _run


# ── Dispatch ────────────────────────────────────────────────────────────────


class _FakeLambda:
    def __init__(self, fail=False):
        self.calls, self.fail = [], fail

    def invoke(self, **kwargs):
        if self.fail:
            raise RuntimeError("invoke refused")
        self.calls.append(kwargs)


def test_dispatch_stores_the_request_and_invokes_with_only_the_job_id(monkeypatch, fake_s3):
    fake_lambda = _FakeLambda()
    monkeypatch.setenv("AWS_LAMBDA_FUNCTION_NAME", "fn")
    monkeypatch.setattr(job_service, "_lambda_client", fake_lambda)
    job_service._dispatch_analysis_job(JOB, _Request({"question_responses": {"Q1": "x" * 900_000}}))
    stored = json.loads(fake_s3.objects[(BUCKET, REQUEST_KEY)])
    assert stored["question_responses"]["Q1"] == "x" * 900_000
    (call,) = fake_lambda.calls
    assert json.loads(call["Payload"]) == {"_analysis_job": {"job_id": JOB}}  # no request in the payload
    assert call["InvocationType"] == "Event"


def test_a_failed_invoke_deletes_the_stored_request(monkeypatch, fake_s3):
    monkeypatch.setenv("AWS_LAMBDA_FUNCTION_NAME", "fn")
    monkeypatch.setattr(job_service, "_lambda_client", _FakeLambda(fail=True))
    with pytest.raises(RuntimeError):
        job_service._dispatch_analysis_job(JOB, _Request({"a": 1}))
    assert fake_s3.keys() == []


def test_a_failed_request_store_fails_the_dispatch_before_invoking(monkeypatch, fake_s3):
    fake_lambda = _FakeLambda()
    fake_s3.fail["put_object"] = "AccessDenied"
    monkeypatch.setenv("AWS_LAMBDA_FUNCTION_NAME", "fn")
    monkeypatch.setattr(job_service, "_lambda_client", fake_lambda)
    with pytest.raises(payloads.PayloadStoreUnavailable):
        job_service._dispatch_analysis_job(JOB, _Request({"a": 1}))
    assert fake_lambda.calls == []


def test_no_results_bucket_fails_the_dispatch(monkeypatch, fake_s3):
    monkeypatch.delenv("RESULTS_BUCKET")
    with pytest.raises(payloads.PayloadStoreUnavailable):
        job_service._dispatch_analysis_job(JOB, _Request({"a": 1}))


# ── Worker ──────────────────────────────────────────────────────────────────


def _pending_with_request(table, fake_s3, request=None):
    table.put_item({"job_id": JOB, "status": "pending", "ttl": int(time.time()) + 60})
    fake_s3.put_object(Bucket=BUCKET, Key=REQUEST_KEY, Body=json.dumps(request or {"answers": "a"}).encode())


def test_worker_reads_and_deletes_the_request_then_stores_the_result_first(table, fake_s3, run_worker, monkeypatch):
    _pending_with_request(table, fake_s3, {"answers": "stored text"})
    order = []
    real_put, real_update = payloads.put_result, job_service._update_if_pending
    monkeypatch.setattr(payloads, "put_result", lambda *a: order.append("put_result") or real_put(*a))
    monkeypatch.setattr(
        job_service,
        "_update_if_pending",
        lambda job_id, **f: (order.append(f.get("status")) if "status" in f else None) or real_update(job_id, **f),
    )
    seen = run_worker({"overall_score": 61.0})
    assert seen == {"answers": "stored text"}
    assert REQUEST_KEY not in fake_s3.keys()  # deleted once read
    assert order == ["put_result", "done"]  # stored before the job is marked done
    item = table.items[JOB]
    assert item["status"] == "done" and item["result_bytes"] == len(fake_s3.objects[(BUCKET, RESULT_KEY)])
    assert "result_json" not in item
    assert (
        item["ttl"] >= int(time.time()) + job_service.JOB_TTL_SECONDS - 2
    )  # served for JOB_TTL_SECONDS (default 3600) from completion


def test_a_2mb_result_is_stored_and_served_by_the_poll(table, fake_s3, run_worker):
    _pending_with_request(table, fake_s3)
    big = {"overall_score": 70.0, "detail": "r" * 2_000_000}
    run_worker(big)
    assert table.items[JOB]["result_bytes"] > 2_000_000
    response = asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert response["status"] == "done" and response["result"] == big


def test_a_failed_result_write_marks_the_job_error_with_no_pointer(table, fake_s3, run_worker):
    _pending_with_request(table, fake_s3)
    fake_s3.fail["put_object"] = "SlowDown"
    run_worker({"overall_score": 1.0})
    item = table.items[JOB]
    assert item["status"] == "error" and "storage is unavailable" in item["error"]
    assert "result_bytes" not in item and RESULT_KEY not in fake_s3.keys()


def test_a_missing_request_is_a_clear_error(table, fake_s3, run_worker):
    table.put_item({"job_id": JOB, "status": "pending"})
    run_worker({"overall_score": 1.0})
    assert table.items[JOB]["status"] == "error"
    assert table.items[JOB]["error"] == "Analysis request not found; please run the analysis again"


def test_a_late_worker_deletes_the_result_it_cannot_record(table, fake_s3, run_worker):
    _pending_with_request(table, fake_s3)
    run_worker({"overall_score": 1.0}, before=lambda: job_service.fail_if_pending(JOB, "Analysis stopped responding"))
    assert table.items[JOB]["status"] == "error"
    assert RESULT_KEY not in fake_s3.keys()


# ── Poll ────────────────────────────────────────────────────────────────────


def test_poll_reports_a_missing_result_object_clearly(table, fake_s3):
    table.put_item({"job_id": JOB, "status": "done", "result_bytes": 10, "ttl": int(time.time()) + 600})
    response = asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert response == {
        "status": "error",
        "detail": "Analysis result is no longer available; please run the analysis again",
    }


def test_poll_refuses_an_expired_job_and_deletes_its_result(table, fake_s3):
    table.put_item({"job_id": JOB, "status": "done", "result_bytes": 2, "ttl": int(time.time()) - 1})
    fake_s3.put_object(Bucket=BUCKET, Key=RESULT_KEY, Body=b"{}")
    with pytest.raises(HTTPException) as refused:
        asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert refused.value.status_code == 404
    assert fake_s3.keys() == []


def test_poll_refuses_an_expired_pending_job(table, fake_s3):
    table.put_item({"job_id": JOB, "status": "pending", "ttl": int(time.time()) - 1})
    with pytest.raises(HTTPException) as refused:
        asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert refused.value.status_code == 404


def test_poll_storage_outage_is_a_503_not_a_lost_result(table, fake_s3):
    table.put_item({"job_id": JOB, "status": "done", "result_bytes": 2, "ttl": int(time.time()) + 600})
    fake_s3.put_object(Bucket=BUCKET, Key=RESULT_KEY, Body=b"{}")
    fake_s3.fail["get_object"] = "InternalError"
    with pytest.raises(HTTPException) as unavailable:
        asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert unavailable.value.status_code == 503
    assert RESULT_KEY in fake_s3.keys()


def test_keys_come_only_from_the_job_id():
    assert payloads.request_key(JOB) == REQUEST_KEY and payloads.result_key(JOB) == RESULT_KEY
