"""The audit report's view model: every value the audit PDF prints, computed and formatted once, here.

``build_view(inputs, fingerprint)`` turns a saved report (the same object Results' "Download Full Report"
writes: the scenario, the accepted analysis result and its configuration snapshot, as ``ReportInputs``) into a
plain, JSON-like dict that templates/audit_report.html.j2 only lays out (services/audit_pdf.py renders it).
Derived figures use the same formulas as the Results page (points lost: ReadinessPoints.pointsLostByDriver;
gravity per answer; leave-one-out; migration complexity), and the scoring configuration comes from the
result's own snapshot, so the report states how the analysis was configured when it ran. Nothing here calls
AWS or Bedrock.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any

from src.engine.priority_scale import priority_max
from src.engine.provider_names import provider_display_name

ANSWERED_LOSS_FLOOR = 0.05  # a driver losing less than this many points is not listed as a consideration
NUMBER_FORMAT = "{:,.%df}"

Row = list[Any]


@dataclass(frozen=True)
class ReportInputs:
    """A validated audit report request: the scenario, the accepted result and when the report was generated."""

    workload: dict[str, Any]
    question_responses: list[dict[str, Any]]
    priorities: dict[str, int]
    result: dict[str, Any]
    generated_at: str


def num(value: Any, places: int = 1) -> str:
    """Format a number to fixed decimals with thousands separators; "—" when there is no number."""
    if not isinstance(value, int | float):
        return "—"
    return (NUMBER_FORMAT % places).format(value)


def pct(share: Any, places: int = 1) -> str:
    """Format a 0 to 1 share as a percentage; "—" when there is no number."""
    return "—" if not isinstance(share, int | float) else f"{num(share * 100, places)}%"


def canonical_json(report: dict[str, Any]) -> bytes:
    """Return the attached data file: the report as canonical JSON (sorted keys, compact, UTF-8)."""
    return json.dumps(report, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256(data: bytes) -> str:
    """Return the hex SHA-256 of ``data``."""
    return hashlib.sha256(data).hexdigest()


class _Names:
    """Provider display names from the names saved with the workload (``provider_labels``).

    The provider list in config is not read: it only fills Workload Context, so a report keeps the names it
    was made with.
    """

    def __init__(self, inputs: ReportInputs):
        """Keep the provider names saved with the workload."""
        self.labels = inputs.workload["provider_labels"]

    def __call__(self, provider: str | None) -> str:
        """Return the name to print for a provider id: its saved name, or "None" when there is no provider."""
        if not provider:
            return "None"
        return provider_display_name(provider, self.labels)


# ── Readiness ────────────────────────────────────────────────────────────────────────────────


def points_lost(result: dict[str, Any]) -> list[dict[str, Any]]:
    """Each driver's share of the readiness points lost, split by cause, largest first.

    Readiness = SUM(weight x score) / SUM(weight), so 100 - readiness = SUM(weight share x (100 - score)).
    Same formulas as app/frontend/src/components/ReadinessPoints.tsx (pointsLostByDriver).
    """
    details = result.get("driver_details") or {}
    total = sum(d.get("overall_weight") or 0 for d in details.values())
    if total <= 0:
        return []
    rows = [_driver_loss(did, d, d.get("overall_weight", 0) / total, result) for did, d in details.items()]
    return sorted(rows, key=lambda r: (-r["lost"], r["name"]))


def _driver_loss(driver_id: str, detail: dict[str, Any], share: float, result: dict[str, Any]) -> dict[str, Any]:
    """Return one driver's lost points, split into those from its factors and those from requirement difficulty."""
    score, base = detail.get("final_score") or 0.0, detail.get("base_score") or 0.0
    factors = [f for f in (detail.get("contributing_factors") or {}).values() if (f.get("contribution") or 0) < 0]
    worst = min(factors, key=lambda f: f["contribution"], default=None)
    return {
        "id": driver_id,
        "name": detail.get("name", driver_id),
        "priority": detail.get("priority"),
        "share": share,
        "score": score,
        "base": base,
        "lost": share * (100 - score),
        "from_factors": share * (100 - base),
        "from_difficulty": share * (base - score),
        "worst": worst,
        "hardest": _hardest_requirement(driver_id, result),
    }


