"""Offline tests for the two-level consensus analysis (consensus.py).

Level 1: the majority of judges within one run gives that run's PASS or FAIL.
Level 2: the fail fraction across runs for a (rung, property) gives its PASS, CHECK or FAIL band.
Transcript files are written to tmp_path; nothing calls Bedrock.
"""

from __future__ import annotations

import json

from .consensus import (
    _verdicts_from_record,
    analyse_transcripts,
    band_for,
    drill_down,
    majority_pass,
    rollup_by_property,
)

# ── Level 1: majority within a run ───────────────────────────────────────────


def test_majority_pass_true():
    assert majority_pass([True, True, True]) is True
    assert majority_pass([True, True, False]) is True  # 2 of 3


def test_majority_pass_false():
    assert majority_pass([False, False, False]) is False
    assert majority_pass([True, False, False]) is False  # 1 of 3


def test_majority_tie_is_fail():
    # An even split does not reach a PASS majority, so it is FAIL.
    assert majority_pass([True, False]) is False


def test_majority_empty_is_none():
    assert majority_pass([]) is None


# ── Level 2: fail-fraction banding ───────────────────────────────────────────


def test_band_pass_noise_floor():
    assert band_for(0, 5) == "PASS"
    assert band_for(1, 5) == "PASS"  # 20%
    assert band_for(2, 10) == "PASS"  # 20%


def test_band_fail_systemic():
    assert band_for(4, 5) == "FAIL"  # 80%
    assert band_for(5, 5) == "FAIL"
    assert band_for(7, 10) == "FAIL"  # 70%


def test_band_check_middle():
    assert band_for(2, 5) == "CHECK"  # 40%
    assert band_for(3, 5) == "CHECK"  # 60%
    assert band_for(3, 10) == "CHECK"  # 30%
    assert band_for(6, 10) == "CHECK"  # 60%


def test_band_no_data_is_check():
    assert band_for(0, 0) == "CHECK"


# ── Reading verdicts from records ────────────────────────────────────────────


def _qq(item, model, run_index, **v):
    """Return a question_quality record with only a raw JSON verdict (no parsed field)."""
    return {
        "kind": "question_quality",
        "item_id": item,
        "run_index": run_index,
        "model": model,
        "raw": json.dumps({"item": item, **v}),
    }


def test_verdicts_question_quality_dict():
    rec = _qq("X-r0", "m1", 0, scope="PASS", resolves_tier="FAIL", volume="PASS", no_steering="FAIL")
    assert _verdicts_from_record(rec) == {
        "scope": True,
        "resolves_tier": False,
        "volume": True,
        "no_steering": False,
    }


def test_verdicts_knowledge_use_bool():
    rec = {
        "kind": "knowledge_use",
        "item_id": "X-r0",
        "run_index": 0,
        "raw": json.dumps({"item": "x", "knowledge_use": "FAIL"}),
    }
    assert _verdicts_from_record(rec) == {"knowledge_use": False}


def test_verdicts_ignores_unparseable():
    rec = {"kind": "question_quality", "item_id": "X-r0", "run_index": 0, "raw": "not json"}
    assert _verdicts_from_record(rec) == {}


# ── End to end: both levels over a temporary transcripts folder ──────────────


def _line(item, model, run_index, **v):
    """Return one question_quality transcript line; properties default to PASS except no_steering, which must be given."""
    base = {"scope": "PASS", "resolves_tier": "PASS", "volume": "PASS"}
    base.update(v)
    return json.dumps(
        {
            "kind": "question_quality",
            "item_id": item,
            "run_index": run_index,
            "model": model,
            "raw": json.dumps({"item": item, **base}),
        }
    )


