"""Offline tests for the analysis eval's judging machinery (no Bedrock).

Covers: rubrics embed the stage's shared rule text; verdict parsing for single and batched items
(a partial batch is invalid, so the judge is re-asked and then abstains); a tie is disputed; the roll-up
over transcript records; the report renders labelled columns per stage; item builders and guardrails on
a synthetic result; the runner's retry, liveness and Accept handling, and the sweep-halt decision, with
run_analysis, accept_unchanged and the judge call monkeypatched.
"""

import json

from src.engine.ai_requirement_analyzer import REQUIREMENT_RULES
from src.engine.factor_tiering import FACTOR_RULES
from src.engine.provider_scoring import GRAVITY_RULES

from .consensus import roll_up
from .items import JudgeItem, all_items, guardrail_violations, load_config
from .judge import parse_verdicts, rubric, tally
from .labels import GUARDRAIL_LABELS, LABELS, STAGE_PROPERTIES
from .report import ScenarioResult, render, render_stage, stage_report_name


def test_rubrics_embed_the_shared_rule_text():
    assert REQUIREMENT_RULES in rubric("requirement") and "{RULES}" not in rubric("requirement")
    assert GRAVITY_RULES in rubric("gravity")
    assert FACTOR_RULES in rubric("factor")


def test_every_property_and_guardrail_has_a_label():
    for props in STAGE_PROPERTIES.values():
        assert all(p in LABELS for p in props)
    assert "req_score_in_band" in GUARDRAIL_LABELS


def _req_text(verdict="PASS", links=("WCQ001",)):
    row = {p: verdict for p in STAGE_PROPERTIES["requirement"]}
    return json.dumps({"item": "REQ010", "links": [{"question_id": q, **row} for q in links]})


def test_parse_requirement_item_one_verdict_per_link():
    item = JudgeItem("requirement", "REQ010", "block", "links", ["WCQ001", "DPQ_G005"])
    out = parse_verdicts(item, "preamble " + _req_text("FAIL", ("WCQ001", "DPQ_G005")))
    assert set(out) == {"WCQ001", "DPQ_G005"} and out["WCQ001"]["difficulty_justified"]["verdict"] == "FAIL"
    assert parse_verdicts(item, _req_text("PASS", ("WCQ001",))) is None  # a missing link invalidates it


def test_requirement_item_judges_each_link_without_drivers_or_requirement_reasoning():
    """The AI's job per (answer, requirement) pair is match, tier, score; drivers and notes are not judged."""
    from .items import requirement_items

    result = {
        "requirement_assessments": [
            {
                "requirement_id": "REQ010",
                "informing_questions": ["DPQ_O003", "WCQ008"],
                "informing_question_tiers": {"DPQ_O003": "Small", "WCQ008": "Medium"},
                "informing_question_scores": {"DPQ_O003": 2, "WCQ008": 4},
                "informing_question_rationales": {"DPQ_O003": "r1", "WCQ008": "r2"},
                "informing_question_quotes": {"DPQ_O003": "q1"},
                "notes": "NOTES-TEXT",
                "activated_drivers": {"DRV002": "DRIVER-TEXT"},
            }
        ]
    }
    request = {
        "question_responses": [
            {"question_id": "DPQ_O003", "answer": "Terraform"},
            {"question_id": "WCQ008", "answer": "CloudFormation"},
        ]
    }
    [item] = requirement_items(result, request, load_config())
    assert item.list_key == "links" and item.sub_ids == ["DPQ_O003", "WCQ008"]
    assert "NOTES-TEXT" not in item.block and "DRIVER-TEXT" not in item.block and "affectedDrivers" not in item.block
    assert "LINK question_id DPQ_O003" in item.block and 'QUOTE (verified verbatim in the answer): "q1"' in item.block
    assert item.content["links"]["WCQ008"]["score"] == 4


def test_parse_batched_item_requires_every_sub_id():
    item = JudgeItem("gravity", "DPQ_G001", "block", "links", ["aws", "azure"])
    row = {p: "PASS" for p in STAGE_PROPERTIES["gravity"]}
    full = json.dumps({"item": "DPQ_G001", "links": [{"provider": "aws", **row}, {"provider": "azure", **row}]})
    partial = json.dumps({"item": "DPQ_G001", "links": [{"provider": "aws", **row}]})
    assert set(parse_verdicts(item, full)) == {"aws", "azure"}
    assert parse_verdicts(item, partial) is None
    assert parse_verdicts(item, "no json here") is None


