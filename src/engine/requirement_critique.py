"""Requirement analysis (2-pass): link with a justification, then critique and score.

Pass 1: one linking call per requirement, in parallel (requirement_linking's link calls), each writing a
justification for every answer it says applies. Only links whose quote is verbatim in the answer are kept.

Pass 2: one call over every requirement that has links. For each proposed link it first writes a critique of
the justification against the answer's own words and the requirement's description and criteria, then sets
link_valid, and only then tiers, places and scores the valid links. Code enforces that only proposed links can
be cited, invalid links are dropped and a requirement left with no valid link is dropped; then
ai_requirement_analyzer's validate() applies every evidence check.

Entry point: ``run``, called by ai_requirement_analyzer with that module as ``ra`` (its prompt, schema and checks).
"""

from __future__ import annotations

import copy
import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from src.engine import answers
from src.engine import requirement_linking as rl
from src.engine.ai_failure import CONTENT, Cause, classify, content_attempts, unusable_output_feedback
from src.engine.raw_output_log import log_raw_output, raw_output_logging_on

logger = logging.getLogger(__name__)

STAGE = "requirement_analysis"


def critique_schema(
    ra: Any, requirement_ids: list[str], question_ids: list[str], driver_ids: list[str]
) -> dict[str, Any]:
    """Return ai_requirement_analyzer's tool schema with critique and link_valid first in each informing question."""
    schema = copy.deepcopy(ra.tool_schema(requirement_ids, question_ids, driver_ids))
    link = schema["input_schema"]["properties"]["assessments"]["items"]["properties"]["informing_questions"]["items"]
    link["properties"] = {"critique": {"type": "string"}, "link_valid": {"type": "boolean"}, **link["properties"]}
    link["required"] = ["critique", "link_valid", *link["required"]]
    return schema


def _links_block(proposed: dict[str, list[dict[str, str]]]) -> str:
    return "\n".join(
        f"- {rid}:\n"
        + "\n".join(
            f"  - question_id: {link['question_id']}\n    quote: {link['quote']}\n    condition: {link['condition']}\n"
            f"    justification: {link['justification']}"
            for link in links
        )
        for rid, links in proposed.items()
    )


def critique_prompt(ra: Any, responses, questions, requirements, ctx, proposed) -> tuple[str, str]:
    """Return pass 2's (instructions, guarded_data) over the linked requirements, with their proposed links."""
    return ra.build_prompt(responses, questions, requirements, ctx, _links_block(proposed))


# ── Link assessments: why each Yes answer is, or is not, linked to each requirement ───────────────────────────
# Shape: requirement id -> question id -> {"linked": bool, "reason": str, "decided_by": "link" | "critique" | "check"}.
#   decided_by "link":     pass 1 judged the answer does not meet the activation criteria (its justification);
#   decided_by "critique": pass 2's critique, for a proposed link it accepted (linked) or refused (not linked);
#   decided_by "check":    code refused it (pass 1 quote not in the answer; pass 2 gave no critique).
QUOTE_NOT_IN_ANSWER = "The link step's quote is not the answer's own words, so the link was not proposed."
NOT_CRITIQUED = "The critique step did not assess this proposed link, so it was not linked."


def pass1_not_proposed(entries: list[dict[str, Any]], ok: set) -> dict[str, dict[str, Any]]:
    """Return why pass 1 did not propose each Yes answer it judged: question id -> link assessment (not linked)."""
    judged: dict[str, dict[str, Any]] = {}
    for entry in entries:
        qid = entry.get("question_id")
        if not isinstance(qid, str) or qid in ok or qid in judged:
            continue
        if entry.get("applies") is True:
            judged[qid] = {"linked": False, "reason": QUOTE_NOT_IN_ANSWER, "decided_by": "check"}
        else:
            judged[qid] = {
                "linked": False,
                "reason": str(entry.get("justification") or "").strip(),
                "decided_by": "link",
            }
    return judged


def _link_with_feedback(prompt: str, failures: list[str]) -> str:
    """Return the link prompt with the previous attempt's failed checks listed, so the retry can fix them."""
    return (
        prompt + "\n\nYOUR PREVIOUS ANSWER FAILED THESE CHECKS. Fix EACH one: copy the answer's exact words into "
        "activation_quote (join separate passages with '...'), or set applies to false:\n- " + "\n- ".join(failures)
    )


