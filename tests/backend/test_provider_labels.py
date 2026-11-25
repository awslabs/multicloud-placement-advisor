"""workload_context.provider_labels: the name of every provider selected on Workload Context (display only).

There is one name for each target and the current provider, and no other; names are 1-80 characters. Labels
never change the analysis.
"""

import pytest
from pydantic import ValidationError

from app.models.requests import WorkloadInfoRequest

LABELS = {"aws": "AWS", "my-cloud": "My Cloud", "oracle-cloud": "Oracle Cloud"}


def _workload(**overrides):
    base = {
        "name": "w",
        "description": "d",
        "current_provider": "oracle-cloud",
        "target_platforms": ["aws", "my-cloud"],
        "provider_labels": dict(LABELS),
    }
    return WorkloadInfoRequest(**{**base, **overrides})


def test_a_name_for_every_selected_provider_is_kept():
    assert _workload().provider_labels == LABELS


def test_labels_are_required():
    with pytest.raises(ValidationError, match="provider_labels"):
        WorkloadInfoRequest(name="w", description="d", current_provider="aws", target_platforms=["aws", "gcp"])


def test_a_selected_provider_without_a_name_is_rejected():
    with pytest.raises(ValidationError, match="no name for: oracle-cloud"):
        _workload(provider_labels={"aws": "AWS", "my-cloud": "My Cloud"})


def test_label_for_a_provider_not_in_the_workload_is_rejected():
    with pytest.raises(ValidationError, match="not in this workload: gcp"):
        _workload(provider_labels={**LABELS, "gcp": "Google"})


@pytest.mark.parametrize("label", ["", "   ", "x" * 81])
def test_label_length_is_bounded(label):
    with pytest.raises(ValidationError, match="1 to 80 characters"):
        _workload(provider_labels={**LABELS, "oracle-cloud": label})
