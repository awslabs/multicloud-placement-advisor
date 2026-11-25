"""In-process blind judge panel for the properties code cannot check.

pytest calls this module directly and it invokes the judge models on Bedrock
(invoke_model), so one ``pytest -m live_eval`` run executes the gate and the judging.

Three graders, each returning a majority verdict per property:
  - ``grade_pass1_decision``: the Pass 1 decision (rubric/pass1_decision.md);
  - ``grade_item``: the quality of Pass 2's follow-up questions (rubric/scope_appropriateness.md);
  - ``grade_knowledge_use``: whether the follow-ups used the right knowledge (rubric/knowledge_use.md).

Each judge grades independently and never sees another judge's verdict; a property
passes only by a strict majority of the judges that returned a verdict. The judge
models come from QUESTIONING_JUDGE_MODELS (``resolve_judge_models``): 2 or 3 distinct
models, none equal to the gate model under test. The grading prompt carries no gate
identity, expected outcome or test authorship, so a judge from the same model family
as the gate is acceptable. Every raw judge response can be captured through
``set_transcript_sink``.
"""

from __future__ import annotations

import json
import logging
import os
import sys
from dataclasses import dataclass
from pathlib import Path

import boto3

from app.services.validation_service import PASS1_RULES, PASS2_RULES
from src.engine import answers
from src.utils.aws_runtime_config import resolve_aws_region

from ._json import ExtractResult, extract_and_validate
from .mechanical import FollowUp

_RUBRIC_PATH = Path(__file__).parent / "rubric" / "scope_appropriateness.md"
_KNOWLEDGE_USE_RUBRIC_PATH = Path(__file__).parent / "rubric" / "knowledge_use.md"
_PASS1_RUBRIC_PATH = Path(__file__).parent / "rubric" / "pass1_decision.md"

# Default panel when QUESTIONING_JUDGE_MODELS is unset: three models from two providers, so the
# panel reaches a majority whenever all three return a verdict. resolve_judge_models rejects the
# panel if any of them is the gate model.
DEFAULT_JUDGE_MODELS = (
    "us.anthropic.claude-opus-4-8",
    "us.openai.gpt-5.6-terra",
    "us.anthropic.claude-sonnet-5-5",
)

_PROPERTIES = ("scope", "resolves_tier", "volume", "no_steering")
_PASS1_PROPERTIES = ("sufficiency", "tier_correct", "tier_support", "product_provider")


class JudgeConfigError(ValueError):
    """Raised when the judge-model parameter is invalid."""


def resolve_judge_models(gate_model: str) -> tuple[str, ...]:
    """Return the judge models from QUESTIONING_JUDGE_MODELS (comma-separated), or the default panel.

    The panel must have 2 or 3 models (3 avoids ties when every judge answers), all
    distinct, and none equal to the gate model under test, so the gate never grades
    itself.

    Raises:
        JudgeConfigError: when any of these rules is broken.
    """
    raw = os.environ.get("QUESTIONING_JUDGE_MODELS", "").strip()
    models = tuple(m.strip() for m in raw.split(",") if m.strip()) if raw else DEFAULT_JUDGE_MODELS

    if len(models) not in (2, 3):
        raise JudgeConfigError(
            "QUESTIONING_JUDGE_MODELS must list 2 or 3 models (3 preferred) "
            f"(got {len(models)}: {models!r}). Pick two or three separate judge models."
        )
    if len(set(models)) != len(models):
        raise JudgeConfigError(f"The judge models must all be distinct (got {models!r}).")
    if gate_model in models:
        raise JudgeConfigError(
            f"A judge model must not equal the gate model under test ({gate_model!r}) "
            "— that reintroduces self-bias. Pick judges different from the gate."
        )
    return models


@dataclass(frozen=True)
class PropertyGrade:
    """Majority verdict for one property across the judge panel."""

    name: str
    passed: bool | None  # None if no judge returned a verdict, or on a tie
    votes_pass: int
    votes_total: int


@dataclass(frozen=True)
class ItemGrades:
    """Panel verdicts for one graded item (one run of one rung), keyed by property name."""

    item_id: str
    grades: dict[str, PropertyGrade]


_bedrock_client = None

# ── Transcript capture (optional, local) ──────────────────────────────────────
# The judge functions reduce each judge's response to PASS/FAIL. A sink, when set,
# receives every raw per-judge record, so a verdict can be investigated or re-judged
# offline. The reliability test sets one that appends to the run's transcript JSONL.
# A sink is: callable(record: dict) -> None.
_transcript_sink = None

