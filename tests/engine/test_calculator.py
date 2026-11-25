"""Tests for src/engine/calculator.py, the numerical core of workload placement scoring.

What is being tested
--------------------
Production functions and the formulas / paths each test class covers:

TestFactorAssessments: calculate_factor_assessments()
    Additive accumulation of question impacts onto factor scores: the direction comes from
    affectedFactors in questions.json; single and multiple answers; unaffected factors stay zero.

TestDynamicFactorScoring: calculate_factor_assessments() magnitudes
    Where each (question, factor) magnitude comes from: an AI value, a user override, the ROC
    (Rank Order Centroid) value of an unvalidated "yes", or the factor's tier maximum for a positive
    "no"; a validated "yes" with no magnitude raises; tiers, rationales and the ROC working.

TestNormalizeYesNo: _normalize_yes_no_answer()
    The answer is a boolean; any other value (including text) is not an answer (None).

TestSynergyBonuses: _calculate_synergy_bonuses()
    Condition evaluation (strict > threshold), per-driver bonus targeting
    via affectedDrivers, no-fire when any condition is below threshold,
    empty / None config returns {}.

TestDriverAssessments: calculate_driver_assessments()
    factor_adjustment = Σ(factor_score × driver factorWeight) + synergy_bonus
    Linear value function: base_score = 50 ± (adjustment / bound) × 50
    Difficulty penalty: alignment_score = base_score × 1/(1 + difficulty/divisor)
    Covers: weight calculation, midpoint (zero adjustment → 50), positive and
    negative adjustment directions, hard clamp at 0 and 100, difficulty=1/5/10
    penalty values, synergy bonus inclusion.

TestCompoundingDifficulty and TestDriverDifficulty: calculate_driver_difficulty()
    D = d1 + k*d2 + k**2*d3 + ... with k = compounding_difficulty_k (k = 0 means the highest
    difficulty wins); unmatched drivers get the default 0; applicable=False requirements are ignored.

TestRequirementDifficultyFromQuestionScores: resolve_requirement_assessment()
    A requirement's difficulty and tier are its highest linked question score; no score above 0
    means not activated.

TestOverallAlignment: calculate_overall_alignment()
    Weighted average: overall = Σ(score × (priority/5)^exponent) / Σ(weights)
    Covers: equal-priority simple average, high-priority dominance, exponent
    amplification (1.0 vs 2.0), boundary behaviour at 0 and 100.

TestFactorEffect: factor_effect(); TestDriverBoundsTierBands: compute_driver_bounds()
    Helps or hurts is the sign of score × weight; driver bounds come from each factor's
    tierBands.Large.max over the questions that link it.

Why these tests exist
---------------------
- The static pipeline test (test_static_pipeline.py) proves the formulas are
  correct with hand-calculated values from fake data.
- These tests prove the pipeline works correctly with real config data.
  Expected values are derived from the config where possible, so config
  changes don't break them; formula changes do.
- A change to synergy thresholds or affectedDrivers in synergies.json would
  alter which drivers receive bonuses; TestSynergyBonuses catches that.
- A change to an affectedFactors impact direction in questions.json would flip a
  factor contribution; TestFactorAssessments catches that.

How the tests work
------------------
Session-scoped fixtures (tests/conftest.py) load real config data once from
data/*.json. Expected values are derived from the config data using the
same functions the engine uses (compute_driver_bounds, config lookups).
All float assertions use pytest.approx().

What is NOT covered
-------------------
- _interpret_factor_score: display-only string generation, no numerical contract.
- The driver assessment's overflow compression path (it needs base_score > 100,
  i.e. factor_adjustment > driver_max, which real config bounds make unlikely).
- Priority 0 ("not applicable") handling.
"""

import json
from pathlib import Path

import pytest

from src.engine.ai_failure import AnalysisFailed
from src.engine.calculator import (
    _calculate_synergy_bonuses,
    _normalize_yes_no_answer,
    calculate_driver_assessments,
    calculate_driver_difficulty,
    calculate_factor_assessments,
    calculate_overall_alignment,
    compute_driver_bounds,
    factor_effect,
    resolve_requirement_assessment,
)
from src.engine.driver_weights import factor_weights
from src.models.schema import DriverAssessment, FactorAssessment

# The readiness bands every model configuration carries; these tests change only the driver assessment.
READINESS = json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())["readiness"]
# The shipped drivers (data/drivers.json): they set the priority scale the overall weights divide by.
DRIVERS = json.loads((Path(__file__).resolve().parents[2] / "data" / "drivers.json").read_text())["drivers"]

