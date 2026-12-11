"""Tests for factor linking criteria with secondaries (src/engine/factor_criteria.py, factor_tiering.validate).

Linking criteria are split in code at each upper-case AND (the primary before the first AND, one secondary per
later AND). A link names its criterion and says where each secondary was found: in that pair's own response
("self") or in another candidate response of the same factor in the same call. Code checks every part of that
choice. No AI calls are made: the tests feed tool outputs to the validator and read the prompt text.
"""

from src.engine import factor_criteria as fc
from src.engine import factor_tiering as ft

FACTORS = {
    "F003": {
        "id": "F003",
        "tierBands": {"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}},
    }
}
KNOWLEDGE = """# F003: X

## Magnitude Test

| Tier | For this factor, this means | A response resolves this tier when it describes… | Stronger | Weaker |
|---|---|---|---|---|
| **Medium** | Provider-shaped process | provider templates; a licence tied to one provider AND no cross-provider review practice | x | y |

## Example Responses

### Small
- Routine paperwork.
"""
CRITS = {"F003": fc.by_id(fc.criteria(KNOWLEDGE))}
LICENCE = ft.FactorPair("DPQ_C001", "F003", "licence?", (("aws", "Licence L runs only on AWS."),))
PRACTICE = ft.FactorPair(
    "DPQ_O002", "F003", "BU scope?", (("aws", "Licence reviews are run for AWS only. Teams are in Leeds."),)
)


def _item(pair, **extra):
    """Return a linked contribution for ``pair`` on C3 (the licence AND practice criterion), citing its statement 1."""
    base = {
        "question_id": pair.question_id,
        "factor_id": pair.factor_id,
        "link_valid": True,
        "critique": "c",
        "tier": "Medium",
        "placement": "middle",
        "value": 5,
        "ranked_statements": [1],
        "rationale": "r",
        "selected_statements": [1],
        "criterion_id": "C3",
        "primary_quote": "Licence L runs only on AWS",
        "primary_relation": "SUPPORTS",
        "secondaries": [{"source": "self", "statements": [1], "quote": "runs only on AWS", "relation": "SUPPORTS"}],
    }
    base.update(extra)
    return base


def test_the_text_before_the_first_and_is_primary_and_each_later_and_starts_a_secondary():
    assert fc.split_at_and("a licence tied to one provider AND no review practice AND no FinOps") == (
        "a licence tied to one provider",
        ("no review practice", "no FinOps"),
    )


def test_a_lower_case_and_is_wording_never_a_split():
    assert fc.split_at_and("templates and solution constructs that must be rewritten") == (
        "templates and solution constructs that must be rewritten",
        (),
    )
    assert fc.split_at_and("governance via OPA/Rego and/or Custodian") == (
        "governance via OPA/Rego and/or Custodian",
        (),
    )


def test_every_uppercase_and_in_the_factor_knowledge_is_in_a_criterion():
    """AND has one meaning: the criteria delimiter. It never appears in a column that is not a criterion source."""
    import re

    for n in range(1, 9):
        md = open(f"data/knowledge/factors/F00{n}.md").read()
        in_criteria = sum(len(fc._AND.findall(" " + fc._clean(t) + " ")) for _, t in fc._texts(md))
        assert len(re.findall(r"\bAND\b", md)) == in_criteria, f"F00{n}"


def test_criteria_come_from_tier_rows_resolve_items_and_example_responses():
    items = fc.criteria(KNOWLEDGE)
    assert [(c.id, c.tier, c.primary, c.secondaries) for c in items] == [
        ("C1", "Medium", "Provider-shaped process", ()),
        ("C2", "Medium", "provider templates", ()),
        ("C3", "Medium", "a licence tied to one provider", ("no cross-provider review practice",)),
        ("C4", "Small", "Routine paperwork", ()),
    ]
    assert (
        "C3 [Medium] primary: a licence tied to one provider | secondary 1: no cross-provider review practice"
        in fc.render(items)
    )


def test_the_real_f003_knowledge_splits_its_and_examples():
    items = fc.criteria(open("data/knowledge/factors/F003.md").read())
    licence = next(c for c in items if c.primary.startswith("A single-provider licence or BYOL restriction"))
    assert licence.secondaries and licence.secondaries[0].startswith(
        "no FinOps, procurement or vendor-vetting practice"
    )


def test_a_secondary_cited_from_another_pair_is_kept_with_its_words():
    raw = {
        "contributions": [
            _item(
                LICENCE,
                secondaries=[
                    {
                        "source": "DPQ_O002",
                        "statements": [1],
                        "quote": "Licence reviews are run for AWS only",
                        "relation": "SUPPORTS",
                    }
                ],
                rationale="runs only on AWS; secondary from DPQ_O002: reviews for AWS only",
            ),
            _item(PRACTICE, criterion_id="C1", secondaries=[], primary_quote="Licence reviews are run for AWS only"),
        ]
    }
    values, failures = ft.validate(raw, [LICENCE, PRACTICE], FACTORS, CRITS)
    assert failures == {}
    v = values["DPQ_C001"]["F003"]
    assert v["criterion_id"] == "C3" and v["secondaries"] == [
        {
            "secondary": "no cross-provider review practice",
            "source": "DPQ_O002",
            "relation": "SUPPORTS",
            "quote": "Licence reviews are run for AWS only",
            "evidence": "Licence reviews are run for AWS only.",
        }
    ]


def test_a_secondary_from_its_own_response_is_self():
    values, failures = ft.validate({"contributions": [_item(LICENCE)]}, [LICENCE], FACTORS, CRITS)
    assert failures == {} and values["DPQ_C001"]["F003"]["secondaries"][0]["source"] == "self"


def test_an_unknown_criterion_fails_the_check():
    _, failures = ft.validate({"contributions": [_item(LICENCE, criterion_id="C9")]}, [LICENCE], FACTORS, CRITS)
    assert "criterion_id C9 is not a criterion of F003" in failures[("DPQ_C001", "F003")]


def test_the_tier_must_be_the_chosen_criterions_tier():
    _, failures = ft.validate({"contributions": [_item(LICENCE, tier="Large", value=8)]}, [LICENCE], FACTORS, CRITS)
    assert "tier must be the chosen criterion's tier (C3 is Medium)" in failures[("DPQ_C001", "F003")]


def test_one_entry_is_needed_per_secondary():
    _, failures = ft.validate({"contributions": [_item(LICENCE, secondaries=[])]}, [LICENCE], FACTORS, CRITS)
    assert "secondaries must have exactly 1 entries" in failures[("DPQ_C001", "F003")]


def test_a_secondary_from_a_question_not_in_the_call_fails_the_check():
    raw = {
        "contributions": [
            _item(
                LICENCE, secondaries=[{"source": "DPQ_O004", "statements": [1], "quote": "x", "relation": "SUPPORTS"}]
            )
        ]
    }
    _, failures = ft.validate(raw, [LICENCE], FACTORS, CRITS)
    assert "set link_valid false" in failures[("DPQ_C001", "F003")]


def test_a_secondary_with_no_source_fails_the_check():
    raw = {
        "contributions": [
            _item(LICENCE, secondaries=[{"source": "", "statements": [], "quote": "", "relation": "NEUTRAL"}])
        ]
    }
    _, failures = ft.validate(raw, [LICENCE], FACTORS, CRITS)
    assert "source must be" in failures[("DPQ_C001", "F003")]


def test_a_secondary_statement_number_must_belong_to_its_source():
    raw = {
        "contributions": [
            _item(
                LICENCE,
                secondaries=[{"source": "DPQ_O002", "statements": [7], "quote": "x", "relation": "SUPPORTS"}],
                rationale="secondary from DPQ_O002: x",
            ),
            _item(PRACTICE, criterion_id="C1", secondaries=[], primary_quote="Licence reviews are run for AWS only"),
        ]
    }
    _, failures = ft.validate(raw, [LICENCE, PRACTICE], FACTORS, CRITS)
    assert "statement number 7 is not one of DPQ_O002's statements" in failures[("DPQ_C001", "F003")]


def test_a_borrowed_secondary_must_be_named_in_the_rationale():
    raw = {
        "contributions": [
            _item(
                LICENCE,
                secondaries=[
                    {
                        "source": "DPQ_O002",
                        "statements": [1],
                        "quote": "Licence reviews are run for AWS only",
                        "relation": "SUPPORTS",
                    }
                ],
            ),
            _item(PRACTICE, criterion_id="C1", secondaries=[], primary_quote="Licence reviews are run for AWS only"),
        ]
    }
    _, failures = ft.validate(raw, [LICENCE, PRACTICE], FACTORS, CRITS)
    assert 'the rationale must say "secondary from DPQ_O002' in failures[("DPQ_C001", "F003")]


def test_no_knowledge_means_no_criterion_checks():
    item = _item(LICENCE)
    del item["criterion_id"]
    values, failures = ft.validate({"contributions": [item]}, [LICENCE], FACTORS, {})
    assert failures == {} and "criterion_id" not in values["DPQ_C001"]["F003"]


def _identify(text):
    """Return the literal #2 IDENTIFY section of a prompt."""
    return text[text.index("#2 IDENTIFY the criterion") : text.index("#3 CONSTRUCT")]


def test_the_identify_section_is_written_out_and_word_for_word_the_same_in_both_prompts():
    assert _identify(ft.FACTOR_RULES) == _identify(ft.FACTOR_BALANCE_RULES)
    src = open("src/engine/factor_tiering.py", encoding="utf-8").read()
    assert (
        "2.2 You MUST choose, in criterion_id, the ONE criterion whose PRIMARY fact THAT pair's response states." in src
    )
    assert "identify_section(" not in src and "IDENTIFY_STEPS" not in src  # static text, never generated


def test_the_identify_checks_are_the_same_in_both_prompts_and_point_at_identify_steps():
    import re

    def checks(text):
        verify = text[text.index("#4 VERIFY") : text.index("#5 RETURN")]
        return [re.sub(r"^4\.\d+ ", "", line) for line in verify.splitlines() if "remediate at STEP 2." in line]

    coupling, balance = checks(ft.FACTOR_RULES), checks(ft.FACTOR_BALANCE_RULES)
    assert coupling == balance and len(coupling) == 16
    steps = set(re.findall(r"^(2\.\d+) ", _identify(ft.FACTOR_RULES), re.M))
    for line in coupling:
        assert re.search(r"STEP (2\.\d+)\.$", line).group(1) in steps, line


def test_a_secondary_may_be_inferred_by_the_link_tests_one_step_rule_and_the_rationale_says_so():
    section = _identify(ft.FACTOR_RULES)
    assert "would conclude in ONE step that it is MOST LIKELY true." in section  # the LINK_TEST inference rule
    assert "When a SECONDARY fact is implied, you MUST say in the rationale that it is inferred." in section
    assert "NEVER infer a SECONDARY" not in section


def test_both_prompts_return_the_new_fields_and_list_the_criteria():
    schema = ft._tool_schema()["input_schema"]["properties"]["contributions"]["items"]
    assert {"criterion_id", "secondaries"} <= set(schema["required"])
    for text in (ft.FACTOR_RULES, ft.FACTOR_BALANCE_RULES):
        assert "selected_statements, criterion_id, primary_quote, primary_relation and secondaries." in text
    _, guarded = ft.build_prompt([LICENCE], FACTORS, {"F003": KNOWLEDGE})
    assert "#### Criteria of F003" in guarded and "C3 [Medium] primary: a licence tied to one provider" in guarded


def test_a_secondary_labelled_contradicts_is_not_linked_without_a_retry():
    raw = {
        "contributions": [
            _item(
                LICENCE,
                secondaries=[
                    {"source": "self", "statements": [1], "quote": "runs only on AWS", "relation": "CONTRADICTS"}
                ],
            )
        ]
    }
    audit = []
    values, failures = ft.validate(raw, [LICENCE], FACTORS, CRITS, audit)
    v = values["DPQ_C001"]["F003"]
    assert failures == {}
    # The same shape as any other not-linked pair, so Review & Adjust shows and treats it the same way.
    assert (
        set(v) == {"not_linked", "rationale", "dropped_by"}
        and v["not_linked"] is True
        and v["dropped_by"] == "judgement"
    )
    assert v["rationale"].startswith("secondary not stated in any response: no cross-provider review practice")
    assert audit[0]["secondaries"][0]["relation"] == "CONTRADICTS"  # labelled quotes for audit only


def test_a_neutral_primary_is_not_linked_without_a_retry():
    values, failures = ft.validate(
        {"contributions": [_item(LICENCE, primary_relation="NEUTRAL")]}, [LICENCE], FACTORS, CRITS
    )
    assert failures == {} and values["DPQ_C001"]["F003"]["rationale"].startswith("primary not stated")


def test_a_quote_not_copied_from_the_cited_statements_is_retried():
    raw = {
        "contributions": [
            _item(
                LICENCE,
                secondaries=[
                    {"source": "self", "statements": [1], "quote": "no review practice exists", "relation": "SUPPORTS"}
                ],
            )
        ]
    }
    values, failures = ft.validate(raw, [LICENCE], FACTORS, CRITS)
    assert values == {} and "not words copied from the response" in failures[("DPQ_C001", "F003")]


def test_a_primary_quote_must_come_from_its_own_response():
    _, failures = ft.validate(
        {"contributions": [_item(LICENCE, primary_quote="Licence reviews are run")]}, [LICENCE], FACTORS, CRITS
    )
    assert "primary of C3: the quote is not words copied from the response" in failures[("DPQ_C001", "F003")]


def test_quote_check_ignores_case_spacing_and_curly_quotes():
    pair = ft.FactorPair("Q", "F003", "q", (("aws", "We’re  on AWS only."),))
    assert ft._quote_problem("we're on aws", pair, [1], "x") == ""


# A response with two facts in one statement, for the joined-quote checks.
ESTATE = ft.FactorPair(
    "DPQ_G003",
    "F005",
    "q",
    (
        (
            "gcp",
            "About 3 TB a day of ad data, all of it unsampled, arrives through the first-party transfer into BigQuery.",
        ),
    ),
)


def test_a_quote_may_join_passages():
    """Separate passages joined with '...' (or the ellipsis character) pass when each is copied word for word."""
    assert ft._quote_problem("About 3 TB a day ... arrives through the first-party transfer", ESTATE, [1], "x") == ""
    assert ft._quote_problem("About 3 TB a day \u2026 the first-party transfer into BigQuery", ESTATE, [1], "x") == ""


def test_joined_passages_may_come_in_any_order():
    """Each passage must be the answer's words; their order is free (the AI may lead with the strongest fact)."""
    assert ft._quote_problem("arrives through the first-party transfer ... About 3 TB a day", ESTATE, [1], "x") == ""


def test_a_quote_leading_with_a_later_sentence_passes():
    """The quote an analysis run produced for C28: a later sentence's passage first, then an earlier one's."""
    pair = ft.FactorPair(
        "WCQ002",
        "F002",
        "q",
        (
            (
                "workload",
                "The 20TB on-premises historian relies on vendor-specific SQL extensions (T-SQL stored procedures and "
                "triggers) for real-time data compression. AWS Timestream is used for ingested telemetry with its own "
                "proprietary query dialect for time-series aggregations.",
            ),
        ),
    )
    quote = (
        "AWS Timestream is used for ingested telemetry with its own proprietary query dialect for time-series "
        "aggregations...vendor-specific SQL extensions (T-SQL stored procedures and triggers)"
    )
    assert ft._quote_problem(quote, pair, [], "x") == ""


def test_a_joined_passage_needs_three_words_but_a_single_quote_does_not():
    assert "has a passage under 3 words" in ft._quote_problem("About 3 TB ... BigQuery", ESTATE, [1], "x")
    assert ft._quote_problem("BigQuery", ESTATE, [1], "x") == ""


def test_both_prompts_label_every_quote_and_say_code_refuses_on_a_non_supports_label():
    for text in (ft.FACTOR_RULES, ft.FACTOR_BALANCE_RULES):
        for line in (
            "You MUST copy every quote word for word from the statements it cites; you MAY join separate passages",
            "You MUST label words CONTRADICTS when they point against the fact.",
            "You MUST NEVER label words SUPPORTS when the fact is broader or narrower than the words.",
            "code sets the pair NOT linked when its PRIMARY fact or ANY SECONDARY fact is NOT labelled SUPPORTS.",
        ):
            assert line in text
        assert "You MUST NEVER cite statements that contradict" not in text