_log = logging.getLogger(__name__)


def set_transcript_sink(sink) -> None:
    """Install a callback invoked with each raw per-judge verdict record, or None to disable."""
    global _transcript_sink
    _transcript_sink = sink


def _emit(record: dict) -> None:
    """Pass one record to the transcript sink, if set; a sink error never reaches the eval."""
    if _transcript_sink is not None:
        try:
            _transcript_sink(record)
        except Exception:  # noqa: BLE001 - capture must never break the eval
            pass


def _client():
    """Return the shared bedrock-runtime client, created on first use."""
    global _bedrock_client
    if _bedrock_client is None:
        _bedrock_client = boto3.client("bedrock-runtime", region_name=resolve_aws_region())
    return _bedrock_client


def _build_prompt(
    question_id: str,
    severity_table: str,
    gap: str,
    user_answer: str,
    follow_ups: tuple[FollowUp, ...],
    current_provider: str = "",
    target_platforms: tuple[str, ...] = (),
) -> str:
    """Build the follow-up quality grading prompt: the rubric (with Pass 2's rules) plus the item."""
    rubric = _RUBRIC_PATH.read_text(encoding="utf-8").replace("{RULES}", PASS2_RULES)
    fu_lines = "\n".join(f"  - [{fu.knowledge_source}] {fu.question}" for fu in follow_ups) or "  - (none produced)"
    context_block = (
        "Customer-provided context (customer-supplied placeholders — the customer's "
        "own stated facts, NOT a vendor the answer identified):\n"
        f"  Current Provider: {current_provider.upper() or '(unspecified)'}\n"
        f"  Target Platforms: {', '.join(p.upper() for p in target_platforms) or '(unspecified)'}\n\n"
    )
    return (
        f"{rubric}\n\n"
        "----\n"
        "GRADE THIS ITEM:\n\n"
        f"item: {question_id}\n"
        f"Question severity table (oracle):\n{severity_table}\n\n"
        f"{context_block}"
        f"{answers.ANSWER_FORMAT_NOTE}\n"
        f"User's (insufficient) answer: {user_answer}\n"
        f"Gap the gate was closing: {gap}\n"
        f"Follow-up question(s) the gate produced:\n{fu_lines}\n\n"
        "Return ONLY one JSON object for this item, exactly in the rubric's "
        "strict-JSON output format (keys: item, scope, scope_reason, "
        "resolves_tier, resolves_tier_reason, volume, volume_reason, "
        "no_steering, no_steering_reason; each verdict PASS or FAIL)."
    )


def _invoke(model_id: str, prompt: str) -> tuple[str, dict]:
    """Call one judge model on Bedrock, using the OpenAI or Anthropic request body as the id requires.

    Returns a tuple (text, meta). meta carries the diagnostics that tell a truncated
    response apart from a formatting or empty one:
      - stop_reason: why generation ended. "max_tokens" (Anthropic) or "length"
        (OpenAI) means the response was cut off at the token cap; any other value
        with an unparseable body is a formatting or empty-response problem.
      - output_tokens: tokens generated, to show how close to the cap it ran.
      - had_thinking: whether a thinking or reasoning block was present (Anthropic
        only; None for OpenAI), since such a block uses budget ahead of the JSON.
    A judge that returns no text gives text="" and abstains; it does not stop the
    panel. A truncated response is logged by _warn_if_truncated.
    """
    if ".openai." in model_id:
        body = json.dumps(
            {
                "messages": [{"role": "user", "content": prompt}],
                "max_completion_tokens": 8000,
            }
        )
        resp = _client().invoke_model(modelId=model_id, body=body)
        data = json.loads(resp["body"].read())
        choice = (data.get("choices") or [{}])[0]
        text = (choice.get("message") or {}).get("content", "") or ""
        usage = data.get("usage") or {}
        meta = {
            "stop_reason": choice.get("finish_reason"),
            "output_tokens": usage.get("completion_tokens"),
            "had_thinking": None,
        }
        _warn_if_truncated(model_id, meta)
        return text, meta
    # Anthropic default
    body = json.dumps(
        {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 8000,
            "messages": [{"role": "user", "content": prompt}],
        }
    )
    resp = _client().invoke_model(modelId=model_id, body=body)
    data = json.loads(resp["body"].read())
    # content[0] is not always text: a model can emit a leading thinking or reasoning
    # block with no "text" field. Take the first text block; fall back to "" so a judge
    # that returned no text abstains (no verdict) instead of stopping the panel.
    blocks = data.get("content", []) or []
    text = next((b["text"] for b in blocks if b.get("type") == "text" and "text" in b), "")
    usage = data.get("usage") or {}
    meta = {
        "stop_reason": data.get("stop_reason"),
        "output_tokens": usage.get("output_tokens"),
        "had_thinking": any(b.get("type") in ("thinking", "reasoning") for b in blocks),
    }
    _warn_if_truncated(model_id, meta)
    return text, meta


