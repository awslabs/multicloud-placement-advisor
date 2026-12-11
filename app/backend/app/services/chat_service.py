"""The analysis chat: answers questions about one accepted analysis with the Bedrock model.

``chat_about_analysis`` (called by routes/chat.py) is the entry point. A message asking for a recommendation
gets ``RECOMMENDATION_REFUSAL`` without calling the model. Otherwise the system prompt
(app/backend/prompts/chat_system.txt) is filled with the analysis the browser sends, worked calculations, the
user's Review & Adjust overrides and the engine-sized contributions. The model's reply then passes the
sanitiser, which removes every sentence that makes a decision claim or states a number not found in the
analysis.
"""

import json
import logging
import re
from pathlib import Path
from typing import Any

import boto3
from botocore.exceptions import ClientError
from fastapi import HTTPException

from app.models.requests import ChatRequest
from app.models.responses import ChatResponse
from src.engine.converse_transport import ConverseTransport
from src.engine.gravity_extractor import SCALE_MAX, tier_bands, top_score
from src.engine.priority_scale import priority_max
from src.engine.provider_names import provider_display_name
from src.utils.aws_runtime_config import resolve_aws_region, resolve_bedrock_model_id

logger = logging.getLogger(__name__)

# ── Module-level Bedrock client singleton ────────────────────────────────────

_bedrock_client = None


def _get_bedrock_client():
    """Return a reusable bedrock-runtime client (created once per process)."""
    global _bedrock_client
    if _bedrock_client is None:
        _bedrock_client = boto3.client("bedrock-runtime", region_name=resolve_aws_region())
    return _bedrock_client


# ── Sanitiser patterns ──────────────────────────────────────────────────────

_CHAT_DECISION_CLAIM_PATTERN = re.compile(
    r"\b(?:recommend\w*|should|choose|chooses|chose|chosen|choices?"
    r"|select\w*|adopt\w*|opt\s+for|go\s+with"
    r"|ideal|winner|wins|best|better|superior)\b",
    re.IGNORECASE,
)
_CHAT_NUMERIC_TOKEN_PATTERN = re.compile(
    r"(?<!\w)[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?%?"
    r"(?!\w)|(?<!\w)[+-]?\.\d+(?:[eE][+-]?\d+)?%?(?!\w)"
)

# The chat's system prompt (the whole analysis, worked calculations, overrides) is the same for every message
# of a conversation, so it is prompt-cached: later messages read it at the cache-read rate. One hour keeps the
# cache across a user's pauses between questions.
CHAT_SYSTEM_CACHE_TTL = "1h"

# The analysis reports findings, not decisions, so the chat never gives a recommendation. A request
# for one gets this reply without calling the model; the system prompt carries the same text for
# requests the pattern misses, and a reply that is exactly this text skips the sanitiser (which would
# otherwise strip the word "recommendation").
RECOMMENDATION_REFUSAL = (
    "I can't provide a recommendation: this analysis reports findings about your workload, "
    "not a decision on a provider or a migration. I can help you understand your analysis results "
    "and data - your readiness scores, provider gravity and how solid its lead is, and how each was "
    "calculated. What would you like to explore?"
)
_ADVICE_VERBS = r"(?:migrate|move|switch|choose|pick|select|go|use|stay|adopt|opt)"
_RECOMMENDATION_REQUEST_PATTERN = re.compile(
    r"\brecommend\w*"
    r"|\b(?:should|shall|would)\s+(?:i|we)\s+(?:\w+\s+){0,2}?" + _ADVICE_VERBS + r"\b"
    r"|\b(?:i|we)\s+should\s+(?:\w+\s+){0,2}?" + _ADVICE_VERBS + r"\b"
    r"|\bwhich\s+(?:provider|cloud|platform|option|one)\b[^?.!]*\b(?:should|best|better|right|pick|choose|use|go)\b"
    r"|\b(?:best|right|better|ideal)\s+(?:provider|cloud|platform|choice|option)\b",
    re.IGNORECASE,
)


def _asks_for_recommendation(message: str) -> bool:
    """Return True when the user's message asks which provider to pick or whether to migrate."""
    return bool(_RECOMMENDATION_REQUEST_PATTERN.search(message or ""))


# ── Sanitiser helpers ───────────────────────────────────────────────────────


