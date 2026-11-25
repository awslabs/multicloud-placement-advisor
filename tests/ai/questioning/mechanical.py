"""Judge-free (mechanical) analysis of the questioning gate's behaviour.

These checks need no model: they compare the gate's structured outputs (RunResult,
built by runner.py) with the scenario's expectations and the knowledge file. The
judge panel in judge.py grades only what cannot be checked here (scope, whether a
follow-up resolves the tier, knowledge use).

Main entry points: ``summarise_rung`` (rates over N runs of one rung),
``is_monotonic``, ``check_follow_up_integrity`` (follow-up source tags against the
file) and ``best_available_source``. Nothing here calls Bedrock, so the module is
unit-tested offline (test_mechanical.py).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from app.knowledge_loader import org_is_empty

from .staircase import KnowledgeSource, Scenario

# A question id is WCQ<n> or DPQ_<letter><n>. A finding id looks like WCQ001-L1 or DPQ_G003-M2; an
# organisational one like WCQ001-ORG-L1. The patterns have no nested repeats, so a near-miss heading
# cannot make the match backtrack.
_QID_RE = r"(?:WCQ|DPQ_[A-Z])\d+"
_FINDING_ID_RE = rf"{_QID_RE}-[LMS]\d+"
_FINDING_HEADING_PATTERN = re.compile(rf"^####\s+({_FINDING_ID_RE})\.", re.MULTILINE)
_ORG_HEADING_PATTERN = re.compile(rf"^####\s+({_QID_RE}-ORG-[LMS]\d+)\.", re.MULTILINE)


@dataclass(frozen=True)
class FollowUp:
    """One follow-up question returned by Pass 2."""

    question: str
    knowledge_source: str
    finding_id: str | None = None
    evidence: str | None = None


@dataclass(frozen=True)
class RunResult:
    """The structured outcome of one Pass 1 (+ Pass 2) invocation for a rung.

    Attributes:
        rung_index: Position on the staircase this run exercised.
        is_sufficient: Pass 1 sufficiency decision.
        severity_tier: Pass 1 tier (Large/Medium/Small/None).
        follow_ups: Pass 2 follow-ups (empty when sufficient or Pass 2 not run).
        pass1_rationale: Pass 1's full supporting_evidence (its whole stated
            reasoning) on both sufficient and insufficient calls, so the judges
            grade the reasoning the gate actually gave.
        pass1_gap: Pass 1's short stated gap (the ``reasoning`` field it sends to
            Pass 2) on an insufficient call; "" when sufficient. The judges see
            both this and pass1_rationale, so they can tell the stated reason for
            deferring from the reasoning behind it.
        pass1_finding_id: The finding id Pass 1 cited, if any.
        error: Set when the invocation failed (degraded response or exception);
            such runs are excluded from the reliability rates and counted
            separately.
    """

    rung_index: int
    is_sufficient: bool
    severity_tier: str | None
    follow_ups: tuple[FollowUp, ...] = ()
    pass1_rationale: str = ""
    pass1_gap: str = ""
    pass1_finding_id: str | None = None
    error: str | None = None


def extract_finding_ids(knowledge_markdown: str) -> set[str]:
    """Return the set of external finding ids defined in a knowledge file.

    Finding headings look like ``#### WCQ001-L1. Title``. Organisational ids
    (``WCQ001-ORG-L1``) do not match.
    """
    ids: set[str] = set()
    for match in _FINDING_HEADING_PATTERN.finditer(knowledge_markdown):
        ids.add(match.group(1))
    return ids


def has_organisational_knowledge(knowledge_markdown: str) -> bool:
    """Return whether the knowledge file has a non-empty Organisational Knowledge section.

    Uses the product's own test (app.knowledge_loader.org_is_empty).
    """
    return not org_is_empty(knowledge_markdown)


# ── Mechanical checks over a set of runs for one rung ────────────────────────


@dataclass(frozen=True)
class RungReliability:
    """Aggregate reliability of one rung across N runs."""

    rung_index: int
    runs: int
    errors: int
    sufficient_rate: float  # fraction of valid runs that said sufficient; NaN when every run errored
    expected_sufficient: bool
    tier_agreement: float | None  # fraction of sufficient runs landing on expected_tier (sufficient rungs only)
    expected_tier: str | None

    @property
    def decision_stable(self) -> bool:
        """Return True when at least 90% of valid runs made the expected decision.

        Stability is measured against the expected decision, so a rung whose
        decision flips from run to run scores near 0.5 and is unstable.
        """
        rate = self.sufficient_rate if self.expected_sufficient else 1 - self.sufficient_rate
        return rate >= 0.9


def summarise_rung(
    rung_index: int,
    results: list[RunResult],
    scenario: Scenario,
) -> RungReliability:
    """Aggregate N runs of one rung into a reliability summary.

    Error runs are excluded from the rates and counted separately, so a failed
    Bedrock call is not counted as a gate decision.
    """
    rung = scenario.rungs[rung_index]
    valid = [r for r in results if r.error is None]
    errors = len(results) - len(valid)

    if not valid:
        return RungReliability(
            rung_index=rung_index,
            runs=len(results),
            errors=errors,
            sufficient_rate=float("nan"),
            expected_sufficient=rung.sufficient,
            tier_agreement=None,
            expected_tier=rung.expected_tier,
        )

    sufficient_rate = sum(1 for r in valid if r.is_sufficient) / len(valid)

    tier_agreement: float | None = None
    if rung.sufficient and rung.expected_tier is not None:
        sufficient_runs = [r for r in valid if r.is_sufficient]
        if sufficient_runs:
            tier_agreement = sum(1 for r in sufficient_runs if r.severity_tier == rung.expected_tier) / len(
                sufficient_runs
            )

    return RungReliability(
        rung_index=rung_index,
        runs=len(results),
        errors=errors,
        sufficient_rate=sufficient_rate,
        expected_sufficient=rung.sufficient,
        tier_agreement=tier_agreement,
        expected_tier=rung.expected_tier,
    )


def is_monotonic(rung_summaries: list[RungReliability]) -> bool:
    """Return whether majority sufficiency never drops back as the staircase climbs.

    Once the gate accepts an answer in at least half of a rung's runs, every more
    detailed rung must also be accepted in at least half. A rung whose runs all
    errored (NaN rate) counts as not sufficient.
    """
    seen_sufficient = False
    for summary in rung_summaries:
        majority_sufficient = (
            summary.sufficient_rate >= 0.5
            if summary.sufficient_rate == summary.sufficient_rate  # not NaN
            else False
        )
        if majority_sufficient:
            seen_sufficient = True
        elif seen_sufficient:
            return False
    return True


@dataclass(frozen=True)
class FollowUpViolations:
    """Mechanical violations found in a single run's follow-ups."""

    invalid_finding_ids: tuple[str, ...] = ()  # cited ids that are not in the file
    external_without_finding_id: int = 0  # tagged external without a valid finding id
    organisational_without_source: int = 0  # tagged organisational but the file has none
    unknown_sources: tuple[str, ...] = ()  # tags outside organisational / external / general

    @property
    def clean(self) -> bool:
        """Return True when no violation was found."""
        return (
            not self.invalid_finding_ids
            and self.external_without_finding_id == 0
            and self.organisational_without_source == 0
            and not self.unknown_sources
        )


