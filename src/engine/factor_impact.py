"""Question -> factor impact: the authored direction of each answer, and the tier of a magnitude.

A question's ``affectedFactors`` (questions.json) records, per linked factor, what each
answer does to that factor's score:

    "affectedFactors": {"F002": {"yes": {"impact": "decrease", "rationale": "..."},
                                 "no":  {"impact": "increase", "rationale": "..."}}}

The authored config supplies only the direction (increase / decrease / neutral). The magnitude always
comes from the analysis (AI tier, ROC, the tier maximum) or the user in Review & Adjust; there is no
authored number to fall back on.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

IMPACT_SIGNS: dict[str, int] = {"increase": 1, "decrease": -1, "neutral": 0}
TIER_ORDER = ("Small", "Medium", "Large")


def linked_factor_ids(question: Mapping[str, Any]) -> list[str]:
    """Return the factor ids a question is linked to (whatever each answer does)."""
    return list((question.get("affectedFactors") or {}).keys())


def answer_signs(question: Mapping[str, Any], answer_key: str) -> dict[str, int]:
    """Return {factor_id: +1 | -1} for the answer ("yes" / "no"); neutral links are omitted.

    Raises ValueError on an impact word other than increase / decrease / neutral, so a malformed
    config fails loudly instead of being read as neutral.
    """
    signs: dict[str, int] = {}
    for factor_id, entry in (question.get("affectedFactors") or {}).items():
        word = ((entry or {}).get(answer_key) or {}).get("impact", "neutral")
        if word not in IMPACT_SIGNS:
            raise ValueError(f"{question.get('id')}/{factor_id}.{answer_key}: unknown impact {word!r}")
        if IMPACT_SIGNS[word]:
            signs[factor_id] = IMPACT_SIGNS[word]
    return signs


def neutral_factor_ids(question: Mapping[str, Any], answer_key: str) -> list[str]:
    """Return the linked factor ids whose impact for the answer ("yes" / "no") is neutral.

    These are the links ``answer_signs`` omits: the question is configured for the factor, but this
    answer leaves its score unchanged. Raises ValueError on an unknown impact word, as answer_signs does.
    """
    signs = answer_signs(question, answer_key)
    return [factor_id for factor_id in linked_factor_ids(question) if factor_id not in signs]


def tier_for(magnitude: float, tier_bands: Mapping[str, Mapping[str, float]]) -> str:
    """Return the tier (Small / Medium / Large) whose band contains ``abs(magnitude)``.

    ``tier_bands`` is the factor's ``tierBands`` (validated contiguous from 1). Raises ValueError when
    the magnitude lies outside every band, rather than guessing a tier.
    """
    size = abs(magnitude)
    for tier in TIER_ORDER:
        band = tier_bands.get(tier) or {}
        if band.get("min", 0) <= size <= band.get("max", -1):
            return tier
    raise ValueError(f"magnitude {magnitude} is outside the tier bands {dict(tier_bands)}")
