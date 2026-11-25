"""Workload Readiness bands, read from the model configuration in use (``model_config.json`` ``readiness``).

The band thresholds and names and the colour status per band live only in the model
configuration (validated by ``app/backend/app/config_validation.py``). The engine's interpretation,
the API response (:func:`readiness_summary`), the UI and the eval all read them from there, so no
copy can drift.

A score belongs to the first band whose ``min`` it reaches; bands are listed from the highest
``min`` down to 0. The score is rounded to the one decimal the UI shows (:func:`shown`) before any
band is chosen, so the number a user sees and its band always agree
(a raw 59.96 shows as 60.0 and is Good, not Moderate).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

SCORE_DECIMALS = 1  # the readiness score is shown and banded at this precision


def shown(score: float) -> float:
    """Return the readiness score as the UI shows it (rounded to SCORE_DECIMALS)."""
    return round(float(score), SCORE_DECIMALS)


def readiness_config(model_config: Mapping[str, Any]) -> dict[str, Any]:
    """Return the ``readiness`` section of the model configuration in use.

    Args:
        model_config: the analysis's model configuration (``model_config.json``); a valid one always has the
            section (``app/backend/app/config_validation.py`` requires it).

    Raises:
        ValueError: when the configuration has no readiness bands.

    Returns:
        ``{"bands": [{"min", "category", "status"}, ...]}``.
    """
    section = model_config.get("readiness")
    if not isinstance(section, dict) or not section.get("bands"):
        raise ValueError("model_config.json has no readiness bands (readiness.bands)")
    return section


def bands(model_config: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Return every band, highest first, with only its public fields."""
    return [
        {key: band[key] for key in ("min", "category", "status")} for band in readiness_config(model_config)["bands"]
    ]


def band_for(score: float, model_config: Mapping[str, Any]) -> dict[str, Any]:
    """Return the band a readiness score falls in (the first whose ``min`` its shown value reaches)."""
    score = shown(score)
    for band in bands(model_config):
        if score >= band["min"]:
            return band
    return bands(model_config)[-1]  # below every min (negative score): the lowest band


def interpretation(band: dict[str, Any]) -> str:
    """Return the text shown under the score: the band's name."""
    return str(band["category"])


def readiness_summary(score: float, model_config: Mapping[str, Any]) -> dict[str, Any]:
    """Return what the API sends so the UI never needs a threshold: this score's band and every band."""
    return {"band": band_for(score, model_config), "bands": bands(model_config)}
