"""Question list helpers shared by the routes and services."""

from typing import Any


def flatten_questions(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return every question in questions.json as one list.

    A decision point question's group is the decisionPointQuestions list it sits in; each is returned as a copy
    carrying that list's name under ``group``. Workload context questions are returned as they are.
    """
    flattened = list(data.get("workloadContextQuestions", []))
    for group, group_questions in data.get("decisionPointQuestions", {}).items():
        flattened.extend({**question, "group": group} for question in group_questions)
    return flattened
