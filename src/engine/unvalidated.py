"""Unvalidated answers: whether an answer completed Pass 1, and its ROC tier and score when it did not.

When Pass 1 did not validate an answer (the user chose "Continue without validation", or the answer
had nothing to validate), no AI stage sizes it. Its magnitude is the Rank Order Centroid (ROC) of
the authored tier examples. ROC does not read the answer, so every unvalidated answer to a question
gets the same tier and score; the user can change it in Review & Adjust.

- Gravity links and requirement links use the question's ROC (``question_roc``, called from
  gravity_extractor and ai_requirement_analyzer): the authored constraints under each
  "### <Tier> Constraints" heading of the question knowledge file (one constraint per "**Synopsis**"),
  ranked by count, weighted onto the target bands' midpoints (the gravity bands, or each requirement's
  own ``tierBands``).
- Factor contributions use the factor's ROC over its example bullets (src/engine/factor_no_magnitude.py,
  applied in calculator.calculate_factor_assessments).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from src.engine.factor_no_magnitude import ROC_WEIGHTS, _round_half_even, tier_midpoints_from_bands

TIERS = ("Large", "Medium", "Small")
_STRENGTH = {"Large": 3, "Medium": 2, "Small": 1}

UNVALIDATED_RATIONALE = (
    "Not validated: the answer did not complete validation, so the tier and score were "
    "calculated by ROC from the authored tier examples"
)


def _field(response: Any, name: str) -> Any:
    return getattr(response, name, None) if not isinstance(response, dict) else response.get(name)


def is_validated(response: Any) -> bool:
    """Return True when Pass 1 resolved the answer's tier (Small, Medium or Large)."""
    return _field(response, "severity_tier") in TIERS


def provider_tier(response: Any, provider: str, single_provider: bool) -> str | None:
    """Return the tier Pass 1 resolved for ``provider`` in this answer, or None when it did not validate it.

    A per-provider Pass 1 entry counts unless it is marked not sufficient. When ``single_provider`` is
    True, the answer's own severity tier also counts as the provider's tier.
    """
    for item in _field(response, "provider_tiers") or []:
        entry = item if isinstance(item, dict) else getattr(item, "__dict__", {})
        if (
            entry.get("provider") == provider
            and entry.get("severity_tier") in TIERS
            and entry.get("is_sufficient", True) is not False
        ):
            return entry["severity_tier"]
    tier = _field(response, "severity_tier")
    return tier if single_provider and tier in TIERS else None


def count_constraint_tiers(markdown: str) -> dict[str, int]:
    """Count the authored constraints per tier in a question knowledge file.

    Every "### <Tier> Constraints" section counts (External and Organisational Knowledge alike), one
    constraint per "**Synopsis**" line.
    """
    counts = {t: 0 for t in TIERS}
    for tier in TIERS:
        for match in re.finditer(
            r"^###\s+" + tier + r"\s+Constraints\b(.*?)(?=^###\s|^##\s|\Z)",
            markdown or "",
            flags=re.MULTILINE | re.DOTALL,
        ):
            counts[tier] += len(re.findall(r"^\*\*Synopsis\*\*", match.group(1), flags=re.MULTILINE))
    return counts


@dataclass(frozen=True)
class RocResult:
    """An unvalidated answer's ROC score on one set of bands, with its working."""

    score: int
    tier: str
    equation: str

    @property
    def rationale(self) -> str:
        """Return the text shown with the value: why it is ROC, and the working."""
        return f"{UNVALIDATED_RATIONALE} ({self.equation})."


def roc_on_bands(counts: dict[str, int], bands: dict[str, dict[str, int]]) -> RocResult | None:
    """Compute the ROC over tier counts onto ``bands``.

    The ROC weights go by rank (most examples first; ties to the stronger tier), times each tier's band
    midpoint; the sum is rounded half-even and kept inside the bands. The tier is the band that holds
    the score (the nearest band when it falls in a gap). Returns None without any examples.
    """
    if sum(counts.get(t, 0) for t in TIERS) == 0:
        return None
    midpoints = tier_midpoints_from_bands(bands)
    ranked = sorted(TIERS, key=lambda t: (counts.get(t, 0), _STRENGTH[t]), reverse=True)
    raw = sum(ROC_WEIGHTS[i] * midpoints[tier] for i, tier in enumerate(ranked))
    lows = [b["min"] for b in bands.values()]
    highs = [b["max"] for b in bands.values()]
    score = int(min(max(_round_half_even(raw), min(lows)), max(highs)))
    inside = [t for t, b in bands.items() if b["min"] <= score <= b["max"]]
    tier = (
        inside[0]
        if inside
        else min(bands, key=lambda t: min(abs(score - bands[t]["min"]), abs(score - bands[t]["max"])))
    )
    equation = (
        " + ".join(f"{ROC_WEIGHTS[i]:.3f}x{midpoints[t]:g}" for i, t in enumerate(ranked))
        + f" = {raw:.2f} -> {score} ({tier})"
    )
    return RocResult(score, tier, equation)


def question_roc(markdown: str, bands: dict[str, dict[str, int]]) -> RocResult | None:
    """Return an unvalidated answer's tier and score for a question, on ``bands``."""
    return roc_on_bands(count_constraint_tiers(markdown), bands)
