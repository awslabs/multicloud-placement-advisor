"""Offline tests for the in-process judge panel (judge.py).

Covers judge-model resolution and its rules, parsing of judge JSON, majority voting
over two and three judges, truncation reporting, and knowledge-use grading. No
Bedrock call is made: judge._invoke is patched with canned responses. Not marked
live_eval.
"""

from __future__ import annotations

import json as _json
from unittest.mock import patch

import pytest

from . import judge
from .judge import JudgeConfigError, resolve_judge_models
from .mechanical import FollowUp

GATE = "us.anthropic.claude-sonnet-4-6"


# ── Judge-model resolution and validation ────────────────────────────────────


def test_resolve_defaults_when_unset(monkeypatch):
    monkeypatch.delenv("QUESTIONING_JUDGE_MODELS", raising=False)
    assert resolve_judge_models(GATE) == judge.DEFAULT_JUDGE_MODELS
    assert len(judge.DEFAULT_JUDGE_MODELS) == 3  # three-model default panel


def test_resolve_two_from_env(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", "us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra")
    assert resolve_judge_models(GATE) == ("us.anthropic.claude-opus-4-8", "us.openai.gpt-5.6-terra")


def test_resolve_three_from_env(monkeypatch):
    monkeypatch.setenv(
        "QUESTIONING_JUDGE_MODELS",
        "us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5",
    )
    assert resolve_judge_models(GATE) == (
        "us.anthropic.claude-opus-4-8",
        "us.openai.gpt-5.6-terra",
        "us.anthropic.claude-sonnet-5-5",
    )


def test_reject_one(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", "only-one-model")
    with pytest.raises(JudgeConfigError, match="2 or 3 models"):
        resolve_judge_models(GATE)


def test_reject_four(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", "m-a,m-b,m-c,m-d")
    with pytest.raises(JudgeConfigError, match="2 or 3 models"):
        resolve_judge_models(GATE)


def test_reject_identical(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", "m-a,m-a")
    with pytest.raises(JudgeConfigError, match="distinct"):
        resolve_judge_models(GATE)


def test_reject_identical_in_three(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", "m-a,m-b,m-a")
    with pytest.raises(JudgeConfigError, match="distinct"):
        resolve_judge_models(GATE)


def test_reject_judge_equals_gate(monkeypatch):
    monkeypatch.setenv("QUESTIONING_JUDGE_MODELS", f"{GATE},us.openai.gpt-5.6-terra")
    with pytest.raises(JudgeConfigError, match="must not equal the gate"):
        resolve_judge_models(GATE)


# ── Single-judge parsing (strict JSON shape, tolerant extraction) ────────────


def _wrap(responses):
    """Wrap string stub payloads in the (text, meta) tuple that _invoke returns.

    Each string becomes (string, {}). Anything else (for example an exception
    instance for side_effect) is passed through unchanged.
    """
    return [(r, {}) if isinstance(r, str) else r for r in responses]


def _qa_json(scope="PASS", resolves_tier="PASS", volume="PASS", no_steering="PASS"):
    """Build a question-quality verdict in the rubric's strict JSON shape."""
    return _json.dumps(
        {
            "item": "x",
            "scope": scope,
            "scope_reason": "r",
            "resolves_tier": resolves_tier,
            "resolves_tier_reason": "r",
            "volume": volume,
            "volume_reason": "r",
            "no_steering": no_steering,
            "no_steering_reason": "r",
        }
    )


def _ku_json(verdict="PASS"):
    """Build a knowledge-use verdict in the rubric's strict JSON shape."""
    return _json.dumps({"item": "x", "knowledge_use": verdict, "knowledge_use_reason": "r"})


def test_parse_single_item_json():
    v = judge._parse_single_item(_qa_json(resolves_tier="FAIL"))
    assert v == {"scope": True, "resolves_tier": False, "volume": True, "no_steering": True}


def test_parse_single_item_tolerates_preamble_and_fence():
    text = "Here is my verdict:\n```json\n" + _qa_json(scope="FAIL") + "\n```"
    v = judge._parse_single_item(text)
    assert v["scope"] is False and v["volume"] is True


def test_parse_single_item_missing_key_is_invalid():
    # A missing property makes the object invalid, so no verdicts are recorded (the judge abstains).
    bad = _json.dumps({"item": "x", "scope": "PASS"})  # missing 3 keys
    assert judge._parse_single_item(bad) == {}


def test_parse_single_item_bad_enum_is_invalid():
    bad = _json.dumps(
        {
            "item": "x",
            "scope": "MAYBE",
            "resolves_tier": "PASS",
            "volume": "PASS",
            "no_steering": "PASS",
        }
    )
    assert judge._parse_single_item(bad) == {}


# ── Majority voting over two judges ──────────────────────────────────────────


def _fu():
    """Return one organisational follow-up for the grading calls."""
    return (FollowUp("Does the BU run a dedicated platform team on CloudA?", "organisational"),)


def _grade_with(responses):
    """Grade one item with two stubbed judges returning ``responses`` in order."""
    with patch.object(judge, "_invoke", side_effect=_wrap(responses)):
        return judge.grade_item(
            item_id="WCQ003-r1",
            question_id="WCQ003",
            severity_table="| Large | ... |",
            gap="no coupling depth",
            user_answer="standardised on CloudA",
            follow_ups=_fu(),
            judge_models=("judge-a", "judge-b"),
        )


def test_majority_both_pass():
    r = _grade_with([_qa_json(), _qa_json()])
    assert r.grades["scope"].passed is True
    assert r.grades["scope"].votes_pass == 2 and r.grades["scope"].votes_total == 2


def test_truncation_warns_and_meta_reaches_sink(capsys):
    """A judge response's stop_reason and output_tokens reach the transcript sink.

    So a judge that hit the token cap can be diagnosed afterwards. The warning
    itself is tested in test_warn_if_truncated_fires_on_cap.
    """
    records = []
    judge.set_transcript_sink(records.append)
    try:
        # judge-a stops normally; judge-b is truncated (stop_reason=max_tokens).
        side_effect = [
            (_qa_json(), {"stop_reason": "end_turn", "output_tokens": 120, "had_thinking": True}),
            (_qa_json(scope="FAIL"), {"stop_reason": "max_tokens", "output_tokens": 8000, "had_thinking": True}),
        ]
        with patch.object(judge, "_invoke", side_effect=side_effect):
            judge.grade_item(
                item_id="WCQ003-r1",
                question_id="WCQ003",
                severity_table="| Large | ... |",
                gap="g",
                user_answer="a",
                follow_ups=_fu(),
                judge_models=("judge-a", "judge-b"),
            )
    finally:
        judge.set_transcript_sink(None)
    # The meta reached the sink.
    by_model = {r["model"]: r for r in records}
    assert by_model["judge-b"]["stop_reason"] == "max_tokens"
    assert by_model["judge-b"]["output_tokens"] == 8000
    assert by_model["judge-a"]["stop_reason"] == "end_turn"


def test_warn_if_truncated_fires_on_cap(capsys):
    judge._warn_if_truncated("judge-x", {"stop_reason": "max_tokens", "output_tokens": 8000, "had_thinking": True})
    err = capsys.readouterr().err
    assert "judge-truncation" in err and "judge-x" in err
    # A normal stop must not warn.
    judge._warn_if_truncated("judge-y", {"stop_reason": "end_turn", "output_tokens": 100, "had_thinking": False})
    assert "judge-y" not in capsys.readouterr().err


def test_split_is_disputed_none():
    r = _grade_with([_qa_json(), _qa_json(scope="FAIL")])
    assert r.grades["scope"].passed is None  # 1-1 tie -> disputed
    assert r.grades["resolves_tier"].passed is True


def test_one_judge_fails_to_return_uses_the_other():
    r = _grade_with([_qa_json(), "garbage with no json"])
    # Only one judge produced a verdict, so that judge decides (a majority of 1).
    assert r.grades["scope"].passed is True
    assert r.grades["scope"].votes_total == 1


def test_judge_exception_does_not_abort(monkeypatch):
    def boom(model_id, prompt):
        if model_id == "judge-b":
            raise RuntimeError("bedrock down")
        return _qa_json(resolves_tier="FAIL"), {}

    with patch.object(judge, "_invoke", side_effect=boom):
        r = judge.grade_item(
            "x",
            "WCQ003",
            "tbl",
            "gap",
            "ans",
            _fu(),
            ("judge-a", "judge-b"),
        )
    assert r.grades["scope"].passed is True  # surviving judge counted
    assert r.grades["resolves_tier"].passed is False


# ── Majority voting over three judges ────────────────────────────────────────


def _grade_with_three(responses):
    """Grade one item with three stubbed judges returning ``responses`` in order."""
    with patch.object(judge, "_invoke", side_effect=_wrap(responses)):
        return judge.grade_item(
            item_id="WCQ003-r1",
            question_id="WCQ003",
            severity_table="| Large | ... |",
            gap="no coupling depth",
            user_answer="standardised on CloudA",
            follow_ups=_fu(),
            judge_models=("judge-a", "judge-b", "judge-c"),
        )


def test_three_judges_two_one_majority_passes():
    r = _grade_with_three([_qa_json(), _qa_json(), _qa_json(scope="FAIL")])
    # 2-1 for PASS is a majority PASS (not a disputed tie, unlike a two-judge split).
    assert r.grades["scope"].passed is True
    assert r.grades["scope"].votes_pass == 2 and r.grades["scope"].votes_total == 3


def test_three_judges_two_one_majority_fails():
    r = _grade_with_three([_qa_json(scope="FAIL"), _qa_json(scope="FAIL"), _qa_json()])
    assert r.grades["scope"].passed is False
    assert r.grades["scope"].votes_pass == 1 and r.grades["scope"].votes_total == 3


def test_three_judges_one_drops_out_remaining_two_can_tie():
    # Only two judges return a valid verdict; a 1-1 among them is disputed.
    r = _grade_with_three([_qa_json(), _qa_json(scope="FAIL"), "garbage no json"])
    assert r.grades["scope"].passed is None  # 1-1 of the two valid votes
    assert r.grades["scope"].votes_total == 2


# ── Pass 2 follow-ups: knowledge-use judging ─────────────────────────────────

_KNOWLEDGE_MD = """## Organisational Knowledge
Contoso's BU runs the ledger on CloudA with a documented single-provider dependency.

## External Knowledge
#### DPQ_X-M2. Something applicable
**Synopsis**: covers the gap.
"""


def test_parse_knowledge_use_json():
    assert judge._parse_knowledge_use(_ku_json("PASS")) is True
    assert judge._parse_knowledge_use(_ku_json("FAIL")) is False
    assert judge._parse_knowledge_use("no json here") is None
    assert judge._parse_knowledge_use(_json.dumps({"item": "x"})) is None  # missing key


def test_parse_knowledge_use_tolerates_fence():
    assert judge._parse_knowledge_use("verdict:\n```json\n" + _ku_json("FAIL") + "\n```") is False


def _ku_with(responses, models=("judge-a", "judge-b", "judge-c")):
    with patch.object(judge, "_invoke", side_effect=_wrap(responses)):
        return judge.grade_knowledge_use(
            item_id="DPQ_X-r2",
            gap="provider not named",
            user_answer="we use a cloud",
            follow_ups=_fu(),
            knowledge_markdown=_KNOWLEDGE_MD,
            judge_models=models,
        )


def test_knowledge_use_majority_pass():
    g = _ku_with([_ku_json("PASS"), _ku_json("PASS"), _ku_json("FAIL")])
    assert g.passed is True
    assert g.votes_pass == 2 and g.votes_total == 3


def test_knowledge_use_majority_fail():
    g = _ku_with([_ku_json("FAIL"), _ku_json("FAIL"), _ku_json("PASS")])
    assert g.passed is False
    assert g.votes_pass == 1 and g.votes_total == 3


def test_knowledge_use_two_judge_tie_is_disputed():
    g = _ku_with([_ku_json("PASS"), _ku_json("FAIL")], models=("judge-a", "judge-b"))
    assert g.passed is None  # 1-1 tie
    assert g.votes_total == 2


def test_knowledge_use_all_judges_silent_is_none():
    g = _ku_with(["no json", "also nothing", "still nothing"])
    assert g.passed is None and g.votes_total == 0


def test_knowledge_use_judge_exception_does_not_abort():
    def boom(model_id, prompt):
        if model_id == "judge-b":
            raise RuntimeError("bedrock down")
        return _ku_json("PASS"), {}

    with patch.object(judge, "_invoke", side_effect=boom):
        g = judge.grade_knowledge_use(
            item_id="x",
            gap="g",
            user_answer="a",
            follow_ups=_fu(),
            knowledge_markdown=_KNOWLEDGE_MD,
            judge_models=("judge-a", "judge-b"),
        )
    assert g.passed is True and g.votes_total == 1  # surviving judge counted


def test_knowledge_use_prompt_carries_file_sections_and_no_expected_sources():
    prompt = judge._build_knowledge_use_prompt(
        item_id="DPQ_X-r2",
        gap="provider not named",
        user_answer="we use a cloud",
        follow_ups=_fu(),
        knowledge_markdown=_KNOWLEDGE_MD,
    )
    assert "Organisational Knowledge" in prompt  # arbiter org section present
    assert "DPQ_X-M2" in prompt  # arbiter external finding present
    # The judges are blind to the scenario's authored expected sources. The source names
    # themselves appear in Pass 2's rules, so the check is that no expected-sources field
    # or hint reaches the prompt.
    lowered = prompt.lower()
    assert "expected_sources" not in lowered
    assert "expected sources" not in lowered
    assert "hint" not in lowered
