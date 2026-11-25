"""In-process blind judge panel for every analysis-AI decision (requirements, gravity, factors, factor links).

Follows tests/ai/questioning/judge.py: each judge model independently grades one item (items.py) against a
versioned rubric (tests/ai/analysis/rubric/*.md). ``rubric`` injects into it the same rule text the analysis AI
was given (REQUIREMENT_RULES, GRAVITY_RULES, FACTOR_RULES and FACTOR_BALANCE_RULES, imported from the engine
modules), so the AI and its judges work to one set of rules. A property passes by majority of the judges that
returned a verdict; a tie is disputed (None). Verdicts are parsed with the tolerant JSON extractor and schema
check in tests/ai/questioning/_json.py, never regex-scraped. The Bedrock call is the questioning panel's
``_invoke`` (8000-token output cap, stop_reason captured, a warning logged when a response is truncated).

Every judge must return a usable verdict: a judge whose call fails or whose response cannot be parsed is
re-asked, with the reason, up to ANALYSIS_JUDGE_ATTEMPTS times (default 3). A batched response that splits one
entry's properties across several entries with the same id is merged, and the merge is recorded in the
transcript. A judge still without a verdict after its attempts abstains, and that is recorded.

The panel must not include the gate model (the analysis model under test), so no model grades its own output.
Entry points: ``resolve_judge_models``, ``grade`` and ``set_transcript_sink`` (where judge records are written).
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.engine.ai_requirement_analyzer import REQUIREMENT_RULES
from src.engine.factor_tiering import FACTOR_BALANCE_RULES, FACTOR_RULES
from src.engine.provider_scoring import GRAVITY_RULES
from tests.ai.questioning._json import extract_and_validate
from tests.ai.questioning.judge import _invoke

from .items import JudgeItem
from .labels import STAGE_PROPERTIES

DEFAULT_JUDGE_MODELS = (
    "us.anthropic.claude-opus-4-8",
    "us.openai.gpt-5.6-terra",
    "us.anthropic.claude-sonnet-5-5",
)
_RUBRIC_DIR = Path(__file__).parent / "rubric"
_RUBRICS = {
    "requirement": ("requirement_assessment.md", REQUIREMENT_RULES),
    "gravity": ("gravity_score.md", GRAVITY_RULES),
    "factor": (
        "factor_tier.md",
        FACTOR_RULES + "\n\n=== RULES FOR CROSS-PROVIDER FACTORS (a factor marked "
        "'cross-provider' below was judged under THESE rules, not the ones above) ===\n\n" + FACTOR_BALANCE_RULES,
    ),
    "factor_link": (
        "factor_link.md",
        FACTOR_RULES + "\n\n=== RULES FOR CROSS-PROVIDER FACTORS (a factor marked "
        "'cross-provider' below was judged under THESE rules, not the ones above) ===\n\n" + FACTOR_BALANCE_RULES,
    ),
}
_VERDICTS = ("PASS", "FAIL")
# The id key of each entry in a batched response, per stage (requirement: one entry per linked answer).
_ID_KEYS = {"requirement": "question_id", "gravity": "provider", "factor": "factor_id", "factor_link": "factor_id"}
# Attempts per judge before it abstains (call failures and unusable responses are re-asked).
JUDGE_ATTEMPTS = int(os.environ.get("ANALYSIS_JUDGE_ATTEMPTS", "3"))
_RETRY_NOTE = (
    "\n\nYOUR PREVIOUS RESPONSE COULD NOT BE USED: {problem}. Return ONLY one JSON object in the "
    "rubric's strict-JSON output format: one entry per listed id, and EACH entry holds EVERY "
    "property with its reason. Judge the item afresh."
)

_transcript_sink = None


def set_transcript_sink(sink) -> None:
    """Install a callback invoked with each raw per-judge verdict record, or None to disable."""
    global _transcript_sink
    _transcript_sink = sink


def _emit(record: dict) -> None:
    if _transcript_sink is not None:
        try:
            _transcript_sink(record)
        except Exception:  # noqa: BLE001 — capture must never break the eval
            pass


class JudgeConfigError(ValueError):
    """Raised when the judge-model parameter is invalid."""


def resolve_judge_models(gate_model: str) -> tuple[str, ...]:
    """Resolve ANALYSIS_JUDGE_MODELS: 2-3 distinct models, none equal to the gate."""
    raw = os.environ.get("ANALYSIS_JUDGE_MODELS", "").strip()
    models = tuple(m.strip() for m in raw.split(",") if m.strip()) if raw else DEFAULT_JUDGE_MODELS
    if len(models) not in (2, 3):
        raise JudgeConfigError(f"ANALYSIS_JUDGE_MODELS must list 2 or 3 models (got {len(models)}: {models!r}).")
    if len(set(models)) != len(models):
        raise JudgeConfigError(f"Judge models must be distinct (got {models!r}).")
    if gate_model in models:
        raise JudgeConfigError(f"A judge model must not equal the gate model under test ({gate_model!r}).")
    return models


def rubric(stage: str) -> str:
    """The stage's rubric with its shared rule text injected."""
    name, rules = _RUBRICS[stage]
    return (_RUBRIC_DIR / name).read_text(encoding="utf-8").replace("{RULES}", rules)


