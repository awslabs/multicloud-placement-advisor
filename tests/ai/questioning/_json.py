"""Tolerant JSON extraction and schema validation for judge verdicts.

A verdict is never scraped from a model's prose with a regex, and a clean fenced
block is never assumed: models return valid JSON wrapped in preamble text, behind an
unterminated ``` fence, or with a trailing comma. So:

  1. Each rubric pins the output to an explicit JSON shape.
  2. ``extract_json`` extracts tolerantly: bare JSON, then a fenced block, then a
     balanced {...} object found in the text.
  3. ``extract_and_validate`` checks required keys and allowed values and reports
     why a response failed, instead of dropping it silently.

Used by judge.py and consensus.py. Pure and offline; tested in test_json_extract.py.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ExtractResult:
    """Outcome of a tolerant extract+validate attempt."""

    ok: bool
    data: dict | None
    error: str | None  # why extraction/validation failed (never None when ok is False)
    strategy: str | None  # which extraction strategy succeeded ("bare"/"fenced"/"balanced")


def _strip_trailing_commas(text: str) -> str:
    """Remove trailing commas before } or ] (for example '...description.",\\n}').

    Aware of string literals, so a comma inside a string value is never touched.
    Models sometimes emit an otherwise complete object with a trailing comma, which
    strict json.loads rejects; this salvages that case without loosening anything else.
    """
    out = []
    in_str = False
    esc = False
    for i, c in enumerate(text):
        if in_str:
            out.append(c)
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
            out.append(c)
        elif c == ",":
            # look ahead past whitespace: drop the comma if the next non-ws is } or ]
            j = i + 1
            while j < len(text) and text[j] in " \t\r\n":
                j += 1
            if j < len(text) and text[j] in "}]":
                continue  # skip this trailing comma
            out.append(c)
        else:
            out.append(c)
    return "".join(out)


def _try_bare(text: str) -> dict | None:
    """Parse the whole text as a JSON object, retrying once with trailing commas removed."""
    stripped = text.strip()
    try:
        obj = json.loads(stripped)
        return obj if isinstance(obj, dict) else None
    except (ValueError, TypeError):
        pass
    # Salvage a trailing comma (…,}) which strict json.loads rejects.
    try:
        obj = json.loads(_strip_trailing_commas(stripped))
        return obj if isinstance(obj, dict) else None
    except (ValueError, TypeError):
        return None


def _try_fenced(text: str) -> dict | None:
    """Parse a ```json ... ``` or ``` ... ``` block, tolerating a missing closing fence."""
    import re

    # closed fence first
    m = re.search(r"```(?:json)?\s*\n(.*?)\n```", text, re.DOTALL | re.IGNORECASE)
    if m:
        obj = _try_bare(m.group(1))
        if obj is not None:
            return obj
    # unterminated fence: take everything after the opening fence
    m = re.search(r"```(?:json)?\s*\n(.*)", text, re.DOTALL | re.IGNORECASE)
    if m:
        return _try_balanced(m.group(1))
    return None


def _try_balanced(text: str) -> dict | None:
    """Return the first balanced {...} that parses as a JSON object, ignoring braces inside strings.

    Scans from each "{" in turn, so preamble and trailing prose are skipped.
    """
    start = text.find("{")
    while start != -1:
        depth = 0
        in_str = False
        esc = False
        for i in range(start, len(text)):
            c = text[i]
            if in_str:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    in_str = False
            else:
                if c == '"':
                    in_str = True
                elif c == "{":
                    depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0:
                        obj = _try_bare(text[start : i + 1])
                        if obj is not None:
                            return obj
                        break
        start = text.find("{", start + 1)
    return None


def extract_json(text: str) -> tuple[dict | None, str | None]:
    """Extract a JSON object from model text.

    Returns:
        (obj, strategy), where strategy is "bare", "fenced" or "balanced"; (None, None) when none is found.
    """
    if not text:
        return None, None
    obj = _try_bare(text)
    if obj is not None:
        return obj, "bare"
    obj = _try_fenced(text)
    if obj is not None:
        return obj, "fenced"
    obj = _try_balanced(text)
    if obj is not None:
        return obj, "balanced"
    return None, None


def extract_and_validate(
    text: str,
    required_keys: tuple[str, ...],
    enum_values: dict[str, tuple[Any, ...]] | None = None,
) -> ExtractResult:
    """Extract a JSON object and validate its required keys and allowed values.

    enum_values maps a key to its allowed values; a key that is present with any
    other value fails validation (reported, not coerced). On failure the result
    keeps the extracted object, if any, and says why in ``error``.
    """
    obj, strategy = extract_json(text)
    if obj is None:
        return ExtractResult(False, None, "no JSON object found", None)
    missing = [k for k in required_keys if k not in obj]
    if missing:
        return ExtractResult(False, obj, f"missing required keys: {missing}", strategy)
    if enum_values:
        for key, allowed in enum_values.items():
            if key in obj and obj[key] not in allowed:
                return ExtractResult(
                    False,
                    obj,
                    f"key {key!r}={obj[key]!r} not in allowed {allowed}",
                    strategy,
                )
    return ExtractResult(True, obj, None, strategy)
