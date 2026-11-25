"""How solid the highest-gravity provider's lead is, and how gravity is spread.

Two published methods, both read off the gravity links the engine already scored (``analyse_lead``),
plus each provider's share of the total gravity (``gravity_spread``). provider_gravity_summary calls both and
stores the results on ProviderGravitySummary:

* Rank acceptability (Stochastic Multicriteria Acceptability Analysis, SMAA-2, Lahdelma & Salminen
  2001): every AI score is uncertain within the tier band it was validated in, so each score is drawn
  uniformly from that band many times, every provider total is recomputed with the same weights, and
  the share of draws in which each provider has the most gravity is its rank acceptability. Scores a
  user set and scores from the ROC rule are not uncertain and stay fixed.
* One-at-a-time sensitivity analysis (leave one answer out): each answer that created gravity is
  removed in turn and the totals recomputed, to find the answers the lead depends on.

The draws are seeded from the workload's name (``draw_seed``), so the same workload always gives the same
result, and the result is stored in the analysis response so a saved report never changes. The gravity scale multiplies every
link equally, so neither result depends on it.
"""

import hashlib
import logging
from dataclasses import dataclass
from typing import Any

import numpy as np

from src.engine.gravity_extractor import gravity_config

logger = logging.getLogger(__name__)

DRAW_COUNT = 5000
# Bytes of the name's SHA-256 the seed is read from: 4 keeps it an exact JavaScript number in the result.
SEED_BYTES = 4
TIE_TOLERANCE = 1e-9
VARIED_SOURCE = "ai_provider_score"


@dataclass(frozen=True)
class GravityLink:
    """One scored (question, provider) link and the gravity it gives each target per score point."""

    question_id: str
    short_label: str
    scored_provider: str
    score: float
    tier: str | None
    source: str
    inverted: bool
    per_point: dict[str, float]  # target provider -> gravity per score point (weights x scale)


def draw_seed(workload_name: str) -> int:
    """Return the seed of a workload's rank-acceptability draws: the first SEED_BYTES of the SHA-256 of its name.

    The name (trimmed) is set once, on Workload Context, so every analysis and recompute of a workload draws the
    same scores, and a change made in Review & Adjust moves the lead only by its own effect.
    """
    digest = hashlib.sha256(workload_name.strip().encode("utf-8")).digest()
    return int.from_bytes(digest[:SEED_BYTES], "big")


def firm_lead_threshold(model_config: dict[str, Any] | None) -> float:
    """Return the rank acceptability at or above which a lead counts as firm (model_config gravity.firm_lead_threshold)."""
    value = gravity_config(model_config)["firm_lead_threshold"]
    return float(value)


def collect_links(provider_gravity: dict[str, dict[str, Any]], candidates: list[str]) -> list[GravityLink]:
    """Group the per-driver gravity sources back into links keyed by (question, scored provider)."""
    grouped: dict[tuple[str, str], dict[str, Any]] = {}
    for target in candidates:
        for driver in provider_gravity.get(target, {}).get("gravity_by_driver", {}).values():
            for source in driver.get("sources", []):
                score = float(source.get("score") or 0)
                if score <= 0:
                    continue
                key = (source["question_id"], source.get("scored_provider") or target)
                link = grouped.setdefault(key, {"source": source, "per_point": {}})
                link["per_point"][target] = link["per_point"].get(target, 0.0) + source["weighted_gravity"] / score
    return [
        GravityLink(
            question_id=key[0],
            short_label=item["source"].get("short_label", key[0]),
            scored_provider=key[1],
            score=float(item["source"]["score"]),
            tier=item["source"].get("tier"),
            source=item["source"].get("score_source", ""),
            inverted=bool(item["source"].get("inverted")),
            per_point=item["per_point"],
        )
        for key, item in sorted(grouped.items())
    ]


def _totals(links: list[GravityLink], candidates: list[str]) -> dict[str, float]:
    """Return every candidate's gravity total from the links at their scored values."""
    totals = {provider: 0.0 for provider in candidates}
    for link in links:
        for target, per_point in link.per_point.items():
            totals[target] += link.score * per_point
    return totals


def _leaders(totals: dict[str, float]) -> list[str]:
    """Return the providers with the most gravity (more than one on an exact tie); none when nothing has gravity."""
    top = max(totals.values(), default=0.0)
    if top <= 0:
        return []
    return sorted(p for p, v in totals.items() if v >= top - TIE_TOLERANCE)


def _is_varied(link: GravityLink, bands: dict[str, dict[str, int]]) -> bool:
    """Return True for an AI score with a known tier band: it is uncertain within that band and is drawn."""
    return link.source == VARIED_SOURCE and link.tier in bands


