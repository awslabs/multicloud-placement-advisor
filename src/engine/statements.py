"""Numbered statements: the evidence an AI stage points at instead of copies.

A model asked to copy the words a decision rests on makes copying mistakes: a 2-word fragment, a dropped "not",
pieces out of order, a quote over the length it was told. So the response is split into numbered statements
(whole sentences), the model returns statement numbers, and code builds the evidence text from them
(``evidence_text``). The text is the user's own words by construction, in order, and never a fragment. Anthropic's
Citations API takes the same approach: the source is chunked into sentences and the model cites sentence indices.
factor_tiering uses this module.

Numbering runs across all of a pair's entries (provider entries of a decision answer), so a number names one
statement of that pair. The rendered form (``render_numbered``) is JSON, so every statement is escaped like any
other user text.
"""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from src.engine import answers

# A sentence ends at . ! or ? followed by whitespace and a capital letter, digit, quote or bracket, so "e.g. the",
# "3.5 TB" and "vs. other" stay whole. Line breaks always end a statement (bullets, paragraphs).
_SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"\u201c\u2018(\[])")
_LINE_BREAK = re.compile(r"[\r\n]+")
SOFT_EVIDENCE_CHARS = 180  # an evidence length target; factor_tiering logs when it is exceeded, never a failure


@dataclass(frozen=True)
class Statement:
    """One numbered statement of a pair's response."""

    number: int
    provider: str  # "" for a workload answer
    text: str


def split_statements(text: str) -> list[str]:
    """Return the whole sentences of ``text``, in order (a line break also ends one)."""
    parts: list[str] = []
    for line in _LINE_BREAK.split(str(text or "")):
        parts.extend(s.strip() for s in _SENTENCE_BREAK.split(line.strip()) if s.strip())
    return parts


def number_statements(texts: Sequence[tuple[str, str]]) -> list[Statement]:
    """Return every statement of a pair's entries, numbered 1..n across the entries."""
    out: list[Statement] = []
    for provider, text in texts:
        label = "" if provider == answers.WORKLOAD_KEY else provider
        for sentence in split_statements(text):
            out.append(Statement(len(out) + 1, label, sentence))
    return out


NOT_SELECTED = "No (not selected)"


def render_numbered(texts: Sequence[tuple[str, str]], targets: Sequence[str] = (), current: str = "") -> str:
    """Return the JSON of a pair's response as numbered statements (escaped like any user text).

    With ``targets``, a decision answer lists every target provider: a target the answer did not select is an
    entry {"provider", "role", "answer": "No (not selected)"} with no statements, so the model can compare
    targets; the current provider and any other non-target entry are labelled (``role``).
    """
    statements = number_statements(texts)
    if answers.is_decision_answer(dict(texts)):
        entries: dict[str, list[dict[str, Any]]] = {}
        for s in statements:
            entries.setdefault(s.provider, []).append({"n": s.number, "statement": s.text})
        if not targets:
            return json.dumps(
                {"provider_answers": [{"provider": p, "statements": items} for p, items in entries.items()]},
                ensure_ascii=False,
            )
        listed: list[dict[str, Any]] = []
        for p in targets:
            listed.append(
                {"provider": p, "role": "target", "statements": entries[p]}
                if p in entries
                else {"provider": p, "role": "target", "answer": NOT_SELECTED}
            )
        for p, items in entries.items():
            if p not in targets:
                role = "current provider, not a target" if p == current else "not a target (context only)"
                listed.append({"provider": p, "role": role, "statements": items})
        return json.dumps({"provider_answers": listed}, ensure_ascii=False)
    return json.dumps(
        {"workload_answer": [{"n": s.number, "statement": s.text} for s in statements]}, ensure_ascii=False
    )


def evidence_text(statements: Sequence[Statement], selected: Sequence[int]) -> str:
    """Return the user's own words for the selected numbers: whole statements, in the order they appear."""
    chosen = set(selected)
    return " ".join(s.text for s in statements if s.number in chosen)


def _numbers(value: Any) -> list[int] | None:
    """Return ``value`` as a list of ints (bools are not numbers), or None when it is not one."""
    if not isinstance(value, list) or any(isinstance(v, bool) or not isinstance(v, int) for v in value):
        return None
    return list(value)


def selection_problem(ranked: Any, selected: Any, statements: Sequence[Statement]) -> str:
    """Return why the model's ranking or selection is unusable ("" when fine). The text carries no answer words.

    Both must be lists of statement numbers of this pair, without repeats; at least one must be selected; and
    every selected number must be ranked.
    """
    ranked_ids, selected_ids = _numbers(ranked), _numbers(selected)
    if ranked_ids is None or selected_ids is None:
        return "ranked_statements and selected_statements must be lists of statement numbers"
    if not selected_ids:
        return "selected_statements is empty"
    valid = {s.number for s in statements}
    bad = sorted({n for n in ranked_ids + selected_ids if n not in valid})
    if bad:
        return f"statement number {bad[0]} is not one of this response's statements (1-{len(statements)})"
    if len(set(ranked_ids)) != len(ranked_ids) or len(set(selected_ids)) != len(selected_ids):
        return "a statement number is repeated"
    if not set(selected_ids) <= set(ranked_ids):
        return "selected_statements has a number that is not in ranked_statements"
    return ""


def selection_is_top_of_ranking(ranked: Sequence[int], selected: Sequence[int]) -> bool:
    """Return True when nothing ranked above a selected statement was left out.

    A warning only (factor_tiering logs it): the ranking follows a generic priority, and a top-ranked statement
    that does not decide this tier may rightly be skipped.
    """
    return set(ranked[: len(selected)]) == set(selected)
