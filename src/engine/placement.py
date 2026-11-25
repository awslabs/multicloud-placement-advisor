"""In-band placement shared by the analysis stages that score inside a tier band.

The model states where the facts sit against the tier's row (low / middle / high) before it gives a
number; code then keeps the number inside that part of the band. This turns "place it higher the
stronger the facts" into a checkable statement. Entry points: ``placement_range`` and ``place``.
"""

from __future__ import annotations

PLACEMENTS = ("low", "middle", "high")


def placement_range(band: dict[str, int], placement: str) -> tuple[int, int]:
    """Return the part of ``band`` a placement allows, as (low, high) inclusive.

    The band is split into overlapping thirds: with k = (width - 1) // 3, low = [min, min + k],
    high = [max - k, max], middle = the values strictly inside the band's ends (at least one in from
    each end); a band under 3 wide pins low/high to its ends and lets middle be either.
    Large 7-10 -> low 7-8, middle 8-9, high 9-10; Medium 4-6 -> 4 / 5 / 6.
    """
    lo, hi = band["min"], band["max"]
    if hi - lo < 2:
        return (lo, lo) if placement == "low" else (hi, hi) if placement == "high" else (lo, hi)
    k = (hi - lo) // 3
    if placement == "low":
        return lo, lo + k
    if placement == "high":
        return hi - k, hi
    inner = max(k, 1)
    return lo + inner, hi - inner


def place(score: int, band: dict[str, int], placement: str) -> tuple[int, bool]:
    """Keep a score inside the band and, when a valid placement is given, inside its part of the band.

    Returns (score, moved): moved is True when the score had to change.
    """
    lo, hi = placement_range(band, placement) if placement in PLACEMENTS else (band["min"], band["max"])
    kept = min(max(int(score), lo), hi)
    return kept, kept != int(score)