def _numeric_representations(value: Any) -> set[str]:
    """Return the written forms of one number with 0 to 4 decimal places (empty for a non-number).

    An int gives "7", "7.0" ... "7.0000"; a float gives its shortest form and every longer one up to
    4 places ("72.5", "72.50" ... "72.5000"). Booleans, NaN and infinities give nothing.
    """
    if isinstance(value, bool) or not isinstance(value, int | float):
        return set()
    if isinstance(value, float) and (value != value or value in {float("inf"), float("-inf")}):
        return set()
    if isinstance(value, int):
        whole, fraction = str(value), ""
    else:
        minimal = format(value, ".4f").rstrip("0").rstrip(".")
        if minimal in {"-0", "+0"}:
            minimal = "0"
        whole, _, fraction = minimal.partition(".")
    return {whole + ("" if places == 0 else "." + fraction.ljust(places, "0")) for places in range(len(fraction), 5)}


def _allowed_numeric_representations(analysis_context: Any) -> set[str]:
    """Return every number in the analysis context, in each written form ``_numeric_representations`` gives.

    A reply sentence whose numbers are not all in this set is stripped by the sanitiser.
    """
    if isinstance(analysis_context, dict):
        values = analysis_context.values()
    elif isinstance(analysis_context, list | tuple):
        values = analysis_context
    else:
        return _numeric_representations(analysis_context)
    allowed: set[str] = set()
    for nested in values:
        allowed |= _allowed_numeric_representations(nested)
    return allowed


# Why a sentence was stripped: logged as a code only, never with the sentence's words.
STRIP_REASON_DECISION = "decision_claim"
STRIP_REASON_NUMBER = "ungrounded_number"


def _ungrounded_reason(candidate: str, allowed_numeric_representations: set[str]) -> str | None:
    """Return why a single sentence is unsafe (a STRIP_REASON_* code), or None when it is grounded and safe.

    Rules:
    - It must not make a decision claim (recommend, should, choose and similar words).
    - Every number in it must appear in the analysis data; percentages are always allowed.
    """
    if _CHAT_DECISION_CLAIM_PATTERN.search(candidate):
        return STRIP_REASON_DECISION

    numeric_tokens = _CHAT_NUMERIC_TOKEN_PATTERN.findall(candidate)
    if numeric_tokens:
        normalized_numeric_tokens = {token.replace(",", "").lstrip("+") for token in numeric_tokens}
        for token in normalized_numeric_tokens:
            if token.endswith("%"):
                continue
            if token not in allowed_numeric_representations:
                return STRIP_REASON_NUMBER

    return None


def _sanitize_generated_chat_text(
    reply: Any,
    fallback_text: Any,
    allowed_numeric_representations: set[str],
) -> str:
    """Return the reply with every unsafe sentence removed (see ``_ungrounded_reason``).

    Returns ``fallback_text`` (or a fixed sentence) when nothing is left, the reply is empty, or the
    sanitiser itself fails.
    """
    fallback = str(fallback_text or "").strip()
    fallback = fallback or "No provider gravity summary was provided."

    try:
        safe_lines: list[str] = []
        sentence_count = 0
        for line in str(reply).splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            safe_sentences = []
            for sentence in re.split(r"(?<=[.!?])\s+", stripped):
                candidate = sentence.strip()
                if not candidate:
                    continue
                sentence_count += 1
                reason = _ungrounded_reason(candidate, allowed_numeric_representations)
                if reason:
                    # Metadata only: the reply is built from user data, so none of its text is logged.
                    logger.info("chat_sentence_stripped reason=%s sentence_count=%d", reason, sentence_count)
                    continue  # drop this sentence, keep the rest
                safe_sentences.append(candidate)
            if safe_sentences:
                safe_lines.append(" ".join(safe_sentences))

        if sentence_count == 0:
            return fallback
        return "\n".join(safe_lines).strip() or fallback
    except Exception:
        logger.exception("chat_generated_prose_sanitizer_failed")
        return fallback


# ── Chat orchestration ──────────────────────────────────────────────────────


def _reasons(edit: dict[str, Any]) -> str:
    """Return the AI's and the user's stated reasons for one Review & Adjust change ("" when neither is given)."""
    parts = []
    if edit.get("ai_rationale"):
        parts.append(f" AI's reason: {edit['ai_rationale']}")
    if edit.get("rationale"):
        parts.append(f" Your reason: {edit['rationale']}")
    return "".join(parts)