def test_tie_is_disputed():
    item = JudgeItem("requirement", "REQ010", "block")
    one = {"": {p: {"verdict": "PASS", "reason": ""} for p in STAGE_PROPERTIES["requirement"]}}
    two = {"": {p: {"verdict": "FAIL", "reason": ""} for p in STAGE_PROPERTIES["requirement"]}}
    grades = tally(item, [one, two])
    assert all(g.passed is None for g in grades)
    assert all(g.passed is True for g in tally(item, [one, one, two]))


def _records():
    verdict = {"aws": {p: {"verdict": "FAIL", "reason": "leaked azure facts"} for p in STAGE_PROPERTIES["gravity"]}}
    recs = []
    for run in (0, 1):
        recs.append(
            {
                "kind": "judge_item",
                "stage": "gravity",
                "item_id": "DPQ_G001",
                "run_index": run,
                "sub_ids": ["aws"],
                "content": {"question_text": "q", "links": {"aws": {"score": 5}}},
            }
        )
        for model in ("m1", "m2", "m3"):
            recs.append(
                {
                    "kind": "judge_verdict",
                    "stage": "gravity",
                    "item_id": "DPQ_G001",
                    "run_index": run,
                    "model": model,
                    "verdicts": verdict,
                }
            )
    return recs


def test_roll_up_and_report_use_labels():
    cells = roll_up(_records(), "s1")
    assert {c.unit for c in cells} == {"DPQ_G001@aws"}
    assert all(c.band == "FAIL" and c.total_runs == 2 for c in cells)

    cons = [type("C", (), {"scenario": "s1", "decision": None, "cells": cells, "contents": {}})()]
    sidecars = {"s1": ScenarioResult("s1", 2, 2, 0)}
    overview = render(cons, sidecars, {"n": 2})
    assert "Own-provider facts only" in overview and "Gravity (provider scores)" in overview
    assert "gravity_consolidated_report.md" in overview and "### DOSSIER" not in overview
    gravity = render_stage("gravity", cons, sidecars, {"n": 2})
    assert "### DOSSIER — Gravity (provider scores) — Own-provider facts only — s1/DPQ_G001@aws" in gravity
    assert "Factor tier justified" not in gravity  # only its own stage
    assert stage_report_name("factor") == "factors_consolidated_report.md"


def test_generate_writes_the_overview_and_one_report_per_area(tmp_path):
    from .report import generate_consolidated

    out = generate_consolidated(tmp_path, tmp_path / "consolidated_report.md", {"n": 1})
    assert out.exists()
    for name in ("requirements", "gravity", "factors"):
        assert (tmp_path / f"{name}_consolidated_report.md").exists()


def test_items_and_guardrails_on_a_synthetic_result():
    cfg = load_config()
    req = cfg["requirements"]["REQ010"]
    result = {
        "requirement_assessments": [
            {
                "requirement_id": "REQ010",
                "difficulty_level": 2,
                "difficulty_tier": "Small",
                "informing_questions": ["DPQ_O003"],
                "informing_question_tiers": {"DPQ_O003": "Small"},
                "informing_question_scores": {"DPQ_O003": 2},
                "informing_question_rationales": {"DPQ_O003": "r"},
                "notes": "why",
                "activated_drivers": {req["affectedDrivers"][0]: "d"},
            }
        ],
        "provider_gravity": {
            "provider_rankings": [
                {
                    "gravity_details": {
                        "DRV001": {
                            "sources": [
                                {
                                    "question_id": "DPQ_G001",
                                    "scored_provider": "aws",
                                    "score_source": "ai_provider_score",
                                    "score": 9,
                                    "tier": "Medium",
                                    "score_rationale": "r",
                                    "inverted": False,
                                }
                            ]
                        }
                    }
                }
            ]
        },
        "factor_assessments": {
            "F001": {
                "contributing_questions": [
                    {"question_id": "WCQ001", "impact": -5.0, "source": "ai", "tier": "Medium", "rationale": "r"}
                ]
            }
        },
    }
    request = {
        "question_responses": [
            {"question_id": "DPQ_O003", "answer": "AWS: Terraform", "severity_tier": "Small"},
            {
                "question_id": "DPQ_G001",
                "answer": "AWS: 40TB",
                "provider_answers": {"aws": "40TB"},
                "provider_tiers": [{"provider": "aws", "severity_tier": "Medium"}],
            },
            {"question_id": "WCQ001", "answer": "GPUs"},
        ]
    }
    stages = sorted(i.stage for i in all_items(result, request, cfg))
    assert stages == ["factor", "factor_link", "gravity", "requirement"]
    v = guardrail_violations(result, request, cfg)
    assert v["req_tier_kept"] == [] and v["req_score_in_band"] == [] and v["req_difficulty_is_highest"] == []
    assert v["gravity_score_in_band"] == ["DPQ_G001@aws Medium 9"]  # 9 is outside Medium 4-6