def link_verdicts(raw: Any, proposed: dict[str, list[dict[str, str]]]) -> dict[str, dict[str, dict[str, Any]]]:
    """Return pass 2's verdict on each proposed link: requirement id -> question id -> {"valid": bool, "critique": str}."""
    rows = raw.get("assessments") if isinstance(raw, dict) else None
    out: dict[str, dict[str, dict[str, Any]]] = {}
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        rid = row.get("requirement_id")
        allowed = {link["question_id"] for link in proposed.get(rid, [])}
        for item in row.get("informing_questions") or []:
            critique = str(item.get("critique") or "").strip() if isinstance(item, dict) else ""
            if critique and item.get("question_id") in allowed:
                out.setdefault(rid, {}).setdefault(
                    item["question_id"], {"valid": item.get("link_valid") is True, "critique": critique}
                )
    return out


def merge_link_assessments(
    not_proposed: dict[str, dict[str, dict[str, Any]]],
    proposed: dict[str, list[dict[str, str]]],
    verdicts: dict[str, dict[str, dict[str, Any]]],
) -> dict[str, dict[str, dict[str, Any]]]:
    """Return a link assessment for every judged (requirement, Yes answer).

    That is pass 1's reason for those it did not propose, pass 2's critique for those it did (linked when
    valid), and a code reason for a proposed link the critique did not assess.
    """
    merged = {rid: dict(judged) for rid, judged in not_proposed.items()}
    for rid, links in proposed.items():
        for link in links:
            verdict = verdicts.get(rid, {}).get(link["question_id"])
            merged.setdefault(rid, {})[link["question_id"]] = (
                {"linked": verdict["valid"], "reason": verdict["critique"], "decided_by": "critique"}
                if verdict
                else {"linked": False, "reason": NOT_CRITIQUED, "decided_by": "check"}
            )
    return merged


def keep_valid(raw: Any, proposed: dict[str, list[dict[str, str]]]) -> tuple[Any, dict[str, int]]:
    """Drop links that are invalid, uncritiqued or not proposed; drop requirements left with none."""
    counts = {"invalid": 0, "not_proposed": 0, "no_critique": 0}
    rows = raw.get("assessments") if isinstance(raw, dict) else None
    if not isinstance(rows, list):
        return raw, counts
    kept = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        allowed = {link["question_id"] for link in proposed.get(row.get("requirement_id"), [])}
        rid = row.get("requirement_id")
        links = []
        for item in row.get("informing_questions") or []:
            qid = item.get("question_id") if isinstance(item, dict) else None
            if not isinstance(item, dict) or item.get("question_id") not in allowed:
                counts["not_proposed"] += 1
                logger.info("requirement_link_rejected rid=%s qid=%s bucket=not_proposed", rid, qid)
            elif not str(item.get("critique") or "").strip():
                counts["no_critique"] += 1
                logger.info("requirement_link_rejected rid=%s qid=%s bucket=no_critique", rid, qid)
            elif item.get("link_valid") is not True:
                counts["invalid"] += 1
                logger.info("requirement_link_rejected rid=%s qid=%s bucket=invalid", rid, qid)
            else:
                links.append({k: v for k, v in item.items() if k not in ("critique", "link_valid")})
        if links:
            kept.append({**row, "informing_questions": links})
    return {**raw, "assessments": kept}, counts


