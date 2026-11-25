"""The one reader and renderer of a question response's answer.

A response carries a definitive Yes/No in ``answer`` (a boolean, never text) and, for a Yes, the
user's text in a named object:

- a decision question (``DPQ_*``): ``provider_answers`` = {provider id: that provider's text};
- a workload context question (``WCQ*``): ``workload_answer`` = one text.

Nothing reads a provider from answer text. Every AI prompt receives an answer as JSON (see
:func:`render_answer`), so the provider is a field value and a provider named inside a response is
only words of that response, never a target provider. A quote's passages are each verbatim within
one entry (:func:`quote_problem_in`).
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

from src.engine.evidence_check import (
    _ELLIPSIS,
    QUOTE_EMPTY,
    QUOTE_NOT_VERBATIM,
    QUOTE_SHORT,
    quote_in_text,
    quote_problem,
)

WORKLOAD_KEY = "workload"  # the key of a workload answer's one text in answer_texts()
DECISION_CATEGORY = "decision_point"  # questions.json category of a decision (provider) question

# Included in every prompt that shows answers, so each model reads the JSON the same way.
ANSWER_FORMAT_NOTE = (
    'ANSWER FORMAT: each answer is JSON. A decision answer is {"provider_answers": [{"provider": ..., '
    '"response": ...}, ...]}: each entry is the user\'s response about THAT provider only, and the '
    "provider field (never words inside a response) says which provider it is. A workload answer is "
    '{"workload_answer": ...}: one response, about no specific provider. Copy each quoted passage word for '
    "word from ONE response's text (never running across two responses, never the JSON keys or the provider "
    'field); separate passages joined with " ... " may come from different responses.'
)


def field(response: Any, name: str) -> Any:
    """Return ``name`` from a response object or dict (None when absent)."""
    return response.get(name) if isinstance(response, Mapping) else getattr(response, name, None)


def is_decision_question(question: Mapping[str, Any]) -> bool:
    """Return True for a decision (provider) question, whose text is per provider.

    The test is the question's configured category; config validation requires a question in a
    decisionPointQuestions list to have category decision_point, so the two agree.
    """
    return question.get("category") == DECISION_CATEGORY


def is_decision_answer(texts: Mapping[str, str]) -> bool:
    """Return True when an answer's texts are per provider (a decision answer), not one workload text.

    The request checks put each answer's text in the object for its question's type
    (:func:`answer_shape_error`), so the shape says which it is.
    """
    return bool(texts) and WORKLOAD_KEY not in texts


def answer_shape_error(question: Mapping[str, Any], response: Any) -> str:
    """Return why an answer's text is in the wrong object for its question's configured type ("" when it is right).

    A decision question takes per-provider text in ``provider_answers``; a workload question one text in
    ``workload_answer``; a Yes needs its text. That a No carries no text is checked by the request model.
    """
    qid, yes = field(response, "question_id"), field(response, "answer") is True
    provider_text, workload_text = field(response, "provider_answers"), field(response, "workload_answer")
    if is_decision_question(question):
        if workload_text is not None:
            return f"{qid}: a decision answer's text goes in provider_answers, not workload_answer"
        if yes and not provider_text:
            return f"{qid}: a Yes decision answer needs provider_answers"
        return ""
    if provider_text is not None:
        return f"{qid}: a workload answer's text goes in workload_answer, not provider_answers"
    if yes and not (workload_text or "").strip():
        return f"{qid}: a Yes workload answer needs workload_answer"
    return ""


def is_yes(response: Any) -> bool:
    """Return True only for ``answer is True``: the definitive Yes."""
    return field(response, "answer") is True


def provider_answers(response: Any) -> dict[str, str]:
    """Return {provider id: text} of a decision answer, with empty entries dropped."""
    structured = field(response, "provider_answers")
    if not isinstance(structured, Mapping):
        return {}
    return {str(p): str(t).strip() for p, t in structured.items() if str(t or "").strip()}


def workload_answer(response: Any) -> str:
    """Return the one text of a workload answer ("" when none)."""
    text = field(response, "workload_answer")
    return text.strip() if isinstance(text, str) else ""


def answer_texts(response: Any) -> dict[str, str]:
    """Return every separate text of a Yes answer: per provider, or {WORKLOAD_KEY: text}; empty for a No."""
    if not is_yes(response):
        return {}
    if field(response, "provider_answers"):
        return provider_answers(response)
    text = workload_answer(response)
    return {WORKLOAD_KEY: text} if text else {}


def has_detail(response: Any) -> bool:
    """Return True when a Yes carries text for the AI to judge."""
    return bool(answer_texts(response))


def render_provider_texts(texts: Mapping[str, str]) -> str:
    """Return the JSON of a decision answer: one {provider, response} entry per provider (values escaped)."""
    return json.dumps(
        {"provider_answers": [{"provider": p, "response": t} for p, t in texts.items()]}, ensure_ascii=False
    )


def render_workload_text(text: str) -> str:
    """Return the JSON of a workload answer's one text (escaped)."""
    return json.dumps({"workload_answer": text}, ensure_ascii=False)


def render_texts(texts: Mapping[str, str]) -> str:
    """Return the JSON for one answer's texts (see ANSWER_FORMAT_NOTE); every value is escaped by json.dumps.

    The shape of ``texts`` decides the format.
    """
    if is_decision_answer(texts):
        return render_provider_texts(texts)
    return render_workload_text(texts.get(WORKLOAD_KEY, ""))


def render_answer(response: Any) -> str:
    """Return the JSON of a Yes answer's text for an AI prompt."""
    return render_texts(answer_texts(response))


def quote_problem_in(quote: Any, texts: Mapping[str, str]) -> str:
    """Return why ``quote`` is not verbatim in the answer's texts ("" when it is).

    Each passage (separated by "..." / "…") must be verbatim within one text (src/engine/evidence_check
    rules), so a passage never runs across two providers' entries; different passages may come from
    different entries, because a decision can rest on the answer as a whole.
    """
    passages = [p for p in _ELLIPSIS.split(str(quote or "")) if p.strip()]
    if not passages or not texts:
        return QUOTE_EMPTY
    for passage in passages:
        if any(quote_in_text(passage, text) for text in texts.values()):
            continue
        problems = {quote_problem(passage, text) for text in texts.values()}
        return QUOTE_SHORT if QUOTE_SHORT in problems else QUOTE_NOT_VERBATIM
    return ""
