"""Tests that the two factor prompts (workload coupling and cross-provider balance) stay in step.

The balance prompt is the coupling prompt with only its role, read, link, comparison, tier, rationale and matching
checks changed. Every other rule must stay word for word identical, so a fix to one is a fix to both."""

import re

from src.engine import factor_tiering as ft

BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}
RULE = re.compile(r"^\d+\.\d+ (.*)$", re.M)
# Rules (by their opening words) the balance prompt changes on purpose; everything else must be identical.
CHANGED = (
    "You MUST read each response as JSON",
    "You MUST treat EVERY response as facts",
    "You MUST treat a pair marked",
    "You MUST judge ONLY THAT pair's response",
    "You MUST FIRST set link_valid",
    "You MUST NEVER use, quote or rely on another pair's",
    "For a pair with several provider entries, you MUST judge",
    "You MUST NEVER treat which provider",
    "You MUST pick the tier whose description",
    "After #-#, when the response STATES",
    "You MUST write rationale as ONE sentence",
    "For a pair with several provider entries, you MUST take",
    "You MUST VERIFY that each link_valid true",
    "You MUST VERIFY that, for a pair with several provider entries",
    "You MUST VERIFY that every claim a rationale",
    "IF any check",
)


def _bodies(text):
    """Return the rule texts with step numbers normalised (the two prompts number their rules differently)."""
    return [re.sub(r"\b\d+\.\d+\b", "#", b) for b in RULE.findall(text)]


def test_every_unchanged_coupling_rule_is_word_for_word_in_the_balance_prompt():
    balance = set(_bodies(ft.FACTOR_BALANCE_RULES))
    missing = [b for b in _bodies(ft.FACTOR_RULES) if not b.startswith(CHANGED) and b not in balance]
    assert missing == []


def test_balance_prompt_states_the_balance_rules():
    t = ft.FACTOR_BALANCE_RULES
    for phrase in (
        '"No (not selected)"',
        "IMBALANCE",
        "balanced across targets",
        "EFFORT to bring the weaker target",
        "Balance across targets",
        "HOW MUCH",
        "NEVER let WHICH provider is strong or weak change the size",
    ):
        assert phrase in t, phrase
    assert f"at most {ft.BALANCE_RATIONALE_PROMPT_CHARS} characters" in t


def test_build_prompt_picks_the_prompt_by_the_factor_class():
    def pair(fid, targets=()):
        return ft.FactorPair("DPQ_O001", fid, "q", (("azure", "Six engineers."),), targets)

    factors = {
        "F004": {"assessmentType": "cross_provider_balance", "tierBands": BANDS},
        "F001": {"assessmentType": "workload_coupling", "tierBands": BANDS},
    }
    rules, guarded = ft.build_prompt([pair("F004", ("aws", "azure"))], factors, {})
    assert rules.startswith(ft.FACTOR_BALANCE_RULES) and "targets: aws, azure" in guarded
    rules, _ = ft.build_prompt([pair("F001")], factors, {})
    assert rules.startswith(ft.FACTOR_RULES) and ft.FACTOR_BALANCE_RULES not in rules


def test_both_prompts_use_the_one_linking_test():
    """Whether a response is linked to a factor never depends on the factor's class."""
    assert ft.LINK_TEST in ft.FACTOR_RULES and ft.LINK_TEST in ft.FACTOR_BALANCE_RULES


def test_each_pair_is_judged_from_its_own_response_in_both_prompts():
    for text in (ft.FACTOR_RULES, ft.FACTOR_BALANCE_RULES):
        assert "NEVER use, quote or rely on another pair's response" in text
        assert "read ALL pairs" not in text and "MAY use another pair" not in text


def test_a_fact_may_count_for_several_factors_in_both_prompts():
    """Overlap between factors is fine: the reviewer unlinks one. No rule may drop a link because another factor owns the fact."""
    for text in (ft.FACTOR_RULES, ft.FACTOR_BALANCE_RULES):
        assert "ANOTHER factor's dimension" not in text and "another factor's dimension" not in text
        assert "the reviewer can unlink one" in text


def test_balance_prompt_links_a_current_provider_only_answer():
    assert "the current provider (not a target) has it while EVERY target lacks it" in ft.FACTOR_BALANCE_RULES


def test_balance_imbalance_is_bound_to_the_question_scope():
    """An unselected target lacks only what this question asks about; it is the factor's imbalance only when the
    question asks about the factor's dimension (e.g. a concentration driver is not a skills or controls gap)."""
    t = ft.FACTOR_BALANCE_RULES
    assert "The imbalance MUST be bound to the question's scope" in t
    assert "bound to the question's scope" in t.split("#4 VERIFY")[1]


def test_balance_prompt_reads_a_workload_answer_with_an_in_dimension_fact_tied_to_one_provider():
    t = ft.FACTOR_BALANCE_RULES
    assert "A workload answer has no entry per target" in t
    assert "that provider has it and every other target does NOT" in t
    assert "or one tied to no provider, link_valid is false" in t
    assert "NEVER infer a skills, process or controls gap from the technology alone" in t
