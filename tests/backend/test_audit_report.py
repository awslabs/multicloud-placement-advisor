"""Tests for the audit PDF: the view model (app/services/audit_report.py), the template and the renderer
(app/services/audit_pdf.py).

What is tested:
    - the view model's numbers against the accepted concentration-risk result, recomputed independently here
      (points lost, gravity totals, deciding answers), and its findings for a tie, a firm lead and no gravity;
    - provider display names (configured names, a custom label the user typed), Review & Adjust changes,
      a result without a run record, and the scoring configuration;
    - the template escapes untrusted text (a workload name, an answer);
    - the contents page ranges;
    - with WeasyPrint installed: a PDF/A-3b file with report.json attached byte-for-byte, the contents
      table printing the page each section starts on, and the fetcher refusing anything but data: URIs;
    - without WeasyPrint: RendererUnavailable, not an ImportError.

Why:
    The PDF is the audit record of an analysis. Its numbers must be the result's numbers, its text must not
    run as markup, and the attached data file must be exactly the report the fingerprint is taken from.

The render tests are skipped when WeasyPrint or its native libraries are not installed (the Lambda gets them
from the WeasyPrint layer; locally: brew install pango, then pip install weasyprint).
"""

import json
import sys
from pathlib import Path

import pytest

from app.services import audit_pdf
from app.services import audit_report as view

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).parent / "fixtures" / "audit_report_concentration_risk.json"
CONFIG_FILES = ("model_config", "factors", "drivers", "questions", "requirements", "synergies")
RUN_RECORD = {
    "analysis_at": "2026-11-13T19:57:46Z",
    "bedrock_model_id": "us.anthropic.claude-sonnet-4-6",
    "app_version": "abc1234",
}


def _report():
    """The saved concentration-risk report, with the configuration in data/ as its snapshot."""
    report = json.loads(FIXTURE.read_text())
    report["model_configuration"] = {n: json.loads((ROOT / "data" / f"{n}.json").read_text()) for n in CONFIG_FILES}
    return report


def _inputs(report=None, run_record=RUN_RECORD):
    report = report or _report()
    result = {**report["analysis_results"], "model_configuration": report["model_configuration"]}
    if run_record is not None:
        result["run_record"] = run_record
    return view.ReportInputs(
        workload=report["workload_context"],
        question_responses=report["question_responses"],
        priorities=report["driver_priorities"],
        result=result,
        generated_at="14 Nov 2026 12:00 UTC",
    )


def _findings(inputs):
    return {row[0]: row[1:] for row in view.executive_view(inputs)["findings"]}


# ── View model: numbers ──────────────────────────────────────────────────────────────────────


def test_points_lost_add_up_to_the_readiness_shortfall():
    result = _inputs().result
    rows = view.points_lost(result)
    assert abs(sum(r["lost"] for r in rows) - (100 - result["overall_score"])) < 0.06
    for r in rows:
        assert abs(r["from_factors"] + r["from_difficulty"] - r["lost"]) < 1e-9
    assert [r["lost"] for r in rows] == sorted((r["lost"] for r in rows), reverse=True)


def test_points_lost_match_an_independent_calculation():
    result = _inputs().result
    details = result["driver_details"]
    total = sum(d["overall_weight"] for d in details.values())
    expected = {d["name"]: d["overall_weight"] / total * (100 - d["final_score"]) for d in details.values()}
    assert {r["name"]: round(r["lost"], 6) for r in view.points_lost(result)} == {
        k: round(v, 6) for k, v in expected.items()
    }


def test_gravity_scale_comes_from_the_model_config_even_without_a_current_provider():
    """The gravity scale is read from the model config, so it is there when the result has no
    migration_complexity_details (a workload with no current provider)."""
    import copy

    inputs = _inputs()
    expected = view.num(inputs.result["model_configuration"]["model_config"]["gravity"]["scale"])
    assert view.gravity_view(inputs)["scale"] == expected
    no_current = copy.deepcopy(inputs.result)
    no_current["provider_gravity"].pop("migration_complexity_details", None)
    assert view.gravity_view(inputs.__class__(**{**inputs.__dict__, "result": no_current}))["scale"] == expected


