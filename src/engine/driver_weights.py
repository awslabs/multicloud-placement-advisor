"""Driver/factor weights, read from one place: ``drivers[].factorWeights`` in drivers.json.

Each driver's ``factorWeights`` maps a factor id to ``{"weight": number, "rationale": text}``; its keys are the
factors that feed the driver (validated by ``app/backend/app/config_validation.py``, class ``Driver``).
"""

from collections.abc import Mapping
from typing import Any


def factor_weights(driver: Mapping[str, Any]) -> dict[str, float]:
    """Return the weight of each factor that feeds ``driver``, by factor id.

    Args:
        driver: One entry of drivers.json ``drivers``.

    Returns:
        {factor_id: weight}.
    """
    return {factor_id: float(entry["weight"]) for factor_id, entry in (driver.get("factorWeights") or {}).items()}
