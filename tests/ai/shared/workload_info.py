"""The workload_info JSON the answer-check services expect, as the Assessment page sends it.

The app requires a name for every selected provider (providerLabels). An eval scenario that carries its own names
(a scenario file's workload_context.provider_labels) passes them; one that names only ids (a questioning staircase)
gets the names in data/providers.json, the names the Workload Context page would have saved. An id with no name
there raises KeyError rather than getting a made-up name.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from pathlib import Path

_PROVIDERS = Path(__file__).resolve().parents[3] / "data" / "providers.json"


def _shipped_names() -> dict[str, str]:
    return {p["id"]: p["name"] for p in json.loads(_PROVIDERS.read_text())["providers"]}


def workload_info_json(
    current_provider: str | None, targets: Iterable[str], labels: Mapping[str, str] | None = None
) -> str:
    """Return the workload_info JSON for validate_answer / generate_followups, naming every selected provider.

    Raises:
        KeyError: a selected provider (a target or the current provider) has no name.
    """
    targets = list(targets)
    selected = targets + ([current_provider] if current_provider and current_provider not in targets else [])
    names = dict(labels) if labels else _shipped_names()
    missing = [p for p in selected if p not in names]
    if missing:
        raise KeyError(f"no provider name for: {', '.join(missing)}")
    return json.dumps(
        {
            "currentProvider": current_provider,
            "targetPlatforms": targets,
            "providerLabels": {p: names[p] for p in selected},
        }
    )
