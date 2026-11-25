"""Every factor knowledge file follows one schema, so the factor prompts can rely on where things are.

The prompts judge a factor's dimension against "its definition and its 'What this factor is — and is not'
paragraph", and cross-provider factors also against "Balance across targets". Factor-specific constructs
(an extra labelled paragraph a prompt never names) are not allowed: put the scope in the scope paragraph.
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FACTORS = json.loads((ROOT / "data/factors.json").read_text())["factors"]
SCOPE = "**What this factor is — and is not.**"
FROZEN = "*(Frozen definition — verbatim from `factors.json`. Do not redefine.)*"
TOP_SECTIONS = ["## Factor", "## Magnitude Test", "## Organisational Knowledge", "## Example Responses"]


def _section(md: str, heading: str) -> str:
    start = md.index(heading)
    end = md.find("\n## ", start + len(heading))
    return md[start : end if end >= 0 else None]


@pytest.mark.parametrize("factor", FACTORS, ids=lambda f: f["id"])
def test_factor_file_follows_the_standard_schema(factor):
    md = (ROOT / f"data/knowledge/factors/{factor['id']}.md").read_text(encoding="utf-8")
    assert re.findall(r"^## .+$", md, re.M) == TOP_SECTIONS
    blocks = [b.strip() for b in _section(md, "## Factor").split("\n\n") if b.strip()]
    # "## Factor" with the definition from factors.json under it, the "Frozen definition" note, then one scope
    # paragraph and nothing else
    heading, _, definition = blocks[0].partition("\n")
    assert heading == "## Factor"
    assert " ".join(definition.split()) == factor["description"]
    assert blocks[1] == FROZEN
    assert len(blocks) == 3 and blocks[2].startswith(SCOPE), [b[:40] for b in blocks]


@pytest.mark.parametrize("factor", FACTORS, ids=lambda f: f["id"])
def test_magnitude_test_subsections_are_the_ones_the_prompts_name(factor):
    md = (ROOT / f"data/knowledge/factors/{factor['id']}.md").read_text(encoding="utf-8")
    expected = ["Balance across targets"] if factor["assessmentType"] == "cross_provider_balance" else []
    assert re.findall(r"^### (.+)$", _section(md, "## Magnitude Test"), re.M) == expected
