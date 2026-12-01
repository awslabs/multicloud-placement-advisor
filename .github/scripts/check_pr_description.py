"""Check that a pull request description fills in the pull request template.

The template is `.github/pull_request_template.md`. Its "Type of change" boxes each name the evidence a kind of
change needs (CONTRIBUTING.md, Testing requirements), and each box other than the first has a section of
`- **Field:**` lines. This check fails when the description:

- has no summary;
- ticks no type of change;
- leaves a part of "Every pull request" empty;
- ticks a type of change whose section is missing, or has a field left empty.

HTML comments (the template's instructions) do not count as content. A section for a type that is not ticked is
ignored, so a contributor who forgets to delete one is not failed for it.

A pull request opened by an automated dependency updater (``EXEMPT_AUTHORS``, such as Dependabot) passes without
the check: it writes its own description and cannot fill in the template. GitHub sets the author, so a pull
request cannot claim it.

Entry point: ``main``. In GitHub Actions it reads the pull request body from the event payload
(``GITHUB_EVENT_PATH``), prints one ``::error::`` line per problem, and exits 1 when there is any problem.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

# Type-of-change box label (its start) -> the heading of the section that box requires (None: no section).
TYPE_SECTIONS: dict[str, str | None] = {
    "Docs, tests, or code that does not change": None,
    "How answers are checked": "How answers are checked",
    "How an analysis is scored": "How an analysis is scored",
    "A test scenario or its oracle": "A test scenario or its oracle",
    "The AI model, or how AI calls are made": "The AI model, or how AI calls are made",
    "The eval harness": "The eval harness",
    "Something that is deployed": "Something that is deployed",
    "The web interface": "The web interface",
}
EVERY_PR_PARTS = ("Changes", "User experience", "Docs changed", "Test suites")
# Pull request authors whose description is not checked: automated dependency updaters.
EXEMPT_AUTHORS = frozenset({"dependabot[bot]"})

_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_HEADING = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
_TICKED = re.compile(r"^\s*-\s*\[[xX]\]\s*(.+)$", re.MULTILINE)
_FIELD = re.compile(r"^\s*-\s*\*\*(.+?):\*\*(.*)$", re.MULTILINE)
_PART = re.compile(r"^\*\*(.+?)\*\*\s*$", re.MULTILINE)


def sections(body: str) -> dict[str, str]:
    """Split a description into its ``## `` sections.

    Args:
        body: the pull request description.

    Returns:
        Each heading mapped to the text under it, with HTML comments removed.
    """
    text = _COMMENT.sub("", body.replace("\r\n", "\n"))
    heads = list(_HEADING.finditer(text))
    out: dict[str, str] = {}
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        out[head.group(1)] = text[head.end() : end]
    return out


def ticked_types(type_section: str) -> list[str]:
    """Return the template's type-of-change labels whose box is ticked."""
    ticked = [m.group(1).strip() for m in _TICKED.finditer(type_section)]
    return [label for label in TYPE_SECTIONS if any(t.startswith(label) for t in ticked)]


def _has_content(text: str) -> bool:
    """True when the text holds anything other than whitespace and section rules."""
    return bool(text.replace("---", "").strip())


def every_pr_problems(section: str) -> list[str]:
    """Return a problem for each part of "Every pull request" that is missing or empty."""
    marks = list(_PART.finditer(section))
    parts = {
        m.group(1): section[m.end() : marks[i + 1].start() if i + 1 < len(marks) else len(section)]
        for i, m in enumerate(marks)
    }
    return [
        f'"Every pull request": fill in **{name}**' for name in EVERY_PR_PARTS if not _has_content(parts.get(name, ""))
    ]


def type_problems(heading: str, all_sections: dict[str, str]) -> list[str]:
    """Return a problem when a ticked type's section is missing, or for each of its empty fields."""
    if heading not in all_sections:
        return [f'You ticked "{heading}": add its "## {heading}" section from the template']
    return [
        f'"{heading}": fill in **{m.group(1)}**'
        for m in _FIELD.finditer(all_sections[heading])
        if not m.group(2).strip()
    ]


def problems(body: str) -> list[str]:
    """Return every way the description does not fill in the template; an empty list means it passes."""
    found = sections(body or "")
    out: list[str] = []
    if not _has_content(found.get("Summary", "")):
        out.append('"Summary": say what this pull request does, and the issue it fixes')
    types = ticked_types(found.get("Type of change", ""))
    if not types:
        out.append('"Type of change": tick every kind of change this pull request makes')
    out += every_pr_problems(found.get("Every pull request", ""))
    for label in types:
        heading = TYPE_SECTIONS[label]
        if heading:
            out += type_problems(heading, found)
    return out


def main() -> int:
    """Check the pull request in ``GITHUB_EVENT_PATH``; print each problem and return 1 if there is any."""
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    author = (event["pull_request"].get("user") or {}).get("login", "")
    if author in EXEMPT_AUTHORS:
        print(f"Opened by {author}, an automated dependency updater: the description is not checked.")
        return 0
    found = problems(event["pull_request"].get("body") or "")
    for problem in found:
        print(f"::error title=Pull request description::{problem}")
    if found:
        print("Fill in the pull request template: see CONTRIBUTING.md, Submitting a pull request.")
        return 1
    print("The pull request description fills in the template.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
