"""Tests for the eval run-folder naming convention (tests/ai/shared/run_id.py).

What is tested: ids are ``<YYYYMMDD-HHMMSS>-<scope>-n<N>[-<tag>]``; scope, N and tag are checked
when the id is built and when a driver-supplied id is read; a direct pytest run (no id) gets an
``adhoc`` id; the CLI prints the id or exits 2 with the reason.
Offline: no AWS, no files written.
"""

import datetime

import pytest

from tests.ai.shared import run_id as rid

NOW = datetime.datetime(2026, 10, 26, 13, 5, 9)


def test_id_carries_timestamp_scope_n_and_optional_tag():
    assert rid.make_run_id("full", 5, now=NOW) == "20261026-130509-full-n5"
    assert rid.make_run_id("subset", 1, "wcq-smoke", now=NOW) == "20261026-130509-subset-n1-wcq-smoke"


@pytest.mark.parametrize(
    "scope,n,tag",
    [
        ("2pass", 5, None),  # modes are not scopes
        ("full", 0, None),
        ("full", True, None),
        ("full", 5, "Bad Tag"),
        ("full", 5, "under_score"),
        ("full", 5, "-leading"),
        ("full", 5, "x" * 31),
    ],
)
def test_inputs_that_break_the_convention_are_rejected(scope, n, tag):
    with pytest.raises(ValueError):
        rid.make_run_id(scope, n, tag, now=NOW)


@pytest.mark.parametrize(
    "good", ["20261026-130509-full-n5", "20261026-130509-subset-n3-blind-judges", "20261026-130509-adhoc-n1"]
)
def test_conforming_ids_are_accepted(good):
    assert rid.check_run_id(good) == good


@pytest.mark.parametrize(
    "bad",
    [
        "20261026-130509-t4-2pass",
        "20261026-102056-blind-functional-n3",
        "adhoc",
        "20261026-130509-full-n5-" + "x" * 31,
        "",
    ],
)
def test_non_conforming_ids_are_rejected(bad):
    with pytest.raises(ValueError):
        rid.check_run_id(bad)


def test_no_driver_id_means_an_adhoc_id():
    assert "-adhoc-n3" in rid.resolve_run_id(None, 3)
    assert "-adhoc-n3" in rid.resolve_run_id("  ", 3)
    assert rid.resolve_run_id("20261026-130509-full-n5", 3) == "20261026-130509-full-n5"
    with pytest.raises(ValueError):
        rid.resolve_run_id("20261026-130509-r5-c", 3)


def test_cli_prints_the_id_or_exits_2(capsys):
    assert rid.main(["full", "5"]) == 0 and capsys.readouterr().out.strip().endswith("-full-n5")
    assert rid.main(["full", "5", ""]) == 0 and capsys.readouterr().out.strip().endswith("-full-n5")
    assert rid.main(["full", "x"]) == 2
    assert rid.main(["mode", "5"]) == 2
    assert rid.main(["full"]) == 2
