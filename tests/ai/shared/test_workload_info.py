"""The eval harness sends workload_info as the Assessment page does: a name for every selected provider."""

import json

import pytest

from tests.ai.shared.workload_info import workload_info_json


def test_names_every_selected_provider_from_the_shipped_list():
    info = json.loads(workload_info_json("on-premises", ["aws", "gcp"]))
    assert info == {
        "currentProvider": "on-premises",
        "targetPlatforms": ["aws", "gcp"],
        "providerLabels": {"aws": "AWS", "gcp": "GCP", "on-premises": "On-Premises"},
    }


def test_uses_the_scenario_names_when_given_and_never_makes_one_up():
    info = json.loads(workload_info_json("aws", ["aws", "acme"], {"aws": "AWS", "acme": "Acme Cloud"}))
    assert info["providerLabels"] == {"aws": "AWS", "acme": "Acme Cloud"}
    with pytest.raises(KeyError, match="acme"):
        workload_info_json("aws", ["aws", "acme"])