def test_length_guardrails_use_hard_limits_not_the_target():
    """A rationale over the AI's 250-character target passes; only the 5000 hard limit fails."""
    cfg = load_config()
    over_target = "x" * 600
    result = {
        "provider_gravity": {
            "provider_rankings": [
                {
                    "gravity_details": {
                        "DRV001": {
                            "sources": [
                                {
                                    "question_id": "DPQ_G001",
                                    "scored_provider": "aws",
                                    "score_source": "ai_provider_score",
                                    "score": 5,
                                    "tier": "Medium",
                                    "score_rationale": over_target,
                                }
                            ]
                        }
                    }
                }
            ]
        },
        "requirement_assessments": [{"requirement_id": "REQ010", "notes": "y" * 5001, "informing_questions": []}],
    }
    v = guardrail_violations(result, {"question_responses": []}, cfg)
    assert v["gravity_rationale_within_limit"] == []
    assert v["req_text_within_limit"] == ["REQ010 reasoning 5001>5000"]
    assert v["review_within_delivery_limit"] == [] and v["chat_context_within_limit"] == []


def test_size_guardrails_measure_the_stored_review_result_and_the_chat_context():
    """The job stores and the poll delivers the review result (5 MB cap); the chat gets the full accepted result (1 MB cap)."""
    from .items import chat_context

    cfg = load_config()
    result = {
        "_eval_sizes": {"review_result_bytes": 5_000_001},
        "model_configuration": {"questions": {"q": [{"id": "DPQ_G001", "knowledge": "k" * 600_000}]}},
    }
    v = guardrail_violations(result, {"question_responses": []}, cfg)
    assert v["review_within_delivery_limit"] == ["review result 5000001>5000000 bytes"]
    assert v["chat_context_within_limit"] == []  # 600 KB is within the 1 MB chat cap
    assert "_eval_sizes" not in chat_context(result)
    result["model_configuration"]["questions"]["q"][0]["knowledge"] = "k" * 1_000_001
    assert guardrail_violations(result, {"question_responses": []}, cfg)["chat_context_within_limit"]


def test_current_provider_links_are_judged_too():
    """A current provider that is not a target has no ranking, but its AI-scored leaving-cost links set
    migration complexity, so they are judged like the targets' links (from leaving_cost_sources)."""
    from .items import gravity_links

    result = {
        "provider_gravity": {
            "provider_rankings": [],
            "migration_complexity_details": {
                "leaving_cost_sources": [
                    {
                        "question_id": "DPQ_G001",
                        "scored_provider": "on-premises",
                        "score_source": "ai_provider_score",
                        "score": 8,
                        "tier": "Large",
                        "score_rationale": "40 TB historian",
                        "driver": "DRV002",
                    },
                    {
                        "question_id": "DPQ_G001",
                        "scored_provider": "on-premises",
                        "score_source": "ai_provider_score",
                        "score": 8,
                        "tier": "Large",
                        "score_rationale": "40 TB historian",
                        "driver": "DRV005",
                    },
                    {"question_id": "DPQ_C007", "scored_provider": "on-premises", "score_source": "user", "score": 5},
                ]
            },
        }
    }
    links = gravity_links(result)
    assert list(links) == [("DPQ_G001", "on-premises")]  # one link per (question, provider); user scores not judged
    assert links[("DPQ_G001", "on-premises")]["score_rationale"] == "40 TB historian"