def test_analyse_two_level(tmp_path):
    # One rung, 3 runs, 3 judges. no_steering: run 0 majority FAIL, run 1 FAIL, run 2 PASS.
    # So 2 of 3 runs fail: fraction 0.67, which is CHECK (just under 0.70).
    rows = []
    # run 0: all 3 judges FAIL no_steering
    for m in ("m1", "m2", "m3"):
        rows.append(_line("DPQ_X-r0", m, 0, no_steering="FAIL"))
    # run 1: 2 of 3 FAIL (majority FAIL)
    rows.append(_line("DPQ_X-r0", "m1", 1, no_steering="FAIL"))
    rows.append(_line("DPQ_X-r0", "m2", 1, no_steering="FAIL"))
    rows.append(_line("DPQ_X-r0", "m3", 1, no_steering="PASS"))
    # run 2: all PASS
    for m in ("m1", "m2", "m3"):
        rows.append(_line("DPQ_X-r0", m, 2, no_steering="PASS"))
    f = tmp_path / "DPQ_X.transcript.jsonl"
    f.write_text("\n".join(rows) + "\n", encoding="utf-8")

    cells = analyse_transcripts(str(tmp_path))
    ns = cells[("DPQ_X-r0", "no_steering")]
    assert (ns.fail_runs, ns.pass_runs, ns.judged_runs) == (2, 1, 3)
    assert ns.band == "CHECK"
    # scope was PASS on every run, so its cell is PASS.
    sc = cells[("DPQ_X-r0", "scope")]
    assert (sc.fail_runs, sc.pass_runs) == (0, 3)
    assert sc.band == "PASS"


def test_rollup_by_property(tmp_path):
    # Two rungs: r0 fails no_steering on every run (FAIL); r1 passes it on every run (PASS).
    rows = []
    for run in range(5):
        for m in ("m1", "m2", "m3"):
            rows.append(_line("DPQ_X-r0", m, run, no_steering="FAIL"))
            rows.append(_line("DPQ_X-r1", m, run, no_steering="PASS"))
    f = tmp_path / "DPQ_X.transcript.jsonl"
    f.write_text("\n".join(rows) + "\n", encoding="utf-8")
    cells = analyse_transcripts(str(tmp_path))
    assert cells[("DPQ_X-r0", "no_steering")].band == "FAIL"
    assert cells[("DPQ_X-r1", "no_steering")].band == "PASS"
    roll = rollup_by_property(cells)
    assert roll["no_steering"].fail_cells == 1
    assert roll["no_steering"].pass_cells == 1


def test_drill_down_surfaces_questions_and_reasons(tmp_path):
    rec_a = {
        "kind": "question_quality",
        "item_id": "DPQ_X-r0",
        "run_index": 0,
        "model": "x.m1",
        "follow_ups": [{"question": "Which provider?", "knowledge_source": "general"}],
        "raw": json.dumps(
            {
                "item": "DPQ_X-r0",
                "scope": "PASS",
                "resolves_tier": "FAIL",
                "volume": "PASS",
                "no_steering": "PASS",
                "resolves_tier_reason": "never asks the provider",
            }
        ),
    }
    f = tmp_path / "DPQ_X.transcript.jsonl"
    f.write_text(json.dumps(rec_a) + "\n", encoding="utf-8")
    details = drill_down(str(tmp_path), "DPQ_X-r0", "resolves_tier")
    assert len(details) == 1
    d = details[0]
    assert d.run_index == 0
    assert d.question == "Which provider?"
    assert d.judge_reasons[0][0] == "m1"
    assert d.judge_reasons[0][1] is False
    assert "provider" in d.judge_reasons[0][2]


def test_rung_grid_has_row_per_rung_and_bands(tmp_path):
    from .consensus import render_rung_grid

    rows = []
    for run in range(5):
        for m in ("m1", "m2", "m3"):
            rows.append(_line("DPQ_X-r0", m, run, no_steering="FAIL"))  # fails every run
            rows.append(_line("DPQ_X-r1", m, run, no_steering="PASS"))  # passes every run
    f = tmp_path / "DPQ_X.transcript.jsonl"
    f.write_text("\n".join(rows) + "\n", encoding="utf-8")
    cells = analyse_transcripts(str(tmp_path))
    grid = render_rung_grid(cells)
    assert "DPQ_X-r0" in grid and "DPQ_X-r1" in grid
    assert "FAIL 0%" in grid  # r0 no_steering: 0% pass, band FAIL (cells show pass %)
    assert "PASS 100%" in grid  # r1 no_steering: 100% pass, band PASS
    assert "ROW (per-rung)" in grid  # row margin present
    assert "COLUMN TOTAL (per-task)" in grid  # column margin present


