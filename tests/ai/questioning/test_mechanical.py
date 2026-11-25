"""Offline unit tests for the mechanical (judge-free) analysis (mechanical.py).

Deterministic and part of the default suite: they do not call Bedrock and are not
marked live_eval. They cover finding-id extraction, organisational-knowledge
detection, rung summaries and monotonicity, follow-up attribution checks and the
source precedence, using inline knowledge files and hand-built scenarios
(staircase_helpers.py).
"""

from __future__ import annotations

from app.knowledge_loader import NO_ORG_KNOWLEDGE

from .mechanical import (
    FollowUp,
    RunResult,
    best_available_source,
    check_follow_up_integrity,
    extract_finding_ids,
    has_organisational_knowledge,
    is_monotonic,
    summarise_rung,
)
from .staircase_helpers import make_scenario

KNOWLEDGE_WITH_ORG = """\
# WCQ999: Example

## Severity Test
| Severity | x | y |
|---|---|---|
| **Large** | a | b |

## Organisational Knowledge
Our platform team standardised on Provider X with custom landing zones.

## External Knowledge

### Large Constraints

#### WCQ999-L1. Some pattern
**Synopsis**: a thing.

### Medium Constraints

#### WCQ999-M1. Another pattern
**Synopsis**: another thing.
"""

KNOWLEDGE_NO_ORG = """\
# WCQ998: Example

## Severity Test
| Severity | x | y |
|---|---|---|

## Organisational Knowledge
{Organisation-specific challenges... Empty when shipped.}

## External Knowledge

### Small Constraints

#### WCQ998-S1. Pattern
**Synopsis**: s.
"""


# ── Finding id extraction ────────────────────────────────────────────────────


def test_extract_finding_ids_finds_all():
    assert extract_finding_ids(KNOWLEDGE_WITH_ORG) == {"WCQ999-L1", "WCQ999-M1"}


def test_extract_finding_ids_empty_when_none():
    assert extract_finding_ids("# no findings here") == set()


# ── Organisational-knowledge detection ───────────────────────────────────────


def test_has_org_knowledge_true():
    assert has_organisational_knowledge(KNOWLEDGE_WITH_ORG) is True


def test_has_org_knowledge_false_on_placeholder():
    # Placeholder braces count as content; a section holding only NO_ORG_KNOWLEDGE (the line
    # code writes when there is no organisational knowledge) is empty.
    shipped_empty = KNOWLEDGE_NO_ORG.replace(
        "{Organisation-specific challenges... Empty when shipped.}",
        NO_ORG_KNOWLEDGE,
    )
    assert has_organisational_knowledge(shipped_empty) is False


# ── Monotonicity ─────────────────────────────────────────────────────────────


def test_is_monotonic_true_for_clean_staircase():
    scenario = make_scenario(
        rungs=[
            {"answer": "vague", "sufficient": False, "expected_sources": ["general"]},
            {"answer": "better", "sufficient": False, "expected_sources": ["external"]},
            {"answer": "resolving", "sufficient": True, "expected_tier": "Medium"},
        ]
    )
    summaries = [
        summarise_rung(0, [RunResult(0, False, None)] * 10, scenario),
        summarise_rung(1, [RunResult(1, False, None)] * 10, scenario),
        summarise_rung(2, [RunResult(2, True, "Medium")] * 10, scenario),
    ]
    assert is_monotonic(summaries) is True


def test_is_monotonic_false_when_sufficiency_regresses():
    scenario = make_scenario(
        rungs=[
            {"answer": "a", "sufficient": False, "expected_sources": ["general"]},
            {"answer": "b", "sufficient": True, "expected_tier": "Small"},
        ]
    )
    # Rung 0 is majority-sufficient and rung 1 majority-insufficient, so sufficiency drops back.
    summaries = [
        summarise_rung(0, [RunResult(0, True, "Small")] * 10, scenario),
        summarise_rung(1, [RunResult(1, False, None)] * 10, scenario),
    ]
    assert is_monotonic(summaries) is False