# Bedrock stop_reasons that mean the response was CUT OFF at the token cap.
_TRUNCATION_STOP_REASONS = {"max_tokens", "length"}


def _warn_if_truncated(model_id: str, meta: dict) -> None:
    """Warn when a judge response hit the token cap (truncated).

    It only logs and does not change control flow, so it cannot cause the failure it
    reports. The warning goes to the module logger and to stderr, so it shows in the
    run log and live.
    """
    if meta.get("stop_reason") in _TRUNCATION_STOP_REASONS:
        msg = (
            f"[judge-truncation] {model_id} hit the token cap "
            f"(stop_reason={meta.get('stop_reason')}, "
            f"output_tokens={meta.get('output_tokens')}, "
            f"had_thinking={meta.get('had_thinking')}) — verdict likely dropped; "
            f"RAISE max_tokens."
        )
        _log.warning(msg)
        print(msg, file=sys.stderr)


def _check_single_item(text: str) -> tuple[dict[str, bool], ExtractResult]:
    """Parse one judge's follow-up quality response; return the verdicts and the extraction result.

    The extraction result (valid, strategy, error) goes to the transcript; see _parse_single_item.
    """
    result = extract_and_validate(
        text,
        required_keys=_PROPERTIES,
        enum_values={p: ("PASS", "FAIL") for p in _PROPERTIES},
    )
    if not result.ok or result.data is None:
        return {}, result
    return {p: result.data[p] == "PASS" for p in _PROPERTIES}, result


def _parse_single_item(text: str) -> dict[str, bool]:
    """Parse PASS/FAIL per follow-up quality property from one judge's JSON response.

    Uses tolerant JSON extraction and schema validation (_json.py), never a regex over
    prose. Verdicts are returned only when the object validates; a failed parse
    returns {}, meaning the judge abstains rather than fails.
    """
    return _check_single_item(text)[0]


