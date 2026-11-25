"""Audit PDF route: POST /api/v1/reports/audit-pdf returns the saved report as a PDF/A-3b download.

The body is the report Results' "Download Full Report" writes. The PDF is rendered in this request (about a
second for a typical report) and returned as the response body, so nothing is stored. The whole report, as
validated, is attached to the PDF as ``report.json`` and its SHA-256 is printed as the report fingerprint.
The route requires a caller (security.require_caller).
"""

import logging
import re
from datetime import UTC, datetime
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Response

from app.models.requests import AuditReportRequest
from app.models.responses import AnalysisResponse
from app.security import require_caller
from app.services import audit_pdf
from app.services import audit_report as view

logger = logging.getLogger(__name__)

router = APIRouter(dependencies=[Depends(require_caller)])

# Lambda's synchronous response limit is 6 MB and a binary body is base64-encoded (4/3 larger), so a PDF
# over 4.5 MB could not be returned.
MAX_AUDIT_PDF_BYTES = 4_500_000
FILENAME_SLUG = re.compile(r"[^a-z0-9]+")
MAX_SLUG_CHARS = 60


def _inputs(body: AuditReportRequest, now: datetime) -> view.ReportInputs:
    """Build the report view inputs: the result parsed as an AnalysisResponse, with the attached configuration."""
    result: dict[str, Any] = AnalysisResponse(**body.analysis_results).model_dump()
    result["model_configuration"] = body.model_configuration or {}
    return view.ReportInputs(
        workload=body.workload_context.model_dump(exclude_none=True),
        question_responses=[q.model_dump(exclude_none=True) for q in body.question_responses],
        priorities=body.driver_priorities.model_dump(),
        result=result,
        generated_at=now.strftime("%d %b %Y %H:%M UTC"),
    )


def _filename(workload_name: str, now: datetime) -> str:
    """Return the download name: ``audit-report-<workload slug>-<date>.pdf`` ("unnamed" for an empty slug)."""
    slug = FILENAME_SLUG.sub("-", workload_name.lower()).strip("-")[:MAX_SLUG_CHARS].strip("-") or "unnamed"
    return f"audit-report-{slug}-{now:%Y-%m-%d}.pdf"


@router.post("/api/v1/reports/audit-pdf", response_class=Response)
def create_audit_pdf(body: AuditReportRequest) -> Response:
    """Render the audit PDF for a saved, accepted report and return it as a file download.

    A sync handler: WeasyPrint is CPU-bound, so FastAPI runs it in its thread pool.
    Errors: 400 for an invalid or unaccepted report, 413 when the PDF is too large to return, 503 when the
    renderer is not installed.
    """
    now = datetime.now(UTC)
    report = body.model_dump(mode="json", exclude_unset=True)
    try:
        pdf, facts = audit_pdf.render_pdf(_inputs(body, now), view.canonical_json(report))
    except audit_pdf.RendererUnavailable as exc:
        logger.error("audit_pdf_unavailable error=%s", exc.__cause__)
        raise HTTPException(status_code=503, detail="The PDF renderer is not available") from exc
    if facts["bytes"] > MAX_AUDIT_PDF_BYTES:
        logger.warning("audit_pdf_too_large bytes=%d", facts["bytes"])
        raise HTTPException(status_code=413, detail="The PDF is too large to download")
    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="{_filename(body.workload_context.name, now)}"',
            "Cache-Control": "no-store",
        },
    )
