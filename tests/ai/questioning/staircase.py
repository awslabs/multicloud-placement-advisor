"""Scenario schema and loader for the questioning reliability eval.

A scenario is one anchor question plus a staircase of answers of increasing
detail. Each rung is an answer the user might give. The staircase declares the
rung at which the answer becomes sufficient (the flip point) and the severity tier
each sufficient answer should land in.

Each scenario lives in ``scenarios/<question id>/staircase.yaml`` beside the test
knowledge file (``knowledge.md``) it is graded against. It is version-controlled
ground truth, written from the "resolves this tier when it tells you" column of the
question's Severity Test.

Entry points: ``load_scenario`` (parse and validate one fixture) and
``discover_scenarios`` (list the question ids that have one).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import yaml

from src.engine import answers

SeverityTier = Literal["Large", "Medium", "Small"]
KnowledgeSource = Literal["organisational", "external", "general", "mixed"]

SCENARIOS_DIR = Path(__file__).parent / "scenarios"


@dataclass(frozen=True)
class Rung:
    """One answer on the staircase, with its per-rung expectations.

    Attributes:
        sufficient: Whether this answer should resolve the severity tier
            (the Pass 1 is_sufficient decision). Rungs below the flip are False;
            rungs at or above the flip are True.
        expected_tier: The severity tier a sufficient answer should land in.
            Set only when sufficient is True; None otherwise.
        expected_sources: For an insufficient rung, the knowledge-source tags
            the follow-up questions are expected to draw on, in precedence
            order (organisational before external before general). Empty when
            the rung is sufficient (no follow-ups expected).
        gap: Plain description of what this rung is still missing. It is shown
            in the diagnostic dossier (tools/gen_report.py); the live judges grade
            against the gap the gate itself states, not this one.
        provider_answers: A gravity question's answer as the app sends it: one
            entry per provider the user answered for ({provider_id: text}). Pass 1
            judges each provider's entry on its own (the per-provider gate) and
            Pass 2 asks only about the insufficient providers.
        workload_answer: A workload context question's single answer text.
        Exactly one of provider_answers and workload_answer is set (the answer
        shapes are defined in src/engine/answers.py).
    """

    sufficient: bool
    expected_tier: SeverityTier | None = None
    expected_sources: tuple[KnowledgeSource, ...] = ()
    gap: str = ""
    provider_answers: dict | None = None
    workload_answer: str | None = None

    @property
    def answer(self) -> str:
        """Return the answer as every AI prompt sees it: JSON rendered by src/engine/answers.py."""
        if self.provider_answers:
            return answers.render_provider_texts(self.provider_answers)
        return answers.render_workload_text(self.workload_answer or "")

    def request_fields(self) -> dict:
        """Return the answer-text fields of an answer-check request for this rung."""
        if self.provider_answers:
            return {"provider_answers": dict(self.provider_answers)}
        return {"workload_answer": self.workload_answer or ""}


@dataclass(frozen=True)
class Scenario:
    """A full staircase scenario for one anchor question.

    Attributes:
        question_id: The anchor question (e.g. "DPQ_O002").
        is_gravity: Whether this is a gravity (differentiation) question, whose
            answer is sent per provider (rung.provider_answers) and judged by
            the per-provider gate.
        current_provider: Workload current provider for the validation context.
        target_platforms: Workload target platforms for the validation context.
        priorities: Driver priorities map for the validation context.
        rungs: The staircase, ordered from least to most specific.
        notes: Free-text authoring notes (where the ground truth comes from,
            the tier ladder, caveats). Copied into the report.
    """

    question_id: str
    is_gravity: bool
    current_provider: str
    target_platforms: tuple[str, ...]
    priorities: dict[str, int]
    rungs: tuple[Rung, ...]
    notes: str = ""

    @property
    def flip_index(self) -> int:
        """Return the index of the first sufficient rung (the flip point).

        Returns len(rungs) when no rung is marked sufficient.
        """
        for index, rung in enumerate(self.rungs):
            if rung.sufficient:
                return index
        return len(self.rungs)

    def validate(self) -> None:
        """Check the staircase is well-formed ground truth.

        A malformed fixture fails at load time instead of mis-grading the gate.
        The rules:
          - sufficiency is monotonic (once True, never False again);
          - every sufficient rung declares an expected_tier;
          - every insufficient rung declares at least one expected source.

        Raises:
            ValueError: naming the first rung that breaks a rule.
        """
        seen_sufficient = False
        for index, rung in enumerate(self.rungs):
            if rung.sufficient:
                seen_sufficient = True
                if rung.expected_tier is None:
                    raise ValueError(f"{self.question_id} rung {index}: sufficient rung must " f"declare expected_tier")
            else:
                if seen_sufficient:
                    raise ValueError(
                        f"{self.question_id} rung {index}: insufficient rung after "
                        f"a sufficient one — staircase must be monotonic"
                    )
                if not rung.expected_sources:
                    raise ValueError(
                        f"{self.question_id} rung {index}: insufficient rung must "
                        f"declare expected_sources for follow-up precedence"
                    )


def _parse_rung(raw: dict) -> Rung:
    """Build a Rung from a YAML mapping.

    Raises:
        ValueError: when the mapping sets neither or both of provider_answers and workload_answer.
    """
    if bool(raw.get("provider_answers")) == bool(raw.get("workload_answer")):
        raise ValueError("a rung needs exactly one of provider_answers / workload_answer")
    return Rung(
        sufficient=bool(raw["sufficient"]),
        expected_tier=raw.get("expected_tier"),
        expected_sources=tuple(raw.get("expected_sources", []) or []),
        gap=raw.get("gap", ""),
        provider_answers=dict(raw["provider_answers"]) if raw.get("provider_answers") else None,
        workload_answer=raw.get("workload_answer"),
    )


def load_scenario(question_id: str) -> Scenario:
    """Load and validate one scenario from its staircase.yaml fixture.

    Args:
        question_id: The anchor question id, matching a scenarios/<id>/ directory.

    Returns:
        A validated Scenario.

    Raises:
        FileNotFoundError: if the scenario fixture does not exist.
        ValueError: if the staircase is not well-formed ground truth.
    """
    path = SCENARIOS_DIR / question_id / "staircase.yaml"
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    scenario = Scenario(
        question_id=raw["question_id"],
        is_gravity=bool(raw.get("is_gravity", False)),
        current_provider=raw.get("current_provider", "aws"),
        target_platforms=tuple(raw.get("target_platforms", ["azure", "gcp"])),
        priorities=dict(raw.get("priorities", {})),
        rungs=tuple(_parse_rung(r) for r in raw["rungs"]),
        notes=raw.get("notes", ""),
    )
    scenario.validate()
    return scenario


def knowledge_fixture_path(question_id: str) -> Path:
    """Return the path of the scenario's version-controlled test knowledge file (scenarios/<id>/knowledge.md)."""
    return SCENARIOS_DIR / question_id / "knowledge.md"


def discover_scenarios() -> list[str]:
    """Return the question ids that have a scenario fixture, sorted."""
    if not SCENARIOS_DIR.exists():
        return []
    return sorted(
        child.name for child in SCENARIOS_DIR.iterdir() if child.is_dir() and (child / "staircase.yaml").exists()
    )