# The scoring working a DriverAssessment carries; the overall alignment does not read it.
_WORKING = {
    "base_score": 50.0,
    "difficulty_impact": 1.0,
    "difficulty_divisor": 15.0,
    "driver_min": -80.0,
    "driver_max": 80.0,
    "synergy_bonus": 0.0,
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _resp(question_id: str, answer) -> dict:
    """Minimal response dict matching the calculator's duck-typed access."""
    return {"question_id": question_id, "answer": answer}


def _factors_list(factors_data):
    """Return the list of factor dicts from the fixture."""
    return factors_data["factors"]


def _fa_score(assessments, factor_id: str) -> float:
    """Extract score for a factor from a list of FactorAssessments."""
    return next(fa.score for fa in assessments if fa.factor_id == factor_id)


def _ai_every_link(all_questions, question_id: str, value: int, **overrides: int) -> dict:
    """Return AI contributions sizing every non-neutral 'yes' link of a question at ``value``.

    Per-factor ``overrides`` win. A test can target one factor without the others failing for lack of a
    magnitude (there is no configured fallback magnitude).
    """
    q = next(x for x in all_questions if x["id"] == question_id)
    linked = [f for f, e in q["affectedFactors"].items() if e["yes"]["impact"] != "neutral"]
    return _ai({f: overrides.get(f, value) for f in linked})


def _ai(values: dict) -> dict:
    """Return AI factor contributions for one question: {factor_id: value} -> engine contribution shape."""
    return {
        fid: {"tier": "Large" if v >= 7 else "Medium" if v >= 4 else "Small", "value": v} for fid, v in values.items()
    }


# ============================================================================
# Factor Assessment Tests
# ============================================================================


class TestFactorAssessments:
    """Factor scoring from question impacts."""

    def test_single_yes_answer_impacts_correct_factors(self, all_questions, factors_data):
        """WCQ001 yes decreases F001 and F007 (affectedFactors yes.impact): the AI magnitude is
        applied with the authored negative direction."""
        responses = [_resp("WCQ001", True)]
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions={"WCQ001": _ai({"F001": 5, "F007": 8})},
        )
        assert _fa_score(assessments, "F001") == pytest.approx(-5.0, abs=0.1)
        assert _fa_score(assessments, "F007") == pytest.approx(-8.0, abs=0.1)

    def test_single_no_answer_impacts_correct_factors(self, all_questions, factors_data):
        """WCQ001 no → F001 and F007 are positive 'no's, each credited at the
        factor's tier maximum (Large.max = 10). Targets F001/F007 only."""
        responses = [_resp("WCQ001", False)]
        assessments = calculate_factor_assessments(all_questions, responses, _factors_list(factors_data))
        # Both are positive 'no's → each earns its factor's tier maximum (10), the authored direction is increase.
        assert _fa_score(assessments, "F001") == pytest.approx(10.0, abs=0.1)
        assert _fa_score(assessments, "F007") == pytest.approx(10.0, abs=0.1)

    def test_unaffected_factors_stay_zero(self, all_questions, factors_data):
        """WCQ001 yes affects F001 and F007 only; others stay 0."""
        # WCQ001 yes only decreases F001 and F007 (affectedFactors).
        # All 8 factors are initialised to 0 by calculate_factor_assessments.
        responses = [_resp("WCQ001", True)]
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions={"WCQ001": _ai({"F001": 5, "F007": 8})},
        )
        # Factors not in WCQ001's impact map must remain at their
        # initialised value of 0, which proves impact isolation between factors.
        unaffected = {"F002", "F003", "F004", "F005", "F006", "F008"}
        for fid in unaffected:
            assert _fa_score(assessments, fid) == pytest.approx(
                0.0, abs=0.1
            ), f"{fid} should be 0 but got {_fa_score(assessments, fid)}"

    def test_multiple_answers_accumulate(self, all_questions, factors_data):
        """Impacts from multiple questions SUM on a shared factor, not overwrite.

        WCQ001 yes and WCQ002 yes both decrease F001: -5 + -6 = -11.
        This is the additive-accumulation behaviour the magnitude feature relies on.
        """
        responses = [_resp("WCQ001", True), _resp("WCQ002", True)]
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions={
                "WCQ001": _ai({"F001": 5, "F007": 8}),
                "WCQ002": _ai_every_link(all_questions, "WCQ002", 6),
            },
        )
        # Proves impacts from multiple questions sum, not overwrite.
        assert _fa_score(assessments, "F001") == pytest.approx(-11.0, abs=0.1)


# ============================================================================
# Dynamic factor scoring: AI contribution, ROC and the positive-"no" credit
# ============================================================================


