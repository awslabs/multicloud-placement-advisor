"""Deterministic (offline) checks on a live analysis result; entry point ``mechanical_checks``.

Two kinds of check:
- each oracle field the oracle states, passed when the result matches any of its listed positions (the value
  grammar in scenarios.py): Highest Gravity Provider (a leader, a tie or no gravity), Gravity Lead (firm or not
  firm), readiness band (the bands in data/model_config.json) and migration complexity;
- the self-consistency of the deterministic findings: the highest-gravity provider is the top of the rankings,
  a tie names exactly the providers tied on top, the lead is firm exactly when the leader's rank-acceptability
  share reaches the threshold, gravity shares add up to 100, every cited question was answered, and activated
  drivers are within the requirement's affected drivers.

These never call Bedrock. They run on a result runner.py has already classified as live; a non-live run is a
failure and is not passed here. ``outcome_of`` is also used by test_analysis_characterise.py.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .scenarios import Oracle, band_for_score

SHARE_TOTAL_TOLERANCE = 0.5  # gravity shares are rounded to 0.1 each, so their sum can miss 100 slightly


@dataclass(frozen=True)
class Check:
    """One check's outcome: its name, whether it passed and a detail line for the report."""

    name: str
    passed: bool
    detail: str


def _gravity(result: dict) -> dict:
    """The provider_gravity block of an accepted result."""
    return result.get("provider_gravity") or {}


def outcome_of(result: dict) -> dict:
    """The facts the oracle fields describe, read from one result."""
    gravity = _gravity(result)
    lead = gravity.get("lead_robustness") or {}
    score = result.get("overall_score")
    leaders = lead.get("leaders") or []
    tied = list(gravity.get("equivalent_candidates") or [])
    return {
        "highest_gravity_provider": gravity.get("highest_gravity_provider"),
        "tied": tied,
        "highest_label": (
            gravity.get("highest_gravity_provider") or (f"Tie({'+'.join(sorted(tied))})" if tied else "None")
        ),
        "gravity_lead": ("firm" if lead.get("firm") else "not firm") if len(leaders) == 1 else None,
        "leader_share": lead.get("leader_share"),
        "tie_reading": (lead.get("tie") or {}).get("reason"),
        "overall_score": score,
        "readiness_band": band_for_score(score) if isinstance(score, int | float) else None,
        "migration_complexity": gravity.get("migration_complexity"),
        "migration_complexity_score": (gravity.get("migration_complexity_details") or {}).get("score"),
    }


def _decision_checks(result: dict, oracle: Oracle) -> list[Check]:
    """One check per oracle field the oracle states; a run passes a field when it matches ANY position."""
    o = outcome_of(result)
    checks: list[Check] = []
    if oracle.highest_gravity:
        ok = any(p.matches(o["highest_gravity_provider"], o["tied"]) for p in oracle.highest_gravity)
        checks.append(
            Check(
                "highest_gravity_provider_matches_oracle",
                ok,
                f"actual={o['highest_label']} oracle={' | '.join(p.label() for p in oracle.highest_gravity)}",
            )
        )
    if oracle.gravity_lead is not None:
        # A tie has no single lead, so it can never be "firm"; it satisfies "not firm" (the documented edge case:
        # a leader whose lead is not firm, splitting with a tie between runs).
        lead_ok = o["gravity_lead"] == oracle.gravity_lead or (
            o["gravity_lead"] is None and bool(o["tied"]) and oracle.gravity_lead == "not firm"
        )
        checks.append(
            Check(
                "gravity_lead_matches_oracle",
                lead_ok,
                f"actual={o['gravity_lead']!r} (leader share {o['leader_share']}) oracle={oracle.gravity_lead!r}",
            )
        )
    if oracle.readiness_bands:
        score = o["overall_score"]
        shown = round(score, 1) if isinstance(score, int | float) else score
        checks.append(
            Check(
                "readiness_band_matches_oracle",
                o["readiness_band"] in oracle.readiness_bands,
                f"actual={o['readiness_band']!r} ({shown}) oracle={' | '.join(oracle.readiness_bands)}",
            )
        )
    if oracle.migration_complexity:
        checks.append(
            Check(
                "migration_complexity_matches_oracle",
                o["migration_complexity"] in oracle.migration_complexity,
                f"actual={o['migration_complexity']!r} (score {o['migration_complexity_score']}) "
                f"oracle={' | '.join(oracle.migration_complexity)}",
            )
        )
    return checks