def _hardest_requirement(driver_id: str, result: dict[str, Any]) -> dict[str, Any] | None:
    """Return the applicable requirement with the highest difficulty that activates the driver, or None when there is none."""
    applies = [
        r
        for r in result.get("requirement_assessments") or []
        if r.get("applicable")
        and driver_id in (r.get("activated_drivers") or {})
        and (r.get("difficulty_level") or 0) > 0
    ]
    return max(applies, key=lambda r: r["difficulty_level"], default=None)


def _cause_text(row: dict[str, Any]) -> str:
    """Return a driver's main causes of lost points: its worst factor and its hardest requirement, or "—" when it has neither."""
    parts = []
    if row["worst"]:
        parts.append(f'{row["worst"]["name"]} ({num(row["worst"]["contribution"])})')
    if row["hardest"]:
        parts.append(
            f'{row["hardest"].get("requirement_text", row["hardest"]["requirement_id"])} '
            f'(difficulty {row["hardest"]["difficulty_level"]})'
        )
    return "; ".join(parts) or "—"


def _consideration(row: dict[str, Any]) -> dict[str, Any]:
    """Return one driver's consideration line: points lost and their two sources, with the main cause of each."""
    sources = []
    if row["from_factors"] >= ANSWERED_LOSS_FLOOR:
        worst = (
            f'; the factor pulling it down most is {row["worst"]["name"]} ({num(row["worst"]["contribution"])})'
            if row["worst"]
            else ""
        )
        sources.append(f'{num(row["from_factors"])} from its factors{worst}')
    if row["from_difficulty"] >= ANSWERED_LOSS_FLOOR and row["hardest"]:
        h = row["hardest"]
        sources.append(
            f'{num(row["from_difficulty"])} from requirement difficulty, the hardest being '
            f'{h.get("requirement_text", h["requirement_id"])} (difficulty {h["difficulty_level"]}, '
            f'{h["requirement_id"]})'
        )
    return {"driver": row["name"], "priority": row["priority"], "lost": num(row["lost"]), "sources": sources}


def _priority_max(result: dict[str, Any]) -> int:
    """Return the top of the priority scale the result was produced with (its drivers' priorityRange)."""
    return priority_max(_config(result, "drivers").get("drivers") or [])


