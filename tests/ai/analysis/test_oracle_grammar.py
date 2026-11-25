"""Offline tests of the oracle value grammar (scenarios.py) and the mechanical checks (mechanical.py). No Bedrock calls.

An oracle field lists every acceptable position separated only by " | ", so a genuine edge case is still
checked; a position must be exactly one token of the field's grammar, and anything else raises rather
than being guessed at (so "medium, not low" is an error, not "medium"). The checks run on minimal
hand-built results; the last test validates every committed scenario's payload.
"""

from __future__ import annotations

import pytest

from .mechanical import _consistency_checks, _decision_checks
from .scenarios import OracleFormatError, _parse_oracle


def _oracle(*lines: str):
    """Parse a minimal Expected Outcome block made of these field lines."""
    return _parse_oracle(
        "## Expected Outcome\n\n" + "".join(f"{line}\n" for line in lines) + "- **Key Insight**: test\n"
    )


def _result(highest="aws", tied=(), firm=True, share=0.95, score=45.0, complexity="medium") -> dict:
    """A minimal accepted result carrying the facts the oracle fields describe."""
    leaders = list(tied) if tied else ([highest] if highest else [])
    return {
        "overall_score": score,
        "provider_gravity": {
            "highest_gravity_provider": highest,
            "equivalent_candidates": list(tied),
            "migration_complexity": complexity,
            "migration_complexity_details": {"score": 40.0},
            "lead_robustness": {
                "leaders": leaders,
                "firm": firm,
                "leader_share": share if len(leaders) == 1 else None,
                "threshold": 0.9,
            },
            "provider_rankings": [],
            "gravity_spread": {"total": 0, "shares": []},
        },
    }


def _by_name(checks, name):
    return [c for c in checks if c.name == name]


# ── grammar ─────────────────────────────────────────────────────────────────────────────────────


def test_positions_are_separated_by_the_pipe_only():
    oracle = _oracle(
        "- **Highest Gravity Provider**: aws | Tie(aws+gcp)",
        "- **Multicloud Readiness**: Moderate | Good",
        "- **Migration Complexity**: medium",
        "- **Gravity Lead**: Not firm",
    )
    assert [p.label() for p in oracle.highest_gravity] == ["aws", "Tie(aws+gcp)"]
    assert oracle.readiness_bands == ("Moderate", "Good")
    assert oracle.migration_complexity == ("medium",)
    assert oracle.gravity_lead == "not firm"


def test_a_word_is_never_read_as_a_separator_or_a_value():
    """'or' / 'and' inside a value, or prose after it, is not a position: it raises."""
    for line in (
        "- **Multicloud Readiness**: Moderate or Good",
        "- **Multicloud Readiness**: Moderate (40.2/100 live)",
        "- **Migration Complexity**: medium, not low",
        "- **Migration Complexity**: Extremely high",
        "- **Highest Gravity Provider**: AWS and GCP",
    ):
        with pytest.raises(OracleFormatError):
            _oracle(line)


def test_tie_and_no_gravity_positions():
    oracle = _oracle("- **Highest Gravity Provider**: Tie(azure + gcp) | None")
    assert [p.label() for p in oracle.highest_gravity] == ["Tie(azure+gcp)", "None"]
    for bad in ("Tie(aws)", "Tie(aws+aws)", "Tie()"):
        with pytest.raises(OracleFormatError):
            _oracle(f"- **Highest Gravity Provider**: {bad}")


def test_gravity_lead_takes_one_position_only():
    with pytest.raises(OracleFormatError, match="one position only"):
        _oracle("- **Gravity Lead**: Firm | Not firm")


def test_empty_or_duplicate_positions_raise():
    for line in ("- **Multicloud Readiness**: Moderate | ", "- **Multicloud Readiness**: Good | good"):
        with pytest.raises(OracleFormatError):
            _oracle(line)


def test_a_field_stated_twice_raises():
    with pytest.raises(OracleFormatError, match="stated 2 times"):
        _oracle("- **Migration Complexity**: low", "- **Migration Complexity**: high")


def test_note_lines_are_free_text():
    oracle = _oracle(
        "- **Multicloud Readiness**: Moderate", "- **Note**: 40.2 live, within 2 points of the 40 edge; or Good"
    )
    assert oracle.readiness_bands == ("Moderate",)


def test_unstated_fields_are_not_checked():
    oracle = _oracle()
    assert oracle.highest_gravity == () and oracle.gravity_lead is None
    assert oracle.readiness_bands == () and oracle.migration_complexity == ()
    assert _decision_checks(_result(), oracle) == []


