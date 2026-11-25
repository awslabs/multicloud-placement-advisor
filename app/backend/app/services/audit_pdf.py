"""Render the audit report to a PDF/A-3b file with the report's data attached (WeasyPrint, server-side).

The PDF is built from ``templates/audit_report.html.j2`` (Jinja2, autoescaped: answers and AI text are
untrusted) with the values from ``services/audit_report.py``. WeasyPrint loads no resource but ``data:`` URIs:
the template references none, and anything else (a URL inside a user's answer, for example) fails the render
rather than being fetched. Request data never reaches WeasyPrint's ``stylesheets`` or metadata options.

The contents table prints the pages each section spans (so a reader can print the report without its
appendices). The whole report is laid out once, which gives the page each section starts on; then only the
cover is laid out again with those numbers and replaces the first page. The cover's content does not depend
on the page numbers' width (one page, fixed rows), so the other pages keep their numbers.

The entry point is ``render_pdf``, called by routes/reports.py.
"""

from __future__ import annotations

import logging
import time
from functools import lru_cache
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

from app.services import audit_report as view

logger = logging.getLogger(__name__)

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
ATTACHMENT_NAME = "report.json"
PDF_VARIANT = "pdf/a-3b"
SECTIONS: list[tuple[str, str, str]] = [
    ("Report", "1. Executive summary", "executive"),
    ("Report", "2. Readiness considerations", "readiness"),
    ("Report", "3. Provider gravity", "gravity"),
    ("Appendix", "Appendix A. Answers given", "appendix-a"),
    ("Appendix", "Appendix B. Methods, configuration and record", "appendix-b"),
    ("Appendix", "Appendix C. Embedded data and verification", "appendix-c"),
]


class RendererUnavailable(RuntimeError):
    """Raised when WeasyPrint or its native libraries are not installed (for example locally without Pango)."""


@lru_cache(maxsize=1)
def _template_env() -> Environment:
    """Return the Jinja2 environment for the templates directory, with autoescaping for .html and .j2 (cached)."""
    # nosemgrep: direct-use-of-jinja2 - no Flask here; autoescape is on for .html/.j2 and the output is a PDF
    return Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )


def _weasyprint():
    """Import WeasyPrint lazily: only this route needs it, so other routes' cold starts don't pay for it."""
    try:
        import weasyprint  # noqa: PLC0415
        from weasyprint.urls import FatalURLFetchingError, URLFetcher  # noqa: PLC0415
    except (ImportError, OSError) as exc:  # OSError: the native libraries could not be loaded
        raise RendererUnavailable("the PDF renderer is not available in this environment") from exc
    return weasyprint, URLFetcher, FatalURLFetchingError


def _fetcher():
    """Return a WeasyPrint URL fetcher that allows ``data:`` URIs only."""
    _, url_fetcher, fatal = _weasyprint()

    class DataOnly(url_fetcher):
        """Allow ``data:`` URIs only; any other resource fails the render instead of being fetched."""

        def fetch(self, url, headers=None):  # noqa: D102 - WeasyPrint's fetcher interface
            if not str(url).startswith("data:"):
                raise fatal(f"resource blocked: {str(url)[:80]}")
            return super().fetch(url, headers)

    return DataOnly(allowed_protocols={"data"}, allow_redirects=False)


def _contents(starts: dict[str, int], total: int) -> tuple[list[list[str]], str]:
    """Return the contents rows (part, section, page range) and the pages to print without the appendices."""
    rows = []
    for i, (part, title, anchor) in enumerate(SECTIONS):
        first = starts.get(anchor, 0)
        last = (starts.get(SECTIONS[i + 1][2], total + 1) - 1) if i + 1 < len(SECTIONS) else total
        rows.append([part, title, str(first) if last <= first else f"{first}–{last}"])
    report_end = starts.get("appendix-a", total + 1) - 1
    return rows, f"1–{report_end}"


def _html(values: dict[str, Any], contents: list[list[str]], report_pages: str, total_pages: int = 0) -> str:
    """Return the report's HTML; with ``total_pages``, the cover only, its footer printing that page total."""
    # The stylesheet is this package's own file, so it is marked safe (autoescaping would turn its quotes and
    # ">" selectors into entities). The only value put into it is the fingerprint, checked to be hex.
    fingerprint = values["fingerprint"][:16]
    if not all(c in "0123456789abcdef" for c in fingerprint):
        raise ValueError("fingerprint must be lowercase hex")
    css = (TEMPLATES / "audit_report.css").read_text(encoding="utf-8").replace("FINGERPRINT", fingerprint)
    if total_pages:
        css = css.replace("counter(pages)", f'"{int(total_pages)}"')
    return (
        _template_env()
        .get_template("audit_report.html.j2")
        .render(
            # nosemgrep: explicit-unescape-with-markup - css is this package's own file; its one value is checked hex
            v=values,
            css=Markup(css),
            contents=contents,
            report_pages=report_pages,
            methods=view.METHODS,
            cover_only=bool(total_pages),
        )
    )


def _section_pages(document) -> dict[str, int]:
    """Return the first page number of every anchor in the laid-out document."""
    starts: dict[str, int] = {}
    for number, page in enumerate(document.pages, start=1):
        for anchor in page.anchors:
            starts.setdefault(anchor, number)
    return starts


def render_pdf(inputs: view.ReportInputs, report_json: bytes) -> tuple[bytes, dict[str, Any]]:
    """Render the audit PDF; return it with facts about it (pages, bytes, fingerprint, seconds).

    ``report_json`` is the canonical report JSON: it is attached as ``report.json`` and its SHA-256 is the
    fingerprint. Raises RendererUnavailable when WeasyPrint cannot be loaded.
    """
    weasyprint, _, _ = _weasyprint()
    started = time.monotonic()
    fingerprint = view.sha256(report_json)
    values = view.build_view(inputs, fingerprint)
    placeholder = [[part, title, "—"] for part, title, _ in SECTIONS]
    full = weasyprint.HTML(string=_html(values, placeholder, "—"), url_fetcher=_fetcher()).render()
    total = len(full.pages)
    contents, report_pages = _contents(_section_pages(full), total)
    cover = weasyprint.HTML(string=_html(values, contents, report_pages, total), url_fetcher=_fetcher()).render()
    if len(cover.pages) != 1:
        raise RuntimeError(f"the cover laid out to {len(cover.pages)} pages, expected 1")
    document = full.copy([cover.pages[0], *full.pages[1:]])
    attachment = weasyprint.Attachment(
        string=report_json,
        name=ATTACHMENT_NAME,
        relationship="Data",
        description="Machine-readable report (the same content as Download Full Report)",
    )
    pdf = document.write_pdf(pdf_variant=PDF_VARIANT, attachments=[attachment])
    facts = {
        "pages": len(document.pages),
        "bytes": len(pdf),
        "fingerprint": fingerprint,
        "seconds": round(time.monotonic() - started, 2),
    }
    logger.info(
        "audit_pdf_rendered pages=%d bytes=%d fingerprint=%s seconds=%.2f",
        facts["pages"],
        facts["bytes"],
        fingerprint[:16],
        facts["seconds"],
    )
    return pdf, facts