def _build_user_overrides_summary(
    review_edits: Any,
    gravity_top: int = SCALE_MAX,
    provider_labels: dict[str, str] | None = None,
) -> str:
    """Summarise the user's Review & Adjust overrides for the chat prompt.

    Produces a "USER OVERRIDES" section listing only what the user changed from the original values (factor
    contributions, requirement question links and gravity scores), with both the original and the user-set
    values, so the chat can answer "what did I change?" and discuss the impact. Returns an empty string when
    there are no edits or no changes.
    """
    if not isinstance(review_edits, dict):
        return ""

    factor_edits = review_edits.get("factor_edits") or []
    requirement_edits = review_edits.get("requirement_edits") or []

    changed_factors: list[str] = []
    for e in factor_edits if isinstance(factor_edits, list) else []:
        if not isinstance(e, dict):
            continue
        if e.get("value") != e.get("ai_value") or e.get("tier") != e.get("ai_tier"):
            sign = "-" if e.get("sign") == -1 else "+"
            changed_factors.append(
                f"  Question {e.get('question_id')} → factor {e.get('factor_id')}: "
                f"AI set {sign}{e.get('ai_value')} ({e.get('ai_tier')}), "
                f"you set {sign}{e.get('value')} ({e.get('tier')}).{_reasons(e)}"
            )

    changed_reqs: list[str] = []
    for e in requirement_edits if isinstance(requirement_edits, list) else []:
        if not isinstance(e, dict):
            continue
        linked = e.get("linked") is not False
        ai_linked = e.get("ai_linked") is not False
        score_changed = e.get("score") != e.get("ai_score") or e.get("tier") != e.get("ai_tier")
        link_changed = linked != ai_linked
        if not (score_changed or link_changed):
            continue
        qid = e.get("question_id")
        rid = e.get("requirement_id")
        if link_changed and not ai_linked and linked:
            changed_reqs.append(
                f"  Question {qid} → requirement {rid}: the AI did NOT link this; "
                f"you linked it and set {e.get('score')} ({e.get('tier')}).{_reasons(e)}"
            )
        elif link_changed and ai_linked and not linked:
            changed_reqs.append(
                f"  Question {qid} → requirement {rid}: the AI linked this; "
                f"you UNLINKED it (no longer informs the requirement).{_reasons(e)}"
            )
        else:
            changed_reqs.append(
                f"  Question {qid} → requirement {rid}: AI set {e.get('ai_score')} "
                f"({e.get('ai_tier')}), you set {e.get('score')} ({e.get('tier')}).{_reasons(e)}"
            )

    changed_gravity = _changed_gravity_lines(review_edits.get("gravity_edits"), provider_labels)

    if not changed_factors and not changed_reqs and not changed_gravity:
        return ""

    out = [
        "\n\nUSER OVERRIDES (Review & Adjust):",
        "The user reviewed the AI's proposed numbers and made the following changes "
        "before this analysis was recomputed. A requirement's difficulty is the "
        "highest score among its linked questions; a factor score is the sum of its "
        "contributions. The scores above already reflect these overrides.",
    ]
    if changed_factors:
        out.append("Factor contribution changes:")
        out.extend(changed_factors)
    if changed_reqs:
        out.append("Requirement question changes:")
        out.extend(changed_reqs)
    if changed_gravity:
        out.append(
            f"Provider gravity score changes (score 1-{gravity_top} for how strongly the answer ties "
            "the workload to the provider; 0 removes that provider's gravity):"
        )
        out.extend(changed_gravity)
    return "\n".join(out)


def _changed_gravity_lines(gravity_edits: Any, provider_labels: dict[str, str] | None = None) -> list[str]:
    """Return one line per (question, provider) gravity score the user changed.

    The provider is named by the workload's name for it.
    """
    lines: list[str] = []
    for e in gravity_edits if isinstance(gravity_edits, list) else []:
        if not isinstance(e, dict) or e.get("score") == e.get("ai_score"):
            continue
        lines.append(
            f"  Question {e.get('question_id')} → {provider_display_name(str(e.get('provider', '')), provider_labels)}: "
            f"AI scored {e.get('ai_score')} ({e.get('ai_tier')}), you set {e.get('score')} "
            f"({e.get('tier')}).{_reasons(e)}"
        )
    return lines


