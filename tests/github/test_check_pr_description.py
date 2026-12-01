"""Tests for the pull request description check (.github/scripts/check_pr_description.py).

Each test starts from the real pull request template, so a change to the template that the check does not
follow fails here.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (REPO_ROOT / ".github" / "pull_request_template.md").read_text(encoding="utf-8")
_SPEC = importlib.util.spec_from_file_location(
    "check_pr_description", REPO_ROOT / ".github" / "scripts" / "check_pr_description.py"
)
check = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(check)

DOCS_ONLY = "Docs, tests, or code that does not change"
ANALYSIS = "How an analysis is scored"


def tick(body: str, label: str) -> str:
    """Tick the type-of-change box whose label starts with ``label``."""
    return re.sub(rf"- \[ \] ({re.escape(label)})", r"- [x] \1", body, count=1)


def fill_basics(body: str) -> str:
    """Fill in the summary and every part of "Every pull request"."""
    body = body.replace("## Summary\n", "## Summary\n\nFixes the gravity label. Fixes #12.\n", 1)
    for part in check.EVERY_PR_PARTS:
        body = body.replace(f"**{part}**\n", f"**{part}**\n\nFilled in.\n", 1)
    return body


def fill_section(body: str, heading: str) -> str:
    """Give every field of one type-of-change section a value."""
    start = body.index(f"## {heading}\n")
    end = body.index("\n## ", start + 1)
    filled = re.sub(r"(- \*\*.+?:\*\*)[^\n]*", r"\1 done", body[start:end])
    return body[:start] + filled + body[end:]


def test_the_template_as_it_opens_fails_on_summary_type_and_every_part():
    found = check.problems(TEMPLATE)
    assert any(p.startswith('"Summary"') for p in found)
    assert any(p.startswith('"Type of change"') for p in found)
    assert sum(p.startswith('"Every pull request"') for p in found) == len(check.EVERY_PR_PARTS)


def test_every_type_box_in_the_template_is_known_to_the_check():
    boxes = re.findall(r"^- \[ \] (.+)$", check.sections(TEMPLATE)["Type of change"], re.MULTILINE)
    assert len(boxes) == len(check.TYPE_SECTIONS)
    assert all(any(box.startswith(label) for label in check.TYPE_SECTIONS) for box in boxes)


def test_every_section_the_check_requires_is_in_the_template():
    headings = check.sections(TEMPLATE)
    assert all(h in headings for h in check.TYPE_SECTIONS.values() if h)


def test_a_filled_docs_only_description_passes():
    assert check.problems(tick(fill_basics(TEMPLATE), DOCS_ONLY)) == []


def test_a_ticked_type_with_empty_fields_names_each_field():
    found = check.problems(tick(fill_basics(TEMPLATE), ANALYSIS))
    assert f'"{ANALYSIS}": fill in **Run id(s)**' in found
    assert f'"{ANALYSIS}": fill in **Effect on results**' in found


def test_a_ticked_type_with_its_fields_filled_passes():
    body = fill_section(tick(fill_basics(TEMPLATE), ANALYSIS), ANALYSIS)
    assert check.problems(body) == []


def test_a_ticked_type_whose_section_was_deleted_fails():
    body = tick(fill_basics(TEMPLATE), ANALYSIS)
    start = body.index(f"## {ANALYSIS}\n")
    body = body[:start] + body[body.index("\n## ", start + 1) + 1 :]
    assert check.problems(body) == [f'You ticked "{ANALYSIS}": add its "## {ANALYSIS}" section from the template']


def test_checklist_ticks_do_not_count_as_a_type_of_change():
    body = fill_basics(TEMPLATE).replace("- [ ] I have read", "- [x] I have read")
    assert any(p.startswith('"Type of change"') for p in check.problems(body))


def test_windows_line_endings_are_read_the_same():
    body = tick(fill_basics(TEMPLATE), DOCS_ONLY).replace("\n", "\r\n")
    assert check.problems(body) == []


def test_an_empty_description_fails():
    assert check.problems("")


@pytest.mark.parametrize(("body", "code"), [("", 1), (None, 1)])
def test_main_prints_errors_and_exits_1(tmp_path, monkeypatch, capsys, body, code):
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"body": body}}), encoding="utf-8")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    assert check.main() == code
    assert "::error title=Pull request description::" in capsys.readouterr().out


def test_main_exits_0_for_a_filled_description(tmp_path, monkeypatch):
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"body": tick(fill_basics(TEMPLATE), DOCS_ONLY)}}), encoding="utf-8")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    assert check.main() == 0


def _event(tmp_path, body, login):
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"body": body, "user": {"login": login}}}), encoding="utf-8")
    return event


def test_main_passes_a_dependabot_pull_request_without_checking(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv(
        "GITHUB_EVENT_PATH", str(_event(tmp_path, "Bumps react-router from 7.18.2 to 7.18.7.", "dependabot[bot]"))
    )
    assert check.main() == 0
    assert "::error" not in capsys.readouterr().out


@pytest.mark.parametrize("login", ["quinnypig", "dependabot", "dependabot[bot]-fork", ""])
def test_main_checks_every_other_author(tmp_path, monkeypatch, login):
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(_event(tmp_path, "", login)))
    assert check.main() == 1