def test_gravity_totals_are_the_sum_of_their_sources():
    g = view.gravity_view(_inputs())
    pg = _inputs().result["provider_gravity"]
    for ranking, provider in zip(
        sorted(pg["provider_rankings"], key=lambda r: (-r["gravity_score"], r["provider"])), g["providers"], strict=True
    ):
        summed = sum(s["weighted_gravity"] for d in ranking["gravity_details"].values() for s in d["sources"])
        assert provider["total"] == view.num(summed)
        assert provider["total"] == view.num(ranking["gravity_score"])


def test_a_tie_is_reported_as_a_tie_with_its_deciding_answers():
    inputs = _inputs()
    findings = _findings(inputs)
    assert findings["Highest Gravity Provider"][0] == "Tie: Azure and GCP"
    assert findings["Gravity Lead"][0] == "Neither leads (tied)"
    assert findings["Multicloud Readiness"][0] == "Good — 74.0 / 100"
    deciding = view.executive_view(inputs)["deciding"]
    assert len(deciding) == 3 and all("(DPQ_" in line for line in deciding)


def test_a_firm_lead_names_the_leader():
    report = _report()
    pg = report["analysis_results"]["provider_gravity"]
    pg["equivalent_candidates"], pg["highest_gravity_provider"] = [], "azure"
    pg["lead_robustness"].update(firm=True, leader_share=0.97, threshold=0.9)
    findings = _findings(_inputs(report))
    assert findings["Highest Gravity Provider"][0] == "Azure"
    assert findings["Gravity Lead"] == ["Firm", "97.0% of draws against a 90.0% threshold."]


def test_no_gravity_says_so():
    report = _report()
    pg = report["analysis_results"]["provider_gravity"]
    pg["equivalent_candidates"], pg["highest_gravity_provider"] = [], None
    findings = _findings(_inputs(report))
    assert findings["Highest Gravity Provider"][0] == "None"
    assert findings["Gravity Lead"][0] == "No lead"


# ── View model: names, changes, record, configuration ────────────────────────────────────────


def test_a_custom_provider_label_replaces_the_configured_name():
    report = _report()
    report["workload_context"]["provider_labels"] = {"aws": "Our AWS estate"}
    inputs = _inputs(report)
    assert view.executive_view(inputs)["current"] == "Our AWS estate"
    assert view.gravity_view(inputs)["current"] == "Our AWS estate"


def test_review_and_adjust_changes_are_listed():
    assert view.user_changes(_inputs().result) == []
    report = _report()
    source = next(
        s
        for r in report["analysis_results"]["provider_gravity"]["provider_rankings"]
        for d in r["gravity_details"].values()
        for s in d["sources"]
    )
    source["score_source"] = "user"
    inputs = _inputs(report)
    changes = view.user_changes(inputs.result)
    assert len(changes) == 1 and changes[0][0] == "Gravity score"
    assert view.executive_view(inputs)["changes"] == 1


def test_a_result_without_a_run_record_says_it_was_not_recorded():
    rows = dict(view.cover_view(_inputs(run_record=None), "0" * 64)["rows"])
    assert rows["Bedrock model"] == "Not recorded in the result"
    rows = dict(view.cover_view(_inputs(), "0" * 64)["rows"])
    assert rows["Bedrock model"] == RUN_RECORD["bedrock_model_id"] and rows["App version"] == "abc1234"


def test_the_executive_summary_opens_with_what_was_entered():
    e = view.executive_view(_inputs())
    assert (e["workload_name"], e["current"]) == ("Complex", "AWS")
    assert e["targets"] == "AWS, Azure, GCP"
    assert len(e["priorities"]) == 5


def test_scoring_configuration_lists_what_feeds_the_scores():
    c = view.configuration_view(_inputs())
    labels = [row[1] for row in c["parameters"]]
    assert "Priority exponent" in labels and not any("bound" in label.lower() for label in labels)
    assert [f[0] for f in c["files"]] == [f"{n}.json" for n in CONFIG_FILES]
    report = _report()
    assert c["files"][0][1] == view.sha256(view.canonical_json(report["model_configuration"]["model_config"]))


