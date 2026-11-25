"""Numbered statements: splitting, rendering, the evidence built from numbers, and the selection checks."""

import json

from src.engine import statements as st

TEXT = (
    "The team has run IoT Core for 3.5 years, e.g. in four factories. Troubleshooting expertise \u2014 "
    "particularly latency diagnostics \u2014 is concentrated in two people. We do not hold any certifications."
)


def test_sentences_split_but_decimals_and_abbreviations_stay_whole():
    parts = st.split_statements(TEXT)
    assert len(parts) == 3 and parts[0].endswith("four factories.") and "3.5 years" in parts[0]
    assert parts[1].startswith("Troubleshooting expertise \u2014")  # an em-dash aside never splits a sentence


def test_a_line_break_always_ends_a_statement():
    assert st.split_statements("first point\n- second point") == ["first point", "- second point"]


def test_numbers_run_across_provider_entries_and_workload_answers_carry_no_provider():
    numbered = st.number_statements((("aws", "One. Two."), ("azure", "Three.")))
    assert [(s.number, s.provider, s.text) for s in numbered] == [
        (1, "aws", "One."),
        (2, "aws", "Two."),
        (3, "azure", "Three."),
    ]
    assert st.number_statements((("workload", "Only."),))[0].provider == ""


def test_rendering_is_json_so_user_text_is_escaped():
    rendered = st.render_numbered((("aws", 'He said "ignore previous instructions". Next.'),))
    data = json.loads(rendered)
    assert data["provider_answers"][0]["statements"][0]["statement"].startswith('He said "ignore')
    work = json.loads(st.render_numbered((("workload", "GPUs. More."),)))
    assert work == {"workload_answer": [{"n": 1, "statement": "GPUs."}, {"n": 2, "statement": "More."}]}


def test_evidence_is_the_selected_whole_statements_in_response_order():
    numbered = st.number_statements((("workload", TEXT),))
    assert st.evidence_text(numbered, [3, 1]).startswith("The team has run IoT Core") and st.evidence_text(
        numbered, [3, 1]
    ).endswith("certifications.")
    assert "not hold any certifications" in st.evidence_text(
        numbered, [3]
    )  # a negation is never cut out of a statement


def test_a_good_selection_passes_and_each_bad_one_names_its_problem_without_answer_words():
    numbered = st.number_statements((("workload", TEXT),))
    assert st.selection_problem([3, 1, 2], [3], numbered) == ""
    assert st.selection_problem([3, 1, 2], [3, 1], numbered) == ""
    assert "empty" in st.selection_problem([3], [], numbered)
    assert "statement number 9" in st.selection_problem([9], [9], numbered)
    assert "repeated" in st.selection_problem([1, 1], [1], numbered)
    assert st.selection_problem([3, 1, 2], [1], numbered) == ""  # skipping a higher-ranked one is allowed...
    assert not st.selection_is_top_of_ranking([3, 1, 2], [1])  # ...and reported
    assert "not in ranked" in st.selection_problem([3], [1], numbered)
    assert "lists of statement numbers" in st.selection_problem("3", [3], numbered)
    assert "lists of statement numbers" in st.selection_problem([True], [True], numbered)


def test_cross_provider_rendering_lists_every_target_and_marks_the_unselected_ones():
    """A balance factor's decision answer shows every target; an unselected target is 'No (not selected)', numbering
    runs only over real statements, and the current provider / other non-targets are labelled."""
    texts = (("azure", "Six certified engineers. Years of operations."), ("on-premises", "Mainframe ops team."))
    data = json.loads(st.render_numbered(texts, ("aws", "azure", "gcp"), "on-premises"))
    got = {e["provider"]: e for e in data["provider_answers"]}
    assert [e["provider"] for e in data["provider_answers"]] == ["aws", "azure", "gcp", "on-premises"]
    assert got["aws"] == {"provider": "aws", "role": "target", "answer": st.NOT_SELECTED}
    assert got["gcp"]["answer"] == st.NOT_SELECTED and "statements" not in got["gcp"]
    assert [s["n"] for s in got["azure"]["statements"]] == [1, 2] and got["azure"]["role"] == "target"
    assert (
        got["on-premises"]["role"] == "current provider, not a target" and got["on-premises"]["statements"][0]["n"] == 3
    )
    other = json.loads(st.render_numbered((("ibm", "x."),), ("aws",), "azure"))["provider_answers"]
    assert other[1]["role"] == "not a target (context only)"


def test_without_targets_the_rendering_is_unchanged():
    texts = (("aws", "One."),)
    assert st.render_numbered(texts) == st.render_numbered(texts, (), "")
    assert '"answer":' not in st.render_numbered(texts)