def _first_counts(
    links: list[GravityLink], candidates: list[str], bands: dict[str, dict[str, int]], *, seed: int
) -> np.ndarray:
    """Count the draws (fractional on a tie) in which each candidate has the most gravity."""
    index = {provider: i for i, provider in enumerate(candidates)}
    fixed = np.zeros(len(candidates))
    varied = [link for link in links if _is_varied(link, bands)]
    coefficients = np.zeros((len(varied), len(candidates)))
    for link in links:
        if _is_varied(link, bands):
            continue
        for target, per_point in link.per_point.items():
            fixed[index[target]] += link.score * per_point
    for row, link in enumerate(varied):
        for target, per_point in link.per_point.items():
            coefficients[row, index[target]] = per_point
    rng = np.random.default_rng(seed)
    low = np.array([bands[link.tier]["min"] for link in varied], dtype=float)
    high = np.array([bands[link.tier]["max"] for link in varied], dtype=float)
    scores = rng.uniform(low, high, size=(DRAW_COUNT, len(varied)))
    totals = fixed + scores @ coefficients
    on_top = totals >= totals.max(axis=1, keepdims=True) - TIE_TOLERANCE
    on_top &= totals > 0
    shares = on_top / np.maximum(on_top.sum(axis=1, keepdims=True), 1)
    return shares.sum(axis=0)


def _link_row(link: GravityLink, bands: dict[str, dict[str, int]]) -> dict[str, Any]:
    """Return one link as the 'Score ranges' step shows it."""
    varied = _is_varied(link, bands)
    band = bands.get(link.tier or "", {})
    return {
        "question_id": link.question_id,
        "short_label": link.short_label,
        "scored_provider": link.scored_provider,
        "credited_to": sorted(link.per_point),
        "inverted": link.inverted,
        "score": link.score,
        "tier": link.tier,
        "score_source": link.source,
        "varied": varied,
        "range_min": band.get("min") if varied else link.score,
        "range_max": band.get("max") if varied else link.score,
    }


def _leave_one_out(links: list[GravityLink], candidates: list[str], leaders: list[str]) -> list[dict[str, Any]]:
    """Return the totals and leaders with each answer's links removed, one answer at a time."""
    rows = []
    for question_id in sorted({link.question_id for link in links}):
        kept = [link for link in links if link.question_id != question_id]
        totals = _totals(kept, candidates)
        without = _leaders(totals)
        rows.append(
            {
                "question_id": question_id,
                "short_label": next(link.short_label for link in links if link.question_id == question_id),
                "totals": {p: round(v, 1) for p, v in totals.items()},
                "leaders": without,
                "changes_lead": without != leaders,
            }
        )
    return rows


def _expected_shift(links: list[GravityLink], provider: str, bands: dict[str, dict[str, int]]) -> float:
    """Return how far a provider's total moves, on average, across the draws.

    Each varied score is drawn uniformly in its tier, so on average it sits at the tier's midpoint: a
    score below the midpoint has more room to rise than to fall. The shift is the sum, over the
    provider's varied links, of (midpoint - score) x gravity per score point.
    """
    shift = 0.0
    for link in links:
        if provider in link.per_point and _is_varied(link, bands):
            band = bands[link.tier]
            shift += ((band["min"] + band["max"]) / 2 - link.score) * link.per_point[provider]
    return shift


def _tie_reading(
    leaders: list[str], acceptability: list[dict[str, Any]], links: list[GravityLink], bands: dict[str, dict[str, int]]
) -> dict[str, Any] | None:
    """Return what the draws say about providers tied on gravity as scored (None without a tie).

    ``reason`` is "move_together" when the tied providers stay equal in every draw (their gravity comes
    from the same answers, e.g. one concentration-risk answer credited to each, or from scores that do
    not vary), "within_margin" when the top share is no more than the sampling margin above an equal
    share, "lean" when one comes out on top clearly more often (beyond the margin) and its scores have
    the most room to rise within their tiers (``expected_shift``), and "no_cause" when one comes out on
    top beyond the margin but its scores do not have the most room to rise, so nothing in the answers
    explains the difference and it is not read as a lean. ``margin`` is two standard errors of an equal
    share, 2 x sqrt(p(1-p)/draws) with p = 1/tied. A lean is never a lead: the providers are still tied
    on gravity.
    """
    if len(leaders) < 2:
        return None
    shares = {row["provider"]: row["share"] for row in acceptability if row["provider"] in leaders}
    shifts = {p: _expected_shift(links, p, bands) for p in sorted(leaders)}
    equal = 1 / len(leaders)
    margin = 2 * (equal * (1 - equal) / DRAW_COUNT) ** 0.5
    top = max(sorted(shares), key=lambda p: shares[p])
    # A lean needs both: a share clearly above an equal one, and the cause behind it (this provider's
    # scores have the most room to rise in their tiers, computed exactly, not sampled). Either alone is noise.
    has_most_room = all(shifts[top] > shifts[p] + TIE_TOLERANCE for p in shifts if p != top)
    if max(shares.values()) - min(shares.values()) == 0:
        reason = "move_together"
    elif shares[top] - equal <= margin:
        reason = "within_margin"
    elif has_most_room:
        reason = "lean"
    else:
        reason = "no_cause"
    return {
        "reason": reason,
        "lean": top if reason == "lean" else None,
        "margin": margin,
        "equal_share": equal,
        "expected_shift": {p: round(v, 1) for p, v in shifts.items()},
    }