def _build_engine_magnitudes(factor_assessments: Any) -> str:
    """Summarise the factor contributions the engine sized itself (not AI-assessed).

    - ``tier_max_no``: a "No" answer that moves the factor is credited with the factor's configured
      tier maximum (``magnitude_breakdown.tier_max``); there is no response detail to judge.
    - ``roc_unvalidated``: a "Yes" that was not validated is sized by the Rank-Order-Centroid (ROC)
      over the factor's authored Small/Medium/Large examples (counts and equation in the breakdown).

    This puts that working into the chat context so the chat can explain how each was derived.
    Returns an empty string when no contribution carries engine working.
    """
    if not isinstance(factor_assessments, dict):
        return ""

    lines: list[str] = []
    for fid, fdata in factor_assessments.items():
        if not isinstance(fdata, dict):
            continue
        fname = fdata.get("name", fid)
        for cq in fdata.get("contributing_questions") or []:
            if not isinstance(cq, dict):
                continue
            bd = cq.get("magnitude_breakdown")
            if not isinstance(bd, dict):
                continue
            qid, impact = cq.get("question_id", ""), cq.get("impact")
            if cq.get("source") == "tier_max_no":
                lines.append(
                    f"  {qid} → {fname}: answered No; credited with the factor's configured tier "
                    f"maximum ({bd.get('tier_max', bd.get('result'))}); contribution {impact}."
                )
            elif cq.get("source") == "roc_unvalidated":
                counts = bd.get("counts", {})
                lines.append(
                    f"  {qid} → {fname}: answered Yes, not validated; ROC over the factor's authored "
                    f"examples (Small {counts.get('Small', 0)}, Medium {counts.get('Medium', 0)}, "
                    f"Large {counts.get('Large', 0)}); {bd.get('equation', '')}; contribution {impact}."
                )

    if not lines:
        return ""
    return "\n".join(
        [
            "\n\nENGINE-SIZED CONTRIBUTIONS (not AI-assessed):",
            'A "No" has no response detail for the AI to judge, so a No that moves a factor is credited '
            'with the factor\'s configured tier maximum. A "Yes" that was not validated is sized by a '
            "Rank-Order-Centroid (ROC) average over the factor's authored examples. The working for each:",
            *lines,
        ]
    )


def _gravity_fallback(gravity_summary: dict[str, Any], provider_labels: dict[str, str] | None = None) -> str:
    """Return the fixed gravity finding the chat falls back to when a reply has no safe sentence."""
    leader = gravity_summary.get("highest_gravity_provider")
    tied = gravity_summary.get("equivalent_candidates") or []
    if leader:
        return (
            f"{provider_display_name(str(leader), provider_labels)} has the highest provider gravity from your answers."
        )
    if tied:
        return f"{' and '.join(provider_display_name(str(p), provider_labels) for p in tied)} are tied on provider gravity from your answers."
    return "Your answers give no provider gravity."


def _configuration_file(ctx: dict[str, Any], name: str) -> dict[str, Any]:
    """Return one configuration file (``model_config``, ``drivers``) the analysis was produced with.

    The analysis context carries the result's configuration snapshot (``model_configuration``); a file the
    context does not carry is read from the configuration the server runs.
    """
    attached = (ctx.get("model_configuration") or {}).get(name)
    if isinstance(attached, dict) and attached:
        return attached
    from app.services import _config

    return _config.get_config_snapshot().configs[f"{name}.json"]