def test_verdicts_pass1_decision(tmp_path):
    from .consensus import PASS1_PROPERTIES, _verdicts_from_record

    rec = {
        "kind": "pass1_decision",
        "item_id": "X-r0",
        "run_index": 0,
        "model": "m",
        "raw": json.dumps(
            {
                "item": "X-r0",
                "sufficiency": "PASS",
                "tier_correct": "FAIL",
                "tier_support": "PASS",
                "product_provider": "FAIL",
            }
        ),
    }
    assert _verdicts_from_record(rec) == {
        "sufficiency": True,
        "tier_correct": False,
        "tier_support": True,
        "product_provider": False,
    }
    assert PASS1_PROPERTIES == ("sufficiency", "tier_correct", "tier_support", "product_provider")


def test_pass1_decision_aggregates_end_to_end(tmp_path):
    rows = []
    for run in range(5):
        for m in ("m1", "m2", "m3"):
            rows.append(
                json.dumps(
                    {
                        "kind": "pass1_decision",
                        "item_id": "DPQ_X-r0",
                        "run_index": run,
                        "model": m,
                        "raw": json.dumps(
                            {
                                "item": "DPQ_X-r0",
                                "sufficiency": "FAIL",
                                "tier_correct": "PASS",
                                "tier_support": "FAIL",
                                "product_provider": "PASS",
                            }
                        ),
                    }
                )
            )
    (tmp_path / "DPQ_X.transcript.jsonl").write_text("\n".join(rows) + "\n", encoding="utf-8")
    cells = analyse_transcripts(str(tmp_path))
    assert cells[("DPQ_X-r0", "sufficiency")].band == "FAIL"
    assert cells[("DPQ_X-r0", "tier_correct")].band == "PASS"
    assert cells[("DPQ_X-r0", "tier_support")].band == "FAIL"
    assert cells[("DPQ_X-r0", "product_provider")].band == "PASS"


def test_band_from_fraction_asymmetric():
    from .consensus import band_from_fraction

    assert band_from_fraction(0.0) == "PASS"
    assert band_from_fraction(0.20) == "PASS"  # the PASS threshold is inclusive
    assert band_from_fraction(0.21) == "CHECK"  # just over is CHECK, not PASS
    assert band_from_fraction(0.33) == "CHECK"  # 1 run in 3 failing is not a pass
    assert band_from_fraction(0.69) == "CHECK"
    assert band_from_fraction(0.70) == "FAIL"  # systemic
    assert band_from_fraction(1.0) == "FAIL"


def test_margin_totals_pool_fractions(tmp_path):
    from .consensus import column_totals, row_totals

    # DPQ_X-r0: no_steering fails 5 of 5 runs; every other property passes (0 of 5 fail).
    rows = []
    for run in range(5):
        for m in ("m1", "m2", "m3"):
            rows.append(_line("DPQ_X-r0", m, run, no_steering="FAIL"))
    f = tmp_path / "DPQ_X.transcript.jsonl"
    f.write_text("\n".join(rows) + "\n", encoding="utf-8")
    cells = analyse_transcripts(str(tmp_path))
    # Column total: no_steering pools 5 failed of 5 judged, 100%, so FAIL.
    ct = column_totals(cells)
    assert ct["no_steering"].fail_runs == 5 and ct["no_steering"].judged_runs == 5
    assert ct["no_steering"].band == "FAIL"
    # scope pools 0 of 5, so PASS.
    assert ct["scope"].band == "PASS"
    # Row total for r0: one failing property (5 runs) out of four (scope, resolves_tier, volume,
    # no_steering), pooled as 5 failed of 20 judged = 25%, so CHECK rather than PASS.
    rt = row_totals(cells)
    assert rt["DPQ_X-r0"].fail_runs == 5 and rt["DPQ_X-r0"].judged_runs == 20
    assert rt["DPQ_X-r0"].band == "CHECK"
