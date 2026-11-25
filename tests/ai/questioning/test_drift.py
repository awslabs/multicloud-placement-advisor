"""Offline tests for the drift crossing (drift.py): the authored outcome, compared in code, crossed with the judges' band.

Transcript records are written to tmp_path and rungs are stand-in objects; nothing calls Bedrock.
"""

import json
from types import SimpleNamespace

from tests.ai.questioning import drift


def test_classify_four_cases_and_mixed():
    assert drift.classify("YES", "PASS") == "WORKING"
    assert drift.classify("NO", "FAIL") == "GATE FAILURE"
    assert drift.classify("NO", "PASS") == "TEST QUALITY: EXPECTATION"
    assert drift.classify("YES", "FAIL") == "TEST QUALITY: CRITERIA"
    assert drift.classify("YES", "CHECK") == "MIXED"


def test_combine_bands():
    assert drift.combine_bands(["PASS", "PASS"]) == "PASS"
    assert drift.combine_bands(["PASS", "FAIL"]) == "FAIL"
    assert drift.combine_bands(["PASS", "CHECK"]) == "CHECK"
    assert drift.combine_bands([None]) is None


def _write(tmp_path, records):
    """Write records as one transcript file in tmp_path and return the folder path."""
    (tmp_path / "Q1.transcript.jsonl").write_text("\n".join(json.dumps(r) for r in records))
    return str(tmp_path)


def test_pass1_deviation_the_judges_pass_is_test_quality(tmp_path):
    d = _write(
        tmp_path,
        [
            {"kind": "pass1_gate", "item_id": "Q1-r0", "run_index": i, "is_sufficient": True, "severity_tier": "Medium"}
            for i in range(3)
        ],
    )
    rung = SimpleNamespace(sufficient=False, expected_tier=None)
    rows = drift.pass1_rows(d, lambda _: rung, lambda _i, _p: "PASS")
    assert len(rows) == 1 and rows[0].match == "NO" and rows[0].klass == "TEST QUALITY: EXPECTATION"
    assert rows[0].observed == "SUFFICIENT MEDIUM" and rows[0].expected == "INSUFFICIENT"


def test_pass1_sufficient_rung_uses_tier_and_both_judge_cells(tmp_path):
    d = _write(
        tmp_path,
        [
            {"kind": "pass1_gate", "item_id": "Q1-r3", "run_index": i, "is_sufficient": True, "severity_tier": "Small"}
            for i in range(3)
        ],
    )
    rung = SimpleNamespace(sufficient=True, expected_tier="Small")
    seen = []

    def band(item, prop):
        seen.append(prop)
        return "FAIL" if prop == "tier_correct" else "PASS"

    rows = drift.pass1_rows(d, lambda _: rung, band)
    assert set(seen) == {"sufficiency", "tier_correct"} and rows[0].klass == "TEST QUALITY: CRITERIA"


def test_pass2_source_tags_against_expected_sources(tmp_path):
    fu = lambda tag: {"knowledge_source": tag, "question": "q"}  # noqa: E731
    d = _write(
        tmp_path,
        [
            {"kind": "knowledge_use", "item_id": "Q1-r1", "run_index": i, "follow_ups": [fu("external")]}
            for i in range(3)
        ],
    )
    rung = SimpleNamespace(expected_sources=["organisational", "external"])
    rows = drift.pass2_rows(d, lambda _: rung, lambda _i, _p: "FAIL")
    assert rows[0].match == "YES" and rows[0].klass == "TEST QUALITY: CRITERIA"


def test_render_lists_only_non_working_rows_in_upper_case():
    rows = [
        drift.DriftRow("Q1-r0", "INSUFFICIENT", "INSUFFICIENT", 3, 3, "PASS", "WORKING"),
        drift.DriftRow("Q1-r1", "INSUFFICIENT", "SUFFICIENT LARGE", 0, 3, "FAIL", "GATE FAILURE"),
    ]
    out = drift.render("Pass 1", rows)
    assert "| Q1-r1 | INSUFFICIENT | SUFFICIENT LARGE | NO | FAIL | **GATE FAILURE** |" in out
    assert "| Q1-r0 |" not in out and "| WORKING | 1 |" in out