def chat_about_analysis(request: ChatRequest) -> ChatResponse:
    """Answer a chat message about the analysis in ``request.analysis_context``.

    A request for a recommendation gets RECOMMENDATION_REFUSAL without a model call. Bedrock throttling
    answers 429, a model timeout 504, any other Bedrock error 502 and any other failure 500.
    """
    if _asks_for_recommendation(request.message):
        logger.info("chat_recommendation_request_refused")
        return ChatResponse(response=RECOMMENDATION_REFUSAL)
    ctx = request.analysis_context
    # The workload's provider names (Workload Context), sent with the result by the chat drawer.
    labels = ctx.get("provider_labels") if isinstance(ctx.get("provider_labels"), dict) else {}
    analysis_summary = json.dumps(ctx, indent=2, default=str)

    # Worked calculations from this analysis's numbers, added to the prompt so the chat can explain them.
    worked = ["\nWORKED CALCULATIONS FROM THIS ANALYSIS:"]

    # Overall readiness: the MAUT (multi-attribute utility) weighted mean of the driver scores.
    dd = ctx.get("driver_details") or {}
    dp = ctx.get("driver_priorities") or {}
    model_config = _configuration_file(ctx, "model_config")
    exponent = model_config["driver_assessment"]["priority_exponent"]
    top_priority = priority_max(_configuration_file(ctx, "drivers")["drivers"])
    if dd and dp:
        parts = []
        total_w = 0.0
        total_c = 0.0
        for did, detail in dd.items():
            score = detail.get("final_score") or detail.get("score") or 0 if isinstance(detail, dict) else detail or 0
            priority = detail.get("priority", dp.get(did, 0)) if isinstance(detail, dict) else dp.get(did, 0)
            w = (priority / float(top_priority)) ** exponent
            c = score * w
            total_w += w
            total_c += c
            name = detail.get("name", did) if isinstance(detail, dict) else did
            parts.append(
                f"  {name}: score {score:.1f} × weight {w:.2f} ((priority {priority}/{top_priority})^{exponent:g}) = {c:.1f}"
            )
        if total_w > 0:
            worked.append(
                f"Overall readiness (MAUT weighted mean): {total_c:.1f} ÷ {total_w:.2f} = {total_c/total_w:.1f}"
            )
            for p in parts:
                worked.append(p)

    # Provider gravity totals
    gravity_summary = ctx.get("provider_gravity") or {}
    for pr in gravity_summary.get("provider_rankings") or []:
        if isinstance(pr, dict):
            provider = provider_display_name(pr.get("provider", ""), labels)
            gravity = pr.get("gravity_score", 0)
            driver_parts = []
            for did, gd in (pr.get("gravity_details") or {}).items():
                if isinstance(gd, dict) and gd.get("score", 0) != 0:
                    driver_parts.append(f"{gd.get('driver_name', did)}: {gd['score']}")
            if driver_parts:
                worked.append(f"{provider} gravity: {' + '.join(driver_parts)} = {gravity} (raw sum, not normalised)")

    # Driver difficulty calculations
    for did, detail in dd.items():
        if isinstance(detail, dict) and detail.get("difficulty", 1) > 1:
            name = detail.get("name", did)
            diff = detail.get("difficulty", 1)
            divisor = detail.get("difficulty_divisor", model_config["driver_assessment"]["difficulty_divisor"])
            base = detail.get("base_score", 0)
            impact = detail.get("difficulty_impact", 1)
            final = detail.get("final_score", 0)
            worked.append(
                f"{name} difficulty penalty: 1 ÷ (1 + {diff}/{divisor}) = {impact:.3f}, base {base:.1f} × {impact:.3f} = {final:.1f}"
            )

    worked_text = "\n".join(worked) if len(worked) > 1 else ""

    # The top of the configured gravity scale (gravity.tier_bands Large max), stated in the prompt text.
    gravity_top = top_score(tier_bands(model_config))
    overrides_text = _build_user_overrides_summary(ctx.get("review_edits"), gravity_top, labels)
    roc_text = _build_engine_magnitudes(ctx.get("factor_assessments"))

    system_prompt_template = (Path(__file__).parent.parent.parent / "prompts" / "chat_system.txt").read_text(
        encoding="utf-8"
    )
    # Our placeholders first, so text inside the analysis summary is never treated as one.
    system_prompt = (
        system_prompt_template.replace("{gravity_score_top}", str(gravity_top))
        .replace("{priority_max}", str(top_priority))
        .replace("{recommendation_refusal}", RECOMMENDATION_REFUSAL)
        .replace("{analysis_summary}", analysis_summary + worked_text + overrides_text + roc_text)
    )

    messages = [{"role": msg.role, "content": [{"text": msg.content}]} for msg in request.conversation_history]
    messages.append({"role": "user", "content": [{"text": request.message}]})

    try:
        client = _get_bedrock_client()
        transport = ConverseTransport(
            client=client,
            model_id=resolve_bedrock_model_id(),
            max_tokens=1024,
            temperature=None,
            system_cache_ttl=CHAT_SYSTEM_CACHE_TTL,
        )
        logger.info("chat_request turns=%d", len(messages))
        reply = transport.call_text(system=system_prompt, messages=messages, stage="chat")
        if str(reply or "").strip() == RECOMMENDATION_REFUSAL:
            return ChatResponse(response=RECOMMENDATION_REFUSAL)
        reply = _sanitize_generated_chat_text(
            reply,
            _gravity_fallback(ctx.get("provider_gravity") or {}, labels),
            _allowed_numeric_representations(ctx),
        )
        logger.info("chat_response response_length=%d", len(reply))
        return ChatResponse(response=reply)
    except ClientError as exc:
        error_code = exc.response["Error"]["Code"]
        if error_code in ("ThrottlingException", "TooManyRequestsException"):
            raise HTTPException(status_code=429, detail="AI service rate limited") from exc
        elif error_code == "ModelTimeoutException":
            raise HTTPException(status_code=504, detail="AI service timeout") from exc
        else:
            logger.error("bedrock_error context=chat code=%s", error_code)
            raise HTTPException(status_code=502, detail="AI service error") from exc
    except Exception as exc:
        logger.error("chat_failed failure_type=%s detail=%s", type(exc).__name__, str(exc))
        raise HTTPException(status_code=500, detail="AI chat failed") from exc
