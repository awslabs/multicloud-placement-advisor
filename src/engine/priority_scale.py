"""The driver priority scale, read from drivers.json ``drivers[].priorityRange`` (one range for every driver).

A driver's weight in the overall readiness is (priority ÷ the scale's max) ^ priority_exponent
(``calculator.calculate_overall_alignment``). Config validation (``app/backend/app/config_validation.py``)
requires min >= 1, max > min and the same range on every driver.
"""

from collections.abc import Iterable, Mapping
from typing import Any


def priority_range(drivers: Iterable[Mapping[str, Any]]) -> tuple[int, int]:
    """Return (min, max) of the configured driver priority scale (the first driver's; every driver has the same).

    Raises:
        ValueError: when no driver sets a priorityRange (config validation requires one on every driver).
    """
    for driver in drivers or ():
        rng = driver.get("priorityRange") or {}
        low, high = rng.get("min"), rng.get("max")
        if isinstance(low, int) and isinstance(high, int):
            return low, high
    raise ValueError("drivers.json has no priorityRange")


def priority_max(drivers: Iterable[Mapping[str, Any]]) -> int:
    """Return the top of the configured priority scale (the divisor in a driver's readiness weight)."""
    return priority_range(drivers)[1]