class TestDynamicFactorScoring:
    """calculate_factor_assessments with optional AI factor_contributions and
    the positive-'no' credit: the accumulation is the same, only the source of the
    per-(question, factor) magnitude varies."""

    def test_ai_contribution_overrides_magnitude_keeps_sign(self, all_questions, factors_data):
        """WCQ001 yes decreases F001. An AI contribution of value 9 yields -9 (AI magnitude,
        authored negative direction), tagged source=ai."""
        responses = [_resp("WCQ001", True)]
        contribs = {"WCQ001": _ai_every_link(all_questions, "WCQ001", 5, F001=9)}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
        )
        assert _fa_score(assessments, "F001") == pytest.approx(-9.0, abs=0.01)
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "ai"

    def test_no_magnitude_source_raises(self, all_questions, factors_data):
        """A validated-path 'yes' with no AI value, override or ROC has no magnitude: there is no
        configured number to fall back on, so scoring fails loudly."""
        responses = [_resp("WCQ001", True)]
        with pytest.raises(AnalysisFailed) as exc:
            calculate_factor_assessments(all_questions, responses, _factors_list(factors_data))
        assert exc.value.causes[0].code == "no_magnitude"

    def test_every_contribution_carries_a_tier(self, all_questions, factors_data):
        """AI keeps its tier; a positive 'no' (tier maximum 10) is Large; a user override keeps the
        user's chosen tier rather than dropping it."""
        responses = [_resp("WCQ001", True), _resp("WCQ002", False)]
        contribs = {
            "WCQ001": {"F001": {"tier": "Medium", "value": 5}, "F007": {"tier": "Small", "value": 2, "override": True}},
        }
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
        )
        entries = {(c["question_id"], a.factor_id): c for a in assessments for c in a.contributing_questions}
        assert entries[("WCQ001", "F001")]["source"] == "ai"
        assert entries[("WCQ001", "F001")]["tier"] == "Medium"
        assert entries[("WCQ001", "F007")]["source"] == "user"
        assert entries[("WCQ001", "F007")]["tier"] == "Small"
        no_entries = [c for (qid, _), c in entries.items() if qid == "WCQ002"]
        assert no_entries and all(c["source"] == "tier_max_no" and c["tier"] == "Large" for c in no_entries)

    def test_unvalidated_yes_carries_roc_tier_and_roc_working(self, all_questions, factors_data):
        """An unvalidated 'yes' is sized by ROC (F001 = 7 on its JSON tier bands: 6 Large / 5 Medium / 5 Small
        examples), its tier is the band that magnitude falls in (Large, 7-10), and its magnitude_breakdown is the ROC working,
        not the positive-'no' tier-maximum breakdown (+10)."""
        f001_md = open("data/knowledge/factors/F001.md", encoding="utf-8").read()
        f007_md = open("data/knowledge/factors/F007.md", encoding="utf-8").read()
        responses = [_resp("WCQ001", True)]  # no severity_tier -> unvalidated
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_knowledge={"F001": f001_md, "F007": f007_md},
            unvalidated_roc=True,
        )
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "roc_unvalidated"
        assert entry["impact"] == pytest.approx(-7.0, abs=0.01)
        assert entry["tier"] == "Large"
        assert entry["magnitude_breakdown"]["result"] == 7
        assert "raw" in entry["magnitude_breakdown"] and "tier_max" not in entry["magnitude_breakdown"]

    def test_positive_no_uses_tier_max(self, all_questions, factors_data):
        """WCQ001 no → F001 is a positive 'no' (configured increase). The magnitude is
        the factor's tier maximum (F001 tierBands.Large.max = 10), with a positive sign:
        absence of harm is maximum readiness on the factor."""
        f001_md = open("data/knowledge/factors/F001.md", encoding="utf-8").read()
        responses = [_resp("WCQ001", False)]
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_knowledge={"F001": f001_md},
        )
        assert _fa_score(assessments, "F001") == pytest.approx(10.0, abs=0.01)
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "tier_max_no"

    def test_positive_no_tier_max_independent_of_knowledge(self, all_questions, factors_data):
        """The positive-'no' credit comes from the factor's tierBands (factors.json),
        not the knowledge file, so it is the tier maximum even with no knowledge
        supplied (it does not depend on example counts)."""
        responses = [_resp("WCQ001", False)]
        assessments = calculate_factor_assessments(all_questions, responses, _factors_list(factors_data))
        # F001 Large.max = 10; positive direction from affectedFactors.F001.no (increase).
        assert _fa_score(assessments, "F001") == pytest.approx(10.0, abs=0.01)
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "tier_max_no"

    def test_override_applies_on_no_answer_keeps_positive_sign(self, all_questions, factors_data):
        """A recorded user override applies to 'no' answers too.

        WCQ001 'no' → F001 is a positive 'no' (configured increase). A marked user override
        of value 9 yields +9 (override magnitude, configured positive sign kept),
        source=user."""
        responses = [_resp("WCQ001", False)]
        contribs = {"WCQ001": {"F001": {"tier": "Large", "value": 9, "override": True}}}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
        )
        assert _fa_score(assessments, "F001") == pytest.approx(9.0, abs=0.01)
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "user"

    def test_override_beats_tier_max_on_positive_no(self, all_questions, factors_data):
        """A recorded user override beats the tier maximum on a positive 'no': a user override
        wins over everything. The tier maximum applies when there is no override."""
        f001_md = open("data/knowledge/factors/F001.md", encoding="utf-8").read()
        responses = [_resp("WCQ001", False)]
        contribs = {"WCQ001": {"F001": {"tier": "Large", "value": 9, "override": True}}}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
            factor_knowledge={"F001": f001_md},
        )
        assert _fa_score(assessments, "F001") == pytest.approx(9.0, abs=0.01)
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "user"

    def test_positive_no_is_tier_max_not_ai(self, all_questions, factors_data):
        """A positive 'no' is credited at the factor's tier maximum, not AI-scored.
        An unmarked AI value must not beat the absence credit on a 'no' (the
        AI has no answer detail to judge a 'no'). Only a marked user override beats it."""
        f001_md = open("data/knowledge/factors/F001.md", encoding="utf-8").read()
        responses = [_resp("WCQ001", False)]
        # No 'override' marker → this is an AI-style value, which must be ignored
        # for a positive 'no'; the factor tier maximum supplies the magnitude instead.
        contribs = {"WCQ001": {"F001": {"tier": "Large", "value": 9}}}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
            factor_knowledge={"F001": f001_md},
        )
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "tier_max_no"
        # Score is the factor's Large-band max (F001 Large.max = 10), not the unmarked AI value of 9.
        assert entry["impact"] == pytest.approx(10.0, abs=0.01)

    def test_user_rationale_attached_to_override_entry(self, all_questions, factors_data):
        """A user override carries the user's free-text rationale through to the
        contributing_questions entry so the analysis UI can show it (with a
        'user set' label). Only user-sourced entries carry it."""
        responses = [_resp("WCQ001", False)]
        contribs = {
            "WCQ001": {
                "F001": {
                    "tier": "Large",
                    "value": 9,
                    "override": True,
                    "rationale": "No compute lock-in; portability enables switching.",
                }
            }
        }
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
        )
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "user"
        assert entry["rationale"] == "No compute lock-in; portability enables switching."

    def test_blank_user_rationale_not_attached(self, all_questions, factors_data):
        """A whitespace-only rationale is treated as none: no empty rationale key."""
        responses = [_resp("WCQ001", False)]
        contribs = {"WCQ001": {"F001": {"tier": "Large", "value": 9, "override": True, "rationale": "   "}}}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
        )
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert "rationale" not in entry

    def test_tier_max_breakdown_attached_on_overridden_positive_no(self, all_questions, factors_data):
        """On an overridden positive 'no', the tier-maximum working is still attached so the
        UI can show it as the basis ('you set +9; absence credit was +10'), even
        though the user override wins the applied number."""
        f001_md = open("data/knowledge/factors/F001.md", encoding="utf-8").read()
        responses = [_resp("WCQ001", False)]
        contribs = {"WCQ001": {"F001": {"tier": "Large", "value": 9, "override": True}}}
        assessments = calculate_factor_assessments(
            all_questions,
            responses,
            _factors_list(factors_data),
            factor_contributions=contribs,
            factor_knowledge={"F001": f001_md},
        )
        f001 = next(a for a in assessments if a.factor_id == "F001")
        entry = next(c for c in f001.contributing_questions if c["question_id"] == "WCQ001")
        assert entry["source"] == "user"
        assert "magnitude_breakdown" in entry
        assert isinstance(entry["magnitude_breakdown"].get("result"), int)


# ============================================================================
# Normalize Yes/No Tests
# ============================================================================


class TestNormalizeYesNo:
    """_normalize_yes_no_answer: the answer is a boolean; text is never read as Yes/No."""

    @pytest.mark.parametrize(
        "raw, expected",
        [
            (True, True),
            (False, False),
            ("yes", None),
            ("no", None),
            ("Yes", None),
            ("detailed notes about my compute", None),  # text is not an answer
            ("", None),
            (None, None),
        ],
        ids=[
            "bool-true",
            "bool-false",
            "str-yes",
            "str-no",
            "str-Yes",
            "str-detailed-notes",
            "str-empty",
            "none",
        ],
    )
    def test_normalize_yes_no_variations(self, raw, expected):
        assert _normalize_yes_no_answer(raw) is expected


# ============================================================================
# Synergy Tests
# ============================================================================


