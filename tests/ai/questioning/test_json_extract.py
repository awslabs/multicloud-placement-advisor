"""Offline tests for tolerant JSON extraction and schema validation (_json.py).

A model's JSON can arrive bare, fenced, behind an unterminated fence, with a trailing
comma, or wrapped in prose; each must be extracted. A missing key or a value outside
its allowed set must be reported, never silently accepted.
"""

from __future__ import annotations

from ._json import extract_and_validate, extract_json


def test_bare_json():
    obj, strat = extract_json('{"a": 1, "b": "x"}')
    assert obj == {"a": 1, "b": "x"} and strat == "bare"


def test_fenced_json():
    obj, strat = extract_json('here:\n```json\n{"a": 1}\n```\nthanks')
    assert obj == {"a": 1} and strat == "fenced"


def test_unterminated_fence_is_salvaged():
    # Valid JSON after an opening fence with no closing fence.
    obj, strat = extract_json('verdict:\n```json\n{"knowledge_use": "PASS"}')
    assert obj == {"knowledge_use": "PASS"}
    assert strat in ("fenced", "balanced")


def test_trailing_comma_is_salvaged():
    # An otherwise complete object with a trailing comma before }.
    obj, strat = extract_json('{"item": "x", "tier": "PASS",\n}')
    assert obj == {"item": "x", "tier": "PASS"} and strat == "bare"


def test_trailing_comma_before_bracket_is_salvaged():
    obj, _ = extract_json('{"xs": [1, 2, 3,], "y": "z",}')
    assert obj == {"xs": [1, 2, 3], "y": "z"}


def test_comma_inside_string_is_preserved():
    # The salvage must not touch a comma inside a string value.
    obj, _ = extract_json('{"a": "x, y", "b": "z",}')
    assert obj == {"a": "x, y", "b": "z"}


def test_trailing_comma_in_fenced_block():
    obj, strat = extract_json('verdict:\n```json\n{"knowledge_use": "FAIL",}\n```')
    assert obj == {"knowledge_use": "FAIL"} and strat in ("fenced", "bare")


def test_prose_wrapped_balanced_object():
    obj, strat = extract_json('I think the answer is {"scope": "FAIL"} overall.')
    assert obj == {"scope": "FAIL"} and strat == "balanced"


def test_balanced_ignores_braces_in_strings():
    obj, _ = extract_json('{"reason": "uses a { brace } in text", "v": "PASS"}')
    assert obj == {"reason": "uses a { brace } in text", "v": "PASS"}


def test_no_json_returns_none():
    obj, strat = extract_json("no object here at all")
    assert obj is None and strat is None


def test_empty_returns_none():
    assert extract_json("") == (None, None)


def test_validate_ok():
    r = extract_and_validate('{"knowledge_use": "PASS"}', ("knowledge_use",), {"knowledge_use": ("PASS", "FAIL")})
    assert r.ok and r.data == {"knowledge_use": "PASS"} and r.error is None


def test_validate_missing_key_reported():
    r = extract_and_validate('{"item": "x"}', ("knowledge_use",))
    assert not r.ok and "missing required keys" in r.error
    assert "knowledge_use" in r.error


def test_validate_bad_enum_reported():
    r = extract_and_validate('{"knowledge_use": "MAYBE"}', ("knowledge_use",), {"knowledge_use": ("PASS", "FAIL")})
    assert not r.ok and "not in allowed" in r.error


def test_validate_no_json_reported():
    r = extract_and_validate("prose only", ("knowledge_use",))
    assert not r.ok and r.error == "no JSON object found"
