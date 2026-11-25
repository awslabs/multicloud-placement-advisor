"""Factor Organisational Knowledge works like the question files' section, and its examples are Example Responses.

- The editing template is an HTML comment: stripped before any model sees the file, never an example, never counted.
- An empty section (template only) is empty; the "none" line is written by code with the factor wording.
- Bullets under Large / Medium / Small in the section are criteria (split at AND), shown to the AI with the shipped
  Example Responses under their tier, and counted for the ROC value, exactly like the shipped examples.
"""

from pathlib import Path

import pytest

from app.knowledge_loader import (
    NO_ORG_KNOWLEDGE,
    NO_ORG_KNOWLEDGE_FACTOR,
    clear_knowledge_cache,
    for_models,
    load_knowledge,
    org_is_empty,
    without_org_template,
)
from src.engine import factor_criteria
from src.engine.factor_no_magnitude import count_example_tiers
from src.engine.factor_tiering import factor_basis

ROOT = Path(__file__).resolve().parents[2]
FACTOR_FILES = sorted((ROOT / "data/knowledge/factors").glob("F*.md"))
ORG_HEADING = "## Organisational Knowledge\n"
ORG_EXAMPLE = "- An in-house batch scheduler that calls one provider's instance APIs directly"
ORG_AND_EXAMPLE = "- A single-provider licence AND no procurement practice across providers"


def _with_org(markdown: str, body: str) -> str:
    """Return the factor file with ``body`` written below the template, as an editor adds it."""
    assert ORG_HEADING in markdown
    end = markdown.index("## Example Responses")
    return markdown[:end].rstrip() + "\n\n" + body + "\n\n" + markdown[end:]


@pytest.fixture(autouse=True)
def _fresh_cache():
    clear_knowledge_cache()
    yield
    clear_knowledge_cache()


@pytest.mark.parametrize("path", FACTOR_FILES, ids=lambda p: p.stem)
def test_factor_section_has_the_template_and_no_placeholder(path):
    """Every factor file has the editing template and no "none" placeholder line.

    This holds for shipped and customised files alike, so an organisation adding examples must keep it.
    """
    md = path.read_text(encoding="utf-8")
    assert "<!--\nORGANISATIONAL KNOWLEDGE:" in md
    assert "No organisational knowledge has been added" not in md, "the none line is written by code, not the file"
    assert "take precedence" not in md


@pytest.mark.parametrize("path", FACTOR_FILES, ids=lambda p: p.stem)
def test_template_never_reaches_a_model_and_the_none_line_names_a_factor(path):
    knowledge = load_knowledge(f"factors/{path.stem}")
    assert "ORGANISATIONAL KNOWLEDGE:" not in knowledge and NO_ORG_KNOWLEDGE not in knowledge
    if org_is_empty(path.read_text(encoding="utf-8")):
        assert NO_ORG_KNOWLEDGE_FACTOR in knowledge


@pytest.mark.parametrize("path", FACTOR_FILES, ids=lambda p: p.stem)
def test_template_bullets_are_never_criteria_or_counted(path):
    md = path.read_text(encoding="utf-8")
    assert count_example_tiers(md) == count_example_tiers(without_org_template(md))
    assert factor_criteria.criteria(md) == factor_criteria.criteria(without_org_template(md))
    assert not any("<an example response" in c.text for c in factor_criteria.criteria(md))


def test_a_filled_section_is_not_empty_and_keeps_its_examples_for_models():
    md = _with_org(FACTOR_FILES[0].read_text(encoding="utf-8"), f"### Medium\n{ORG_EXAMPLE}")
    assert not org_is_empty(md)
    shown = for_models(md, NO_ORG_KNOWLEDGE_FACTOR)
    assert ORG_EXAMPLE in shown and NO_ORG_KNOWLEDGE_FACTOR not in shown


def test_an_organisational_example_is_a_criterion_at_its_tier():
    md = _with_org(FACTOR_FILES[0].read_text(encoding="utf-8"), f"### Medium\n{ORG_EXAMPLE}")
    shipped = factor_criteria.criteria(without_org_template(FACTOR_FILES[0].read_text(encoding="utf-8")))
    crits = factor_criteria.criteria(md)
    assert len(crits) == len(shipped) + 1
    [added] = [c for c in crits if c.text.startswith("An in-house batch scheduler")]
    assert added.tier == "Medium" and added.primary == ORG_EXAMPLE[2:] and added.secondaries == ()


def test_an_organisational_example_is_split_at_its_uppercase_and():
    md = _with_org(FACTOR_FILES[0].read_text(encoding="utf-8"), f"### Large\n{ORG_AND_EXAMPLE}")
    [added] = [c for c in factor_criteria.criteria(md) if c.text.startswith("A single-provider licence AND")]
    assert added.tier == "Large"
    assert added.primary == "A single-provider licence"
    assert added.secondaries == ("no procurement practice across providers",)


def test_an_organisational_example_is_shown_with_the_shipped_examples_of_its_tier():
    md = _with_org(FACTOR_FILES[0].read_text(encoding="utf-8"), f"### Medium\n{ORG_EXAMPLE}")
    basis = factor_basis(for_models(md, NO_ORG_KNOWLEDGE_FACTOR))
    examples = basis[basis.index("## Example Responses") :]
    medium = examples[examples.index("### Medium") : examples.index("### Small")]
    assert ORG_EXAMPLE in medium
    assert "## Organisational Knowledge" not in basis


def test_an_organisational_example_is_counted_like_a_shipped_one():
    original = FACTOR_FILES[0].read_text(encoding="utf-8")
    md = _with_org(original, f"### Small\n{ORG_EXAMPLE}")
    before, after = count_example_tiers(original), count_example_tiers(md)
    assert after == {**before, "Small": before["Small"] + 1}


def test_an_example_under_another_heading_is_ignored():
    original = FACTOR_FILES[0].read_text(encoding="utf-8")
    md = _with_org(original, f"### Huge\n{ORG_EXAMPLE}")
    assert count_example_tiers(md) == count_example_tiers(original)
    assert len(factor_criteria.criteria(md)) == len(factor_criteria.criteria(original))