def test_verify_counts_read_every_stage_counter():
    from .items import verify_counts

    result = {
        "ai_metadata": {
            "stages": [
                {"component": "requirement_analysis", "quality": {"quote_not_in_answer": 2, "uncited_fact_rows": 1}},
                {"component": "factor_tiering", "verify_dropped": 3},
                {"component": "provider_scoring", "verify_dropped": 0},
            ]
        }
    }
    counts = verify_counts(result)
    assert counts["requirement_analysis.quote_not_in_answer"] == 2
    assert counts["requirement_analysis.uncited_fact_rows"] == 1
    assert counts["factor_tiering.verify_dropped"] == 3 and counts["provider_scoring.verify_dropped"] == 0


def test_coverage_guardrails_flag_pairs_that_fell_back():
    cfg = load_config()
    result = {
        "ai_metadata": {
            "stages": [
                {"component": "factor_tiering", "requested": 35, "result_count": 0, "degraded_batches": ["WCQ#1"]},
                {"component": "provider_scoring", "requested": 12, "result_count": 12},
            ]
        }
    }
    v = guardrail_violations(result, {"question_responses": []}, cfg)
    assert (
        v["factor_all_ai_sized"] and "0/35 AI" in v["factor_all_ai_sized"][0] and "WCQ#1" in v["factor_all_ai_sized"][0]
    )
    assert v["gravity_all_ai_scored"] == []


def test_liveness_requires_success_and_degraded_exactly_false():
    from .runner import _liveness_error

    ok = {"component": "factor_tiering", "outcome": "success", "degraded": False}

    def md(degraded, outcome="success_nonempty"):
        return {"ai_metadata": {"outcome": outcome, "degraded": degraded, "stages": [ok]}}

    assert _liveness_error(md(False)) is None
    assert _liveness_error(md(False, "success_empty")) is None
    assert _liveness_error(md(True)) == "ai_degraded:True"
    assert _liveness_error(md(None)) == "ai_degraded:None"
    assert _liveness_error(md(False, "failed")) == "ai_outcome_not_success:'failed'"
    assert _liveness_error({"ai_metadata": None}) == "ai_metadata_missing_or_null"


def test_liveness_fails_when_a_stage_produced_nothing_even_if_labelled_success():
    """A stage asked to score work (requested > 0) that produced none (result_count == 0) fails the run.

    It fails even when outcome and degraded claim success: this check does not trust those flags.
    """
    from .runner import _liveness_error

    def md(stages):
        return {"ai_metadata": {"outcome": "success_nonempty", "degraded": False, "stages": stages}}

    dead = {
        "component": "provider_scoring",
        "outcome": "success",
        "degraded": False,
        "requested": 13,
        "result_count": 0,
    }  # asked for 13, got 0 -> dead gate
    live = {
        "component": "provider_scoring",
        "outcome": "success",
        "degraded": False,
        "requested": 13,
        "result_count": 13,
    }
    empty_scenario = {
        "component": "provider_scoring",
        "outcome": "success",
        "degraded": False,
        "requested": 0,
        "result_count": 0,
    }  # nothing to score -> legitimately fine

    assert _liveness_error(md([dead])) == "gate_produced_nothing:provider_scoring(requested=13 result_count=0)"
    assert _liveness_error(md([live])) is None
    assert _liveness_error(md([empty_scenario])) is None  # requested=0 must NOT false-trip
    # a dead stage alongside a live one still fails the run
    assert _liveness_error(md([live, dead])) is not None


def test_sidecar_load_ignores_fields_the_report_does_not_define(tmp_path):
    from .report import _load_sidecars

    (tmp_path / "s1.json").write_text(
        json.dumps(
            {
                "scenario": "s1",
                "n": 1,
                "live_runs": 1,
                "failed_runs": 0,
                "readiness_band": "Good",
                "not_a_field": {"x": 1},
            }
        )
    )
    loaded = _load_sidecars(tmp_path)
    assert loaded["s1"].readiness_band == "Good" and not hasattr(loaded["s1"], "not_a_field")


# ── Drift tables: authored outcome (code) x blind judges' verdict ─────────────