def readiness_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Section 2, Readiness considerations."""
    result = inputs.result
    rows = points_lost(result)
    top = _priority_max(result)
    return {
        "priority_max": top,
        "score": num(result.get("overall_score")),
        "band": ((result.get("readiness") or {}).get("band") or {}).get("category", ""),
        "total_lost": num(sum(r["lost"] for r in rows)),
        "considerations": [_consideration(r) for r in rows if r["lost"] >= ANSWERED_LOSS_FLOOR],
        "lost_rows": [
            [
                r["name"],
                f'{r["priority"]}/{top}',
                num(r["share"], 3),
                num(r["score"]),
                num(r["lost"]),
                num(r["from_factors"]),
                num(r["from_difficulty"]),
                _cause_text(r),
            ]
            for r in rows
        ],
        "lost_chart": [(r["name"], r["lost"]) for r in rows],
        "drivers": _driver_rows(result),
        "worked": _worked_example(result),
        "factors": _factor_rows(result),
        "requirements": [
            {**r, "activated_driver_names": [_driver_names(result).get(d, d) for d in r.get("activated_drivers") or {}]}
            for r in result.get("requirement_assessments") or []
            if r.get("applicable")
        ],
        "requirements_not_applicable": sum(
            1 for r in result.get("requirement_assessments") or [] if not r.get("applicable")
        ),
        "constraints": [
            [qid, q.get("short_label", qid), "Yes" if q.get("answer") else "No"]
            for qid, q in (result.get("question_impacts") or {}).items()
            if q.get("category") == "workload_context"
        ],
    }


def _driver_rows(result: dict[str, Any]) -> list[Row]:
    """Return one row per driver for the methods table: factor adjustment, synergy, base score, difficulty, difficulty impact and final score."""
    return [
        [
            d.get("name", did),
            num(d.get("factor_adjustment")),
            num(d.get("synergy_bonus")),
            num(d.get("base_score")),
            str(d.get("difficulty", "—")),
            num(d.get("difficulty_impact"), 3),
            num(d.get("final_score")),
        ]
        for did, d in (result.get("driver_details") or {}).items()
    ]


def _worked_example(result: dict[str, Any]) -> str | None:
    """Return the method worked through for one driver: the highest-priority driver that has a difficulty."""
    details = list((result.get("driver_details") or {}).values())
    if not details:
        return None
    d = max(details, key=lambda x: ((x.get("difficulty") or 0) > 0, x.get("priority") or 0))
    return (
        f'{d.get("name")}: factor adjustment Σ(factor score × weight) {num(d.get("factor_adjustment"))} + synergy '
        f'{num(d.get("synergy_bonus"))}; factor-only score = clamp(50 + adjustment ÷ {num(d.get("driver_max"))} × 50, '
        f'0, 100) = {num(d.get("base_score"))}; difficulty impact = 1 ÷ (1 + {d.get("difficulty")} ÷ '
        f'{d.get("difficulty_divisor")}) = {num(d.get("difficulty_impact"), 3)}; driver score = '
        f'{num(d.get("base_score"))} × {num(d.get("difficulty_impact"), 3)} = {num(d.get("final_score"))}.'
    )


def _factor_rows(result: dict[str, Any]) -> list[Row]:
    """Return one row per factor: its id, name, score, the number of questions that contribute and its interpretation."""
    names = {f["id"]: f.get("name", f["id"]) for f in _config(result, "factors").get("factors", [])}
    return [
        [
            fid,
            names.get(fid, fid),
            num(f.get("score")),
            str(len(f.get("contributing_questions") or [])),
            (f.get("interpretation") or "").split(":")[0],
        ]
        for fid, f in (result.get("factor_assessments") or {}).items()
    ]


def _config(result: dict[str, Any], name: str) -> dict[str, Any]:
    """Return one configuration document (``model_config``, ``drivers``, ...) from the result's own snapshot, or an empty one."""
    return (result.get("model_configuration") or {}).get(name) or {}


# ── Provider gravity ─────────────────────────────────────────────────────────────────────────


def _gravity(result: dict[str, Any]) -> dict[str, Any]:
    """Return the result's ``provider_gravity`` section, or an empty one."""
    return result.get("provider_gravity") or {}


def _answer_rows(ranking: dict[str, Any], total_priority: int, names: _Names) -> list[Row]:
    """Return one row per answer that creates gravity for this provider: its drivers' gravity and the AI's reason."""
    by_question: dict[str, dict[str, Any]] = {}
    for drv in (ranking.get("gravity_details") or {}).values():
        for s in drv.get("sources") or []:
            entry = by_question.setdefault(s["question_id"], {"source": s, "parts": [], "total": 0.0})
            entry["parts"].append(
                f'{drv.get("driver_name")} {s.get("priority")}/{total_priority}: ' f'{num(s.get("weighted_gravity"))}'
            )
            entry["total"] += s.get("weighted_gravity") or 0.0
    rows = []
    for qid, entry in sorted(by_question.items(), key=lambda kv: -kv[1]["total"]):
        s = entry["source"]
        reason = s.get("score_rationale") or s.get("rationale") or ""
        if s.get("inverted"):
            reason += f' (credited from an answer about {names(s.get("scored_provider"))})'
        rows.append(
            [
                qid,
                s.get("short_label", qid),
                s.get("tier") or "",
                num(s.get("score"), 0),
                entry["parts"],
                num(entry["total"]),
                reason,
            ]
        )
    return rows


