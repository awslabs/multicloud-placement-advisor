"""Tests for the analysis time budget, job deadline and heartbeat.

What is tested:
    - src/utils/analysis_budget.py: one setting (ANALYSIS_TIMEOUT_S) drives the AI-stage budget, the
      finish reserve and the job deadline; with no Lambda context (the eval, the synchronous path)
      the budget comes from the configured timeout.
    - job_service: a new job carries its deadline; the worker takes its budget from the Lambda's
      remaining time, reports its stage (heartbeat), records its own outcome, never runs a job that is
      not pending, and never overwrites an outcome already recorded.
    - the poll route: the server (not the browser) fails a pending job that is past its deadline or
      started but silent; a pending job reports its stage and seconds to the deadline.

Why:
    The server owns one deadline derived from one setting, so the browser, the worker and the AI
    stages cannot disagree about when a job has run too long.

How:
    DynamoDB is an in-memory fake that applies our update expressions and the "still pending"
    condition. run_analysis is replaced where the analysis itself is not under test. No AWS calls.
"""

import asyncio
import threading
import time

import pytest
from botocore.exceptions import ClientError
from starlette.requests import Request

from app.routes import analysis as analysis_routes
from app.services import analysis_stages, job_service
from src.utils import analysis_budget as ab


class FakeTable:
    """Just enough DynamoDB: put/get, and update_item with SET + an optional status condition."""

    def __init__(self, items=None):
        self.items = {k: dict(v) for k, v in (items or {}).items()}
        self.lock = threading.Lock()

    def put_item(self, Item):
        with self.lock:
            self.items[Item["job_id"]] = dict(Item)

    def get_item(self, Key):
        with self.lock:
            item = self.items.get(Key["job_id"])
            return {"Item": dict(item)} if item else {}

    def update_item(
        self, Key, UpdateExpression, ExpressionAttributeNames, ExpressionAttributeValues, ConditionExpression=None
    ):
        with self.lock:
            item = self.items.setdefault(Key["job_id"], {"job_id": Key["job_id"]})
            if ConditionExpression == "#s = :pending" and item.get("status") != "pending":
                raise ClientError({"Error": {"Code": "ConditionalCheckFailedException"}}, "UpdateItem")
            for part in UpdateExpression.removeprefix("SET ").split(", "):
                name, value = (p.strip() for p in part.split(" = "))
                item[ExpressionAttributeNames.get(name, name)] = ExpressionAttributeValues[value]


@pytest.fixture
def table(monkeypatch, fake_s3):
    fake = FakeTable()
    fake_s3.put_object(Bucket="results-bucket", Key=f"requests/{JOB}.json", Body=b"{}")  # the stored request
    monkeypatch.setattr(job_service, "_jobs_table", lambda: fake)
    monkeypatch.setattr(job_service, "_get_job", lambda job_id: fake.get_item({"job_id": job_id}).get("Item"))
    return fake


class FakeContext:
    def __init__(self, remaining_ms):
        self.remaining_ms = remaining_ms

    def get_remaining_time_in_millis(self):
        return self.remaining_ms


def _local_request():
    return Request({"type": "http", "method": "GET", "path": "/", "headers": []})


JOB = "c" * 32


# ── One setting drives everything ──────────────────────────────────────────


def test_one_setting_drives_budget_reserve_and_deadline(monkeypatch):
    monkeypatch.delenv("ANALYSIS_TIMEOUT_S", raising=False)
    assert ab.analysis_timeout_s() == 600
    assert ab.default_stage_budget_s() == 600 - ab.FINISH_RESERVE_S
    assert ab.job_deadline_s() == 600 + ab.DISPATCH_GRACE_S
    monkeypatch.setenv("ANALYSIS_TIMEOUT_S", "900")
    assert ab.default_stage_budget_s() == 900 - ab.FINISH_RESERVE_S
    monkeypatch.setenv("ANALYSIS_TIMEOUT_S", "nonsense")
    assert ab.analysis_timeout_s() == ab.DEFAULT_ANALYSIS_TIMEOUT_S


def test_no_lambda_context_uses_the_configured_timeout_as_in_the_eval(monkeypatch):
    monkeypatch.delenv("ANALYSIS_TIMEOUT_S", raising=False)
    assert 538 <= ab.AnalysisRun.starting_now().stage_budget_s() <= 540
    assert analysis_stages.STAGES_TIMEOUT_S == 540


def test_the_lambdas_remaining_time_sets_the_budget():
    assert 238 <= ab.AnalysisRun.starting_now(remaining_s=300).stage_budget_s() <= 240
    assert ab.AnalysisRun.starting_now(remaining_s=30).stage_budget_s() == 0.0


# ── Submit and worker ─────────────────────────────────────────────────────────


def test_a_new_job_carries_its_deadline():
    before = int(time.time())
    assert (
        before + ab.job_deadline_s() <= job_service.new_job_fields()["deadline_at"] <= before + ab.job_deadline_s() + 1
    )