def _cell(scenario, stage, unit, prop, fail, total):
    from .consensus import PropertyCell, band_for

    return PropertyCell(
        scenario, stage, unit, unit, "", prop, total, fail, 100 * (total - fail) / total, band_for(fail, total)
    )


def test_outcome_drift_flags_an_oracle_miss_the_judges_pass_as_test_quality():
    from .report import render_outcome_drift

    s = ScenarioResult(
        "s1",
        3,
        3,
        0,
        highest_gravity="aws",
        gravity_lead="firm",
        oracle={
            "highest_gravity": ["gcp", "Tie(aws+gcp)"],
            "gravity_lead": [],
            "readiness_bands": [],
            "migration_complexity": [],
        },
    )
    out = render_outcome_drift("gravity", [_cell("s1", "gravity", "Q1", "score_justified", 0, 3)], {"s1": s})
    assert "| s1 | NO | PASS | **TEST QUALITY: ORACLE OR SCORING** |" in out
    assert "| TEST QUALITY: ORACLE OR SCORING | 1 |" in out


def test_outcome_drift_band_match_and_working_rows_are_counted_not_listed():
    from .report import render_outcome_drift

    s = ScenarioResult("s1", 3, 3, 0, readiness_band="Good", oracle={"readiness_bands": ["Moderate", "Good"]})
    out = render_outcome_drift("factor", [_cell("s1", "factor", "Q1/F1", "tier_justified", 0, 3)], {"s1": s})
    assert "| WORKING | 1 |" in out and "| s1 |" not in out


def _patch_run_analysis(monkeypatch, outcomes):
    """run_analysis returns/raises each outcome in turn; returns the call counter."""
    import app.services.analysis_service as service

    calls = {"n": 0}

    def fake(_request):
        calls["n"] += 1
        item = outcomes.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    monkeypatch.setattr(service, "run_analysis", fake)
    # Accept (no AI calls) returns its own metadata; the runner must keep the analysis's AI proof.
    import app.services.accept_service as accept

    monkeypatch.setattr(
        accept,
        "accept_unchanged",
        lambda _request, review: {
            **review,
            "accepted": True,
            "ai_metadata": {"component": "recompute", "outcome": "recomputed"},
        },
    )
    monkeypatch.setenv("ANALYSIS_EVAL_INITIAL_BACKOFF_S", "0")
    return calls


LIVE = {"ai_metadata": {"outcome": "success_nonempty", "degraded": False, "stages": []}}


def test_runner_retries_a_failed_analysis_and_counts_it(monkeypatch):
    from src.engine.ai_failure import CONTENT, TRANSPORT, AnalysisFailed, Cause

    from .runner import run_scenario_once

    calls = _patch_run_analysis(
        monkeypatch,
        [
            AnalysisFailed([Cause("factor_tiering", "checks_failed", CONTENT)]),
            AnalysisFailed([Cause("provider_scoring", "throttled", TRANSPORT)]),
            dict(LIVE),
        ],
    )
    run = run_scenario_once(object(), 0)
    assert run.live and run.stop is None and calls["n"] == 3
    assert (run.retries["content"], run.retries["transport"]) == (1, 1)
    # The judged result is the accepted one, with the analysis's AI metadata.
    assert run.result["accepted"] is True and run.result["ai_metadata"] == LIVE["ai_metadata"]


def test_runner_judges_exactly_what_accept_returned(monkeypatch):
    """The runner adds nothing to the accepted result but the analysis's AI metadata.

    If Accept dropped the AI's requirement evidence, the judges must see that.
    """
    from .runner import run_scenario_once

    review = {
        **LIVE,
        "requirement_assessments": [
            {
                "requirement_id": "REQ002",
                "informing_questions": ["DPQ_G005"],
                "informing_question_quotes": {"DPQ_G005": "latency targets in the 50-80ms range"},
            }
        ],
    }
    _patch_run_analysis(monkeypatch, [review])
    import app.services.accept_service as accept

    accepted_rows = [{"requirement_id": "REQ002", "informing_questions": ["DPQ_G005"]}]
    monkeypatch.setattr(
        accept,
        "accept_unchanged",
        lambda _request, _review: {"ai_metadata": {"outcome": "recomputed"}, "requirement_assessments": accepted_rows},
    )
    run = run_scenario_once(object(), 0)
    assert run.result["requirement_assessments"] == accepted_rows  # not patched up by the runner
    assert run.result["ai_metadata"] == LIVE["ai_metadata"]