def _consistency_checks(result: dict) -> list[Check]:
    """The deterministic findings agree with each other (engine self-consistency, no oracle needed)."""
    gravity = _gravity(result)
    lead = gravity.get("lead_robustness") or {}
    rankings = gravity.get("provider_rankings") or []
    checks: list[Check] = []

    score = result.get("overall_score")
    checks.append(
        Check("overall_score_in_range", isinstance(score, int | float) and 0 <= score <= 100, f"overall_score={score}")
    )

    # The highest-gravity provider is the unique top of the rankings; a tie names exactly the tied top.
    totals = {r.get("provider"): r.get("gravity_score") or 0 for r in rankings}
    top = max(totals.values(), default=0)
    on_top = sorted(p for p, v in totals.items() if top > 0 and math.isclose(v, top, abs_tol=1e-6))
    highest, tied = gravity.get("highest_gravity_provider"), sorted(gravity.get("equivalent_candidates") or [])
    expected = (on_top[0], []) if len(on_top) == 1 else (None, on_top if len(on_top) > 1 else [])
    checks.append(
        Check(
            "highest_gravity_is_top_of_rankings",
            (highest, tied) == expected,
            f"highest={highest} tied={tied} top_of_rankings={on_top}",
        )
    )

    # The lead is firm exactly when the leader's rank-acceptability share (leader_share) reaches the threshold.
    share, threshold = lead.get("leader_share"), lead.get("threshold")
    if share is not None and threshold is not None:
        checks.append(
            Check(
                "lead_firm_iff_share_reaches_threshold",
                bool(lead.get("firm")) == (share >= threshold),
                f"firm={lead.get('firm')} share={share} threshold={threshold}",
            )
        )

    # Gravity shares add up to 100 when there is gravity.
    spread = gravity.get("gravity_spread") or {}
    shares = [row.get("share") or 0 for row in spread.get("shares") or []]
    if (spread.get("total") or 0) > 0:
        checks.append(
            Check(
                "gravity_shares_sum_to_100",
                abs(sum(shares) - 100) <= SHARE_TOTAL_TOLERANCE,
                f"sum={round(sum(shares), 1)}",
            )
        )
    return checks


def _citation_checks(result: dict, answered_qids: set[str]) -> list[Check]:
    checks: list[Check] = []
    bad = [
        (a.get("requirement_id"), q)
        for a in result.get("requirement_assessments", [])
        for q in a.get("informing_questions", [])
        if q not in answered_qids
    ]
    checks.append(
        Check(
            "no_fabricated_citations",
            not bad,
            f"bad={bad}" if bad else "all informing_questions resolve to answered questions",
        )
    )

    drift = []
    for a in result.get("requirement_assessments", []):
        allowed = set(a.get("affected_drivers", []) or [])
        activated = set((a.get("activated_drivers") or {}).keys())
        if allowed and not activated.issubset(allowed):
            drift.append((a.get("requirement_id"), sorted(activated - allowed)))
    checks.append(
        Check(
            "activated_drivers_within_affected",
            not drift,
            f"drift={drift}" if drift else "all activated_drivers subset of affected_drivers",
        )
    )
    return checks


def mechanical_checks(result: dict, oracle: Oracle, answered_qids: set[str]) -> list[Check]:
    """Run all deterministic checks for one live result. Returns the full list."""
    return _decision_checks(result, oracle) + _consistency_checks(result) + _citation_checks(result, answered_qids)