def build_prompt(item: JudgeItem) -> str:
    """Rubric + the item."""
    return (
        f"{rubric(item.stage)}\n\n----\nGRADE THIS ITEM:\n\n{item.block}\n\n"
        "Return ONLY one JSON object, exactly in the rubric's strict-JSON output format."
    )


@dataclass(frozen=True)
class Parsed:
    """One judge response, parsed: verdicts (None when unusable), why not, and whether rows were merged."""

    verdicts: dict[str, dict[str, dict[str, str]]] | None
    problem: str = ""
    merged: bool = False


def parse_verdicts(item: JudgeItem, text: str) -> dict[str, dict[str, dict[str, str]]] | None:
    """{sub_id: {prop: {"verdict", "reason"}}} from one judge's response; None when invalid."""
    return parse_response(item, text).verdicts


def parse_response(item: JudgeItem, text: str) -> Parsed:
    """Parse one judge response.

    Single items use sub_id "". Batched items need every listed sub id with every property; entries sharing
    an id are merged first (a judge may split one entry's properties across several).
    """
    props = STAGE_PROPERTIES[item.stage]
    if item.list_key is None:
        res = extract_and_validate(text, required_keys=props, enum_values={p: _VERDICTS for p in props})
        return Parsed({"": _entry(res.data, props)}) if res.ok and res.data else Parsed(None, "no valid JSON object")
    res = extract_and_validate(text, required_keys=(item.list_key,))
    rows = res.data.get(item.list_key) if res.ok and res.data else None
    if not isinstance(rows, list):
        return Parsed(None, f'no JSON object with a "{item.list_key}" list')
    merged_rows, merged = _merge_rows(rows, _ID_KEYS[item.stage], item.sub_ids)
    missing = [s for s in item.sub_ids if not all(merged_rows.get(s, {}).get(p) in _VERDICTS for p in props)]
    if missing:
        return Parsed(None, f"entries missing or without PASS/FAIL for every property: {missing}", merged)
    return Parsed({s: _entry(merged_rows[s], props) for s in item.sub_ids}, "", merged)


def _merge_rows(rows: list[Any], id_key: str, sub_ids: list[str]) -> tuple[dict[str, dict[str, Any]], bool]:
    """Rows keyed by id; True when any were merged.

    Entries sharing an id are merged. An entry with no id continues the entry before it. A merge may
    only add properties not already set: a conflicting value drops that id, so the response is
    invalid and the judge is re-asked rather than a verdict being guessed.
    """
    out: dict[str, dict[str, Any]] = {}
    merged, last, conflicted = False, None, set()
    for row in rows:
        if not isinstance(row, dict):
            continue
        rid = row.get(id_key) if id_key in row else last
        if rid not in sub_ids:
            continue
        merged |= rid in out
        target = out.setdefault(rid, {})
        if any(k in target and target[k] != v for k, v in row.items() if k != id_key):
            conflicted.add(rid)
        target.update({k: v for k, v in row.items() if k not in target})
        last = rid
    return {k: v for k, v in out.items() if k not in conflicted}, merged


