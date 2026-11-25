"""Tests for the administrators' overrides on the deployed configuration (app/config_overrides.py).

What is tested:
    - diff: an unchanged configuration has no overrides; a changed value, an added or removed key, an added or
      removed id item and a reordered id list each give the expected override
    - apply: diff then apply gives back the target, on the real deployed configuration too; a changed value
      follows a new base everywhere it was not overridden; an override whose path is gone, or that breaks a rule,
      is left out as orphaned; changes valid only together stay together when another one is left out

How: small hand-built documents with a stand-in validate; the deployed data/ files for the round trip.
"""

import copy
import json
from pathlib import Path

import pytest

from app import config_overrides
from app.config_loader import CONFIG_FILES
from app.config_validation import validate_config_bundle

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def _accept(_configs):
    """A validate that accepts everything."""


def _weights_sum_to_ten(configs):
    """A validate requiring the item weights in doc.json to sum to 10."""
    if sum(item["w"] for item in configs["doc.json"]["items"]) != 10:
        raise ValueError("weights must sum to 10")


BASE = {
    "doc.json": {
        "title": "T",
        "items": [{"id": "a", "w": 5}, {"id": "b", "w": 5}],
        "tags": ["x", "y"],
    }
}


def _changed(**edits):
    target = copy.deepcopy(BASE)
    for key, value in edits.items():
        target["doc.json"][key] = value
    return target


def test_an_unchanged_configuration_has_no_overrides():
    assert config_overrides.diff(BASE, copy.deepcopy(BASE)) == []


def test_a_changed_value_in_an_id_item_is_one_set():
    target = _changed(items=[{"id": "a", "w": 4}, {"id": "b", "w": 5}])
    assert config_overrides.diff(BASE, target) == [
        {"document": "doc.json", "path": ["items", {"id": "a"}, "w"], "op": "set", "value": 4, "base": 5}
    ]


def test_a_list_without_ids_is_one_value():
    [override] = config_overrides.diff(BASE, _changed(tags=["x"]))
    assert (override["path"], override["op"], override["value"]) == (["tags"], "set", ["x"])


def test_added_and_removed_keys_and_items():
    target = _changed(items=[{"id": "a", "w": 5}, {"id": "c", "w": 5}])
    target["doc.json"]["extra"] = 1
    del target["doc.json"]["title"]
    overrides = config_overrides.diff(BASE, target)
    assert {"document": "doc.json", "path": ["extra"], "op": "set", "value": 1, "base": None} in overrides
    assert {"document": "doc.json", "path": ["title"], "op": "remove", "base": "T"} in overrides
    assert {"document": "doc.json", "path": ["items"], "op": "add", "value": {"id": "c", "w": 5}, "after": "a"} in (
        overrides
    )
    assert {"document": "doc.json", "path": ["items", {"id": "b"}], "op": "remove", "base": {"id": "b", "w": 5}} in (
        overrides
    )


def test_a_reordered_id_list_replaces_the_whole_list():
    target = _changed(items=[{"id": "b", "w": 5}, {"id": "a", "w": 5}])
    [override] = config_overrides.diff(BASE, target)
    assert (override["path"], override["op"]) == (["items"], "set")


@pytest.mark.parametrize(
    "target",
    [
        _changed(items=[{"id": "a", "w": 4}, {"id": "b", "w": 6}]),
        _changed(items=[{"id": "z", "w": 1}, {"id": "a", "w": 5}, {"id": "b", "w": 4}]),
        _changed(items=[{"id": "b", "w": 10}]),
        _changed(tags=[], title="New"),
    ],
)
def test_diff_then_apply_gives_back_the_target(target):
    configs, applied, orphaned = config_overrides.apply(BASE, config_overrides.diff(BASE, target), _accept)
    assert configs == target
    assert orphaned == []
    assert len(applied) == len(config_overrides.diff(BASE, target))


def test_the_round_trip_holds_on_the_deployed_configuration():
    base = {name: json.loads((DATA_DIR / name).read_text()) for name in CONFIG_FILES}
    target = copy.deepcopy(base)
    target["drivers.json"]["drivers"][0]["description"] = "changed"
    target["synergies.json"]["synergies"][0]["bonus"] = 21.5
    target["model_config.json"]["gravity"]["tier_bands"]["Large"]["max"] = 9
    overrides = config_overrides.diff(base, target)
    assert len(overrides) == 3
    configs, applied, orphaned = config_overrides.apply(base, overrides, validate_config_bundle)
    assert configs == target
    assert (len(applied), orphaned) == (3, [])


def test_a_new_base_shows_through_where_nothing_was_overridden():
    overrides = config_overrides.diff(BASE, _changed(title="Admin title"))
    new_base = _changed(items=[{"id": "a", "w": 7}, {"id": "b", "w": 3}], title="Deployed title")
    configs, _, orphaned = config_overrides.apply(new_base, overrides, _accept)
    assert configs["doc.json"]["title"] == "Admin title"
    assert configs["doc.json"]["items"] == [{"id": "a", "w": 7}, {"id": "b", "w": 3}]
    assert orphaned == []


def test_an_override_whose_path_is_gone_is_orphaned():
    overrides = config_overrides.diff(BASE, _changed(items=[{"id": "a", "w": 4}, {"id": "b", "w": 5}]))
    new_base = _changed(items=[{"id": "b", "w": 5}])
    configs, applied, orphaned = config_overrides.apply(new_base, overrides, _accept)
    assert configs == new_base
    assert (applied, orphaned) == ([], overrides)


def test_an_override_that_breaks_a_rule_is_orphaned_and_the_rest_apply():
    overrides = [
        {"document": "doc.json", "path": ["title"], "op": "set", "value": "Admin", "base": "T"},
        {"document": "doc.json", "path": ["items", {"id": "a"}, "w"], "op": "set", "value": 9, "base": 5},
    ]
    configs, applied, orphaned = config_overrides.apply(BASE, overrides, _weights_sum_to_ten)
    assert configs["doc.json"]["title"] == "Admin"
    assert configs["doc.json"]["items"][0]["w"] == 5
    assert (applied, orphaned) == ([overrides[0]], [overrides[1]])


def test_changes_valid_only_together_stay_together():
    """Two weights that must sum to 10 are each invalid alone; leaving out the bad third keeps them both."""
    pair = config_overrides.diff(BASE, _changed(items=[{"id": "a", "w": 3}, {"id": "b", "w": 7}]))
    bad = {"document": "doc.json", "path": ["items"], "op": "add", "value": {"id": "c", "w": 1}, "after": "b"}
    configs, applied, orphaned = config_overrides.apply(BASE, [*pair, bad], _weights_sum_to_ten)
    assert configs["doc.json"]["items"] == [{"id": "a", "w": 3}, {"id": "b", "w": 7}]
    assert (applied, orphaned) == (pair, [bad])


def test_an_override_for_a_document_that_is_gone_is_orphaned():
    override = {"document": "gone.json", "path": ["x"], "op": "set", "value": 1, "base": 0}
    _, applied, orphaned = config_overrides.apply(BASE, [override], _accept)
    assert (applied, orphaned) == ([], [override])