def analyse_lead(
    provider_gravity: dict[str, dict[str, Any]],
    candidates: list[str],
    bands: dict[str, dict[str, int]],
    threshold: float,
    *,
    seed: int,
) -> dict[str, Any]:
    """Compute rank acceptability and leave-one-out for the highest-gravity provider's lead.

    Args:
        provider_gravity: Gravity from extract_comprehensive_gravity.
        candidates: The target platforms.
        bands: Gravity tier bands ({tier: {min, max}}).
        threshold: Rank acceptability (0-1) at or above which the lead is firm.
        seed: The seed of the draws (``draw_seed`` of the workload's name).

    Returns:
        {draws, seed, threshold, leaders, totals, acceptability: [{provider, first_draws, share}],
         leader_share, firm, runner_up, links: [...], leave_one_out: [...], deciding: [question ids],
         tie: {reason, lean, margin, equal_share, expected_shift} or None (see _tie_reading)}.
        ``leaders`` is empty when no provider has gravity and holds more than one on an exact tie.
    """
    links = collect_links(provider_gravity, candidates)
    totals = _totals(links, candidates)
    leaders = _leaders(totals)
    counts = _first_counts(links, candidates, bands, seed=seed) if leaders else np.zeros(len(candidates))
    acceptability = sorted(
        (
            {"provider": p, "first_draws": round(float(counts[i]), 1), "share": float(counts[i]) / DRAW_COUNT}
            for i, p in enumerate(candidates)
        ),
        key=lambda row: (-row["share"], -totals[row["provider"]], row["provider"]),
    )
    # The share of the provider with the most gravity as scored, not of whichever provider wins the
    # most draws (that can be another provider when the leader's scores have more room to fall).
    leader_share = (
        next(row["share"] for row in acceptability if row["provider"] == leaders[0]) if len(leaders) == 1 else None
    )
    loo = _leave_one_out(links, candidates, leaders) if leaders else []
    ranked = sorted(candidates, key=lambda p: (-totals[p], p))
    result = {
        "draws": DRAW_COUNT,
        "seed": seed,
        "threshold": threshold,
        "leaders": leaders,
        "totals": {p: round(v, 1) for p, v in totals.items()},
        "acceptability": acceptability,
        "leader_share": leader_share,
        "firm": leader_share is not None and leader_share >= threshold,
        "runner_up": ranked[1] if len(leaders) == 1 and len(ranked) > 1 else None,
        "links": [_link_row(link, bands) for link in links],
        "leave_one_out": loo,
        "deciding": [row["question_id"] for row in loo if row["changes_lead"]],
        "tie": _tie_reading(leaders, acceptability, links, bands),
    }
    logger.info(
        "lead_robustness leaders=%s leader_share=%s firm=%s varied_links=%d deciding=%d",
        leaders,
        leader_share,
        result["firm"],
        sum(row["varied"] for row in result["links"]),
        len(result["deciding"]),
    )
    return result


def gravity_spread(provider_gravity: dict[str, dict[str, Any]], candidates: list[str]) -> dict[str, Any]:
    """Return each candidate's share of the total gravity against an equal share.

    Returns:
        {total, equal_share (percent), shares: [{provider, gravity, share (percent), difference (points)}]},
        largest share first. Shares are 0 when no provider has gravity.
    """
    gravity = {p: float(provider_gravity.get(p, {}).get("total_gravity", 0.0)) for p in candidates}
    total = sum(gravity.values())
    equal = 100.0 / len(candidates) if candidates else 0.0
    shares = [
        {"provider": p, "gravity": round(v, 1), "share": round(v / total * 100, 1) if total > 0 else 0.0}
        for p, v in sorted(gravity.items(), key=lambda item: (-item[1], item[0]))
    ]
    for row in shares:
        row["difference"] = round(row["share"] - equal, 1) if total > 0 else 0.0
    return {"total": round(total, 1), "equal_share": round(equal, 1), "shares": shares}