def test_runner_could_not_complete_stops_the_scenario(monkeypatch):
    from src.engine.ai_failure import CONTENT, AnalysisFailed, Cause

    from .runner import run_scenario_n_times

    monkeypatch.setenv("ANALYSIS_EVAL_MAX_RETRIES", "1")
    failed = AnalysisFailed([Cause("requirement_analysis", "checks_failed", CONTENT)])
    calls = _patch_run_analysis(monkeypatch, [failed, failed, dict(LIVE), dict(LIVE)])
    runs = run_scenario_n_times(object(), 3)
    assert len(runs) == 1 and calls["n"] == 2  # the remaining runs never start
    assert not runs[0].live and runs[0].stop.startswith("could_not_complete:content:")


def test_runner_config_failure_stops_without_retrying(monkeypatch):
    from src.engine.ai_failure import CONFIG, AnalysisFailed, Cause

    from .runner import run_scenario_once

    calls = _patch_run_analysis(monkeypatch, [AnalysisFailed([Cause("factor_tiering", "access_denied", CONFIG)])])
    run = run_scenario_once(object(), 0)
    assert calls["n"] == 1 and run.stop.startswith("stopped_config:")


def test_report_merges_retries_and_passed_on_attempt():
    from .report import merge_passed_on_attempt, merge_retries, render_retries

    retries = merge_retries([{"transport": 1, "content": 2, "causes": {"content:x": 2}}, {}, None])
    assert retries == {"transport": 1, "content": 2, "causes": {"content:x": 2}}
    result = {
        "ai_metadata": {
            "stages": [
                {"component": "factor_tiering", "passed_on_attempt": {"1": 4, "3": 1}},
                {"component": "requirement_analysis", "quality": {"passed_on_attempt": 2}},
            ]
        }
    }
    passed = merge_passed_on_attempt([result, result])
    assert passed == {"factor_tiering": {"1": 8, "3": 2}, "requirement_analysis": {"2": 2}}
    sr = ScenarioResult("s1", 2, 2, 0, eval_retries=retries, passed_on_attempt=passed)
    text = render_retries({"s1": sr})
    assert "**1** transport, **2** content" in text and "| factor_tiering | 8 | 0 | 2 |" in text


def test_parse_merges_entries_split_by_property():
    """A judge that splits one link's properties across entries with the same id is merged, and flagged."""
    from .judge import parse_response

    item = JudgeItem("requirement", "REQ014", "block", "links", ["DPQ_G005"])
    split = json.dumps(
        {
            "item": "REQ014",
            "links": [
                {"question_id": "DPQ_G005", p: "PASS", f"{p}_reason": "r"} for p in STAGE_PROPERTIES["requirement"]
            ],
        }
    )
    parsed = parse_response(item, split)
    assert parsed.merged and set(parsed.verdicts["DPQ_G005"]) == set(STAGE_PROPERTIES["requirement"])
    assert not parse_response(item, _req_text("PASS", ("DPQ_G005",))).merged


def _scripted_invoke(monkeypatch, responses):
    """judge._invoke returns (or raises) each response in turn; returns the prompts it was sent."""
    from . import judge as judge_mod

    sent, queue = [], list(responses)

    def fake(_model, prompt):
        sent.append(prompt)
        nxt = queue.pop(0)
        if isinstance(nxt, Exception):
            raise nxt
        return nxt, {"stop_reason": "stop", "output_tokens": 1}

    monkeypatch.setattr(judge_mod, "_invoke", fake)
    return sent


def test_unusable_judge_is_reasked_with_the_reason_until_it_answers(monkeypatch):
    from .judge import grade, set_transcript_sink

    records = []
    set_transcript_sink(records.append)
    try:
        sent = _scripted_invoke(monkeypatch, [RuntimeError("throttled"), "not json", _req_text("FAIL")])
        item = JudgeItem("requirement", "REQ010", "block", "links", ["WCQ001"])
        grades = grade(item, ("judge-a",))
    finally:
        set_transcript_sink(None)
    assert len(sent) == 3 and "COULD NOT BE USED" in sent[2] and "COULD NOT BE USED" not in sent[0]
    assert all(g.votes_total == 1 for g in grades)
    kinds = [r["kind"] for r in records]
    assert kinds.count("judge_attempt") == 2 and kinds.count("judge_verdict") == 1
    assert next(r for r in records if r["kind"] == "judge_verdict")["attempts"] == 3


