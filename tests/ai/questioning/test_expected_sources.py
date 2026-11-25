"""Offline guard: each insufficient rung's expected_sources is a valid tag the knowledge file supports.

Runs in the default suite (not live_eval) and makes no Bedrock call. For every insufficient
rung in every staircase it checks that:
  - every expected source is one of the four knowledge_source tags the gate may return;
  - organisational is listed only when the knowledge file has organisational knowledge, and
    external only when the file defines at least one external finding id.

Which tag a rung expects is a prediction of Pass 2's matching (rules 2.2-2.11 and 2.42-2.47
in app/backend/app/services/validation_service.py): the source of the knowledge items whose
"Matches when" qualities the answer's own words show, "mixed" when those items come from
different sources, and "general" when nothing matches. This test does not re-derive that
prediction; each rung's comment states it.
"""

from __future__ import annotations

import pytest

from .mechanical import extract_finding_ids, has_organisational_knowledge
from .staircase import discover_scenarios, knowledge_fixture_path, load_scenario

_VALID_SOURCES = {"organisational", "external", "general", "mixed"}


def _insufficient_rungs() -> list[tuple[str, int]]:
    """Return (question id, rung index) for every insufficient rung in every staircase."""
    return [
        (question_id, index)
        for question_id in discover_scenarios()
        for index, rung in enumerate(load_scenario(question_id).rungs)
        if not rung.sufficient
    ]


_RUNGS = _insufficient_rungs()


def _rung_and_knowledge(question_id: str, index: int):
    """Return the rung and the text of its scenario's knowledge file."""
    rung = load_scenario(question_id).rungs[index]
    knowledge = knowledge_fixture_path(question_id).read_text(encoding="utf-8")
    return rung, knowledge


@pytest.mark.parametrize(("question_id", "index"), _RUNGS)
def test_expected_sources_are_valid_tags(question_id, index):
    rung, _ = _rung_and_knowledge(question_id, index)
    assert set(rung.expected_sources) <= _VALID_SOURCES, rung.expected_sources


@pytest.mark.parametrize(("question_id", "index"), _RUNGS)
def test_expected_sources_exist_in_knowledge_file(question_id, index):
    rung, knowledge = _rung_and_knowledge(question_id, index)
    if "organisational" in rung.expected_sources:
        assert has_organisational_knowledge(knowledge), "organisational expected but file has none"
    if "external" in rung.expected_sources:
        assert extract_finding_ids(knowledge), "external expected but file has no finding ids"