def gravity_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Section 3, Provider gravity."""
    pg, names = _gravity(inputs.result), _Names(inputs)
    lead, cx = pg.get("lead_robustness") or {}, pg.get("migration_complexity_details") or {}
    accept = {r["provider"]: r.get("share") for r in lead.get("acceptability") or []}
    spread = {s["provider"]: s for s in (pg.get("gravity_spread") or {}).get("shares") or []}
    ranking = sorted(pg.get("provider_rankings") or [], key=lambda r: (-(r.get("gravity_score") or 0), r["provider"]))
    current = pg.get("current_provider")
    tie = lead.get("tie") or {}
    return {
        # The configured gravity scale (model config), for every workload: with no current provider there are no
        # migration-complexity details to read it from.
        "scale": num((_config(inputs.result, "model_config").get("gravity") or {}).get("scale")),
        "max_possible": num(pg.get("gravity_max_possible")),
        "totals": [
            [
                names(r["provider"]) + (" (current)" if r["provider"] == current else ""),
                num(r.get("gravity_score")),
                f'{num((spread.get(r["provider"]) or {}).get("share"))}%',
                num((spread.get(r["provider"]) or {}).get("difference")),
                pct(accept.get(r["provider"])),
            ]
            for r in ranking
        ],
        "chart": [(names(r["provider"]), r.get("gravity_score") or 0.0) for r in ranking],
        "equal_share": num((pg.get("gravity_spread") or {}).get("equal_share")),
        "total": num((pg.get("gravity_spread") or {}).get("total")),
        "provider_count": len(ranking),
        "draws": f'{lead.get("draws", 0):,}',
        "seed": lead.get("seed"),
        "threshold": pct(lead.get("threshold")),
        "tie": (
            {
                "reason": (tie.get("reason") or "").replace("_", " "),
                "equal": pct(tie.get("equal_share")),
                "margin": pct(tie.get("margin")),
                "shift": ", ".join(f"{names(p)} {v:+.1f}" for p, v in (tie.get("expected_shift") or {}).items()),
            }
            if tie
            else None
        ),
        "leave_one_out": [
            [
                d["question_id"],
                d.get("short_label", d["question_id"]),
                ", ".join(f"{names(p)} {num(v)}" for p, v in (d.get("totals") or {}).items()),
                " and ".join(names(p) for p in d.get("leaders") or []) or "None",
                "Yes" if d.get("changes_lead") else "No",
            ]
            for d in lead.get("leave_one_out") or []
        ],
        "providers": [
            _provider_view(r, current, spread, accept, cx.get("total_priority") or 0, names) for r in ranking
        ],
        "current": names(current),
        "leaving": _leaving_view(pg, cx),
    }


def _provider_view(
    r: dict[str, Any],
    current: str | None,
    spread: dict[str, Any],
    accept: dict[str, Any],
    total_priority: int,
    names: _Names,
) -> dict[str, Any]:
    """Return one provider's part of Section 3: its total, its share of the gravity, its share of first places, its answer rows, benefits and risks."""
    return {
        "name": names(r["provider"]),
        "is_current": r["provider"] == current,
        "total": num(r.get("gravity_score")),
        "share": num((spread.get(r["provider"]) or {}).get("share")),
        "first": pct(accept.get(r["provider"])),
        "rows": _answer_rows(r, total_priority, names),
        "benefits": list(r.get("strengths") or []),
        "risks": list(r.get("considerations") or []),
    }


def _leaving_view(pg: dict[str, Any], cx: dict[str, Any]) -> dict[str, Any]:
    """Return the migration complexity working: the leaving-cost answers, the calculation lines, the score and its band."""
    return {
        "sources": [
            [
                s["question_id"],
                s.get("short_label", ""),
                s.get("driver_name", ""),
                s.get("tier", ""),
                num(s.get("score"), 0),
                num(s.get("gravity")),
            ]
            for s in cx.get("leaving_cost_sources") or []
        ],
        "lines": [
            ("Leaving-cost gravity", num(cx.get("current_gravity"))),
            ("Maximum possible leaving cost", num(cx.get("max_leaving_cost"))),
            ("Normalised (0–100)", num(cx.get("normalized_gravity"))),
            (
                f'Readiness gap (100 − {num(cx.get("alignment_score"))}) × {cx.get("portability_weight")}',
                num(cx.get("alignment_contribution")),
            ),
            (f'Leaving cost × {cx.get("gravity_weight")}', num(cx.get("gravity_contribution"))),
        ],
        "score": num(cx.get("score")),
        "band": pg.get("migration_complexity") or "",
    }