class CritiqueRunner:
    """Pass 1 (parallel link calls with justifications) and pass 2 (one critique + score call)."""

    def __init__(self, caller: Any, analyzer_module: Any):
        self.caller, self.ra = caller, analyzer_module
        self.failed: list[tuple[str, BaseException]] = []  # (requirement id, why its link call failed)
        # requirement id -> question id -> why pass 1 did not propose that Yes answer (link assessment shape)
        self.not_proposed: dict[str, dict[str, dict[str, Any]]] = {}
        self.contract_problem = ""  # why the last pass 2 output broke its contract (ids and field names only)

    def propose(
        self, responses: list[Any], requirements: list[dict[str, Any]], ctx: dict[str, Any]
    ) -> dict[str, list[dict[str, str]]]:
        """Run pass 1 and return requirement id -> its verified proposed links (quote verbatim in the answer).

        A failed link call is recorded in ``self.failed``; the reasons for answers not proposed go to
        ``self.not_proposed``.
        """
        yes = [
            (self.ra._get(r, "question_id"), answers.render_answer(r))
            for r in responses
            if self.ra._get(r, "question_id") in ctx["yes_ids"]
        ]
        if not yes:
            return {}

        def one(req: dict[str, Any]) -> tuple[str, list[dict[str, str]], dict[str, dict[str, Any]]]:
            return self._propose_one(req, yes, ctx)

        with ThreadPoolExecutor(max_workers=rl.parallel_cap(), thread_name_prefix="req-propose") as pool:
            results = list(pool.map(one, requirements))
        self.not_proposed = {rid: judged for rid, _, judged in results if judged}
        return {rid: links for rid, links, _ in results if links}

    def _propose_one(
        self, req: dict[str, Any], yes: list[tuple[str, str]], ctx: dict[str, Any]
    ) -> tuple[str, list[dict[str, str]], dict[str, dict[str, Any]]]:
        """Run one requirement's link call, retrying links whose quote fails, and return its verified links.

        Up to ``content_attempts()`` calls. A link the AI says applies but whose activation_quote is not the
        answer's own words is retried with that failure listed; a response with no usable output is retried
        saying why. A link verified on any attempt is kept. Returns (requirement id, verified links, why each
        other Yes answer was not proposed). A call that fails in transport, or with no usable output on every
        attempt, is recorded in ``self.failed``.
        """
        instructions, guarded = rl.link_prompt(req, yes)
        tool = rl.link_schema([q for q, _ in yes])
        verified: dict[str, dict[str, str]] = {}  # question id -> its proposed link, from the attempt that verified it
        entries: list[dict[str, Any]] = []  # the last usable attempt's link entries
        feedback: list[str] = []
        for attempt in range(1, content_attempts() + 1):
            prompt = _link_with_feedback(instructions, feedback) if feedback else instructions
            suffix = "" if attempt == 1 else f":retry{attempt - 1}"
            raw, exc = rl.call_link(self.caller, prompt, tool, f"link:{req['id']}{suffix}", guarded=guarded)
            if raw is None:
                if classify(exc)[1] == CONTENT and attempt < content_attempts():
                    feedback = [unusable_output_feedback(exc)]
                    continue
                if attempt == 1 or not entries:
                    self.failed.append((req["id"], exc))
                    return req["id"], [], {}
                break  # an earlier attempt's verified links stand
            ok = set(rl.linked_answers(raw, ctx["answers"]))
            entries = [link for link in raw.get("links") or [] if isinstance(link, dict)]
            for link in entries:
                qid = link.get("question_id")
                if qid in ok and qid not in verified:
                    verified[qid] = {
                        "question_id": qid,
                        "quote": link.get("activation_quote", ""),
                        "condition": link.get("condition_met", ""),
                        "justification": link.get("justification", ""),
                    }
            # Links the AI said apply but whose quote is not in the answer: the only failed check of this call.
            feedback = [
                f"{link.get('question_id')}: activation_quote "
                + answers.quote_problem_in(
                    link.get("activation_quote"), ctx["answers"].get(link.get("question_id"), {})
                )
                for link in entries
                if link.get("applies") is True and link.get("question_id") not in verified
            ]
            if not feedback:
                break
            log_raw_output(f"link:{req['id']}{suffix}", attempt, raw, feedback)
        return req["id"], list(verified.values()), pass1_not_proposed(entries, set(verified))

    def link_failure_causes(self) -> list[Cause]:
        """Return one cause per failure code, listing the requirements whose link call failed."""
        by_code: dict[tuple[str, str], list[str]] = {}
        for rid, exc in self.failed:
            code, kind = classify(exc)
            by_code.setdefault((code, kind), []).append(rid)
        return [Cause(STAGE, code, kind, "link calls", tuple(sorted(rids))) for (code, kind), rids in by_code.items()]

    def assess(self, responses, questions, requirements, ctx, proposed, attempt: int, prompt: str, guarded: str):
        """Make one critique and score call.

        Returns ((assessments, errors, quality), None) on success, (None, the call's exception) when the
        call failed, or (None, None) when the output broke its contract.
        """
        rids = sorted(proposed)
        qids = sorted({link["question_id"] for links in proposed.values() for link in links})
        drivers = sorted({d for r in requirements for d in r.get("affectedDrivers", [])})
        try:
            raw = self.caller.call(
                prompt, critique_schema(self.ra, rids, qids, drivers), "requirement_critique", guarded=guarded
            )
        except Exception as exc:  # noqa: BLE001 - type only: call errors can carry answer text
            logger.warning("requirement_critique attempt=%d call_failed failure_type=%s", attempt, type(exc).__name__)
            return None, exc
        # The output as the model returned it, kept for the debug log before keep_valid trims it.
        returned = copy.deepcopy(raw) if raw_output_logging_on() else None
        verdicts = link_verdicts(raw, proposed)
        raw, counts = keep_valid(raw, proposed)
        logger.info("requirement_critique attempt=%d dropped=%s", attempt, json.dumps(counts))
        sub = {**ctx, "yes_ids": set(qids)}
        try:
            result = self.ra.validate(raw, requirements, sub)
            result[2].link_verdicts = verdicts
            if self.ra._failures(result):
                log_raw_output("requirement_critique", attempt, returned, self.ra._failures(result))
            return result, None
        except ValueError as exc:  # validate()'s contract message (ids and field names only)
            self.contract_problem = str(exc)[:300]
            logger.warning("requirement_critique attempt=%d invalid_output detail=%s", attempt, self.contract_problem)
            log_raw_output("requirement_critique", attempt, returned, [self.contract_problem])
            return None, None


