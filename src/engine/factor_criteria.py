"""A factor's linking criteria, split in code from its knowledge file (data/knowledge/factors/<id>.md).

A criterion is one thing a response can be linked on: the "For this factor, this means" cell of a Magnitude Test
tier row, each ";"-separated item of its "A response resolves this tier when it describes…" cell, and each Example
Response. Every criterion is split at each AND, the upper-case word, which the knowledge author writes only where a
criterion needs a second, separately stated fact (a lower-case "and" is wording: a list, or a fact joined to the
effort of moving it, and stays inside the fact):

- the text before the first AND is its primary fact (that pair's own response must state it);
- each later AND starts another secondary fact (that response, or another candidate response of the same factor,
  may state it; the factor prompt prefers that response, then the others).

Organisational examples (bullets under the Large / Medium / Small headings of the factor file's Organisational
Knowledge section) are Example Responses too. ``example_bullets`` returns both, Example Responses first; the
criteria and the ROC count (factor_no_magnitude) read them through it, and the factor text the prompt shows adds
them with ``organisational_bullets`` (factor_tiering). HTML comments, which hold the section's editing template,
are never examples. ``criteria`` and ``render`` are the entry points factor_tiering uses.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

TIERS = ("Large", "Medium", "Small")
_AND = re.compile(r"\s+AND\s+")  # case-sensitive: only the author's upper-case delimiter
_ROW = re.compile(r"^\|\s*\*\*(Large|Medium|Small)\*\*\s*\|(.*)$", re.MULTILINE)
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
EXAMPLE_SECTIONS = ("## Example Responses", "## Organisational Knowledge")
_TAG = re.compile(r"\*\*\((?:people|process|controls|technology)\)\*\*\s*", re.IGNORECASE)


@dataclass(frozen=True)
class Criterion:
    """One linking criterion of a factor: its id (C1..), tier, full text, primary fact and secondary facts."""

    id: str
    tier: str
    text: str
    primary: str
    secondaries: tuple[str, ...]


def _clean(text: str) -> str:
    """Return one line of plain text: bold markers and (people)/(process)/(controls)/(technology) tags removed, spaces collapsed."""
    text = _TAG.sub("", text)
    text = text.replace("**", "")
    return " ".join(text.split()).strip(" .;")


def split_at_and(text: str) -> tuple[str, tuple[str, ...]]:
    """Return (primary, secondaries): the text before the first AND, then one secondary per later AND."""
    parts = [p.strip(" ,.;") for p in _AND.split(text) if p.strip(" ,.;")]
    return (parts[0], tuple(parts[1:])) if parts else ("", ())


def _section(markdown: str, heading: str) -> str:
    start = markdown.find(heading)
    if start < 0:
        return ""
    end = markdown.find("\n## ", start + len(heading))
    return markdown[start : end if end >= 0 else None]


def _texts(markdown: str) -> list[tuple[str, str]]:
    """Return (tier, raw text) for every criterion source: Magnitude Test rows first, then the example bullets."""
    out: list[tuple[str, str]] = []
    for tier, rest in _ROW.findall(_section(markdown, "## Magnitude Test")):
        cells = [c.strip() for c in rest.split("|")]
        if len(cells) >= 2:
            out.append((tier, cells[0]))
            out.extend((tier, item) for item in cells[1].split(";") if item.strip())
    for tier, bullets in example_bullets(markdown).items():
        out.extend((tier, bullet[2:]) for bullet in bullets)
    return out


def _tier_bullets(section: str, tier: str) -> list[str]:
    """Return the "- " bullets (with their continuation lines) under one tier heading of a section."""
    block = re.search(rf"^### {tier}\n(.*?)(?=^### |\Z)", section, re.MULTILINE | re.DOTALL)
    if not block:
        return []
    return [b.rstrip() for b in re.split(r"\n(?=- )", block.group(1).strip()) if b.startswith("- ")]


def example_bullets(markdown: str) -> dict[str, list[str]]:
    """Return {tier: example bullets}: the Example Responses, then the organisational examples, HTML comments removed."""
    text = _COMMENT.sub("", markdown or "")
    return {
        tier: [b for heading in EXAMPLE_SECTIONS for b in _tier_bullets(_section(text, heading), tier)]
        for tier in TIERS
    }


def organisational_bullets(markdown: str) -> dict[str, list[str]]:
    """Return {tier: organisational example bullets} from the Organisational Knowledge section, HTML comments removed."""
    section = _section(_COMMENT.sub("", markdown or ""), "## Organisational Knowledge")
    return {tier: _tier_bullets(section, tier) for tier in TIERS}


def criteria(markdown: str) -> list[Criterion]:
    """Return every linking criterion of the factor, numbered C1.. in source order, each split at its ANDs."""
    result = []
    for tier, raw in _texts(markdown):
        text = _clean(raw)
        if not text:
            continue
        primary, secondaries = split_at_and(text)
        result.append(Criterion(f"C{len(result) + 1}", tier, text, primary, secondaries))
    return result


def render(items: list[Criterion]) -> str:
    """Return the criteria list for the prompt: one line per criterion, its primary and numbered secondaries."""
    lines = []
    for c in items:
        parts = [f"{c.id} [{c.tier}] primary: {c.primary}"]
        parts += [f"secondary {n}: {s}" for n, s in enumerate(c.secondaries, 1)]
        lines.append(" | ".join(parts))
    return "\n".join(lines)


def by_id(items: list[Criterion]) -> dict[str, Criterion]:
    """Return {criterion id: criterion}."""
    return {c.id: c for c in items}