# ── Executive summary ────────────────────────────────────────────────────────────────────────


def _driver_names(result: dict[str, Any]) -> dict[str, str]:
    """Return each driver's name by id, from the configuration and the result's driver details."""
    names = {d["id"]: d.get("name", d["id"]) for d in _config(result, "drivers").get("drivers", [])}
    names.update({k: v.get("name", k) for k, v in (result.get("driver_details") or {}).items()})
    return names


def _band_range(result: dict[str, Any]) -> str:
    """Return the score range of the result's readiness band, such as "50–74"."""
    readiness = result.get("readiness") or {}
    band = readiness.get("band") or {}
    above = [b["min"] for b in readiness.get("bands") or [] if b.get("min", 0) > band.get("min", 0)]
    top = (min(above) - 1) if above else 100
    return f'{band.get("min", 0):g}–{top:g}'


def _findings(inputs: ReportInputs, names: _Names) -> list[Row]:
    """Return the four findings as rows of (finding, value, explanation): the highest gravity provider (or a tie), the gravity lead,
    the multicloud readiness and the migration complexity."""
    result, pg = inputs.result, _gravity(inputs.result)
    lead, cx = pg.get("lead_robustness") or {}, pg.get("migration_complexity_details") or {}
    totals, tied = lead.get("totals") or {}, list(pg.get("equivalent_candidates") or [])
    accept = {r["provider"]: r.get("share") for r in lead.get("acceptability") or []}
    if tied:
        highest = (
            "Tie: " + " and ".join(names(p) for p in tied),
            "Equal gravity totals: "
            + ", ".join(f"{names(p)} {num(totals.get(p))}" for p in tied)
            + " points. Neither is shown ahead.",
        )
        tie = lead.get("tie") or {}
        lead_row = (
            "Neither leads (tied)",
            f'Across {lead.get("draws", 0):,} draws, '
            + ", ".join(f"{names(p)} {pct(accept.get(p))}" for p in tied)
            + f' of first places; ±{pct(tie.get("margin"))} sampling margin; reading: '
            + (tie.get("reason") or "").replace("_", " ")
            + ".",
        )
    elif pg.get("highest_gravity_provider"):
        leader = pg["highest_gravity_provider"]
        highest = (names(leader), f"{num(totals.get(leader))} gravity points, the highest total.")
        lead_row = (
            "Firm" if lead.get("firm") else "Not firm",
            f'{pct(lead.get("leader_share"))} of draws against a {pct(lead.get("threshold"))} threshold.',
        )
    else:
        highest = ("None", "None of the answers gives any provider gravity.")
        lead_row = ("No lead", "No provider has gravity.")
    rows = points_lost(result)
    readiness = (
        f'{((result.get("readiness") or {}).get("band") or {}).get("category", "")} — '
        f'{num(result.get("overall_score"))} / 100',
        f'Band {_band_range(result)}. {num(100 - (result.get("overall_score") or 0))} points short of 100'
        + (f'; {rows[0]["name"]} accounts for the most ({num(rows[0]["lost"])})' if rows else "")
        + ". Each lost point is a readiness consideration (Section 2).",
    )
    bands = cx.get("bands") or {}
    complexity = (
        f'{(pg.get("migration_complexity") or "").capitalize()} — {num(cx.get("score"))}',
        f'Moving off {names(pg.get("current_provider"))}. Bands: low {bands.get("low", "")}, medium '
        f'{bands.get("medium", "")}, high {bands.get("high", "")}. (100 − readiness {num(cx.get("alignment_score"))}) × '
        f'{cx.get("portability_weight")} + leaving cost {num(cx.get("normalized_gravity"))} × {cx.get("gravity_weight")} '
        f'= {num(cx.get("score"))}.',
    )
    return [
        ["Highest Gravity Provider", *highest],
        ["Gravity Lead", *lead_row],
        ["Multicloud Readiness", *readiness],
        ["Migration Complexity", *complexity],
    ]