def grade_item(
    item_id: str,
    question_id: str,
    severity_table: str,
    gap: str,
    user_answer: str,
    follow_ups: tuple[FollowUp, ...],
    judge_models: tuple[str, ...],
    run_index: int = 0,
    current_provider: str = "",
    target_platforms: tuple[str, ...] = (),
) -> ItemGrades:
    """Grade one run's follow-up questions with the blind panel; majority per property.

    Properties: scope, resolves_tier, volume and no_steering (rubric/scope_appropriateness.md).
    Each judge is called independently and sees no other judge's verdict. A property
    passes only if a strict majority of the judges that returned a verdict passed it;
    a tie gives passed=None (disputed). The customer-provided current and target
    providers are included so a follow-up that quotes them is not mistaken for
    steering; they are not evidence that the answer identified a provider. Every
    judge response is emitted to the transcript as kind "question_quality".
    """
    prompt = _build_prompt(
        question_id,
        severity_table,
        gap,
        user_answer,
        follow_ups,
        current_provider,
        target_platforms,
    )
    fu_dump = [
        {"question": fu.question, "knowledge_source": fu.knowledge_source, "finding_id": fu.finding_id}
        for fu in follow_ups
    ]

    per_judge: list[dict[str, bool]] = []
    for model_id in judge_models:
        try:
            raw, _meta = _invoke(model_id, prompt)
            parsed, result = _check_single_item(raw)
            per_judge.append(parsed)
            _emit(
                {
                    "kind": "question_quality",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "follow_ups": fu_dump,
                    "raw": raw,
                    "parsed": parsed,
                    "valid": result.ok,
                    "parse_strategy": result.strategy,
                    "parse_error": result.error,
                    "stop_reason": _meta.get("stop_reason"),
                    "output_tokens": _meta.get("output_tokens"),
                    "had_thinking": _meta.get("had_thinking"),
                }
            )
        except Exception as exc:  # noqa: BLE001 - a judge failure must not abort the run
            per_judge.append({})
            _emit(
                {
                    "kind": "question_quality",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "follow_ups": fu_dump,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )

    grades: dict[str, PropertyGrade] = {}
    for prop in _PROPERTIES:
        votes = [j[prop] for j in per_judge if prop in j]
        if not votes:
            grades[prop] = PropertyGrade(prop, None, 0, 0)
            continue
        passes = sum(1 for v in votes if v)
        if passes * 2 > len(votes):
            passed: bool | None = True
        elif passes * 2 < len(votes):
            passed = False
        else:
            passed = None  # tie / dispute
        grades[prop] = PropertyGrade(prop, passed, passes, len(votes))
    return ItemGrades(item_id=item_id, grades=grades)


# ── Pass 1 decision judging ──────────────────────────────────────────────────
#
# Judges whether Pass 1 made a good call: the sufficiency decision, the tier (when
# sufficient), whether its stated evidence justifies the call, and whether it handled
# the product or provider as its rules require. The reliability test calls it on every
# run, sufficient and insufficient, so Pass 1 is graded across all N runs. Same blind
# panel and majority as above, with its own rubric and four properties.


def _build_pass1_prompt(
    item_id: str,
    severity_table: str,
    user_answer: str,
    is_sufficient: bool,
    severity_tier: str | None,
    rationale: str,
    knowledge_markdown: str = "",
    current_provider: str = "",
    target_platforms: tuple[str, ...] = (),
    gap: str = "",
) -> str:
    """Build the Pass 1 decision grading prompt: the rubric (with Pass 1's rules) plus the decision.

    The knowledge file's organisational and external sections are included as the
    arbiter, so the judge can tell a real reference (a finding or organisational detail
    the gate had) from a fabrication. Without them, a judge that cannot see the cited
    knowledge would wrongly call it fabricated. By default Pass 1 itself sees a trimmed
    view (Severity Test, organisational knowledge and finding synopses), but the judge
    needs the full sections to check what the rationale cites.
    """
    rubric = _PASS1_RUBRIC_PATH.read_text(encoding="utf-8").replace("{RULES}", PASS1_RULES)
    knowledge_block = (
        "Knowledge file (ARBITER — use to tell a real reference from a fabrication; "
        "a finding id or org detail the rationale cites is NOT fabricated if it "
        "appears here):\n"
        f"{_org_section(knowledge_markdown)}\n\n"
        f"{_external_section(knowledge_markdown)}\n\n"
        if knowledge_markdown
        else ""
    )
    context_block = (
        "Customer-provided context (customer-supplied placeholders for this "
        "assessment — given facts, NOT evidence that the answer identified a "
        "provider):\n"
        f"  Current Provider: {current_provider.upper() or '(unspecified)'}\n"
        f"  Target Platforms: {', '.join(p.upper() for p in target_platforms) or '(unspecified)'}\n\n"
    )
    return (
        f"{rubric}\n\n"
        "----\n"
        "GRADE THIS PASS 1 DECISION:\n\n"
        f"item: {item_id}\n"
        f"Question severity table (oracle):\n{severity_table}\n\n"
        f"{knowledge_block}"
        f"{context_block}"
        f"{answers.ANSWER_FORMAT_NOTE}\n"
        f"User's answer: {user_answer}\n\n"
        f"Pass 1 decision — is_sufficient: {str(is_sufficient).lower()}\n"
        f"Pass 1 severity_tier: {severity_tier or 'None'}\n"
        f"Pass 1 rationale (`supporting_evidence` — the gate's FULL chain of thought "
        f"for its call):\n{rationale or '(none provided)'}\n\n"
        f"Pass 1 stated gap (the concise `reasoning` the gate output as what is "
        f"missing — its DECISION, sent to Pass 2; empty when sufficient):\n"
        f"{gap or '(n/a — sufficient, no gap)'}\n\n"
        "Return ONLY one JSON object, exactly in the rubric's strict-JSON output "
        "format (keys: item, sufficiency, sufficiency_reason, tier_correct, "
        "tier_correct_reason, tier_support, tier_support_reason, product_provider, "
        "product_provider_reason; each verdict PASS or FAIL)."
    )


def grade_pass1_decision(
    item_id: str,
    severity_table: str,
    user_answer: str,
    is_sufficient: bool,
    severity_tier: str | None,
    rationale: str,
    judge_models: tuple[str, ...],
    gap: str = "",
    run_index: int = 0,
    knowledge_markdown: str = "",
    current_provider: str = "",
    target_platforms: tuple[str, ...] = (),
) -> ItemGrades:
    """Grade one run's Pass 1 decision with the blind panel; majority per property.

    Properties (rubric/pass1_decision.md): sufficiency (was the sufficient or
    insufficient call right), tier_correct (when sufficient, is the tier defensible),
    tier_support (does the stated evidence justify the call, with nothing fabricated)
    and product_provider (was the product or provider identified, or deferred, as the
    rules require). The knowledge file is passed as arbiter so a real finding or
    organisational reference is not mistaken for fabrication. The customer-provided
    current and target providers are passed so quoting them is not mistaken for
    fabrication; they are not evidence that the answer identified a provider. Emits
    per-judge records to the transcript as kind "pass1_decision" with run_index.
    """
    prompt = _build_pass1_prompt(
        item_id,
        severity_table,
        user_answer,
        is_sufficient,
        severity_tier,
        rationale,
        knowledge_markdown,
        current_provider,
        target_platforms,
        gap,
    )
    per_judge: list[dict[str, bool]] = []
    for model_id in judge_models:
        try:
            raw, _meta = _invoke(model_id, prompt)
            result = extract_and_validate(
                raw,
                required_keys=_PASS1_PROPERTIES,
                enum_values={p: ("PASS", "FAIL") for p in _PASS1_PROPERTIES},
            )
            parsed = (
                {p: result.data[p] == "PASS" for p in _PASS1_PROPERTIES}
                if result.ok and result.data is not None
                else {}
            )
            per_judge.append(parsed)
            _emit(
                {
                    "kind": "pass1_decision",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "is_sufficient": is_sufficient,
                    "severity_tier": severity_tier,
                    "raw": raw,
                    "parsed": parsed,
                    "valid": result.ok,
                    "parse_strategy": result.strategy,
                    "parse_error": result.error,
                    "stop_reason": _meta.get("stop_reason"),
                    "output_tokens": _meta.get("output_tokens"),
                    "had_thinking": _meta.get("had_thinking"),
                }
            )
        except Exception as exc:  # noqa: BLE001 - a judge failure must not abort the run
            per_judge.append({})
            _emit(
                {
                    "kind": "pass1_decision",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )

    grades: dict[str, PropertyGrade] = {}
    for prop in _PASS1_PROPERTIES:
        votes = [j[prop] for j in per_judge if prop in j]
        if not votes:
            grades[prop] = PropertyGrade(prop, None, 0, 0)
            continue
        passes = sum(1 for v in votes if v)
        if passes * 2 > len(votes):
            passed: bool | None = True
        elif passes * 2 < len(votes):
            passed = False
        else:
            passed = None  # tie / dispute
        grades[prop] = PropertyGrade(prop, passed, passes, len(votes))
    return ItemGrades(item_id=item_id, grades=grades)


# ── Pass 2 follow-up: knowledge-use judging ──────────────────────────────────
#
# Judges whether the gate used the right knowledge (source type and specific finding)
# for the gap, with the knowledge file as the arbiter. Uses the same blind panel
# (_invoke and majority) with its own rubric, prompt and single property
# (knowledge_use). It is separate from grade_item so each is reported on its own.


@dataclass(frozen=True)
class KnowledgeUseGrade:
    """Majority knowledge-use verdict for one follow-up item across the panel."""

    item_id: str
    passed: bool | None  # None if no judge returned a verdict, or a tie
    votes_pass: int
    votes_total: int


def _org_section(knowledge_markdown: str) -> str:
    """Return the Organisational Knowledge section text, up to External Knowledge (arbiter input)."""
    start = knowledge_markdown.find("## Organisational Knowledge")
    if start < 0:
        return "(no organisational knowledge section)"
    end = knowledge_markdown.find("## External Knowledge", start)
    section = knowledge_markdown[start : end if end >= 0 else None].strip()
    return section or "(empty organisational knowledge section)"


def _external_section(knowledge_markdown: str) -> str:
    """Return the External Knowledge section text, up to the next ``## `` heading (arbiter input)."""
    start = knowledge_markdown.find("## External Knowledge")
    if start < 0:
        return "(no external knowledge section)"
    # Stop at the next second-level heading, if any, to keep the prompt bounded.
    rest = knowledge_markdown[start:]
    nxt = rest.find("\n## ", 1)
    section = (rest[:nxt] if nxt >= 0 else rest).strip()
    return section or "(empty external knowledge section)"


def _build_knowledge_use_prompt(
    item_id: str,
    gap: str,
    user_answer: str,
    follow_ups: tuple[FollowUp, ...],
    knowledge_markdown: str,
) -> str:
    """Build the knowledge-use grading prompt: the rubric (with Pass 2's rules), the file as arbiter, and the item."""
    rubric = _KNOWLEDGE_USE_RUBRIC_PATH.read_text(encoding="utf-8").replace("{RULES}", PASS2_RULES)
    fu_lines = (
        "\n".join(
            f"  - type={fu.knowledge_source or '(none)'} " f"finding_id={fu.finding_id or '(none)'} :: {fu.question}"
            for fu in follow_ups
        )
        or "  - (none produced)"
    )
    return (
        f"{rubric}\n\n"
        "----\n"
        "ARBITER — the knowledge file's curated knowledge:\n\n"
        f"{_org_section(knowledge_markdown)}\n\n"
        f"{_external_section(knowledge_markdown)}\n\n"
        "----\n"
        "GRADE THIS ITEM:\n\n"
        f"item: {item_id}\n"
        f"{answers.ANSWER_FORMAT_NOTE}\n"
        f"User's (insufficient) answer: {user_answer}\n"
        f"Gap the gate was closing: {gap}\n"
        f"Follow-up(s) the gate produced (with the gate's own type + finding_id tags):\n{fu_lines}\n\n"
        "Return ONLY one JSON object, exactly in the rubric's strict-JSON output "
        "format (keys: item, knowledge_use [PASS|FAIL], knowledge_use_reason)."
    )


def _check_knowledge_use(text: str) -> tuple[bool | None, ExtractResult]:
    """Parse one judge's knowledge_use response; return the verdict and the extraction result.

    The extraction result (valid, strategy, error) goes to the transcript; see _parse_knowledge_use.
    """
    result = extract_and_validate(
        text,
        required_keys=("knowledge_use",),
        enum_values={"knowledge_use": ("PASS", "FAIL")},
    )
    if not result.ok or result.data is None:
        return None, result
    return result.data["knowledge_use"] == "PASS", result


def _parse_knowledge_use(text: str) -> bool | None:
    """Parse the knowledge_use PASS/FAIL from one judge's JSON response.

    Uses tolerant JSON extraction and schema validation (_json.py), not a regex.
    Returns None when the object does not validate, meaning the judge abstains.
    """
    return _check_knowledge_use(text)[0]


def grade_knowledge_use(
    item_id: str,
    gap: str,
    user_answer: str,
    follow_ups: tuple[FollowUp, ...],
    knowledge_markdown: str,
    judge_models: tuple[str, ...],
    run_index: int = 0,
) -> KnowledgeUseGrade:
    """Grade one run's follow-up knowledge use with the blind panel; majority verdict.

    Each judge independently checks, against the knowledge file, whether the gate used
    the best source the file offers for the gap (or rightly used general when nothing
    applies). A strict majority of the judges that returned a verdict decides; a tie
    gives passed=None (disputed). Every judge response is emitted to the transcript as
    kind "knowledge_use".
    """
    prompt = _build_knowledge_use_prompt(item_id, gap, user_answer, follow_ups, knowledge_markdown)
    fu_dump = [
        {"question": fu.question, "knowledge_source": fu.knowledge_source, "finding_id": fu.finding_id}
        for fu in follow_ups
    ]

    votes: list[bool] = []
    for model_id in judge_models:
        try:
            raw, _meta = _invoke(model_id, prompt)
            v, result = _check_knowledge_use(raw)
            _emit(
                {
                    "kind": "knowledge_use",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "follow_ups": fu_dump,
                    "raw": raw,
                    "parsed": v,
                    "valid": result.ok,
                    "parse_strategy": result.strategy,
                    "parse_error": result.error,
                    "stop_reason": _meta.get("stop_reason"),
                    "output_tokens": _meta.get("output_tokens"),
                    "had_thinking": _meta.get("had_thinking"),
                }
            )
        except Exception as exc:  # noqa: BLE001 - a judge failure must not abort the run
            v = None
            _emit(
                {
                    "kind": "knowledge_use",
                    "item_id": item_id,
                    "run_index": run_index,
                    "model": model_id,
                    "follow_ups": fu_dump,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
        if v is not None:
            votes.append(v)

    if not votes:
        return KnowledgeUseGrade(item_id, None, 0, 0)
    passes = sum(1 for v in votes if v)
    if passes * 2 > len(votes):
        passed: bool | None = True
    elif passes * 2 < len(votes):
        passed = False
    else:
        passed = None  # tie / dispute
    return KnowledgeUseGrade(item_id, passed, passes, len(votes))