def test_worker_uses_remaining_time_reports_stages_and_records_done(table, monkeypatch):
    table.put_item({"job_id": JOB, "status": "pending"})
    seen = {}

    def fake_run(request, run):
        seen["budget"] = run.stage_budget_s()
        run.progress("ai_stages")
        seen["stage_during"] = table.items[JOB]["stage"]
        return _Result()

    monkeypatch.setattr("app.services.analysis_service.run_analysis", fake_run)
    monkeypatch.setattr("app.models.requests.AnalysisRequest", lambda **kw: object())
    job_service._run_analysis_job({"job_id": JOB}, FakeContext(remaining_ms=600_000))
    assert 538 <= seen["budget"] <= 540
    assert seen["stage_during"] == "ai_stages"
    assert table.items[JOB]["status"] == "done" and "started_at" in table.items[JOB]


def test_worker_does_not_run_a_job_that_is_no_longer_pending(table, monkeypatch):
    table.put_item({"job_id": JOB, "status": "error", "error": "Analysis did not complete within 600 seconds"})
    ran = []
    monkeypatch.setattr("app.services.analysis_service.run_analysis", lambda *a: ran.append(1))
    assert job_service._run_analysis_job({"job_id": JOB})["status"] == "skipped"
    assert ran == [] and table.items[JOB]["status"] == "error"


def test_a_late_worker_never_overwrites_an_outcome_already_recorded(table, monkeypatch):
    table.put_item({"job_id": JOB, "status": "pending"})

    def fake_run(request, run):
        job_service.fail_if_pending(JOB, "Analysis stopped responding")  # the poller gave up meanwhile
        return _Result()

    monkeypatch.setattr("app.services.analysis_service.run_analysis", fake_run)
    monkeypatch.setattr("app.models.requests.AnalysisRequest", lambda **kw: object())
    job_service._run_analysis_job({"job_id": JOB})
    assert table.items[JOB]["status"] == "error" and "result_bytes" not in table.items[JOB]


def test_worker_failure_is_recorded_by_the_worker(table, monkeypatch):
    table.put_item({"job_id": JOB, "status": "pending"})

    def boom(request, run):
        raise RuntimeError("secret answer text")

    monkeypatch.setattr("app.services.analysis_service.run_analysis", boom)
    monkeypatch.setattr("app.models.requests.AnalysisRequest", lambda **kw: object())
    job_service._run_analysis_job({"job_id": JOB})
    assert table.items[JOB]["status"] == "error" and table.items[JOB]["error"] == "Analysis failed"


def test_heartbeat_keeps_the_job_fresh_while_running(table, monkeypatch):
    table.put_item({"job_id": JOB, "status": "pending", "updated_at": 0})
    monkeypatch.setattr(job_service, "HEARTBEAT_INTERVAL_S", 0.01)
    with job_service._Heartbeat(JOB) as beat:
        beat.report("scoring")
        time.sleep(0.05)
    assert table.items[JOB]["stage"] == "scoring" and table.items[JOB]["updated_at"] > 0


# ── Poll: the server decides ────────────────────────────────────────────────


def test_poll_fails_a_job_past_its_deadline(table):
    table.put_item({"job_id": JOB, "status": "pending", "deadline_at": int(time.time()) - 1})
    response = asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert response["status"] == "error" and "did not complete within" in response["detail"]
    assert table.items[JOB]["status"] == "error"


def test_poll_fails_a_started_job_whose_heartbeat_stopped(table):
    now = int(time.time())
    table.put_item(
        {
            "job_id": JOB,
            "status": "pending",
            "deadline_at": now + 300,
            "started_at": now - 200,
            "updated_at": now - job_service.HEARTBEAT_STALE_S - 5,
        }
    )
    response = asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert response["status"] == "error" and "stopped responding" in response["detail"]


def test_a_queued_job_is_not_failed_for_silence_before_its_deadline(table):
    now = int(time.time())
    table.put_item({"job_id": JOB, "status": "pending", "deadline_at": now + 300, "updated_at": now - 500})
    assert asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))["status"] == "pending"


def test_poll_reports_stage_and_seconds_to_the_deadline(table):
    now = int(time.time())
    table.put_item(
        {
            "job_id": JOB,
            "status": "pending",
            "deadline_at": now + 300,
            "started_at": now,
            "updated_at": now,
            "stage": "ai_stages",
        }
    )
    response = asyncio.run(analysis_routes.get_analysis(JOB, _local_request()))
    assert response["status"] == "pending" and response["stage"] == "ai_stages"
    assert 298 <= response["deadline_in_s"] <= 300


class _Result:
    """Stands in for AnalysisResponse: only model_dump is used when storing the job."""

    def model_dump(self):
        return {"overall_score": 1.0}
