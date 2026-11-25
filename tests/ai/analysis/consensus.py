"""Two-level roll-up of the analysis eval's judge verdicts from the per-scenario transcripts.

First the panel majority per (unit, property, run), then the fail fraction across runs gives PASS, CHECK or
FAIL. Units, per stage (labels.STAGES): a requirement link (REQ010<-WCQ001), a gravity link (DPQ_G001@aws), a
factor pair (WCQ003->F001) or a factor link decision (WCQ003~>F001). The bands are fractions of the counted
runs, so they do not depend on N, and use the same thresholds as the questioning eval. A run whose panel tied
or returned no verdict is not counted (disputed, not failed). Entry point: ``analyse_transcripts``, read by
report.py.
"""

from __future__ import annotations

import glob
import json
import os
from dataclasses import dataclass, field
from typing import Literal

from .labels import STAGE_PROPERTIES

Band = Literal["PASS", "CHECK", "FAIL"]

# Bands by fail fraction (independent of N), asymmetric; the same thresholds as the questioning eval.
PASS_MAX_FAIL_FRAC = 0.20  # <=20% of runs FAIL -> PASS (noise floor)
FAIL_MIN_FAIL_FRAC = 0.70  # >=70% of runs FAIL -> FAIL (systemic)
_SEP = {"requirement": "<-", "gravity": "@", "factor": "->", "factor_link": "~>"}


def band_from_fraction(fail_frac: float) -> Band:
    """Band for a fail fraction."""
    if fail_frac <= PASS_MAX_FAIL_FRAC:
        return "PASS"
    if fail_frac >= FAIL_MIN_FAIL_FRAC:
        return "FAIL"
    return "CHECK"


def band_for(fail_runs: int, total_runs: int) -> Band:
    """Band for fail runs out of counted runs."""
    if total_runs <= 0:
        return "CHECK"
    return band_from_fraction(fail_runs / total_runs)


def unit_id(stage: str, item_id: str, sub_id: str) -> str:
    """Row id: REQ010<-WCQ001, DPQ_G001@aws, WCQ003->F001, WCQ003~>F001; the item id alone when sub_id is ""."""
    return f"{item_id}{_SEP[stage]}{sub_id}" if sub_id else item_id


def majority(votes: list[bool]) -> bool | None:
    """Majority of the judges that voted; None when no votes or a tie (disputed)."""
    if not votes or sum(votes) * 2 == len(votes):
        return None
    return sum(votes) * 2 > len(votes)


@dataclass
class PropertyCell:
    """Across-run roll-up for one (scenario, stage, unit, property)."""

    scenario: str
    stage: str
    unit: str
    item_id: str
    sub_id: str
    property_name: str
    total_runs: int
    fail_runs: int
    pass_pct: float
    band: Band
    run_details: list[dict] = field(default_factory=list)  # per run: verdict + every judge's reason


@dataclass
class DecisionStability:
    """Across-run stability of one scenario's outcome: each field's value -> number of runs."""

    scenario: str
    total_runs: int
    highest_gravity: dict
    gravity_lead: dict
    readiness_bands: dict
    migration_complexity: dict
    stable: bool


def _load_records(transcript_path: str) -> list[dict]:
    records = []
    with open(transcript_path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                try:
                    records.append(json.loads(line))
                except ValueError:
                    continue
    return records


def _cell(scenario: str, key: tuple, prop: str, by_run: dict) -> PropertyCell:
    """Roll one (stage, item, sub, property) up across runs."""
    stage, item_id, sub = key
    fail = passed = 0
    details = []
    for ri in sorted(by_run):
        judges = [
            (j["model"], j["verdicts"][sub][prop])
            for j in by_run[ri]
            if isinstance(j.get("verdicts"), dict) and sub in j["verdicts"] and prop in j["verdicts"][sub]
        ]
        verdict = majority([v["verdict"] == "PASS" for _, v in judges])
        details.append(
            {
                "run_index": ri,
                "verdict": None if verdict is None else ("PASS" if verdict else "FAIL"),
                "judges": [{"model": m, "verdict": v["verdict"], "reasoning": v.get("reason", "")} for m, v in judges],
            }
        )
        if verdict is not None:
            fail += verdict is False
            passed += verdict is True
    counted = fail + passed
    return PropertyCell(
        scenario,
        stage,
        unit_id(stage, item_id, sub),
        item_id,
        sub,
        prop,
        counted,
        fail,
        (100.0 * passed / counted) if counted else 0.0,
        band_for(fail, counted),
        details,
    )


def roll_up(records: list[dict], scenario: str) -> list[PropertyCell]:
    """Cells for every judged unit and property in one scenario's transcript."""
    subs: dict[tuple, set] = {}
    verdicts: dict[tuple, dict[int, list[dict]]] = {}
    for r in records:
        if r.get("kind") == "judge_item":
            for sub in r.get("sub_ids") or [""]:
                subs.setdefault((r["stage"], r["item_id"]), set()).add(sub)
        elif r.get("kind") == "judge_verdict":
            verdicts.setdefault((r["stage"], r["item_id"]), {}).setdefault(r.get("run_index"), []).append(r)
    cells = []
    for (stage, item_id), sub_ids in sorted(subs.items()):
        by_run = verdicts.get((stage, item_id), {})
        for sub in sorted(sub_ids):
            for prop in STAGE_PROPERTIES.get(stage, ()):
                cells.append(_cell(scenario, (stage, item_id, sub), prop, by_run))
    return cells


def item_contents(records: list[dict]) -> dict:
    """(stage, item_id, run_index) -> the content the judges saw (for the report's diagnostic dossiers)."""
    return {
        (r["stage"], r["item_id"], r.get("run_index")): r.get("content") or {}
        for r in records
        if r.get("kind") == "judge_item"
    }


def _decision_stability(records: list[dict], scenario: str) -> DecisionStability | None:
    dec = [r for r in records if r.get("kind") == "analysis_decision"]
    if not dec:
        return None

    def tally(key):
        out: dict = {}
        for r in dec:
            out[r.get(key)] = out.get(r.get(key), 0) + 1
        return out

    tallies = [tally(k) for k in ("highest_gravity", "gravity_lead", "readiness_band", "migration_complexity")]
    return DecisionStability(scenario, len(dec), *tallies, all(len(t) <= 1 for t in tallies))


@dataclass
class ScenarioConsensus:
    """Everything rolled up for one scenario."""

    scenario: str
    decision: DecisionStability | None
    cells: list[PropertyCell]
    contents: dict


def analyse_transcripts(transcripts_dir: str) -> list[ScenarioConsensus]:
    """Roll up every <scenario>.transcript.jsonl in the dir."""
    out: list[ScenarioConsensus] = []
    for path in sorted(glob.glob(os.path.join(transcripts_dir, "*.transcript.jsonl"))):
        scenario = os.path.basename(path).replace(".transcript.jsonl", "")
        records = _load_records(path)
        out.append(
            ScenarioConsensus(
                scenario, _decision_stability(records, scenario), roll_up(records, scenario), item_contents(records)
            )
        )
    return out