def _deciding(inputs: ReportInputs, names: _Names) -> list[str]:
    """Return one line for each answer whose removal changes the lead, with the outcome of leaving it out."""
    lead = _gravity(inputs.result).get("lead_robustness") or {}
    lines = []
    for d in lead.get("leave_one_out") or []:
        if not d.get("changes_lead"):
            continue
        leaders = d.get("leaders") or []
        outcome = (
            "no provider has gravity"
            if not leaders
            else f'{" and ".join(names(p) for p in leaders)} {"tie" if len(leaders) > 1 else "leads"}'
        )
        lines.append(f'Without the answer to {d.get("short_label", d["question_id"])} ({d["question_id"]}), {outcome}.')
    return lines


def user_changes(result: dict[str, Any], names: _Names | None = None) -> list[Row]:
    """Return the values a reviewer set in Review & Adjust (source "user"), or an empty list when there were none."""
    label = names or (lambda p: p or "")
    rows: list[Row] = []
    for fid, f in (result.get("factor_assessments") or {}).items():
        rows += [
            ["Factor contribution", f'{fid} / {c["question_id"]}', num(c.get("impact"))]
            for c in f.get("contributing_questions") or []
            if c.get("source") == "user"
        ]
    seen = set()
    for r in _gravity(result).get("provider_rankings") or []:
        for drv in (r.get("gravity_details") or {}).values():
            for s in drv.get("sources") or []:
                key = (s["question_id"], s.get("scored_provider"))
                if s.get("score_source") == "user" and key not in seen:
                    seen.add(key)
                    rows.append(
                        [
                            "Gravity score",
                            f'{s["question_id"]} / {label(s.get("scored_provider"))}',
                            num(s.get("score"), 0),
                        ]
                    )
    rows += [
        ["Requirement difficulty", r["requirement_id"], str(r.get("difficulty_level"))]
        for r in result.get("requirement_assessments") or []
        if r.get("source") == "user"
    ]
    return rows


def executive_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Section 1: what was assessed, then the findings."""
    names, wc = _Names(inputs), inputs.workload
    drivers = _driver_names(inputs.result)
    return {
        "workload_name": wc.get("name", ""),
        "workload_description": wc.get("description", ""),
        "current": names(wc.get("current_provider")),
        "targets": ", ".join(names(p) for p in wc.get("target_platforms") or []),
        "operating_model": (wc.get("operating_model") or "").replace("_", " "),
        "priorities": [(drivers.get(k, k), v) for k, v in inputs.priorities.items()],
        "findings": _findings(inputs, names),
        "deciding": _deciding(inputs, names),
        "changes": len(user_changes(inputs.result, names)),
    }


# ── Appendices ───────────────────────────────────────────────────────────────────────────────


def _question_index(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Return every configured question by id, from the result's own configuration snapshot."""
    questions = _config(result, "questions")
    index = {q["id"]: q for q in questions.get("workloadContextQuestions") or []}
    for section in (questions.get("decisionPointQuestions") or {}).values():
        index.update({q["id"]: q for q in section})
    return index


