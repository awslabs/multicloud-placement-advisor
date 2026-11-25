"""Rank Order Centroid (ROC) magnitude for a factor contribution the AI did not size.

This sizes a "Yes" that was not validated (source ``roc_unvalidated``, see calculator.py): the
magnitude comes from the factor's knowledge file examples rather than an AI tier. A "No" that
moves a factor does not use this module; it is credited with the factor's configured tier maximum
(source ``tier_max_no``). ``ROC_WEIGHTS`` and ``tier_midpoints_from_bands`` are also used by
unvalidated.py for questions. The method:

1. Count the knowledge file's Example Responses per tier (Large / Medium / Small).
   Organisational examples, added under the same tier headings, are counted too.
2. Rank the tiers by example count (most examples = rank 1 = most likely).
3. Apply Rank-Order-Centroid weights to the ranked tiers and the tier midpoints, taken from the
   factor's tierBands ((min + max) / 2).
4. Round half to even; clamp to [0, 10].

This runs at analysis time against the knowledge markdown in use, so an organisation
editing its examples changes the derived magnitude; nothing is precomputed.

The result is an unsigned magnitude; the caller applies the authored sign of the answer's direction.
"""

from __future__ import annotations

from src.engine.factor_criteria import example_bullets

_TIERS = ("Large", "Medium", "Small")


def tier_midpoints_from_bands(tier_bands: dict[str, dict[str, float]]) -> dict[str, float]:
    """Return each tier's midpoint, the centre of its band in the factor's ``tierBands``: ``(min + max) / 2``.

    ``tierBands`` is the one source for a tier's number, so changing a band moves the ROC magnitude with it.
    """
    return {tier: (tier_bands[tier]["min"] + tier_bands[tier]["max"]) / 2.0 for tier in _TIERS}


# Rank-Order-Centroid weights for 3 ranked items (Barron & Barrett, 1996):
#   w1 = (1 + 1/2 + 1/3)/3 = 0.6111
#   w2 = (1/2 + 1/3)/3     = 0.2778
#   w3 = (1/3)/3           = 0.1111
ROC_WEIGHTS: list[float] = [
    (1 + 1 / 2 + 1 / 3) / 3,
    (1 / 2 + 1 / 3) / 3,
    (1 / 3) / 3,
]


def count_example_tiers(knowledge_markdown: str) -> dict[str, int]:
    """Count the example bullets under each tier heading.

    Counts the Example Responses and the organisational examples under the same Large / Medium / Small headings of
    the Organisational Knowledge section (``factor_criteria.example_bullets``, the same examples the AI links on).
    The section's editing template, an HTML comment, is never counted.
    """
    bullets = example_bullets(knowledge_markdown)
    return {t: len(bullets.get(t, [])) for t in _TIERS}


def roc_magnitude_from_counts(
    counts: dict[str, int],
    tier_bands: dict[str, dict[str, float]],
) -> float | None:
    """Compute the ROC magnitude from a per-tier example count.

    Tier midpoints are derived from ``tier_bands``. Ties in count are broken by the stronger tier first. Returns the unrounded
    value, or None when there are no examples at all.
    """
    total = sum(counts.get(t, 0) for t in _TIERS)
    if total == 0:
        return None

    midpoints = tier_midpoints_from_bands(tier_bands)
    # Rank tiers by count, descending (most examples first). Ties are broken by the
    # stronger tier first (Large > Medium > Small), so the order is deterministic.
    tier_strength = {"Large": 3, "Medium": 2, "Small": 1}
    ranked = sorted(
        _TIERS,
        key=lambda t: (counts.get(t, 0), tier_strength[t]),
        reverse=True,
    )
    value = sum(ROC_WEIGHTS[i] * midpoints[tier] for i, tier in enumerate(ranked))
    return value


def _round_half_even(x: float) -> int:
    """Round half to even (banker's rounding), returning an int.

    Half-to-even is IEEE 754's default rounding mode and Python's built-in ``round``
    behaviour. ROC magnitudes are summed into factor scores, so a rule that always
    rounds a half up would inflate the total; half-to-even has no such bias.

    The ROC weights are repeating fractions ((1+1/2+1/3)/3 etc.), so a sum that is
    mathematically exactly N.5 can arrive as N.4999999999 in floating point; the value
    is rounded to 9 decimal places first so a true half is recognised.
    """
    return int(round(round(x, 9)))


def roc_magnitude(
    knowledge_markdown: str,
    tier_bands: dict[str, dict[str, float]],
) -> int | None:
    """Turn knowledge markdown into the integer ROC magnitude for an unvalidated "yes".

    Tier midpoints come from ``tier_bands``. Returns an unsigned integer
    magnitude in [0, 10], or None when the knowledge file has no tier-tagged examples
    to count (the calculator then fails the analysis with ``roc_unavailable``).
    """
    counts = count_example_tiers(knowledge_markdown)
    raw = roc_magnitude_from_counts(counts, tier_bands)
    if raw is None:
        return None
    return max(0, min(10, _round_half_even(raw)))


def roc_magnitude_breakdown(
    knowledge_markdown: str,
    tier_bands: dict[str, dict[str, float]],
) -> dict[str, object] | None:
    """Return the full ROC working for an unvalidated-"yes" magnitude, for UI explanation.

    Tier midpoints are derived from ``tier_bands``; the returned ``midpoints`` are the
    ones actually used. ``raw`` is summed from the rounded terms. Shape:
      {
        "counts": {"Large": n, "Medium": n, "Small": n},
        "ranked": ["Medium", "Large", "Small"],        # by example count, ties by strength
        "weights": [0.6111, 0.2778, 0.1111],            # ROC weights applied in ranked order
        "midpoints": {"Large": 8, "Medium": 5, "Small": 2},
        "terms": [{"tier": "Medium", "weight": 0.6111, "midpoint": 5, "product": 3.056}, ...],
        "raw": 5.5,
        "result": 6,
        "equation": "0.611x5 + 0.278x8 + 0.111x2 = 5.50 -> 6",
      }
    Returns None when there are no tier-tagged examples.
    """
    counts = count_example_tiers(knowledge_markdown)
    total = sum(counts.get(t, 0) for t in _TIERS)
    if total == 0:
        return None
    midpoints = tier_midpoints_from_bands(tier_bands)
    tier_strength = {"Large": 3, "Medium": 2, "Small": 1}
    ranked = sorted(_TIERS, key=lambda t: (counts.get(t, 0), tier_strength[t]), reverse=True)
    terms = []
    for i, tier in enumerate(ranked):
        w = ROC_WEIGHTS[i]
        mp = midpoints[tier]
        terms.append({"tier": tier, "weight": round(w, 4), "midpoint": mp, "product": round(w * mp, 3)})
    raw = sum(t["product"] for t in terms)
    result = max(0, min(10, _round_half_even(raw)))
    equation = " + ".join(f"{t['weight']:.3f}x{t['midpoint']:g}" for t in terms) + f" = {raw:.2f} -> {result}"
    return {
        "counts": counts,
        "ranked": ranked,
        "weights": [round(w, 4) for w in ROC_WEIGHTS[:3]],
        "midpoints": dict(midpoints),
        "terms": terms,
        "raw": round(raw, 3),
        "result": result,
        "equation": equation,
    }