def test_judge_abstains_after_its_attempts_and_says_why(monkeypatch):
    from .judge import JUDGE_ATTEMPTS, grade, set_transcript_sink

    records = []
    set_transcript_sink(records.append)
    try:
        _scripted_invoke(monkeypatch, ["not json"] * JUDGE_ATTEMPTS)
        grades = grade(JudgeItem("requirement", "REQ010", "block", "links", ["WCQ001"]), ("judge-a",))
    finally:
        set_transcript_sink(None)
    assert all(g.votes_total == 0 for g in grades)
    final = [r for r in records if r["kind"] == "judge_verdict"]
    assert len(final) == 1 and final[0]["verdicts"] is None and "no usable verdict" in final[0]["error"]


def test_parse_entry_without_id_continues_the_previous_entry_and_conflicts_invalidate():
    from .judge import parse_response

    props = STAGE_PROPERTIES["factor"]
    item = JudgeItem("factor", "DPQ_G003", "block", "factors", ["F006", "F008"])
    rows = [
        {"factor_id": "F006", props[0]: "PASS"},
        {p: "PASS" for p in props[1:]},
        {"factor_id": "F008", **{p: "FAIL" for p in props}},
    ]
    parsed = parse_response(item, json.dumps({"item": "DPQ_G003", "factors": rows}))
    assert parsed.merged and parsed.verdicts["F008"][props[0]]["verdict"] == "FAIL"
    conflict = rows + [{props[0]: "PASS"}]  # continues F008 but contradicts its FAIL
    assert parse_response(item, json.dumps({"item": "DPQ_G003", "factors": conflict})).verdicts is None


def test_halts_sweep_only_on_transport_or_config():
    """The sweep halts on model-not-responding (transport, after backoff) or a config failure.

    A content failure does not halt the sweep.
    """
    from .test_analysis_characterise import _halts_sweep

    # Model not responding after extended backoff, or a config/credential failure -> halt the sweep.
    assert _halts_sweep("could_not_complete:transport:ThrottlingException") is True
    assert _halts_sweep("could_not_complete:config:access_denied") is True
    assert _halts_sweep("stopped_config:access denied - retrying cannot help") is True

    # The model answered but its output failed a check -> keep sweeping.
    assert _halts_sweep("could_not_complete:content:requirement_analysis: evidence checks (REQ010)") is False

    # An unclassified stop is conservatively treated as a halt (never silently continued).
    assert _halts_sweep("some_unexpected_reason") is True


def test_a_content_failure_costs_only_that_run_and_a_transport_failure_halts():
    """A run whose output failed a check is discarded on its own: the scenario's other live runs are judged
    and the scenario does not fail; a transport/config stop still halts the sweep."""
    from types import SimpleNamespace as R

    from .test_analysis_characterise import _stop_outcome

    live = [R(stop="", run_index=i) for i in range(4)]
    content = R(stop="could_not_complete:content:requirement_analysis: evidence checks (REQ010)", run_index=4)
    halt, failure = _stop_outcome(live + [content], "azure-regulatory-mandate")
    assert halt == "" and failure.startswith("azure-regulatory-mandate run 5 discarded (content)")
    transport = R(stop="could_not_complete:transport:ThrottlingException", run_index=2)
    halt, failure = _stop_outcome(live + [transport], "x")
    assert halt.startswith("RUN FAILED — could not complete: x run 3") and failure == ""
    assert _stop_outcome(live, "x") == ("", "")