def answers_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Appendix A: every Yes answer in full (text per provider, tier); every No answer listed."""
    names, questions = _Names(inputs), _question_index(inputs.result)
    yes, no = [], []
    for q in inputs.question_responses:
        config = questions.get(q["question_id"], {})
        if not q.get("answer"):
            no.append([q["question_id"], config.get("shortLabel") or config.get("text", "")])
            continue
        tiers = {t.get("provider"): t.get("severity_tier") for t in q.get("provider_tiers") or []}
        texts = [
            (names(p), tiers.get(p) or q.get("severity_tier") or "", text)
            for p, text in (q.get("provider_answers") or {}).items()
        ]
        if q.get("workload_answer"):
            texts.append(("Workload", q.get("severity_tier") or "", q["workload_answer"]))
        yes.append({"id": q["question_id"], "text": config.get("text", ""), "answers": texts})
    half = (len(no) + 1) // 2
    paired = [no[i] + (no[i + half] if i + half < len(no) else ["", ""]) for i in range(half)]
    return {"yes": yes, "no_count": len(no), "no_pairs": paired}


def _parameters(model: dict[str, Any]) -> list[Row]:
    """Return the scoring parameters of ``model_config`` as rows of (area, parameter, value, what it does)."""
    g, d, c = model.get("gravity") or {}, model.get("driver_assessment") or {}, model.get("migration_complexity") or {}
    tb = g.get("tier_bands") or {}
    tiers = ", ".join(f'{t} {tb[t]["min"]}–{tb[t]["max"]}' for t in ("Small", "Medium", "Large") if t in tb)
    bands = ", ".join(f'{b["category"]} {b["min"]:g}' for b in (model.get("readiness") or {}).get("bands") or [])
    cb = c.get("bands") or {}
    return [
        ["Gravity", "Scale", num(g.get("scale")), "Multiplies every gravity link"],
        [
            "Gravity",
            "Tier bands (AI score range)",
            tiers,
            "Range each AI gravity score must fall in; the range drawn in the lead robustness draws",
        ],
        ["Gravity", "Firm-lead threshold", pct(g.get("firm_lead_threshold")), "Share of draws a lead needs to be firm"],
        [
            "Readiness",
            "Priority exponent",
            num(d.get("priority_exponent")),
            "Driver weight = (priority ÷ the top of the priority scale) ^ exponent",
        ],
        [
            "Readiness",
            "Difficulty divisor",
            num(d.get("difficulty_divisor"), 0),
            "Difficulty impact = 1 ÷ (1 + difficulty ÷ divisor)",
        ],
        [
            "Readiness",
            "Compounding difficulty k",
            num(d.get("compounding_difficulty_k")),
            "Weight of each further requirement on the same driver",
        ],
        ["Readiness", "Bands (score from)", bands, "Band the readiness score falls in"],
        [
            "Migration complexity",
            "Weights",
            f'readiness gap {c.get("portability_weight")}, leaving cost {c.get("gravity_weight")}',
            "complexity = (100 − readiness) × w1 + leaving cost × w2",
        ],
        [
            "Migration complexity",
            "Bands",
            f'Low 0–{cb.get("low")}, Medium over {cb.get("low")}–{cb.get("medium")}, High over {cb.get("medium")}',
            "Band the complexity score falls in",
        ],
    ]


def configuration_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Appendix B.2: the configuration that feeds the scores, from the result's snapshot."""
    result = inputs.result
    snapshot, drivers = result.get("model_configuration") or {}, _driver_names(result)
    if not snapshot:
        return {"recorded": False}
    order = list((result.get("driver_details") or {}).keys())
    weights = [
        [f"{fid} {f.get('name', '')}"]
        + [
            num((f.get("drivers") or {}).get(d, {}).get("weight")) if d in (f.get("drivers") or {}) else "—"
            for d in order
        ]
        for fid, f in (result.get("factor_driver_weights") or {}).items()
    ]
    factors = [
        [f"{f['id']} {f['name']}"]
        + [f'{f["tierBands"][t]["min"]}–{f["tierBands"][t]["max"]}' for t in ("Small", "Medium", "Large")]
        + [(f.get("assessmentType") or "").replace("_", " ")]
        for f in _config(result, "factors").get("factors", [])
    ]
    requirements = [
        [
            r["id"],
            r.get("text", ""),
            str(r.get("difficultyLevel")),
            ", ".join(f'{t} {b["min"]}–{b["max"]}' for t, b in (r.get("tierBands") or {}).items()),
            ", ".join(drivers.get(d, d) for d in r.get("affectedDrivers") or []),
        ]
        for r in _config(result, "requirements").get("requirements", [])
    ]
    synergies = [
        [
            s["id"],
            s.get("name", ""),
            " and ".join(f'{c["factorName"]} {c["operator"]} {c["threshold"]}' for c in s.get("conditions") or []),
            num(s.get("bonus")),
            ", ".join(drivers.get(d, d) for d in s.get("affectedDrivers") or []),
        ]
        for s in _config(result, "synergies").get("synergies", [])
    ]
    questions = _question_index(result)
    links = sum(len(q.get("affectedFactors") or {}) for q in questions.values())
    files = [
        [f"{name}.json", sha256(canonical_json(snapshot[name]))]
        for name in ("model_config", "factors", "drivers", "questions", "requirements", "synergies")
        if name in snapshot
    ]
    return {
        "recorded": True,
        "parameters": _parameters(snapshot.get("model_config") or {}),
        "driver_names": [drivers.get(d, d) for d in order],
        "weights": weights,
        "factors": factors,
        "requirements": requirements,
        "synergies": synergies,
        "question_factor_links": links,
        "files": files,
    }


