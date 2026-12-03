"""Mechanical check that an AI-quoted piece of evidence really is in the user's answer.

An AI stage that makes a decision from a user's answer quotes the words its decision rests on
(answer validation Pass 1, requirement linking, provider scoring). The quote is the model's own
verification output; this module lets code test it, so a decision resting on words the user never
wrote is caught in code and not only by an eval judge. ``quote_in_text`` is the test and
``quote_problem`` says why a quote failed, in words the retry prompt can use.
"""

from __future__ import annotations

import re
from typing import Any

# A quote shorter than this cannot carry a stated condition ("AWS", "we use S3").
MIN_QUOTE_WORDS = 3
# Separate verbatim passages may be joined with an ellipsis; each passage is checked on its own.
_ELLIPSIS = re.compile(r"\.\.\.|\u2026")
# Models also stitch whole sentences from different parts of an answer without the ellipsis,
# skipping or reordering sentences. A sentence end (. ! or ? then whitespace) is then a passage
# boundary too.
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def normalise(text: Any) -> str:
    """Return the text as lower-case words only, so a verbatim quote matches regardless of punctuation and spacing."""
    return " ".join(re.findall(r"[a-z0-9]+", str(text or "").lower()))


def split_passages(quote: Any) -> list[str]:
    """Return the quote's passages: the parts between "..." / "\u2026", blank parts dropped."""
    return [p for p in _ELLIPSIS.split(str(quote or "")) if p.strip()]


def _passages_in_text(passages: list, t: str, needed: int) -> bool:
    """Return True when every passage, as normalised words, has at least ``needed`` words and is a run of the words in ``t``."""
    passages = [p for p in (normalise(p) for p in passages) if p]
    return bool(passages) and all(len(p.split()) >= needed and p in t for p in passages)


# Why a quote failed, worded so the retry can fix it. No answer text: these reach logs and causes.
QUOTE_EMPTY = "is empty (copy the words your decision rests on)"
QUOTE_SHORT = (
    f"has a passage under {MIN_QUOTE_WORDS} words (every passage between '...' must be at least "
    f"{MIN_QUOTE_WORDS} consecutive words copied exactly from the response)"
)
QUOTE_NOT_VERBATIM = (
    "is not words copied from the response (copy exact consecutive words; join separate " "passages with '...')"
)


def quote_problem(quote: Any, text: Any, min_words: int = MIN_QUOTE_WORDS) -> str:
    """Return why ``quote`` fails :func:`quote_in_text` (one of the QUOTE_* texts), or "" when it passes."""
    if quote_in_text(quote, text, min_words):
        return ""
    t = normalise(text)
    needed = min(min_words, len(t.split()))
    passages = [p for p in (normalise(p) for p in _ELLIPSIS.split(str(quote or ""))) if p]
    if not passages:
        return QUOTE_EMPTY
    if all(p in t for p in passages) and any(len(p.split()) < needed for p in passages):
        return QUOTE_SHORT
    return QUOTE_NOT_VERBATIM


def quote_in_text(quote: Any, text: Any, min_words: int = MIN_QUOTE_WORDS) -> bool:
    """Return True when every passage of the quote is a contiguous run of the answer's words.

    Passages are separated by "..." or "\u2026". Each must have at least ``min_words`` words (or be the
    whole answer when the answer is shorter) and appear, in order of its own words, in ``text``.
    A quote that fails this is also accepted when each of its sentences is such a passage: whole
    sentences stitched together without the ellipsis still contain only the user's own words. A
    word the answer does not contain still fails, as does a passage shorter than ``min_words``.

    Args:
        quote: the words the model says it copied from the answer.
        text: the answer the quote must come from.
        min_words: shortest passage accepted.

    Returns:
        True only when the quote is non-empty and every passage is verbatim in the answer.
    """
    t = normalise(text)
    needed = min(min_words, len(t.split()))  # a whole answer shorter than min_words may be quoted entire
    passages = _ELLIPSIS.split(str(quote or ""))
    if _passages_in_text(passages, t, needed):
        return True
    sentences = [s for p in passages for s in _SENTENCE_END.split(p)]
    return len(sentences) > len(passages) and _passages_in_text(sentences, t, needed)