# ── any-of checks ──────────────────────────────────────────────────────────────────────────────


def test_highest_gravity_passes_on_any_listed_position():
    oracle = _oracle("- **Highest Gravity Provider**: aws | Tie(aws+gcp)")
    assert [c.passed for c in _decision_checks(_result(highest="aws"), oracle)] == [True]
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=("aws", "gcp")), oracle)] == [True]
    failed = _decision_checks(_result(highest="gcp"), oracle)
    assert [c.passed for c in failed] == [False] and "actual=gcp" in failed[0].detail


def test_a_tie_must_name_the_same_providers():
    oracle = _oracle("- **Highest Gravity Provider**: Tie(aws+gcp)")
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=("aws", "azure")), oracle)] == [False]


def test_no_gravity_position():
    oracle = _oracle("- **Highest Gravity Provider**: None")
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=()), oracle)] == [True]
    assert [c.passed for c in _decision_checks(_result(highest="aws"), oracle)] == [False]


def test_band_and_complexity_pass_on_any_listed_position():
    oracle = _oracle("- **Multicloud Readiness**: Moderate | Good", "- **Migration Complexity**: low | medium")
    ok = _decision_checks(_result(score=61.0, complexity="low"), oracle)
    assert all(c.passed for c in ok) and len(ok) == 2
    bad = _decision_checks(_result(score=85.0, complexity="high"), oracle)
    assert not any(c.passed for c in bad)


def test_gravity_lead_check():
    oracle = _oracle("- **Gravity Lead**: Firm")
    assert [c.passed for c in _decision_checks(_result(firm=True, share=0.95), oracle)] == [True]
    assert [c.passed for c in _decision_checks(_result(firm=False, share=0.6), oracle)] == [False]
    # On a tie there is no single lead, so "Firm" fails.
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=("aws", "gcp")), oracle)] == [False]
    # ...and "Not firm" passes: a tie is never a firm lead (a not-firm leader splitting with a tie is an edge case).
    not_firm = _oracle("- **Gravity Lead**: Not firm")
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=("aws", "gcp")), not_firm)] == [True]
    assert [c.passed for c in _decision_checks(_result(highest=None, tied=()), not_firm)] == [
        False
    ]  # no gravity: no lead


# ── consistency of the deterministic findings ──────────────────────────────────────────────────


def _consistency(result):
    return {c.name: c.passed for c in _consistency_checks(result)}


def test_highest_gravity_is_the_top_of_the_rankings():
    result = _result(highest="aws")
    result["provider_gravity"]["provider_rankings"] = [
        {"provider": "aws", "gravity_score": 9},
        {"provider": "gcp", "gravity_score": 5},
    ]
    assert _consistency(result)["highest_gravity_is_top_of_rankings"]
    result["provider_gravity"]["highest_gravity_provider"] = "gcp"
    assert not _consistency(result)["highest_gravity_is_top_of_rankings"]


def test_a_tie_names_exactly_the_providers_tied_on_top():
    result = _result(highest=None, tied=("aws", "gcp"))
    result["provider_gravity"]["provider_rankings"] = [
        {"provider": "aws", "gravity_score": 5},
        {"provider": "gcp", "gravity_score": 5},
        {"provider": "azure", "gravity_score": 1},
    ]
    assert _consistency(result)["highest_gravity_is_top_of_rankings"]


def test_firm_exactly_when_share_reaches_threshold():
    assert _consistency(_result(firm=True, share=0.95))["lead_firm_iff_share_reaches_threshold"]
    assert not _consistency(_result(firm=True, share=0.5))["lead_firm_iff_share_reaches_threshold"]


def test_gravity_shares_sum_to_100():
    result = _result()
    result["provider_gravity"]["gravity_spread"] = {"total": 10, "shares": [{"share": 53.6}, {"share": 46.4}]}
    assert _consistency(result)["gravity_shares_sum_to_100"]
    result["provider_gravity"]["gravity_spread"]["shares"] = [{"share": 60.0}, {"share": 46.4}]
    assert not _consistency(result)["gravity_shares_sum_to_100"]


def test_every_scenario_payload_validates_as_analysis_request():
    """Each committed scenario's analysis payload passes the strict AnalysisRequest, and its oracle parses."""
    from app.models.requests import AnalysisRequest

    from .scenarios import discover_scenarios, load_scenario

    for name in discover_scenarios():
        AnalysisRequest(**load_scenario(name).analysis_payload())