def test_every_answer_is_in_appendix_a():
    inputs = _inputs()
    a = view.answers_view(inputs)
    assert len(a["yes"]) + a["no_count"] == len(inputs.question_responses)


# ── Template ─────────────────────────────────────────────────────────────────────────────────


def test_untrusted_text_is_escaped():
    report = _report()
    report["workload_context"]["name"] = "<script>alert(1)</script>"
    yes = next(q for q in report["question_responses"] if q["answer"] and q.get("provider_answers"))
    yes["provider_answers"] = {p: '<img src="http://example.com/x.png">' for p in yes["provider_answers"]}
    values = view.build_view(_inputs(report), "0" * 64)
    html = audit_pdf._html(values, [], "—")
    assert "<script>" not in html and "&lt;script&gt;" in html
    assert "&#34;" not in html.split("</style>")[0], "the stylesheet must not be HTML-escaped"
    assert '<img src="http' not in html


def test_contents_page_ranges():
    starts = {"executive": 2, "readiness": 3, "gravity": 6, "appendix-a": 9, "appendix-b": 11, "appendix-c": 14}
    rows, report_pages = audit_pdf._contents(starts, 14)
    assert [r[2] for r in rows] == ["2", "3–5", "6–8", "9–10", "11–13", "14"]
    assert report_pages == "1–8"


def test_a_missing_renderer_is_reported_as_unavailable(monkeypatch):
    monkeypatch.setitem(sys.modules, "weasyprint", None)
    with pytest.raises(audit_pdf.RendererUnavailable):
        audit_pdf.render_pdf(_inputs(), b"{}")


# ── Renderer (needs WeasyPrint) ──────────────────────────────────────────────────────────────


def _require_weasyprint():
    try:
        audit_pdf._weasyprint()
    except audit_pdf.RendererUnavailable:
        pytest.skip("WeasyPrint or its native libraries are not installed")


@pytest.fixture(scope="module")
def rendered():
    _require_weasyprint()
    report = _report()
    data = view.canonical_json(report)
    pdf, facts = audit_pdf.render_pdf(_inputs(report), data)
    return pdf, facts, data


def test_the_pdf_is_pdf_a_3b(rendered):
    pypdf = pytest.importorskip("pypdf")
    import io  # noqa: PLC0415

    pdf, facts, data = rendered
    assert pdf.startswith(b"%PDF-")
    xmp = pypdf.PdfReader(io.BytesIO(pdf)).trailer["/Root"]["/Metadata"].get_object().get_data()
    assert b'pdfaid:part="3"' in xmp and b'pdfaid:conformance="B"' in xmp
    assert facts["fingerprint"] == view.sha256(data) and facts["pages"] >= 10


def test_the_report_is_attached_byte_for_byte(rendered):
    pypdf = pytest.importorskip("pypdf")
    import io  # noqa: PLC0415

    pdf, _, data = rendered
    attachments = pypdf.PdfReader(io.BytesIO(pdf)).attachments
    assert list(attachments) == ["report.json"]
    assert attachments["report.json"][0] == data


def test_the_contents_print_the_page_each_section_starts_on(rendered):
    pypdf = pytest.importorskip("pypdf")
    import io  # noqa: PLC0415

    pdf, _, _ = rendered
    pages = [p.extract_text() for p in pypdf.PdfReader(io.BytesIO(pdf)).pages]
    for _, title, _ in audit_pdf.SECTIONS:
        starts = [i for i, text in enumerate(pages[1:], start=2) if text.lstrip().startswith(title)]
        assert starts, title
        assert f"{title} {starts[0]}" in pages[0].replace("\n", " ")
    assert f"Page 1 of {len(pages)}" in pages[0]  # the re-laid-out cover keeps the report's page total


@pytest.mark.parametrize("url", ["http://example.com/x.png", "https://example.com/x.css", "file:///etc/passwd"])
def test_the_fetcher_refuses_anything_but_data_uris(url):
    _require_weasyprint()
    _, _, fatal = audit_pdf._weasyprint()
    with pytest.raises(fatal):
        audit_pdf._fetcher().fetch(url)