def run(
    ra: Any, caller: Any, responses, questions, requirements, ctx, budget_s: float | None = None
) -> tuple[tuple | None, dict[str, Any], list[Cause]]:
    """Run both passes; return (the best attempt or None, timing, failure causes).

    Pass 2 gets up to ``content_attempts()`` tries when its output fails a check, each only when it fits
    ``budget_s``. Each retry says what was wrong with the attempt before it: the failed checks, the broken
    output contract, or why the response could not be used. A call that failed in transport or
    configuration is not retried here: botocore already retried it. Any failure left at the end fails
    the stage: there is no fallback, so an unchecked requirement never reads as "does not apply".
    """
    runner = CritiqueRunner(caller, ra)
    started = time.monotonic()
    proposed = runner.propose(responses, requirements, ctx)
    timing = {"propose_s": round(time.monotonic() - started, 1), "proposed_requirements": len(proposed)}
    if runner.failed:
        return None, timing, runner.link_failure_causes()
    if not proposed:
        empty = ra._Quality()
        empty.link_assessments = merge_link_assessments(runner.not_proposed, {}, {})
        return ([], [], empty), timing, []
    linked = [r for r in requirements if r["id"] in proposed]
    instructions, guarded = critique_prompt(ra, responses, questions, linked, ctx, proposed)
    prompt = current = instructions
    best, last_cause = None, None
    for attempt in range(1, content_attempts() + 1):
        if attempt > 1 and not ra._retry_fits(time.monotonic() - started, budget_s):
            logger.warning(
                "requirement_critique retry_skipped attempt=%d elapsed_s=%.0f", attempt, time.monotonic() - started
            )
            break
        result, exc = runner.assess(responses, questions, linked, ctx, proposed, attempt, current, guarded)
        if exc is not None:
            code, kind = classify(exc)
            last_cause = Cause(STAGE, code, kind, "pass 2 call", tuple(sorted(proposed)))
            if kind != CONTENT:
                break  # transport/config: botocore already retried; the stage fails
            current = ra._with_feedback(prompt, [unusable_output_feedback(exc)])
            continue
        if result is None:
            last_cause = Cause(
                STAGE, "checks_failed", CONTENT, "pass 2 output broke its contract", tuple(sorted(proposed))
            )
            current = ra._with_feedback(
                prompt, [f"your previous output broke the output contract: {runner.contract_problem}"]
            )
            continue
        best = ra._better(best, result)
        if not ra._failures(best):
            timing["passed_on_attempt"] = attempt
            break
        current = ra._with_feedback(prompt, ra._failures(result))
    timing["total_s"] = round(time.monotonic() - started, 1)
    if best is None:
        return None, timing, [last_cause or Cause(STAGE, "no_tool_output", CONTENT, "pass 2 call")]
    failures = ra._failures(best)
    if failures:
        logger.warning("requirement_critique failed_checks=%s", failures[:5])
        return (
            None,
            timing,
            [
                Cause(
                    STAGE,
                    "checks_failed",
                    CONTENT,
                    "; ".join(failures[:3])[:300],
                    tuple(sorted({f.split(":")[0].split("/")[0] for f in failures})),
                )
            ],
        )
    best[2].link_assessments = merge_link_assessments(runner.not_proposed, proposed, best[2].link_verdicts)
    return best, timing, []
