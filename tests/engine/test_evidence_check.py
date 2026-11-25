"""Tests for evidence_check.quote_in_text, the mechanical verbatim-quote check shared by the AI stages."""

from src.engine.evidence_check import QUOTE_EMPTY, QUOTE_NOT_VERBATIM, QUOTE_SHORT, quote_in_text, quote_problem

ANSWER = "We keep about 40 TB in BigQuery, refreshed daily for pricing models."


def test_verbatim_quote_matches_ignoring_case_and_punctuation():
    assert quote_in_text("about 40 TB in BigQuery refreshed daily", ANSWER)
    assert quote_in_text("ABOUT 40 tb, in BigQuery", ANSWER)


def test_paraphrase_or_words_out_of_order_do_not_match():
    assert not quote_in_text("roughly 40 TB in BigQuery", ANSWER)
    assert not quote_in_text("BigQuery about 40 TB", ANSWER)


def test_too_short_or_empty_quote_does_not_match():
    assert not quote_in_text("BigQuery", ANSWER)
    assert not quote_in_text("", ANSWER)
    assert not quote_in_text(None, ANSWER)


def test_a_whole_answer_shorter_than_three_words_may_be_quoted_entire():
    assert quote_in_text("40TB daily", "~40TB, daily")
    assert not quote_in_text("40TB", "~40TB, daily")


def test_passages_joined_by_an_ellipsis_are_each_checked():
    assert quote_in_text("We keep about 40 TB ... refreshed daily for pricing", ANSWER)
    assert quote_in_text("We keep about 40 TB\u2026 refreshed daily for pricing", ANSWER)
    assert not quote_in_text("We keep about 40 TB ... refreshed hourly for pricing", ANSWER)
    assert not quote_in_text("We keep about 40 TB ... daily", ANSWER)  # a passage under 3 words


LONG = (
    "The ML pipelines run on SageMaker, and the AWS team helped design them. ElastiCache Redis backs "
    "caching for the same workflows. Other platforms have equivalent ML services, so this is real cost."
)


def test_whole_sentences_stitched_without_an_ellipsis_match():
    # A model can skip a sentence or put a later sentence first; whole sentences still match.
    assert quote_in_text(
        "The ML pipelines run on SageMaker. Other platforms have equivalent ML services, so this is real cost.", LONG
    )
    assert quote_in_text("Other platforms have equivalent ML services. ElastiCache Redis backs caching", LONG)


def test_stitched_sentences_still_need_the_users_own_words():
    assert not quote_in_text("The ML pipelines run on SageMaker. Other clouds have equivalent ML services.", LONG)
    assert not quote_in_text("The ML pipelines run on SageMaker. Real cost.", LONG)  # a sentence under 3 words
    assert not quote_in_text("BigQuery about 40 TB. Refreshed daily for pricing", ANSWER)  # reordered inside a sentence


def test_quote_problem_says_which_rule_failed_without_answer_text():
    assert quote_problem("about 40 TB in BigQuery", ANSWER) == ""
    assert quote_problem("", ANSWER) == QUOTE_EMPTY
    assert quote_problem("We keep about 40 TB ... daily", ANSWER) == QUOTE_SHORT  # verbatim, but a passage is short
    assert quote_problem("roughly 40 TB in BigQuery", ANSWER) == QUOTE_NOT_VERBATIM
    assert "bigquery" not in (QUOTE_SHORT + QUOTE_NOT_VERBATIM).lower()


def test_output_token_limit_can_only_be_raised(monkeypatch):
    from src.engine.constants import MIN_OUTPUT_TOKEN_LIMIT, output_token_limit

    monkeypatch.setenv("BEDROCK_MAX_OUTPUT_TOKENS", "4000")
    assert output_token_limit() == MIN_OUTPUT_TOKEN_LIMIT
    monkeypatch.setenv("BEDROCK_MAX_OUTPUT_TOKENS", "48000")
    assert output_token_limit() == 48000
    assert MIN_OUTPUT_TOKEN_LIMIT == 32000
    monkeypatch.setenv("BEDROCK_MAX_OUTPUT_TOKENS", "x")
    assert output_token_limit() == MIN_OUTPUT_TOKEN_LIMIT