def _entry(data: dict[str, Any], props) -> dict[str, dict[str, str]]:
    return {p: {"verdict": data[p], "reason": str(data.get(f"{p}_reason") or "")} for p in props}


@dataclass(frozen=True)
class Grade:
    """Panel majority for one (sub item, property); passed None = no verdicts or a tie."""

    sub_id: str
    prop: str
    passed: bool | None
    votes_pass: int
    votes_total: int


def grade(item: JudgeItem, judge_models: tuple[str, ...], *, scenario: str = "", run_index: int = 0) -> list[Grade]:
    """Grade one item with the blind panel; emits one transcript record per judge."""
    prompt = build_prompt(item)
    base = {"scenario": scenario, "stage": item.stage, "item_id": item.item_id, "run_index": run_index}
    _emit({"kind": "judge_item", **base, "sub_ids": item.sub_ids, "content": item.content})
    per_judge: list[dict[str, dict[str, dict[str, str]]]] = []
    for model in judge_models:
        verdicts = _judge_with_retries(item, prompt, model, {"kind": "judge_verdict", **base, "model": model})
        if verdicts:
            per_judge.append(verdicts)
    return tally(item, per_judge)


def _judge_with_retries(
    item: JudgeItem, prompt: str, model: str, record: dict
) -> dict[str, dict[str, dict[str, str]]] | None:
    """One judge's verdicts, re-asking with the reason until usable or JUDGE_ATTEMPTS is spent.

    Each failed attempt is emitted as a ``judge_attempt`` record (with the raw text when there is one); the
    final outcome is one ``judge_verdict`` record, so the report counts each judge once.
    """
    attempt_prompt, problem = prompt, ""
    for attempt in range(1, JUDGE_ATTEMPTS + 1):
        try:
            text, meta = _invoke(model, attempt_prompt)
        except Exception as exc:  # noqa: BLE001 — a judge error is retried, then abstains; never crashes the panel
            problem = f"call failed: {type(exc).__name__}"
            _emit({**record, "kind": "judge_attempt", "attempt": attempt, "problem": problem})
            continue
        parsed = parse_response(item, text)
        if parsed.verdicts:
            _emit(
                {
                    **record,
                    "verdicts": parsed.verdicts,
                    "attempts": attempt,
                    "merged_rows": parsed.merged,
                    "stop_reason": meta.get("stop_reason"),
                    "output_tokens": meta.get("output_tokens"),
                }
            )
            return parsed.verdicts
        problem = parsed.problem
        _emit(
            {
                **record,
                "kind": "judge_attempt",
                "attempt": attempt,
                "problem": problem,
                "raw": text,
                "stop_reason": meta.get("stop_reason"),
                "output_tokens": meta.get("output_tokens"),
            }
        )
        attempt_prompt = prompt + _RETRY_NOTE.format(problem=problem)
    _emit({**record, "verdicts": None, "attempts": JUDGE_ATTEMPTS, "error": f"no usable verdict: {problem}"})
    return None


def tally(item: JudgeItem, per_judge: list[dict[str, dict[str, dict[str, str]]]]) -> list[Grade]:
    """Majority per (sub item, property); a tie is disputed (None)."""
    grades = []
    for sub in item.sub_ids or [""]:
        for prop in STAGE_PROPERTIES[item.stage]:
            votes = [j[sub][prop]["verdict"] == "PASS" for j in per_judge if sub in j]
            passes = sum(votes)
            passed = None if not votes or passes * 2 == len(votes) else passes * 2 > len(votes)
            grades.append(Grade(sub, prop, passed, passes, len(votes)))
    return grades