_ALLOWED_SOURCES: set[str] = {"organisational", "external", "general"}


def check_follow_up_integrity(
    follow_ups: tuple[FollowUp, ...],
    knowledge_markdown: str,
) -> FollowUpViolations:
    """Check each follow-up's knowledge attribution against the knowledge file.

    The checks:
      - every cited finding id exists in the file (an organisational follow-up may
        cite only organisational ids, any other only external ids);
      - an ``external`` tag carries at least one id, and every id is a valid external one;
      - an ``organisational`` tag is used only when the file has organisational content;
      - knowledge_source is organisational, external or general.
    """
    valid_ids = extract_finding_ids(knowledge_markdown)
    # Organisational items may carry an optional {qid}-ORG-{L|M|S}{n} ID; a cited one must exist in the file.
    org_ids = set(_ORG_HEADING_PATTERN.findall(knowledge_markdown))
    org_available = has_organisational_knowledge(knowledge_markdown)

    invalid_ids: list[str] = []
    external_missing_id = 0
    org_without_source = 0
    unknown: list[str] = []

    for fu in follow_ups:
        source = (fu.knowledge_source or "").strip()
        if source not in _ALLOWED_SOURCES:
            unknown.append(source)

        # One ID, or several separated by commas when a follow-up is built on several findings.
        cited = [i.strip() for i in (fu.finding_id or "").split(",") if i.strip()]
        allowed = org_ids if source == "organisational" else valid_ids
        invalid_ids.extend(i for i in cited if i not in allowed)

        if source == "external" and not (cited and all(i in valid_ids for i in cited)):
            external_missing_id += 1

        if source == "organisational" and not org_available:
            org_without_source += 1

    return FollowUpViolations(
        invalid_finding_ids=tuple(invalid_ids),
        external_without_finding_id=external_missing_id,
        organisational_without_source=org_without_source,
        unknown_sources=tuple(unknown),
    )


def best_available_source(
    expected_sources: tuple[KnowledgeSource, ...],
    knowledge_markdown: str,
) -> KnowledgeSource | None:
    """Return the source the gate should prefer for a rung, given the file.

    Precedence is organisational, then external, then general. An expected source
    counts only if the file supports it (organisational content present, or at
    least one external finding); general always counts. Returns None when no
    expected source is listed.
    """
    org_available = has_organisational_knowledge(knowledge_markdown)
    has_external = bool(extract_finding_ids(knowledge_markdown))
    for source in ("organisational", "external", "general"):
        if source not in expected_sources:
            continue
        if source == "organisational" and not org_available:
            continue
        if source == "external" and not has_external:
            continue
        return source  # type: ignore[return-value]
    return None
