"""Provider display names.

A provider is named by the name selected or typed for it on Workload Context, saved with the workload as
``provider_labels`` (required, one for every selected provider: app/backend/app/models/requests.py). The provider
list in config only fills Workload Context, so it is not read here.
"""

from collections.abc import Mapping


def provider_display_name(provider: str, labels: Mapping[str, str] | None = None) -> str:
    """Return the workload's name for ``provider``.

    Falls back to the provider id when the caller passes no names (engine calls made directly, outside a request).
    """
    label = (labels or {}).get(provider)
    return label.strip() if label and label.strip() else provider
