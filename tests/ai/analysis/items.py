"""Build what the judges see, and the mechanical guardrails, from one live analysis result.

One judge item per decision unit (``all_items`` builds them all):
- requirement : one activated requirement, with each cited answer, its Pass 1 tier, evidence and Severity Test
- gravity     : one gravity question, with every provider link the AI scored (seen together, so a fact leaking
                from one provider's answer into another's score shows)
- factor      : one Yes answer, with every linked factor the AI tiered (each with its Magnitude Test)
- factor_link : one Yes answer, with every candidate factor and the AI's decision to link it or not

The judges get the same inputs the analysis AI had plus the AI's choices. Finding titles are not included: no
judged property uses them. ``guardrail_violations`` checks the rules that are arithmetic rather than judgement;
``verify_counts`` reads how many AI outputs the code's own checks dropped. Configuration and knowledge are read
from data/.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.engine import answers as answer_fields
from src.engine.ai_requirement_analyzer import _tier_entries

REPO = Path(__file__).resolve().parents[3]
TIERS = ("Large", "Medium", "Small")
GRAVITY_BANDS = {"Small": (1, 3), "Medium": (4, 6), "Large": (7, 10)}
# The judges see exactly what the analysis AI saw: answers and Pass 1 evidence are never truncated.
# Guardrails check the system's HARD limits only (the AI is told a lower target, which is headroom):
# a Review & Adjust round-trip validates these texts (app/backend/app/models/requests.py). Two size limits
# (compact JSON):
#   - the REVIEW result is what the async analysis job stores in S3 and the poll returns (job_service;
#     MAX_DELIVERABLE_RESULT_BYTES, the poll's Lambda response limit; larger raises AnalysisResultTooLargeError,
#     so the analysis fails);
#   - the CHAT context is the accepted result as the frontend sends it to the chat (ChatDrawer: the full
#     result plus any review edits; ChatRequest rejects more than MAX_CHAT_CONTEXT_BYTES).
# Texts with no hard limit are not length-checked.
TEXT_HARD_LIMIT = (
    5000  # RequirementAssessmentOverride.notes, GravityScoreOverride / FactorContributionOverride.rationale
)
RESULT_HARD_LIMIT_BYTES = 5_000_000  # MAX_DELIVERABLE_RESULT_BYTES
CHAT_CONTEXT_LIMIT_BYTES = 1_000_000  # MAX_CHAT_CONTEXT_BYTES
EVAL_SIZES_KEY = "_eval_sizes"


def chat_context(result: dict[str, Any]) -> dict[str, Any]:
    """The accepted result as the frontend sends it to the chat (without the eval's own bookkeeping)."""
    return {k: v for k, v in result.items() if k != EVAL_SIZES_KEY}


def _compact_bytes(value: Any) -> int:
    return len(json.dumps(value, default=str, separators=(",", ":")).encode("utf-8"))


@dataclass
class JudgeItem:
    """One unit the panel grades."""

    stage: str
    item_id: str  # e.g. REQ010, DPQ_G001, WCQ003
    block: str  # the item text appended to the rubric
    list_key: str | None = None  # "links" / "factors" for batched items
    sub_ids: list[str] = field(default_factory=list)  # provider / factor ids in a batched item
    content: dict[str, Any] = field(default_factory=dict)  # the item's inputs and AI choices, for the transcript


# ── config + knowledge ────────────────────────────────────────────────────────


def load_config() -> dict[str, Any]:
    """Requirements, factors and questions keyed by id."""
    data = REPO / "data"
    q = json.loads((data / "questions.json").read_text())
    questions = {x["id"]: x for x in q["workloadContextQuestions"]}
    for group in q["decisionPointQuestions"].values():
        questions.update({x["id"]: x for x in (group if isinstance(group, list) else group.get("questions", []))})
    return {
        "requirements": {r["id"]: r for r in json.loads((data / "requirements.json").read_text())["requirements"]},
        "factors": {f["id"]: f for f in json.loads((data / "factors.json").read_text())["factors"]},
        "drivers": {d["id"]: d for d in json.loads((data / "drivers.json").read_text())["drivers"]},
        "questions": questions,
    }


def _knowledge(kind: str, ident: str) -> str:
    path = REPO / "data" / "knowledge" / kind / f"{ident}.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def _section(markdown: str, heading: str) -> str:
    start = markdown.find(heading)
    if start < 0:
        return ""
    end = markdown.find("\n## ", start + len(heading))
    return markdown[start : end if end >= 0 else None].strip()


def severity_test(qid: str) -> str:
    """The question's Severity Test section from its knowledge file (the tier criteria judges grade against)."""
    return _section(_knowledge("questions", qid), "## Severity Test") or "No severity test available."


def magnitude_test(fid: str) -> str:
    """The factor's definition, Magnitude Test and examples."""
    md = _knowledge("factors", fid)
    return "\n\n".join(
        s for s in (_section(md, h) for h in ("## Factor", "## Magnitude Test", "## Example Responses")) if s
    )


# ── scenario answers ──────────────────────────────────────────────────────────


def _is_yes(answer: Any) -> bool:
    return answer is True


def _validated_tier(resp: dict[str, Any]) -> str:
    """Pass 1's tier as the analysis AI saw it, with the provider entries that set it."""
    tier = resp.get("severity_tier")
    if tier not in TIERS:
        return "not validated"
    setters = _tier_entries(resp, tier)
    return (
        f"{tier} (set by the {', '.join(setters)} {'entry' if len(setters) == 1 else 'entries'})" if setters else tier
    )


def _answer(resp: dict[str, Any]) -> str:
    """A response's answer exactly as the analysis AI saw it (src/engine/answers.py JSON)."""
    return answer_fields.render_answer(resp) if _is_yes(resp.get("answer")) else "No"


def answers_by_id(request: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """The scenario's responses keyed by question id."""
    return {r["question_id"]: r for r in request.get("question_responses", [])}


def _provider_tier(resp: dict[str, Any], provider: str) -> str | None:
    for t in resp.get("provider_tiers") or []:
        if t.get("provider") == provider and t.get("severity_tier") in TIERS:
            return t["severity_tier"]
    return None


# ── requirement items ─────────────────────────────────────────────────────────


def activated_requirements(result: dict[str, Any]) -> list[dict[str, Any]]:
    """The requirements the result activated.

    An accepted result lists every configured requirement; the ones not activated (applicable False, no links)
    are not findings.
    """
    return [a for a in result.get("requirement_assessments") or [] if a.get("applicable", True)]


def requirement_items(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> list[JudgeItem]:
    """One item per activated requirement, batched: one judged link per cited answer.

    The AI's job per (answer, requirement) pair is to link the answer to the requirement, keep its
    validated tier and place a score in that tier's band. Each link is judged on its own. The
    requirement-level reasoning and the driver rationales are not judged (the drivers come from the
    requirement's configured affectedDrivers, not from the AI).
    """
    resp = answers_by_id(request)
    items = []
    for a in activated_requirements(result):
        links = list(a.get("informing_questions") or [])
        if not links:
            continue
        req = cfg["requirements"].get(a.get("requirement_id"), {})
        per = {
            k: a.get(f"informing_question_{k}") or {} for k in ("tiers", "scores", "rationales", "quotes", "conditions")
        }
        blocks = [_requirement_link_block(q, resp.get(q, {}), cfg, per) for q in links]
        block = (
            f"item: {a.get('requirement_id')}\n\nREQUIREMENT {a.get('requirement_id')}: {req.get('text', '')}\n"
            f"activationCriteria: {req.get('activationCriteria', '')}\n"
            f"tierBands: {json.dumps(req.get('tierBands'))}\n\n"
            f"{answer_fields.ANSWER_FORMAT_NOTE}\n\n"
            f"LINKS TO JUDGE (one per linked answer):\n\n" + "\n\n".join(blocks)
        )
        items.append(
            JudgeItem(
                "requirement",
                a.get("requirement_id", "?"),
                block,
                "links",
                links,
                content={
                    "requirement_text": req.get("text", ""),
                    "activationCriteria": req.get("activationCriteria", ""),
                    "tierBands": req.get("tierBands"),
                    "links": {
                        q: {
                            "answer": _answer(resp.get(q, {})),
                            "tier": per["tiers"].get(q),
                            "score": per["scores"].get(q),
                            "rationale": per["rationales"].get(q, ""),
                            "quote": per["quotes"].get(q, ""),
                            "condition": per["conditions"].get(q, ""),
                        }
                        for q in links
                    },
                },
            )
        )
    return items


def _requirement_link_block(q: str, r: dict[str, Any], cfg: dict[str, Any], per: dict[str, dict[str, Any]]) -> str:
    """What the judges see for one (answer, requirement) link."""
    return (
        f"### LINK question_id {q} — {cfg['questions'].get(q, {}).get('text', '')}\n"
        f"answer: {_answer(r)}\n"
        f"validated tier (Pass 1): {_validated_tier(r)}\n"
        f"validation evidence: {r.get('supporting_evidence') or '(none)'}\n"
        f"{severity_test(q)}\n"
        f"AI ACTIVATION QUOTE (verified verbatim in the answer): \"{per['quotes'].get(q, '')}\"\n"
        f"AI CLAIMS THIS CONDITION IS MET: {per['conditions'].get(q) or '(not stated)'}\n"
        f"AI CHOICE: tier {per['tiers'].get(q)}, score {per['scores'].get(q)} — rationale: {per['rationales'].get(q, '')}"
    )


# ── gravity items ─────────────────────────────────────────────────────────────


def gravity_links(result: dict[str, Any]) -> dict[tuple[str, str], dict[str, Any]]:
    """AI-scored (question, provider) links, de-duplicated across drivers and rankings.

    Every link the AI scored is judged: the targets' links (from the provider rankings) AND the current
    provider's links when it is not a target (from migration complexity's leaving-cost sources), whose
    scores set the leaving cost and so migration complexity.
    """
    gravity = result.get("provider_gravity") or {}
    links: dict[tuple[str, str], dict[str, Any]] = {}
    for ranking in gravity.get("provider_rankings") or []:
        for detail in (ranking.get("gravity_details") or {}).values():
            for s in detail.get("sources") or []:
                if str(s.get("score_source", "")).startswith("ai") and s.get("scored_provider"):
                    links.setdefault((s["question_id"], s["scored_provider"]), s)
    for s in (gravity.get("migration_complexity_details") or {}).get("leaving_cost_sources") or []:
        if str(s.get("score_source", "")).startswith("ai") and s.get("scored_provider"):
            links.setdefault((s["question_id"], s["scored_provider"]), s)
    return links


def gravity_items(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> list[JudgeItem]:
    """One item per gravity question: every scored provider link together."""
    resp = answers_by_id(request)
    by_q: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for (q, p), s in gravity_links(result).items():
        by_q.setdefault(q, []).append((p, s))
    items = []
    for q, links in sorted(by_q.items()):
        r = resp.get(q, {})
        entries = r.get("provider_answers") or {}
        inverted = any(str(s.get("inverted")).lower() == "true" for _, s in links)
        lines = []
        for p, s in sorted(links):
            tier = _provider_tier(r, p) or s.get("tier")
            lo, hi = GRAVITY_BANDS.get(tier, (None, None))
            entry = answer_fields.render_provider_texts({p: entries[p]}) if p in entries else "(not separately stated)"
            peers = [o for o, _ in links if o != p and (_provider_tier(r, o) or dict(links)[o].get("tier")) == tier]
            lines.append(
                f"- provider: {p}\n  this provider's answer: {entry}\n"
                f"  validated tier: {tier} (band {lo}-{hi})\n"
                f"  same-tier providers: {', '.join(peers) or 'none'}\n"
                f"  AI CHOICE: score {s.get('score')} — rationale: {s.get('score_rationale', '')}"
            )
        rest = {p: t for p, t in entries.items() if p not in {p for p, _ in links}}
        others = answer_fields.render_provider_texts(rest) if rest else ""
        block = (
            f"item: {q}\n\nQUESTION {q}: {cfg['questions'].get(q, {}).get('text', '')}\n"
            f"concentration risk question: {'yes' if inverted else 'no'}\n\n{severity_test(q)}\n\n"
            f"{answer_fields.ANSWER_FORMAT_NOTE}\n\n"
            f"PROVIDER LINKS TO JUDGE:\n"
            + "\n".join(lines)
            + (f"\n\nOTHER ENTRIES IN THIS ANSWER (not scored here, for reference):\n{others}" if others else "")
        )
        items.append(
            JudgeItem(
                "gravity",
                q,
                block,
                "links",
                [p for p, _ in sorted(links)],
                content={
                    "question_text": cfg["questions"].get(q, {}).get("text", ""),
                    "inverted": inverted,
                    "links": {
                        p: {
                            "score": s.get("score"),
                            "tier": _provider_tier(r, p) or s.get("tier"),
                            "rationale": s.get("score_rationale", ""),
                            "answer": entries.get(p, ""),
                        }
                        for p, s in links
                    },
                },
            )
        )
    return items


# ── factor items ──────────────────────────────────────────────────────────────


def factor_contributions(result: dict[str, Any]) -> dict[str, dict[str, dict[str, Any]]]:
    """AI factor contributions {question: {factor: entry}} from factor_assessments."""
    out: dict[str, dict[str, dict[str, Any]]] = {}
    for fid, fa in (result.get("factor_assessments") or {}).items():
        for c in fa.get("contributing_questions") or []:
            if c.get("source") == "ai":
                out.setdefault(c["question_id"], {})[fid] = c
    return out


def factor_items(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> list[JudgeItem]:
    """One item per Yes answer: every linked factor the AI tiered."""
    resp = answers_by_id(request)
    wc = request.get("workload_context") or {}
    targets, current = list(wc.get("target_platforms") or []), wc.get("current_provider") or ""
    items = []
    for q, contribs in sorted(factor_contributions(result).items()):
        lines = []
        for fid, c in sorted(contribs.items()):
            bands = cfg["factors"].get(fid, {}).get("tierBands") or {}
            band = ", ".join(f"{t} {bands[t]['min']}-{bands[t]['max']}" for t in TIERS if t in bands)
            cross = cfg["factors"].get(fid, {}).get("assessmentType") == "cross_provider_balance"
            kind = "cross-provider factor: judged ACROSS the targets" if cross else "workload-coupling factor"
            lines.append(
                f"### FACTOR {fid} ({kind}; bands: {band})\n{magnitude_test(fid)}\n"
                f"AI CHOICE: tier {c.get('tier')}, value {abs(c.get('impact') or 0):g} — "
                f"rationale: {c.get('rationale', '')}"
            )
        block = (
            f"item: {q}\n\nQUESTION {q}: {cfg['questions'].get(q, {}).get('text', '')}\n"
            f"{answer_fields.ANSWER_FORMAT_NOTE}\nanswer: {_answer(resp.get(q, {}))}\n"
            f"target providers: {', '.join(targets) or 'none'}; current provider: {current or 'none'}. "
            "A target with no entry in this answer was NOT selected: it does not have what the question asks.\n\n"
            f"LINKED FACTORS TO JUDGE:\n\n" + "\n\n".join(lines)
        )
        items.append(
            JudgeItem(
                "factor",
                q,
                block,
                "factors",
                sorted(contribs),
                content={
                    "question_text": cfg["questions"].get(q, {}).get("text", ""),
                    "answer": _answer(resp.get(q, {})),
                    "factors": {
                        f: {
                            "tier": c.get("tier"),
                            "value": abs(c.get("impact") or 0),
                            "rationale": c.get("rationale", ""),
                        }
                        for f, c in contribs.items()
                    },
                },
            )
        )
    return items


def factor_candidates(result: dict[str, Any]) -> dict[str, dict[str, dict[str, Any]]]:
    """Every AI-judged factor candidate {question: {factor: entry}}: linked (source ai) and not linked."""
    out: dict[str, dict[str, dict[str, Any]]] = {}
    for fid, fa in (result.get("factor_assessments") or {}).items():
        for c in fa.get("contributing_questions") or []:
            if c.get("source") in ("ai", "not_linked"):
                out.setdefault(c["question_id"], {})[fid] = c
    return out


def factor_link_items(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> list[JudgeItem]:
    """One item per Yes answer: every factor the configuration made a candidate, with the AI's link decision and its
    reason — linked (WHY linked) or not linked (WHY not). Judges whether each DECISION is justified."""
    resp = answers_by_id(request)
    wc = request.get("workload_context") or {}
    targets, current = list(wc.get("target_platforms") or []), wc.get("current_provider") or ""
    items = []
    for q, cands in sorted(factor_candidates(result).items()):
        lines = []
        for fid, c in sorted(cands.items()):
            cross = cfg["factors"].get(fid, {}).get("assessmentType") == "cross_provider_balance"
            kind = "cross-provider factor: judged ACROSS the targets" if cross else "workload-coupling factor"
            linked = c.get("source") == "ai"
            reason = (c.get("link_rationale") or c.get("rationale") or "") if linked else (c.get("rationale") or "")
            lines.append(
                f"### FACTOR {fid} ({kind})\n{magnitude_test(fid)}\n"
                f"AI LINK DECISION: {'LINKED' if linked else 'NOT LINKED'} — reason: {reason}"
            )
        block = (
            f"item: {q}\n\nQUESTION {q}: {cfg['questions'].get(q, {}).get('text', '')}\n"
            f"{answer_fields.ANSWER_FORMAT_NOTE}\nanswer: {_answer(resp.get(q, {}))}\n"
            f"target providers: {', '.join(targets) or 'none'}; current provider: {current or 'none'}. "
            "A target with no entry in this answer was NOT selected: it does not have what the question asks.\n\n"
            f"CANDIDATE FACTORS TO JUDGE:\n\n" + "\n\n".join(lines)
        )
        items.append(
            JudgeItem(
                "factor_link",
                q,
                block,
                "factors",
                sorted(cands),
                content={
                    "question_text": cfg["questions"].get(q, {}).get("text", ""),
                    "answer": _answer(resp.get(q, {})),
                    "factors": {
                        f: {
                            "linked": c.get("source") == "ai",
                            "reason": (c.get("link_rationale") or c.get("rationale") or "")
                            if c.get("source") == "ai"
                            else (c.get("rationale") or ""),
                        }
                        for f, c in cands.items()
                    },
                },
            )
        )
    return items


def all_items(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> list[JudgeItem]:
    """Every judge item for one live result."""
    return (
        requirement_items(result, request, cfg)
        + gravity_items(result, request, cfg)
        + factor_items(result, request, cfg)
        + factor_link_items(result, request, cfg)
    )


# ── verify drops (counted, not violations) ────────────────────────────────────

VERIFY_COUNTERS = {
    "requirement_analysis": ("quote_not_in_answer", "condition_not_stated", "uncited_fact_rows", "rows_dropped"),
    "provider_scoring": ("verify_dropped",),
    "factor_tiering": ("verify_dropped",),
}


def verify_counts(result: dict[str, Any]) -> dict[str, int]:
    """'stage.counter' -> count of AI outputs the code's VERIFY checks dropped or corrected in one run."""
    out: dict[str, int] = {}
    for stage in (result.get("ai_metadata") or {}).get("stages") or []:
        component = stage.get("component")
        source = (stage.get("quality") or {}) if component == "requirement_analysis" else stage
        for counter in VERIFY_COUNTERS.get(component, ()):
            out[f"{component}.{counter}"] = int(source.get(counter) or 0)
    return out


# ── guardrails (mechanical) ───────────────────────────────────────────────────


def guardrail_violations(result: dict[str, Any], request: dict[str, Any], cfg: dict[str, Any]) -> dict[str, list[str]]:
    """Check name -> list of violations (empty list = passed) for one live result."""
    v: dict[str, list[str]] = {
        k: []
        for k in (
            "req_tier_kept",
            "req_score_in_band",
            "req_difficulty_is_highest",
            "req_cites_yes_only",
            "gravity_tier_kept",
            "gravity_score_in_band",
            "factor_tier_valid",
            "factor_value_in_band",
            "factor_sign_kept",
            "req_text_within_limit",
            "gravity_rationale_within_limit",
            "factor_rationale_within_limit",
            "review_within_delivery_limit",
            "chat_context_within_limit",
            "factor_all_ai_sized",
            "gravity_all_ai_scored",
        )
    }
    resp = answers_by_id(request)
    _requirement_guardrails(result, resp, cfg, v)
    _gravity_guardrails(result, resp, v)
    _factor_guardrails(result, resp, cfg, v)
    _coverage_guardrails(result, v)
    review_bytes = (result.get(EVAL_SIZES_KEY) or {}).get("review_result_bytes")
    if review_bytes is not None and review_bytes > RESULT_HARD_LIMIT_BYTES:
        v["review_within_delivery_limit"].append(f"review result {review_bytes}>{RESULT_HARD_LIMIT_BYTES} bytes")
    chat_bytes = _compact_bytes(chat_context(result))
    if chat_bytes > CHAT_CONTEXT_LIMIT_BYTES:
        v["chat_context_within_limit"].append(f"chat context {chat_bytes}>{CHAT_CONTEXT_LIMIT_BYTES} bytes")
    return v


COVERAGE_CHECKS = {"factor_tiering": "factor_all_ai_sized", "provider_scoring": "gravity_all_ai_scored"}


def _coverage_guardrails(result, v) -> None:
    """Check every factor pair and gravity link the stage was asked for got an AI value.

    The stage's ``requested`` and ``result_count`` come from ai_metadata.stages; this guards a result that comes
    back incomplete.
    """
    for stage in (result.get("ai_metadata") or {}).get("stages") or []:
        check = COVERAGE_CHECKS.get(stage.get("component"))
        if not check:
            continue
        requested, returned = int(stage.get("requested") or 0), int(stage.get("result_count") or 0)
        if returned < requested:
            failed = ",".join(stage.get("degraded_batches") or []) or "none"
            v[check].append(
                f"{returned}/{requested} AI (missing: {requested - returned}; failed batches: {failed}; "
                f"verify-dropped: {int(stage.get('verify_dropped') or 0)})"
            )


def _requirement_guardrails(result, resp, cfg, v) -> None:
    for a in activated_requirements(result):
        rid = a.get("requirement_id")
        bands = cfg["requirements"].get(rid, {}).get("tierBands") or {}
        tiers, scores = a.get("informing_question_tiers") or {}, a.get("informing_question_scores") or {}
        for q in a.get("informing_questions") or []:
            r = resp.get(q, {})
            if not _is_yes(r.get("answer")):
                v["req_cites_yes_only"].append(f"{rid}:{q}")
            if r.get("severity_tier") in TIERS and tiers.get(q) != r["severity_tier"]:
                v["req_tier_kept"].append(f"{rid}:{q} {tiers.get(q)}!={r['severity_tier']}")
            band, sc = bands.get(tiers.get(q)), scores.get(q)
            if not band or not isinstance(sc, int | float) or not band["min"] <= sc <= band["max"]:
                v["req_score_in_band"].append(f"{rid}:{q} {tiers.get(q)} {sc}")
        if scores and a.get("difficulty_level") != max(scores.values()):
            v["req_difficulty_is_highest"].append(f"{rid} {a.get('difficulty_level')}!=max {max(scores.values())}")
        if len(a.get("notes") or "") > TEXT_HARD_LIMIT:
            v["req_text_within_limit"].append(f"{rid} reasoning {len(a['notes'])}>{TEXT_HARD_LIMIT}")


def _gravity_guardrails(result, resp, v) -> None:
    for (q, p), s in gravity_links(result).items():
        validated = _provider_tier(resp.get(q, {}), p)
        if validated and s.get("tier") != validated:
            v["gravity_tier_kept"].append(f"{q}@{p} {s.get('tier')}!={validated}")
        lo, hi = GRAVITY_BANDS.get(s.get("tier"), (None, None))
        try:
            score = float(s.get("score"))
        except (TypeError, ValueError):
            score = None
        if lo is None or score is None or not lo <= score <= hi:
            v["gravity_score_in_band"].append(f"{q}@{p} {s.get('tier')} {s.get('score')}")
        if len(s.get("score_rationale") or "") > TEXT_HARD_LIMIT:
            v["gravity_rationale_within_limit"].append(f"{q}@{p} {len(s['score_rationale'])}>{TEXT_HARD_LIMIT}")


def _factor_guardrails(result, resp, cfg, v) -> None:
    for q, contribs in factor_contributions(result).items():
        # The configured direction of a Yes per factor (questions.json affectedFactors: +1 increase, -1 decrease).
        default = {
            fid: {"increase": 1, "decrease": -1}.get(link["yes"]["impact"], 0)
            for fid, link in (cfg["questions"].get(q, {}).get("affectedFactors") or {}).items()
        }
        for fid, c in contribs.items():
            tier, impact = c.get("tier"), c.get("impact") or 0
            band = (cfg["factors"].get(fid, {}).get("tierBands") or {}).get(tier)
            if tier not in TIERS:
                v["factor_tier_valid"].append(f"{q}->{fid} {tier}")
            elif not band or not band["min"] <= abs(impact) <= band["max"]:
                v["factor_value_in_band"].append(f"{q}->{fid} {tier} {abs(impact):g}")
            if default.get(fid) and (impact > 0) != (default[fid] > 0):
                v["factor_sign_kept"].append(f"{q}->{fid} {impact:g} vs authored direction {default[fid]:+d}")
            if len(c.get("rationale") or "") > TEXT_HARD_LIMIT:
                v["factor_rationale_within_limit"].append(f"{q}->{fid} {len(c['rationale'])}>{TEXT_HARD_LIMIT}")