class TestSynergyBonuses:
    """Synergy rule evaluation."""

    def test_synergy_fires_when_thresholds_met(self, synergies_data):
        """SYN003 fires when F001>15 AND F002>5 → bonus 10.0 to DRV005 & DRV001.

        SYN003 conditions: F001 > 15, F002 > 5
        SYN003 bonus: 10.0, affectedDrivers: ["DRV005", "DRV001"]
        """
        factor_assessments = [
            FactorAssessment(
                factor_id="F001",
                score=20.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F002",
                score=10.0,
                contributing_questions=[],
                interpretation="",
            ),
            # Other factors at 0, below the thresholds for SYN001/SYN002
            FactorAssessment(
                factor_id="F003",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F004",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
        ]
        bonuses = _calculate_synergy_bonuses(factor_assessments, synergies_data["synergies"])
        # SYN003 applies to DRV005 and DRV001
        assert bonuses.get("DRV005", 0.0) == pytest.approx(10.0, abs=0.1)
        assert bonuses.get("DRV001", 0.0) == pytest.approx(10.0, abs=0.1)

    def test_synergy_does_not_fire_below_threshold(self, synergies_data):
        """F001=14 (NOT > 15) → SYN001/SYN003 don't fire; F004=0 → SYN002 doesn't fire."""
        # F001=14 is deliberately 1 below the > 15 threshold used by
        # SYN001 (F001>15, F004>10) and SYN003 (F001>15, F002>5).
        # SYN002 requires F003>10 and F004>10 — both are 0 here.
        # This tests strict inequality: 14 is NOT > 15.
        factor_assessments = [
            FactorAssessment(
                factor_id="F001",
                score=14.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F002",
                score=10.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F003",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F004",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
        ]
        bonuses = _calculate_synergy_bonuses(factor_assessments, synergies_data["synergies"])
        # No synergy fires → empty dict (no driver receives any bonus).
        assert bonuses == {}

    def test_synergy_targets_specific_drivers(self, synergies_data):
        """SYN001 fires → bonus to DRV005 and DRV003 only, not DRV002/DRV004.

        SYN001 conditions: F001 > 15, F004 > 10
        SYN001 bonus: 15.0, affectedDrivers: ["DRV005", "DRV003"]
        """
        # F001=20 (>15) and F004=15 (>10) satisfy SYN001.
        # F002=0 means SYN003 (F001>15, F002>5) does NOT fire.
        # F003=0 means SYN002 (F003>10, F004>10) does NOT fire.
        # Only SYN001 fires, targeting DRV005 and DRV003.
        factor_assessments = [
            FactorAssessment(
                factor_id="F001",
                score=20.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F002",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F003",
                score=0.0,
                contributing_questions=[],
                interpretation="",
            ),
            FactorAssessment(
                factor_id="F004",
                score=15.0,
                contributing_questions=[],
                interpretation="",
            ),
        ]
        bonuses = _calculate_synergy_bonuses(factor_assessments, synergies_data["synergies"])
        # SYN001 → DRV005=15.0, DRV003=15.0
        # Targeted drivers receive bonus; non-targeted drivers absent.
        assert "DRV005" in bonuses
        assert "DRV003" in bonuses
        assert bonuses.get("DRV002", 0.0) == pytest.approx(0.0, abs=0.1)
        assert bonuses.get("DRV004", 0.0) == pytest.approx(0.0, abs=0.1)

    def test_no_synergies_empty_config(self):
        """Empty synergies list returns {}."""
        # High factor score that would trigger synergies if any were configured.
        # Tests the guard clause: empty list and None both short-circuit to {}.
        factor_assessments = [
            FactorAssessment(
                factor_id="F001",
                score=50.0,
                contributing_questions=[],
                interpretation="",
            ),
        ]
        assert _calculate_synergy_bonuses(factor_assessments, []) == {}
        assert _calculate_synergy_bonuses(factor_assessments, None) == {}


# ============================================================================
# Driver Assessment Tests
# ============================================================================


class TestDriverAssessments:
    """Driver scoring, normalisation, difficulty and synergy bonus."""

    def _make_factor_assessments(self, score_map: dict) -> list:
        """Build FactorAssessments from {factor_id: score} dict."""
        return [
            FactorAssessment(factor_id=fid, score=score, contributing_questions=[], interpretation="")
            for fid, score in score_map.items()
        ]

    def _get_driver_assessment(self, assessments, driver_id):
        """Find a DriverAssessment by driver_id."""
        return next(da for da in assessments if da.driver_id == driver_id)

    def test_driver_score_from_factor_weights(self, drivers_data, model_config_data, all_questions, factors_data):
        """factor_adjustment = sum(score * weight) for known factor scores.

        Uses DRV001 weights from config. Expected adjustment is derived from
        the actual weights, not hardcoded.
        """
        factor_scores = {
            "F001": 10.0,
            "F002": 5.0,
            "F003": 0.0,
            "F004": 0.0,
            "F005": -10.0,
            "F006": 0.0,
            "F007": 0.0,
            "F008": 0.0,
        }
        fas = self._make_factor_assessments(factor_scores)

        driver_difficulty = {"DRV001": 1, "DRV002": 1, "DRV003": 1, "DRV004": 1, "DRV005": 1}
        driver_priority = {"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        da = self._get_driver_assessment(assessments, "DRV001")
        # Derive expected from config weights
        drv001 = next(d for d in drivers_data["drivers"] if d["id"] == "DRV001")
        expected = sum(factor_scores[fid] * w for fid, w in factor_weights(drv001).items())
        assert da.factor_adjustment == pytest.approx(expected, abs=0.01)

    def test_normalisation_midpoint(self, drivers_data, model_config_data, all_questions, factors_data):
        """factor_adjustment=0 → base_score=50.0 (midpoint of 0-100 range)."""
        # All 8 factor scores set to 0 → every driver's
        # factor_adjustment = Σ(0 × weight) = 0 regardless of weights.
        # This isolates the linear value function's neutral point.
        fas = self._make_factor_assessments({f"F{i:03d}": 0.0 for i in range(1, 9)})
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        # Factor_adjustment=0 → base_score = 50 + (0/max)*50 = 50.0
        # Every driver hits the exact midpoint, proving the value
        # function is centred correctly regardless of per-driver bounds.
        for da in assessments:
            assert da.base_score == pytest.approx(
                50.0, abs=0.1
            ), f"{da.driver_id} base_score should be 50 at zero adjustment"

    def test_normalisation_positive_adjustment(self, drivers_data, model_config_data, all_questions, factors_data):
        """Positive factor_adjustment → base_score > 50.

        Sets F001=20, others=0. Expected base_score derived from computed bounds.
        """
        fas = self._make_factor_assessments(
            {"F001": 20.0, "F002": 0.0, "F003": 0.0, "F004": 0.0, "F005": 0.0, "F006": 0.0, "F007": 0.0, "F008": 0.0}
        )
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        da = self._get_driver_assessment(assessments, "DRV002")
        # Derive expected from config
        drv002 = next(d for d in drivers_data["drivers"] if d["id"] == "DRV002")
        expected_adj = sum({"F001": 20.0}.get(fid, 0.0) * w for fid, w in factor_weights(drv002).items())
        bounds = compute_driver_bounds(drivers_data["drivers"], all_questions, [], factors_data["factors"])
        expected_base = 50 + (expected_adj / max(bounds["DRV002"]["max"], 1.0)) * 50

        assert da.factor_adjustment == pytest.approx(expected_adj, abs=0.01)
        assert da.base_score == pytest.approx(expected_base, abs=0.01)
        assert da.base_score > 50.0

    def test_normalisation_negative_adjustment(self, drivers_data, model_config_data, all_questions, factors_data):
        """Negative factor_adjustment → base_score proportionally below 50.

        Uses an F005 score WITHIN DRV001's computed bounds so the result exercises
        the real normalisation curve (not the 0-floor clamp). DRV001 has a negative
        weight on F005, so a positive F005 score yields a negative adjustment.
        """
        # DRV001 bounds.min is small (-5.0 with the config in data/); pick an F005 that lands the adjustment
        # inside [min, 0] so base_score is a genuine proportional value, not clamped.
        fas = self._make_factor_assessments(
            {"F001": 0.0, "F002": 0.0, "F003": 0.0, "F004": 0.0, "F005": 1.0, "F006": 0.0, "F007": 0.0, "F008": 0.0}
        )
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        da = self._get_driver_assessment(assessments, "DRV001")
        # Derive expected from config, mirroring _calculate_base_score including its [0,100] clamp.
        drv001 = next(d for d in drivers_data["drivers"] if d["id"] == "DRV001")
        expected_adj = sum({"F005": 1.0}.get(fid, 0.0) * w for fid, w in factor_weights(drv001).items())
        bounds = compute_driver_bounds(drivers_data["drivers"], all_questions, [], factors_data["factors"])
        raw_base = 50 + (expected_adj / max(abs(bounds["DRV001"]["min"]), 1.0)) * 50
        expected_base = max(0.0, min(100.0, raw_base))

        assert da.factor_adjustment == pytest.approx(expected_adj, abs=0.01)
        assert da.base_score == pytest.approx(expected_base, abs=0.01)
        assert da.base_score < 50.0

    def test_normalisation_clamps_to_0_100(self, drivers_data, model_config_data, all_questions, factors_data):
        """Extreme negative adjustment clamps base_score to 0 (not negative).

        Use large negative factor scores to push base_score below 0.
        """
        # Extreme factor scores (±200) far beyond any real config bounds.
        # F005=+200 with a negative F005 weight (DRV001: -0.8) pushes factor_adjustment
        # deeply negative; with the other factors at -200 the raw base_score formula
        # (50 + adjustment/|min| × 50) would go well below 0.
        fas = self._make_factor_assessments(
            {
                "F001": -200.0,
                "F002": -200.0,
                "F003": -200.0,
                "F004": -200.0,
                "F005": 200.0,
                "F006": -200.0,
                "F007": -200.0,
                "F008": -200.0,
            }
        )
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        # Hard floor at 0 and ceiling at 100 hold for all drivers.
        # This tests the max(0, min(100, base_score)) clamp in production code.
        for da in assessments:
            assert da.alignment_score >= 0.0, f"{da.driver_id} score below 0"
            assert da.alignment_score <= 100.0, f"{da.driver_id} score above 100"

    def test_difficulty_penalty_formula(self, drivers_data, model_config_data, all_questions, factors_data):
        """difficulty=5: penalty derived from config divisor.

        base_score = 50 (zero adjustment), alignment = 50 × 1/(1+5/divisor)
        """
        fas = self._make_factor_assessments({f"F{i:03d}": 0.0 for i in range(1, 9)})
        driver_difficulty = {d["id"]: 5 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        divisor = model_config_data["driver_assessment"]["difficulty_divisor"]
        expected_mult = 1.0 / (1.0 + 5 / divisor)
        expected_score = 50.0 * expected_mult
        for da in assessments:
            assert da.difficulty_impact == pytest.approx(expected_mult, abs=0.001)
            assert da.alignment_score == pytest.approx(expected_score, abs=0.01)

    def test_difficulty_1_minimal_penalty(self, drivers_data, model_config_data, all_questions, factors_data):
        """difficulty=1: minimal penalty derived from config divisor."""
        fas = self._make_factor_assessments({f"F{i:03d}": 0.0 for i in range(1, 9)})
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        divisor = model_config_data["driver_assessment"]["difficulty_divisor"]
        expected_mult = 1.0 / (1.0 + 1 / divisor)
        expected_score = 50.0 * expected_mult
        for da in assessments:
            assert da.difficulty_impact == pytest.approx(expected_mult, abs=0.001)
            assert da.alignment_score == pytest.approx(expected_score, abs=0.01)

    def test_difficulty_10_heavy_penalty(self, drivers_data, model_config_data, all_questions, factors_data):
        """difficulty=10: heavy penalty derived from config divisor."""
        fas = self._make_factor_assessments({f"F{i:03d}": 0.0 for i in range(1, 9)})
        driver_difficulty = {d["id"]: 10 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        assessments = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        divisor = model_config_data["driver_assessment"]["difficulty_divisor"]
        expected_mult = 1.0 / (1.0 + 10 / divisor)
        expected_score = 50.0 * expected_mult
        for da in assessments:
            assert da.difficulty_impact == pytest.approx(expected_mult, abs=0.001)
            assert da.alignment_score == pytest.approx(expected_score, abs=0.01)

    def test_synergy_bonus_included_in_adjustment(
        self, drivers_data, synergies_data, model_config_data, all_questions, factors_data
    ):
        """Driver with synergy bonus has higher factor_adjustment than without.

        SYN003: F001>15 AND F002>5 → bonus 10.0 to DRV005 and DRV001.
        With synergy, DRV001.factor_adjustment includes +10.0 bonus.
        """
        factor_scores = {
            "F001": 20.0,
            "F002": 10.0,
            "F003": 0.0,
            "F004": 0.0,
            "F005": 0.0,
            "F006": 0.0,
            "F007": 0.0,
            "F008": 0.0,
        }
        fas = self._make_factor_assessments(factor_scores)
        driver_difficulty = {d["id"]: 1 for d in drivers_data["drivers"]}
        driver_priority = {d["id"]: 3 for d in drivers_data["drivers"]}

        # With synergies
        with_syn = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=synergies_data["synergies"],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )
        # Without synergies
        without_syn = calculate_driver_assessments(
            drivers_data["drivers"],
            fas,
            driver_difficulty,
            driver_priority,
            synergies_config=[],
            model_config=model_config_data,
            questions=all_questions,
            factors=factors_data["factors"],
        )

        da_with = self._get_driver_assessment(with_syn, "DRV001")
        da_without = self._get_driver_assessment(without_syn, "DRV001")

        # SYN003 gives DRV001 a 10.0 bonus
        assert da_with.factor_adjustment == pytest.approx(da_without.factor_adjustment + 10.0, abs=0.1)
        assert da_with.synergy_bonus == pytest.approx(10.0, abs=0.1)


# ============================================================================
# Driver Difficulty Tests
# ============================================================================


class TestCompoundingDifficulty:
    """compounding_difficulty_k: diminishing-returns aggregation of requirement difficulties.

    DRV002 (Cost) is affected by both REQ001 (difficulty 10) and REQ002 (difficulty 9)
    per requirements.json, so it is the natural fixture for multi-requirement aggregation.
    """

    def _drv002(self, drivers_data, requirements_data, k):
        req_assessments = [
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 10,
                "informing_question_scores": {"WCQ001": 10},
            },
            {
                "requirement_id": "REQ002",
                "applicable": True,
                "difficulty_level": 9,
                "informing_question_scores": {"WCQ001": 9},
            },
        ]
        return calculate_driver_difficulty(
            requirements_data["requirements"],
            req_assessments,
            drivers_data["drivers"],
            compounding_k=k,
        )["DRV002"]

    def test_k_zero_gives_the_highest_difficulty(self, drivers_data, requirements_data):
        """k=0 (the default) gives 'highest wins' exactly:
        max(10, 9) = 10, both when k is passed explicitly and when it is omitted."""
        assert self._drv002(drivers_data, requirements_data, 0.0) == 10
        # Omitting compounding_k entirely gives the same result.
        omitted = calculate_driver_difficulty(
            requirements_data["requirements"],
            [
                {
                    "requirement_id": "REQ001",
                    "applicable": True,
                    "difficulty_level": 10,
                    "informing_question_scores": {"WCQ001": 10},
                },
                {
                    "requirement_id": "REQ002",
                    "applicable": True,
                    "difficulty_level": 9,
                    "informing_question_scores": {"WCQ001": 9},
                },
            ],
            drivers_data["drivers"],
        )["DRV002"]
        assert omitted == 10

    def test_k_one_is_the_plain_sum(self, drivers_data, requirements_data):
        """k=1 adds every affecting requirement at full weight: 10 + 9 = 19."""
        assert self._drv002(drivers_data, requirements_data, 1.0) == 19

    def test_intermediate_k_dampens_the_extra_requirement(self, drivers_data, requirements_data):
        """0<k<1 adds the second requirement with a shrinking weight:
        D = 10 + 0.5*9 = 14.5. The engine uses int(round(d)); Python's round is
        half-to-even, so 14.5 -> 14. The result is strictly between the max (10) and
        the sum (19), i.e. the extra requirement is dampened but still counts."""
        result = self._drv002(drivers_data, requirements_data, 0.5)
        assert result == 14
        assert 10 < result < 19

    def test_k_is_clamped_to_unit_interval(self, drivers_data, requirements_data):
        """Out-of-range k is clamped: k>1 behaves as 1 (sum), k<0 behaves as 0 (max)."""
        assert self._drv002(drivers_data, requirements_data, 5.0) == 19
        assert self._drv002(drivers_data, requirements_data, -3.0) == 10

    def test_single_requirement_is_unaffected_by_k(self, drivers_data, requirements_data):
        """A driver with only one affecting requirement yields that difficulty for every k
        (there is no second term to weight)."""
        one = [
            {
                "requirement_id": "REQ002",
                "applicable": True,
                "difficulty_level": 9,
                "informing_question_scores": {"WCQ001": 9},
            }
        ]
        for k in (0.0, 0.25, 0.5, 0.75, 1.0):
            # DRV002 is affected by REQ002 alone here.
            got = calculate_driver_difficulty(
                requirements_data["requirements"],
                one,
                drivers_data["drivers"],
                compounding_k=k,
            )["DRV002"]
            assert got == 9, f"k={k} changed a single-requirement driver"


class TestDriverDifficulty:
    """calculate_driver_difficulty from requirement assessments."""

    def test_max_difficulty_per_driver(self, drivers_data, requirements_data):
        """Two requirements affecting same driver: highest difficulty wins.

        REQ001 (difficulty 10) affects DRV001, DRV002, DRV004, DRV005.
        REQ002 (difficulty 9) affects DRV002, DRV004, DRV005.
        DRV002 should get max(10, 9) = 10.
        """
        # REQ001 and REQ002 both affect DRV002 (Cost) but with different
        # difficulty levels. This exercises the max() aggregation path.
        # requirements.json REQ001.affectedDrivers = ["DRV001", "DRV002", "DRV004", "DRV005"]
        # requirements.json REQ002.affectedDrivers = ["DRV002", "DRV004", "DRV005"]
        req_assessments = [
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 10,
                "informing_question_scores": {"WCQ001": 10},
            },
            {
                "requirement_id": "REQ002",
                "applicable": True,
                "difficulty_level": 9,
                "informing_question_scores": {"WCQ001": 9},
            },
        ]
        result = calculate_driver_difficulty(
            requirements_data["requirements"],
            req_assessments,
            drivers_data["drivers"],
        )
        # DRV002 difficulty = max(10, 9) = 10
        # Highest difficulty wins, not latest or sum.
        assert result["DRV002"] == 10

    def test_unmatched_drivers_get_default(self, drivers_data, requirements_data):
        """Drivers not affected by any applicable requirement get the default difficulty 0.

        REQ002 only affects DRV002, DRV004 and DRV005. All other drivers should remain at default 0.
        """
        # Only REQ002 is applicable. A latency target is paid for in edge/CDN/multi-region
        # cost (DRV002) and obstructs multi-cloud (DRV005: every inter-cloud hop eats the budget),
        # which also makes regulator-driven multi-cloud harder (DRV004); it never lands on
        # Performance, the goal it serves.
        # requirements.json REQ002.affectedDrivers = ["DRV002", "DRV004", "DRV005"]
        # The other drivers are never mentioned → they keep the initial default_difficulty=0.
        req_assessments = [
            {
                "requirement_id": "REQ002",
                "applicable": True,
                "difficulty_level": 9,
                "informing_question_scores": {"WCQ001": 9},
            },
        ]
        result = calculate_driver_difficulty(
            requirements_data["requirements"],
            req_assessments,
            drivers_data["drivers"],
        )
        # DRV002, DRV004 and DRV005 get REQ002's difficulty; others stay at default 0
        # (no requirement detected → no difficulty → no penalty downstream).
        assert result["DRV002"] == 9
        assert result["DRV004"] == 9
        assert result["DRV005"] == 9
        assert result["DRV001"] == 0
        assert result["DRV003"] == 0

    def test_non_applicable_requirement_ignored(self, drivers_data, requirements_data):
        """applicable=False → doesn't affect difficulty.

        REQ001 affects DRV001/DRV002/DRV004/DRV005 but is not applicable.
        All drivers should remain at default 0.
        """
        # REQ001 has difficulty 10 and affects 4 drivers, but
        # applicable=False means the loop skips it entirely.
        req_assessments = [
            {"requirement_id": "REQ001", "applicable": False, "difficulty_level": 10},
        ]
        result = calculate_driver_difficulty(
            requirements_data["requirements"],
            req_assessments,
            drivers_data["drivers"],
        )
        # Every driver stays at default_difficulty=0 because the only
        # requirement assessment was not applicable, which proves the guard clause works.
        for driver in drivers_data["drivers"]:
            assert result[driver["id"]] == 0


class TestRequirementDifficultyFromQuestionScores:
    """The calculation derives a requirement's difficulty from its linked question scores."""

    def test_highest_linked_question_score_wins(self):
        # Three links; the reviewed per-question scores are the source of truth, not the
        # stale difficulty_level the caller sent (9).
        resolved = resolve_requirement_assessment(
            {
                "applicable": True,
                "difficulty_level": 9,
                "difficulty_tier": "Large",
                "informing_question_scores": {"Q1": 3, "Q2": 6, "Q3": 5},
                "informing_question_tiers": {"Q1": "Small", "Q2": "Medium", "Q3": "Medium"},
            }
        )
        # The highest score (Q2) sets both the difficulty and the tier.
        assert resolved == {"applicable": True, "difficulty_level": 6, "difficulty_tier": "Medium"}

    def test_every_link_removed_means_not_activated(self):
        # The user unlinked every question (no linked questions, no scores); the AI's original
        # difficulty (8) is still on the row.
        resolved = resolve_requirement_assessment(
            {
                "applicable": True,
                "difficulty_level": 8,
                "informing_questions": [],
                "informing_question_scores": {},
            }
        )
        assert resolved == {"applicable": False, "difficulty_level": 0, "difficulty_tier": None}

    def test_not_set_links_are_ignored(self):
        # The only links are Not Set (score 0), so nothing is set yet.
        resolved = resolve_requirement_assessment(
            {
                "applicable": True,
                "informing_question_scores": {"Q1": 0, "Q2": 0},
            }
        )
        assert resolved["applicable"] is False and resolved["difficulty_level"] == 0

    def test_linked_questions_without_scores_are_not_activated(self):
        # Linked questions but no score above 0: the stored difficulty_level is not used.
        resolved = resolve_requirement_assessment(
            {
                "applicable": True,
                "difficulty_level": 9,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {},
            }
        )
        assert resolved == {"applicable": False, "difficulty_level": 0, "difficulty_tier": None}

    def test_driver_takes_the_derived_difficulty(self, drivers_data, requirements_data):
        # REQ011 (affects DRV002) arrives with a stale difficulty_level 9 but linked scores 2 and 4;
        # REQ013 (affects DRV002) had every link removed.
        result = calculate_driver_difficulty(
            requirements_data["requirements"],
            [
                {
                    "requirement_id": "REQ011",
                    "applicable": True,
                    "difficulty_level": 9,
                    "informing_question_scores": {"Q1": 2, "Q2": 4},
                },
                {
                    "requirement_id": "REQ013",
                    "applicable": True,
                    "difficulty_level": 10,
                    "informing_questions": [],
                    "informing_question_scores": {},
                },
            ],
            drivers_data["drivers"],
        )
        # Cost takes REQ011's highest linked score; the unlinked REQ013 adds nothing.
        assert result["DRV002"] == 4


# ============================================================================
# Overall Alignment Score Tests
# ============================================================================


class TestOverallAlignment:
    """Weighted average with priority exponent."""

    def _make_driver_assessments(self, scores: dict) -> list:
        """Build DriverAssessments from {driver_id: alignment_score}."""
        return [
            DriverAssessment(
                **_WORKING,
                driver_id=did,
                difficulty=1,
                priority=3,
                factor_adjustment=0.0,
                alignment_score=score,
            )
            for did, score in scores.items()
        ]

    def test_equal_priorities_simple_average(self):
        """All priority 3 → equal weights → overall = mean of driver scores.

        Scores: DRV001=60, DRV002=70, DRV003=80, DRV004=50, DRV005=40
        All priority 3 → weight = (3/5)^1.0 = 0.6 each.
        overall = (60+70+80+50+40) * 0.6 / (5 * 0.6) = 300/5 = 60.0
        """
        # All 5 drivers at priority 3, so every weight is identical.
        # When weights are equal, the weighted average reduces to arithmetic mean.
        scores = {
            "DRV001": 60.0,
            "DRV002": 70.0,
            "DRV003": 80.0,
            "DRV004": 50.0,
            "DRV005": 40.0,
        }
        priorities = {did: 3 for did in scores}
        das = self._make_driver_assessments(scores)

        config = {"driver_assessment": {"priority_exponent": 1.0}, "readiness": READINESS}
        result = calculate_overall_alignment(das, priorities, DRIVERS, model_config=config)
        # (60+70+80+50+40) / 5 = 300/5 = 60.0
        # The 0.6 weights cancel in numerator and denominator.
        assert result.overall_score == pytest.approx(60.0, abs=0.1)

    def test_high_priority_dominates(self):
        """Priority 5 driver with score 80 + priority 1 with score 20 → closer to 80.

        DRV001: score=80, priority=5 → weight = (5/5)^1.0 = 1.0
        DRV002: score=20, priority=1 → weight = (1/5)^1.0 = 0.2

        overall = (80*1.0 + 20*0.2) / (1.0 + 0.2) = (80 + 4) / 1.2 = 70.0
        """
        # Two drivers with a 4:1 priority ratio and opposite scores.
        # This tests that high-priority drivers dominate the weighted average.
        das = [
            DriverAssessment(
                **_WORKING,
                driver_id="DRV001",
                difficulty=1,
                priority=5,
                factor_adjustment=0.0,
                alignment_score=80.0,
            ),
            DriverAssessment(
                **_WORKING,
                driver_id="DRV002",
                difficulty=1,
                priority=1,
                factor_adjustment=0.0,
                alignment_score=20.0,
            ),
        ]
        priorities = {"DRV001": 5, "DRV002": 1}
        config = {"driver_assessment": {"priority_exponent": 1.0}, "readiness": READINESS}

        result = calculate_overall_alignment(das, priorities, DRIVERS, model_config=config)
        # (80×1.0 + 20×0.2) / (1.0 + 0.2) = 84/1.2 = 70.0
        assert result.overall_score == pytest.approx(70.0, abs=0.1)
        # Result is pulled toward the high-priority driver (80),
        # not the midpoint (50) of the two scores.
        assert result.overall_score > 60.0

    def test_priority_exponent_amplifies_differences(self):
        """exponent 2.0 vs 1.0: bigger spread between high/low priority.

        DRV001: score=80, priority=5
        DRV002: score=20, priority=1

        Exponent 1.0:
          w1 = (5/5)^1 = 1.0, w2 = (1/5)^1 = 0.2
          overall = (80 + 4) / 1.2 = 70.0

        Exponent 2.0:
          w1 = (5/5)^2 = 1.0, w2 = (1/5)^2 = 0.04
          overall = (80*1.0 + 20*0.04) / (1.0 + 0.04) = 80.8 / 1.04 ≈ 77.69
        """
        # Identical driver scores and priorities, only the exponent differs.
        # This isolates the exponent's effect on weight spread.
        das = [
            DriverAssessment(
                **_WORKING,
                driver_id="DRV001",
                difficulty=1,
                priority=5,
                factor_adjustment=0.0,
                alignment_score=80.0,
            ),
            DriverAssessment(
                **_WORKING,
                driver_id="DRV002",
                difficulty=1,
                priority=1,
                factor_adjustment=0.0,
                alignment_score=20.0,
            ),
        ]
        priorities = {"DRV001": 5, "DRV002": 1}

        config_1 = {"driver_assessment": {"priority_exponent": 1.0}, "readiness": READINESS}
        config_2 = {"driver_assessment": {"priority_exponent": 2.0}, "readiness": READINESS}

        result_1 = calculate_overall_alignment(das, priorities, DRIVERS, model_config=config_1)
        result_2 = calculate_overall_alignment(das, priorities, DRIVERS, model_config=config_2)

        # At exponent 1.0: weights 1.0 and 0.2 → (80+4)/1.2 = 70.0
        assert result_1.overall_score == pytest.approx(70.0, abs=0.1)
        # At exponent 2.0: weights 1.0 and 0.04 → 80.8/1.04 ≈ 77.69
        assert result_2.overall_score == pytest.approx(77.69, abs=0.2)
        # Higher exponent amplifies priority differences, pulling
        # the result closer to the high-priority driver's score (80).
        assert result_2.overall_score > result_1.overall_score

    def test_overall_score_bounded(self):
        """Overall score stays in 0-100 regardless of inputs."""
        # All 5 drivers at the extremes (100 and 0) with maximum priority.
        # If the weighted average or rounding introduced drift, these would catch it.
        das_high = self._make_driver_assessments({f"DRV{i:03d}": 100.0 for i in range(1, 6)})
        das_low = self._make_driver_assessments({f"DRV{i:03d}": 0.0 for i in range(1, 6)})
        priorities = {f"DRV{i:03d}": 5 for i in range(1, 6)}
        config = {"driver_assessment": {"priority_exponent": 1.0}, "readiness": READINESS}

        result_high = calculate_overall_alignment(das_high, priorities, DRIVERS, model_config=config)
        result_low = calculate_overall_alignment(das_low, priorities, DRIVERS, model_config=config)

        # Weighted average of all-100s = 100, all-0s = 0.
        # Also verifies no off-by-one or floating point drift outside [0, 100].
        assert 0.0 <= result_high.overall_score <= 100.0
        assert 0.0 <= result_low.overall_score <= 100.0
        assert result_high.overall_score == pytest.approx(100.0, abs=0.1)
        assert result_low.overall_score == pytest.approx(0.0, abs=0.1)


class TestFactorEffect:
    """Helps / hurts is the sign of factor score x weight, never the weight's sign alone."""

    def test_same_signs_help_different_signs_hurt_zero_none(self):
        assert factor_effect(-8, -0.8) == "helps"  # Data Gravity present -> Performance (co-location)
        assert factor_effect(-8, 0.8) == "hurts"  # Data Gravity present -> Cost
        assert factor_effect(5, 0.5) == "helps"
        assert factor_effect(5, -0.5) == "hurts"
        assert factor_effect(0, 0.8) == "none"
        assert factor_effect(-8, 0) == "none"


class TestDriverBoundsTierBands:
    """compute_driver_bounds derives the normalisation envelope from the factor's reachable
    tier ceiling (tierBands.Large.max), carrying each linked question's configured direction
    (questions.json holds no magnitudes). The bound must cover the scores the engine can produce."""

    QUESTIONS = [
        # F1 is positive on Yes in Q1 and Q2 (two linked questions); F2 positive on Yes in Q1 only.
        {
            "id": "Q1",
            "affectedFactors": {
                "F1": {"yes": {"impact": "increase"}, "no": {"impact": "decrease"}},
                "F2": {"yes": {"impact": "increase"}, "no": {"impact": "decrease"}},
            },
        },
        {"id": "Q2", "affectedFactors": {"F1": {"yes": {"impact": "increase"}, "no": {"impact": "decrease"}}}},
    ]
    DRIVERS = [
        {
            "id": "DX",
            "factorWeights": {"F1": {"weight": 1.0, "rationale": ""}, "F2": {"weight": -0.5, "rationale": ""}},
        },
    ]

    def test_ceiling_comes_from_tier_bands_not_default_impact(self):
        """With a factor whose Large.max is 8, each linked question contributes ±8, not the
        authored direction alone (there is no authored magnitude)."""
        factors = [
            {"id": "F1", "tierBands": {"Large": {"min": 6, "max": 8}}},
            {"id": "F2", "tierBands": {"Large": {"min": 7, "max": 10}}},
        ]
        b = compute_driver_bounds(self.DRIVERS, self.QUESTIONS, [], factors)["DX"]
        # F1 reachable: Q1 ±8, Q2 ±8 -> best +16, worst -16 ; weight +1.0 -> max +16, min -16
        # F2 reachable: Q1 ±10 -> best +10, worst -10 ; weight -0.5 -> max 5, min -5 (sign flip)
        assert b["max"] == pytest.approx(16 + 5, abs=0.01)  # 21.0
        assert b["min"] == pytest.approx(-16 + -5, abs=0.01)  # -21.0

    def test_synergy_added_to_max_only(self):
        # F1: Q1 ±10 + Q2 ±10 -> ±20 ; weight 1 -> max 20, min -20. F2: Q1 ±10 ; weight -0.5 -> ±5.
        factors = [
            {"id": "F1", "tierBands": {"Large": {"min": 7, "max": 10}}},
            {"id": "F2", "tierBands": {"Large": {"min": 7, "max": 10}}},
        ]
        syn = [{"bonus": 7.0, "affectedDrivers": ["DX"]}]
        b = compute_driver_bounds(self.DRIVERS, self.QUESTIONS, syn, factors)["DX"]
        assert b["max"] == pytest.approx(25.0 + 7.0, abs=0.01)
        assert b["min"] == pytest.approx(-25.0, abs=0.01)

    def test_only_linked_questions_contribute(self):
        """A factor is only summed over questions whose affectedFactors links it."""
        factors = [
            {"id": "F1", "tierBands": {"Large": {"min": 7, "max": 10}}},
            {"id": "F2", "tierBands": {"Large": {"min": 7, "max": 10}}},
        ]
        drivers = [{"id": "DY", "factorWeights": {"F1": {"weight": 1.0, "rationale": ""}}}]
        # F1 is linked by Q1 and Q2 only -> ±10 each -> max 20. A third unlinked question adds nothing.
        qs = self.QUESTIONS + [
            {"id": "Q3", "affectedFactors": {"F2": {"yes": {"impact": "increase"}, "no": {"impact": "decrease"}}}}
        ]
        b = compute_driver_bounds(drivers, qs, [], factors)["DY"]
        assert b["max"] == pytest.approx(20.0, abs=0.01)