def test_factor_item_tells_judges_the_targets_and_which_factors_are_cross_provider():
    """Judges must see every target (an unselected target is a No) and which factors are judged across targets."""
    from src.engine.factor_tiering import FACTOR_BALANCE_RULES

    from .items import factor_items, load_config
    from .judge import rubric

    result = {
        "factor_assessments": {
            "F004": {
                "contributing_questions": [
                    {
                        "question_id": "DPQ_O001",
                        "source": "ai",
                        "tier": "Large",
                        "impact": -8,
                        "rationale": "Azure has deep skills; AWS and GCP not selected.",
                    }
                ]
            },
            "F001": {
                "contributing_questions": [
                    {"question_id": "DPQ_O001", "source": "ai", "tier": "Small", "impact": -2, "rationale": "r"}
                ]
            },
        }
    }
    request = {
        "workload_context": {"target_platforms": ["aws", "azure", "gcp"], "current_provider": "azure"},
        "question_responses": [
            {"question_id": "DPQ_O001", "answer": True, "provider_answers": {"azure": "Six engineers certified here."}}
        ],
    }
    block = factor_items(result, request, load_config())[0].block
    assert "target providers: aws, azure, gcp; current provider: azure" in block and "was NOT selected" in block
    assert "FACTOR F004 (cross-provider factor: judged ACROSS the targets" in block
    assert "FACTOR F001 (workload-coupling factor" in block
    assert FACTOR_BALANCE_RULES in rubric("factor") and "naming providers there is CORRECT" in rubric("factor")


def test_factor_link_item_lists_linked_and_not_linked_candidates_with_their_reasons():
    """The link judge sees every AI-judged candidate of an answer: linked ones with WHY linked, dropped ones with WHY not."""
    from .items import factor_link_items, load_config
    from .judge import rubric

    result = {
        "factor_assessments": {
            "F003": {
                "contributing_questions": [
                    {
                        "question_id": "DPQ_D002",
                        "source": "ai",
                        "tier": "Large",
                        "impact": -9,
                        "rationale": "sizing",
                        "link_rationale": "No tested exit plan: a process gap.",
                    }
                ]
            },
            "F004": {
                "contributing_questions": [
                    {
                        "question_id": "DPQ_D002",
                        "source": "not_linked",
                        "impact": 0,
                        "rationale": "No team-expertise facts are stated.",
                    }
                ]
            },
            "F008": {
                "contributing_questions": [{"question_id": "DPQ_D002", "source": "roc_unvalidated", "impact": -6}]
            },
        }
    }
    request = {
        "workload_context": {"target_platforms": ["aws", "azure"], "current_provider": "aws"},
        "question_responses": [{"question_id": "DPQ_D002", "answer": True, "provider_answers": {"aws": "Regulator."}}],
    }
    items = factor_link_items(result, request, load_config())
    assert len(items) == 1 and items[0].stage == "factor_link" and items[0].sub_ids == ["F003", "F004"]
    block = items[0].block
    assert "AI LINK DECISION: LINKED — reason: No tested exit plan: a process gap." in block
    assert "AI LINK DECISION: NOT LINKED — reason: No team-expertise facts are stated." in block
    assert "### FACTOR F008" not in block  # an unvalidated ROC value is not an AI link decision
    r = rubric("factor_link")
    assert "FACTOR_LINK_JUSTIFIED" in r and "bound to the question's scope" in r and "Overlap is fine" in r
    # A factor-link dossier shows the link decision and its reason (an item's content has no tier or value).
    from .consensus import PropertyCell
    from .report import _content_lines

    cell = PropertyCell(
        "s1", "factor_link", "DPQ_D002~>F004", "DPQ_D002", "F004", "factor_link_justified", 1, 1, 0.0, "FAIL"
    )
    lines = "\n".join(_content_lines(cell, items[0].content))
    assert "**AI link decision for F004:** NOT LINKED — No team-expertise facts are stated." in lines
    assert "tier None" not in lines and "value None" not in lines


def test_factor_link_stage_is_registered_everywhere_a_stage_is_enumerated():
    from . import consensus, judge
    from .labels import LABELS, STAGE_PROPERTIES, STAGES
    from .report import STAGE_GUARDRAIL_PREFIX, STAGE_VERIFY_PREFIX, stage_report_name

    assert STAGE_PROPERTIES["factor_link"] == ("factor_link_justified",) and "factor_link" in STAGES
    assert LABELS["factor_link_justified"] and judge._ID_KEYS["factor_link"] == "factor_id"
    assert (
        "factor_link" in STAGE_GUARDRAIL_PREFIX
        and "factor_link" in STAGE_VERIFY_PREFIX
        and "factor_link" in consensus._SEP
    )
    assert stage_report_name("factor_link") == "factor_links_consolidated_report.md"
