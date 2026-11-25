"""Load the analysis eval's scenarios and parse their oracles.

A scenario is a directory tests/scenarios/complete/<name>/ holding two files:
- scenario.json, an analysis input in the upload format (ScenarioFileWire: workload_context, question_responses,
  driver_priorities). It stays uploadable, so the oracle cannot live in it.
- oracle.md, a markdown companion whose "## Expected Outcome" block is the oracle (the expected result).

The oracle's structured fields (Highest Gravity Provider, Gravity Lead, Multicloud Readiness, Migration
Complexity) are each a " | "-separated list of acceptable positions (see the value grammar below) and feed the
mechanical checks in mechanical.py. The prose "Key Insight" is kept as ``key_drivers_prose``.

Entry points: ``discover_scenarios`` and ``load_scenario``. Paths are relative to this file, so a plain checkout
finds the scenarios with no parameter, as in the questioning eval.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from src.engine import answers as answer_fields

# Shared golden scenario fixtures: tests/scenarios/complete/<name>/{scenario.json, oracle.md}, also read by
# tests/e2e/test_scenario_scores.py. Incomplete scenarios live under tests/scenarios/incomplete/ and are not
# part of this eval: they have no analysis oracle.
SCENARIOS_DIR = Path(__file__).resolve().parents[2] / "scenarios" / "complete"


MODEL_CONFIG_PATH = Path(__file__).resolve().parents[3] / "data" / "model_config.json"


def _model_config() -> dict:
    """The repository's data/model_config.json: the configuration the eval runs the analysis with."""
    return json.loads(MODEL_CONFIG_PATH.read_text(encoding="utf-8"))


def band_for_score(score: float) -> str:
    """The readiness band name for an overall score, from the bands in data/model_config.json."""
    from src.engine.readiness import band_for  # local: the engine path is set up by the test conftest

    return band_for(score, _model_config())["category"]


def _band_names() -> list[str]:
    """Every readiness band name, highest first (for reading an oracle's stated band)."""
    from src.engine.readiness import bands

    return [band["category"] for band in bands(_model_config())]


# ── Oracle value grammar ─────────────────────────────────────────────────────────────────────────────
# A field lists every acceptable position, separated only by " | " (never by a word such as "or"), so a
# genuine edge case (a band the runs straddle, a lead that splits with a tie) is still checked: a run passes
# a field when its value equals any listed position. Each position must be exactly one token of the field's
# grammar; anything else raises OracleFormatError rather than being guessed at. Notes and explanations go
# on their own "- **Note**: ..." lines, never inside a value.
#   Highest Gravity Provider: <provider id> | Tie(<id>+<id>[+<id>]) | None      e.g. "aws | Tie(aws+gcp)"
#   Gravity Lead:             Firm | Not firm   (ONE position: listing both would check nothing)
#   Multicloud Readiness:     <band name>[ | <band name>]                          e.g. "Moderate | Good"
#   Migration Complexity:     low | medium | high (one or more)
POSITION_SEPARATOR = "|"
GRAVITY_LEAD_POSITIONS = ("firm", "not firm")
COMPLEXITY_POSITIONS = ("low", "medium", "high")
NO_GRAVITY_POSITION = "none"
_PROVIDER_ID_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
_TIE_RE = re.compile(r"^tie\(([^()]+)\)$")


class OracleFormatError(ValueError):
    """An oracle field does not follow the value grammar."""


@dataclass(frozen=True)
class ProviderPosition:
    """One acceptable Highest Gravity Provider outcome: a single leader, a tie, or no gravity."""

    leader: str | None = None  # the provider id, for a single leader
    tied: frozenset = frozenset()  # the tied provider ids, for a tie
    no_gravity: bool = False

    def matches(self, highest: str | None, tied: list) -> bool:
        """Whether an analysis outcome (highest_gravity_provider, equivalent_candidates) is this position."""
        if self.no_gravity:
            return highest is None and not tied
        if self.tied:
            return highest is None and frozenset(tied) == self.tied
        return highest == self.leader

    def label(self) -> str:
        """The position as an oracle writes it: a provider id, Tie(a+b) or None."""
        if self.no_gravity:
            return "None"
        return f"Tie({'+'.join(sorted(self.tied))})" if self.tied else str(self.leader)


def _positions(field_name: str, raw: str) -> list[str]:
    """The " | "-separated positions of a field value, stripped; an empty position is an error."""
    positions = [p.strip() for p in raw.split(POSITION_SEPARATOR)]
    if not positions or any(not p for p in positions):
        raise OracleFormatError(f"{field_name}: empty position in {raw!r} (separate positions with ' | ')")
    if len({p.lower() for p in positions}) != len(positions):
        raise OracleFormatError(f"{field_name}: a position is listed twice in {raw!r}")
    return positions


def _provider_id(field_name: str, token: str) -> str:
    provider = token.strip().lower()
    if not _PROVIDER_ID_RE.fullmatch(provider):
        raise OracleFormatError(f"{field_name}: {token!r} is not a provider id")
    return provider


def parse_provider_positions(raw: str) -> list[ProviderPosition]:
    """Highest Gravity Provider: each position is a provider id, Tie(a+b[+c]) or None."""
    out = []
    for token in _positions("Highest Gravity Provider", raw):
        low = token.lower()
        tie = _TIE_RE.fullmatch(low.replace(" ", ""))
        if low == NO_GRAVITY_POSITION:
            out.append(ProviderPosition(no_gravity=True))
        elif tie:
            members = [_provider_id("Highest Gravity Provider", m) for m in tie.group(1).split("+")]
            if len(members) < 2 or len(set(members)) != len(members):
                raise OracleFormatError(
                    f"Highest Gravity Provider: {token!r} must name two or more different providers"
                )
            out.append(ProviderPosition(tied=frozenset(members)))
        else:
            out.append(ProviderPosition(leader=_provider_id("Highest Gravity Provider", token)))
    return out


