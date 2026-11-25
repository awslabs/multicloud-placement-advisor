"""Tests for job_service.py: DynamoDB job-record reads and writes, serialisation, and the deliverable size bound.

What is tested:
    - _put_job / create flow: UUID format, DynamoDB put_item structure
    - _get_job / poll flow: pending status, completed with result, not-found
    - _update_job / record outcome: update_item call with the outcome fields
    - _serialize_analysis_result: a result too large to deliver in the poll response is rejected

Why:
    The job service is the async bridge between API Gateway (submit/poll) and the
    Lambda worker. Correct DynamoDB interaction is critical for the job lifecycle.
    The request and result themselves live in S3 (tests/backend/test_job_payloads.py).

How:
    The DynamoDB table is mocked at the _jobs_table() level. All tests exercise the
    actual serialization and validation logic. No real DynamoDB calls are made.

What is NOT covered:
    - Dispatch, worker, S3 payloads and expiry: tests/backend/test_job_payloads.py, test_job_deadline.py
"""

import uuid
from unittest.mock import MagicMock, patch

import pytest
from pydantic import BaseModel

from app.models.requests import MAX_DELIVERABLE_RESULT_BYTES
from app.services.job_service import (
    AnalysisResultTooLargeError,
    _get_job,
    _put_job,
    _serialize_analysis_result,
    _update_job,
)


class _FakeAnalysisResult(BaseModel):
    """Minimal Pydantic model to exercise _serialize_analysis_result."""

    overall_score: float
    data: str = ""


def test_create_job_returns_job_id():
    """_put_job accepts a UUID-format job_id and succeeds."""
    job_id = str(uuid.uuid4())
    mock_table = MagicMock()

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        _put_job(job_id, "pending")

    parsed = uuid.UUID(job_id)
    assert str(parsed) == job_id
    mock_table.put_item.assert_called_once()


def test_create_job_writes_to_dynamodb():
    """put_item is called with correct structure including job_id, status, ttl."""
    job_id = "test-job-001"
    mock_table = MagicMock()

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        _put_job(job_id, "pending")

    call_kwargs = mock_table.put_item.call_args[1]
    item = call_kwargs["Item"]
    assert item["job_id"] == "test-job-001"
    assert item["status"] == "pending"
    assert "updated_at" in item
    assert "ttl" in item
    assert item["ttl"] > item["updated_at"]


def test_poll_job_returns_status():
    """get_item returning a pending job returns the item dict."""
    mock_table = MagicMock()
    mock_table.get_item.return_value = {"Item": {"job_id": "job-123", "status": "pending", "updated_at": 1000}}

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        result = _get_job("job-123")

    assert result["status"] == "pending"


def test_poll_job_completed_includes_result():
    """get_item returning a done job gives the job record: status and result size, no result body
    (the result is in S3)."""
    mock_table = MagicMock()
    mock_table.get_item.return_value = {"Item": {"job_id": "job-456", "status": "done", "result_bytes": 2048}}

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        result = _get_job("job-456")

    assert result["status"] == "done"
    assert result["result_bytes"] == 2048
    assert "result_json" not in result


def test_poll_job_not_found_returns_none():
    """get_item with no Item key returns None."""
    mock_table = MagicMock()
    mock_table.get_item.return_value = {}  # no "Item" key

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        result = _get_job("nonexistent-job")

    assert result is None


def test_store_result_updates_item():
    """_update_job calls update_item with the outcome fields (the result itself is in S3)."""
    mock_table = MagicMock()

    with patch("app.services.job_service._jobs_table", return_value=mock_table):
        _update_job("job-789", "done", result_bytes=1234)

    mock_table.update_item.assert_called_once()
    call_kwargs = mock_table.update_item.call_args[1]
    assert call_kwargs["Key"] == {"job_id": "job-789"}
    assert ":s" in call_kwargs["ExpressionAttributeValues"]
    assert call_kwargs["ExpressionAttributeValues"][":s"] == "done"
    assert call_kwargs["ExpressionAttributeValues"][":result_bytes"] == 1234


def test_result_size_bounded():
    """A result larger than the poll response can deliver is rejected before it is stored."""
    oversized_data = "x" * (MAX_DELIVERABLE_RESULT_BYTES + 1000)
    oversized_result = _FakeAnalysisResult(overall_score=50.0, data=oversized_data)

    with pytest.raises(AnalysisResultTooLargeError):
        _serialize_analysis_result(oversized_result)