def test_summarise_rung_excludes_errors_from_rate():
    scenario = make_scenario(rungs=[{"answer": "a", "sufficient": True, "expected_tier": "Large"}])
    results = [
        RunResult(0, True, "Large"),
        RunResult(0, True, "Large"),
        RunResult(0, False, None, error="ThrottlingException"),
    ]
    summary = summarise_rung(0, results, scenario)
    assert summary.errors == 1
    assert summary.runs == 3
    assert summary.sufficient_rate == 1.0  # error run excluded
    assert summary.tier_agreement == 1.0


# ── Follow-up integrity ──────────────────────────────────────────────────────


def test_integrity_clean_when_external_has_valid_id():
    fus = (FollowUp("q?", "external", finding_id="WCQ999-L1"),)
    v = check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG)
    assert v.clean


def test_integrity_flags_invalid_finding_id():
    fus = (FollowUp("q?", "external", finding_id="WCQ999-X9"),)
    v = check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG)
    assert v.invalid_finding_ids == ("WCQ999-X9",)
    assert not v.clean


def test_integrity_flags_external_without_id():
    fus = (FollowUp("q?", "external", finding_id=None),)
    v = check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG)
    assert v.external_without_finding_id == 1


def test_integrity_accepts_several_external_ids():
    fus = (FollowUp("q?", "external", finding_id="WCQ999-L1, WCQ999-M1"),)
    assert check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG).clean


def test_integrity_flags_a_listed_id_that_is_not_in_the_file():
    fus = (FollowUp("q?", "external", finding_id="WCQ999-L1, WCQ999-X9"),)
    v = check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG)
    assert v.invalid_finding_ids == ("WCQ999-X9",) and v.external_without_finding_id == 1


def test_integrity_accepts_an_optional_org_id_present_in_the_file():
    with_org_id = KNOWLEDGE_WITH_ORG.replace(
        "Our platform team standardised",
        "### Large Constraints\n#### WCQ999-ORG-L1. Platform team\nOur platform team standardised",
    )
    assert check_follow_up_integrity((FollowUp("q?", "organisational", finding_id="WCQ999-ORG-L1"),), with_org_id).clean
    assert check_follow_up_integrity((FollowUp("q?", "organisational"),), with_org_id).clean
    v = check_follow_up_integrity((FollowUp("q?", "organisational", finding_id="WCQ999-ORG-L7"),), with_org_id)
    assert v.invalid_finding_ids == ("WCQ999-ORG-L7",)


def test_integrity_flags_org_tag_when_file_has_no_org():
    shipped_empty = KNOWLEDGE_NO_ORG.replace(
        "{Organisation-specific challenges... Empty when shipped.}",
        NO_ORG_KNOWLEDGE,
    )
    fus = (FollowUp("q?", "organisational"),)
    v = check_follow_up_integrity(fus, shipped_empty)
    assert v.organisational_without_source == 1


def test_integrity_flags_unknown_source():
    fus = (FollowUp("q?", "made_up_source"),)
    v = check_follow_up_integrity(fus, KNOWLEDGE_WITH_ORG)
    assert v.unknown_sources == ("made_up_source",)


# ── Precedence: best available source ────────────────────────────────────────


def test_best_available_prefers_org_when_present():
    assert best_available_source(("organisational", "external", "general"), KNOWLEDGE_WITH_ORG) == "organisational"


def test_best_available_falls_to_external_when_no_org():
    shipped_empty = KNOWLEDGE_NO_ORG.replace(
        "{Organisation-specific challenges... Empty when shipped.}",
        NO_ORG_KNOWLEDGE,
    )
    assert best_available_source(("organisational", "external", "general"), shipped_empty) == "external"


def test_best_available_falls_to_general_when_no_knowledge():
    bare = "# nothing\n## Organisational Knowledge\n_No organisational knowledge has been added for this question._\n"
    assert best_available_source(("organisational", "external", "general"), bare) == "general"
