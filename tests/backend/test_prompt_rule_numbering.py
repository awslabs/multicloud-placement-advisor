"""Rule-numbering guard for every rule-numbered AI prompt.

Each prompt's tasks are numbered "<section>.<n>" with ONE number per rule: no letter suffixes
(no "2.17a"), numbered 1, 2, 3 … without gaps within each section, and every "STEP x.y" pointer
(VERIFY remediation, loop jumps) and "x.y-x.z" check range names a rule that exists. No Bedrock calls.
"""

import re

import pytest

from app.services.validation_service import _PASS1_TASKS, _PASS2_TASKS
from src.engine.ai_requirement_analyzer import REQUIREMENT_RULES
from src.engine.factor_tiering import FACTOR_BALANCE_RULES, FACTOR_RULES
from src.engine.provider_scoring import GRAVITY_RULES
from src.engine.requirement_linking import LINK_RULES

PROMPTS = {
    "pass1": _PASS1_TASKS,
    "pass2": _PASS2_TASKS,
    "requirement": REQUIREMENT_RULES,
    "factor": FACTOR_RULES,
    "factor_balance": FACTOR_BALANCE_RULES,
    "gravity": GRAVITY_RULES,
    "link": LINK_RULES,
}
RULE_ID = re.compile(r"^(\d+)\.(\d+)(\w*) ", re.M)


def _rule_ids(text: str) -> list[str]:
    """Return every rule id defined at the start of a line, in order."""
    return [f"{m.group(1)}.{m.group(2)}{m.group(3)}" for m in RULE_ID.finditer(text)]


@pytest.mark.parametrize("name", PROMPTS)
def test_rules_have_no_letter_suffix(name: str) -> None:
    lettered = [rid for rid in _rule_ids(PROMPTS[name]) if not rid.replace(".", "").isdigit()]
    assert lettered == [], f"{name}: lettered rules {lettered}"


@pytest.mark.parametrize("name", PROMPTS)
def test_rules_are_sequential_per_section(name: str) -> None:
    by_section: dict[str, list[int]] = {}
    for rid in _rule_ids(PROMPTS[name]):
        section, number = rid.split(".")
        by_section.setdefault(section, []).append(int(number))
    for section, numbers in by_section.items():
        assert numbers == list(range(1, len(numbers) + 1)), f"{name} section {section}: {numbers}"


@pytest.mark.parametrize("name", PROMPTS)
def test_every_step_pointer_names_an_existing_rule(name: str) -> None:
    text = PROMPTS[name]
    defined = set(_rule_ids(text))
    pointers = set(re.findall(r"STEP (\d+\.\d+\w*)", text))
    for start, end in re.findall(r"(\d+\.\d+)-(\d+\.\d+)", text):
        pointers.update((start, end))
    assert pointers - defined == set(), f"{name}: dangling pointers {sorted(pointers - defined)}"


@pytest.mark.parametrize("name", PROMPTS)
def test_act_on_no_failure_points_at_the_loop_rule(name: str) -> None:
    """The VERIFY preamble defers action until the 'IF you HAVE already looped' rule."""
    text = PROMPTS[name]
    deferred = re.search(r"act on NO failure until (\d+\.\d+)", text)
    loop = re.search(r"^(\d+\.\d+) IF you HAVE already looped", text, re.M)
    assert deferred and loop, f"{name}: preamble or loop rule missing"
    assert deferred.group(1) == loop.group(1)