def parse_enumerated(field_name: str, raw: str, allowed: tuple, single: bool = False) -> list[str]:
    """A field whose positions must each equal one allowed value exactly (case-insensitive)."""
    positions = _positions(field_name, raw)
    if single and len(positions) > 1:
        raise OracleFormatError(f"{field_name}: one position only (listing several would check nothing): {raw!r}")
    by_lower = {a.lower(): a for a in allowed}
    unknown = [p for p in positions if p.lower() not in by_lower]
    if unknown:
        raise OracleFormatError(f"{field_name}: {unknown} not in {list(allowed)} (notes go on a '- **Note**:' line)")
    return [by_lower[p.lower()] for p in positions]


@dataclass(frozen=True)
class Oracle:
    """Expected outcome parsed from a scenario's oracle.md. A field that is not stated is not checked."""

    highest_gravity: tuple  # acceptable ProviderPositions; () = not checked
    gravity_lead: str | None  # "firm" / "not firm"; None = not checked
    readiness_bands: tuple  # acceptable band names; () = not checked
    migration_complexity: tuple  # acceptable low/medium/high; () = not checked
    key_drivers_prose: str  # the "Key Insight" prose; no check reads it
    raw: str  # the full Expected Outcome block


# A scenario file is the upload format; like the frontend, send only these keys to analysis
# (question_completion and review_edits stay client-side; AnalysisRequest forbids extra fields).
ANALYSIS_REQUEST_KEYS = ("workload_context", "question_responses", "driver_priorities")


@dataclass(frozen=True)
class Scenario:
    """A loaded analysis scenario: uploadable input + oracle."""

    name: str
    request: dict  # the ScenarioFileWire dict (upload format, unmodified)
    oracle: Oracle
    answers: dict = field(default_factory=dict)  # question_id -> answer, for the judge

    def analysis_payload(self) -> dict:
        """The request keys AnalysisRequest accepts (frontend-only keys dropped)."""
        return {k: self.request[k] for k in ANALYSIS_REQUEST_KEYS if k in self.request}


def _expected_outcome_block(md_text: str) -> str:
    """The "## Expected Outcome" block, up to an HTML comment or the next top-level heading."""
    if "## Expected Outcome" not in md_text:
        return ""
    block = md_text.split("## Expected Outcome", 1)[1]
    for stop in ("<!--", "\n## "):
        idx = block.find(stop)
        if idx >= 0:
            block = block[:idx]
    return block.strip()


def _parse_oracle(md_text: str) -> Oracle:
    """Parse the Expected Outcome block with the strict value grammar (see the module constants)."""
    block = _expected_outcome_block(md_text)

    def field_value(label: str) -> str | None:
        found = re.findall(rf"^\s*-\s*\*\*{re.escape(label)}\*\*\s*:\s*(.+?)\s*$", block, re.MULTILINE)
        if len(found) > 1:
            raise OracleFormatError(f"{label}: stated {len(found)} times")
        return found[0] if found else None

    provider_raw = field_value("Highest Gravity Provider")
    lead_raw = field_value("Gravity Lead")
    readiness_raw = field_value("Multicloud Readiness")
    complexity_raw = field_value("Migration Complexity")
    return Oracle(
        highest_gravity=tuple(parse_provider_positions(provider_raw)) if provider_raw else (),
        gravity_lead=(
            parse_enumerated("Gravity Lead", lead_raw, GRAVITY_LEAD_POSITIONS, single=True)[0].lower()
            if lead_raw
            else None
        ),
        readiness_bands=tuple(parse_enumerated("Multicloud Readiness", readiness_raw, tuple(_band_names())))
        if readiness_raw
        else (),
        migration_complexity=tuple(parse_enumerated("Migration Complexity", complexity_raw, COMPLEXITY_POSITIONS))
        if complexity_raw
        else (),
        key_drivers_prose=field_value("Key Insight") or "",
        raw=block,
    )


def discover_scenarios() -> list[str]:
    """Return the names of the scenario directories that hold both scenario.json and oracle.md.

    Sorted, so the pytest parametrisation order is deterministic.
    """
    if not SCENARIOS_DIR.exists():
        return []
    names = []
    for d in sorted(SCENARIOS_DIR.iterdir()):
        if d.is_dir() and (d / "scenario.json").exists() and (d / "oracle.md").exists():
            names.append(d.name)
    return names


def load_scenario(name: str) -> Scenario:
    """Load one scenario: parse the uploadable scenario.json and the oracle.md."""
    jf = SCENARIOS_DIR / name / "scenario.json"
    mdf = SCENARIOS_DIR / name / "oracle.md"
    request = json.loads(jf.read_text(encoding="utf-8"))
    oracle = _parse_oracle(mdf.read_text(encoding="utf-8"))
    answers = {  # each answer as the analysis AI sees it (src/engine/answers.py), "No" for a No
        qr["question_id"]: answer_fields.render_answer(qr) if qr.get("answer") is True else "No"
        for qr in request.get("question_responses", [])
    }
    return Scenario(name=name, request=request, oracle=oracle, answers=answers)