def record_view(inputs: ReportInputs) -> dict[str, Any]:
    """Return the values of Appendix B.3 to B.5: configuration provenance, AI stage record, Review & Adjust changes."""
    result, prov = inputs.result, inputs.result.get("config_provenance") or {}
    stages = [s for s in (result.get("ai_metadata") or {}).get("stages") or [] if isinstance(s, dict)]
    return {
        "provenance": [
            ["Source", prov.get("source", "")],
            ["Administrator changes", str(prov.get("overrides", ""))],
            ["SHA-256", prov.get("hash", "")],
            ["Files", ", ".join(prov.get("files") or [])],
        ],
        "stages": [
            [
                s.get("component", ""),
                s.get("outcome", ""),
                "Yes" if s.get("degraded") else "No",
                str(s.get("result_count", "")),
                str(s.get("attempts_used", "")),
            ]
            for s in stages
        ],
        "changes": user_changes(result, _Names(inputs)),
    }


def _recorded(value: str | None) -> str:
    """Return the value, or "Not recorded in the result" when the result does not carry it."""
    return value or "Not recorded in the result"


METHODS = [
    ["Readiness", "Multi-attribute utility (MAUT): priority-weighted mean of the driver scores"],
    ["Driver priorities to weights", "weight = (priority ÷ the top of the priority scale) ^ exponent (Appendix B.2.1)"],
    ["Unvalidated Yes answers", "The question's rank-order centroid (ROC) value (Barron & Barrett 1996)"],
    ["Gravity", "AI score × (priority ÷ total priority) × scale, summed per provider"],
    ["Lead robustness", "Stochastic multicriteria acceptability analysis (SMAA): rank acceptability"],
    ["Deciding answers", "One-at-a-time (leave-one-out) sensitivity"],
    [
        "Migration complexity",
        "(100 − readiness) × readiness-gap weight + normalised leaving cost × leaving-cost weight",
    ],
]


def cover_view(inputs: ReportInputs, fingerprint: str) -> dict[str, Any]:
    """Return the cover values: what the report is of, and when and with what it was produced."""
    result, run = inputs.result, inputs.result.get("run_record") or {}
    prov = result.get("config_provenance") or {}
    answered = sum(1 for q in inputs.question_responses if q.get("answer"))
    return {
        "workload_name": inputs.workload.get("name", ""),
        "rows": [
            ["Analysis run at", _recorded(run.get("analysis_at"))],
            ["Bedrock model", _recorded(run.get("bedrock_model_id"))],
            ["App version", _recorded(run.get("app_version"))],
            ["Answers assessed", f"{len(inputs.question_responses)} questions ({answered} answered Yes)"],
            ["Analysis status", "Accepted (Review & Adjust completed)"],
            ["Report generated", inputs.generated_at],
            ["Model configuration", f'{prov.get("source", "")}, SHA-256 {(prov.get("hash") or "")[:16]}…'],
            ["Report fingerprint", f"SHA-256 {fingerprint[:16]}… of the attached data file (Appendix C)"],
        ],
    }


def build_view(inputs: ReportInputs, fingerprint: str) -> dict[str, Any]:
    """Return every section's values for the template, plus the report fingerprint."""
    return {
        "cover": cover_view(inputs, fingerprint),
        "executive": executive_view(inputs),
        "readiness": readiness_view(inputs),
        "gravity": gravity_view(inputs),
        "answers": answers_view(inputs),
        "configuration": configuration_view(inputs),
        "record": record_view(inputs),
        "fingerprint": fingerprint,
    }
