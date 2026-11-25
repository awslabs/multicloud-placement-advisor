"""Tests for POST /api/v1/reports/audit-pdf (app/routes/reports.py).

What is tested:
    - a saved, accepted report returns application/pdf as an attachment with a safe file name, no caching,
      and the response is not wrapped in the JSON envelope;
    - the attached data is the report as validated (scenario, result, configuration, review edits);
    - 401 without a principal when auth is on; 400 for a review-stage result, an unknown field, a missing
      part; 413 when the PDF is too large to return; 503 when the renderer is not installed;
    - with WeasyPrint installed: a real render through the route.

Why:
    The route is the only way the audit PDF is produced. It runs behind the API's JWT authorizer and must
    also refuse unauthenticated calls itself, and refuse anything it cannot print faithfully.
"""

import json
from pathlib import Path

import pytest
from conftest import client_as
from fastapi.testclient import TestClient

from app import main
from app.routes import reports
from app.services import audit_pdf
from app.services import audit_report as view

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).parent / "fixtures" / "audit_report_concentration_risk.json"
CONFIG_FILES = ("model_config", "factors", "drivers", "questions", "requirements", "synergies")
URL = "/api/v1/reports/audit-pdf"
client = TestClient(main.app)


def _report():
    report = json.loads(FIXTURE.read_text())
    report["model_configuration"] = {n: json.loads((ROOT / "data" / f"{n}.json").read_text()) for n in CONFIG_FILES}
    report["exported_at"] = "2026-11-14T12:00:00Z"
    return report


@pytest.fixture
def captured(monkeypatch):
    """Replace the renderer with a stub that records what it was given."""
    seen = {}

    def fake_render(inputs, report_json):
        seen.update(inputs=inputs, report_json=report_json)
        return b"%PDF-1.7 stub", {"pages": 1, "bytes": 13, "fingerprint": view.sha256(report_json), "seconds": 0.0}

    monkeypatch.setattr(audit_pdf, "render_pdf", fake_render)
    return seen


def test_an_accepted_report_downloads_as_a_pdf(captured):
    report = _report()
    report["workload_context"]["name"] = 'Payments "Core" / EU'
    response = client.post(URL, json=report)
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    disposition = response.headers["content-disposition"]
    assert disposition.startswith('attachment; filename="audit-report-payments-core-eu-') and disposition.endswith(
        '.pdf"'
    )
    assert response.headers["cache-control"] == "no-store"
    assert response.content == b"%PDF-1.7 stub"


def test_the_attachment_is_the_report_as_validated(captured):
    report = _report()
    report["review_edits"] = {"factors": [], "requirements": [], "gravity": []}
    client.post(URL, json=report)
    attached = json.loads(captured["report_json"])
    assert attached["review_edits"] == report["review_edits"]
    assert attached["analysis_results"] == report["analysis_results"]
    assert attached["model_configuration"] == report["model_configuration"]
    assert attached["workload_context"]["name"] == "Complex"
    inputs = captured["inputs"]
    # The PDF names providers from the workload's saved names, never from the provider list in config.
    from app.services import audit_report as view

    assert view._Names(inputs)("azure") == inputs.workload["provider_labels"]["azure"]
    assert inputs.result["model_configuration"] == report["model_configuration"]


def test_auth_on_without_a_principal_is_refused(monkeypatch, captured):
    monkeypatch.setenv("AUTH_ENABLED", "true")
    assert client.post(URL, json=_report()).status_code == 401
    assert captured == {}
    assert client_as({"sub": "user-1"}).post(URL, json=_report()).status_code == 200


@pytest.mark.parametrize(
    "change",
    [
        lambda r: r["analysis_results"].update(stage="review"),
        lambda r: r.update(unexpected="x"),
        lambda r: r.pop("analysis_results"),
        lambda r: r["workload_context"].update(current_provider=7),
    ],
)
def test_an_invalid_report_is_refused(change, captured):
    report = _report()
    change(report)
    assert client.post(URL, json=report).status_code == 400
    assert captured == {}


def test_a_pdf_too_large_to_return_is_refused(monkeypatch):
    monkeypatch.setattr(
        audit_pdf,
        "render_pdf",
        lambda *_: (b"%PDF", {"bytes": reports.MAX_AUDIT_PDF_BYTES + 1, "fingerprint": "0" * 64}),
    )
    assert client.post(URL, json=_report()).status_code == 413


def test_a_missing_renderer_is_503(monkeypatch):
    def unavailable(*_):
        raise audit_pdf.RendererUnavailable("not installed")

    monkeypatch.setattr(audit_pdf, "render_pdf", unavailable)
    response = client.post(URL, json=_report())
    assert response.status_code == 503


def test_a_real_render_through_the_route():
    try:
        audit_pdf._weasyprint()
    except audit_pdf.RendererUnavailable:
        pytest.skip("WeasyPrint or its native libraries are not installed")
    response = client.post(URL, json=_report())
    assert response.status_code == 200 and response.content.startswith(b"%PDF-")
    assert len(response.content) < reports.MAX_AUDIT_PDF_BYTES
