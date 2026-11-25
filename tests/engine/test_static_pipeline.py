"""Static pipeline test: fake data, hand-calculated expected outputs.

Proves the scoring engine math is correct independent of any config files.
All inputs are hardcoded in this file. All expected outputs are hand-calculated
from those inputs. If a formula changes, this test breaks.

Pipeline under test:
  question answers → factor scores → compute bounds → driver scores
  → difficulty penalty → overall alignment

Also tests calculation functions in isolation:
  synergy bonuses, driver difficulty, gravity (per-provider score),
  migration complexity and the leaving cost
"""

import json
from pathlib import Path

import pytest

from src.engine.ai_failure import AnalysisFailed
from src.engine.calculator import (
    _calculate_synergy_bonuses,
    calculate_driver_assessments,
    calculate_driver_difficulty,
    calculate_factor_assessments,
    calculate_overall_alignment,
    compute_driver_bounds,
)
from src.engine.gravity_extractor import extract_comprehensive_gravity, max_possible_gravity
from src.engine.provider_gravity_summary import _calculate_migration_complexity
from src.models.schema import FactorAssessment

# ============================================================================
# Static test data: completely self-contained, no config files
# ============================================================================


def _link(yes: str, no: str) -> dict:
    """One authored question -> factor link: the direction of each answer."""
    return {"yes": {"impact": yes}, "no": {"impact": no}}


QUESTIONS = [
    {
        "id": "Q1",
        "text": "Test question 1",
        "responseType": "yes_no",
        "affectedFactors": {"FA": _link("increase", "decrease"), "FB": _link("decrease", "increase")},
    },
    {
        "id": "Q2",
        "text": "Test question 2",
        "responseType": "yes_no",
        "affectedFactors": {"FA": _link("decrease", "increase"), "FB": _link("increase", "decrease")},
    },
    {
        "id": "Q3",
        "text": "Test question 3",
        "responseType": "yes_no",
        "affectedFactors": {"FB": _link("increase", "decrease")},
    },
]

_BANDS = {"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}

FACTORS = [
    {"id": "FA", "name": "Factor A", "tierBands": _BANDS},
    {"id": "FB", "name": "Factor B", "tierBands": _BANDS},
]

# The magnitudes the analysis supplies (config holds only directions): AI values for
# the 'yes' answers and for Q2's negative 'no' on FB. Q2's positive 'no' on FA needs none: it
# earns the factor's tier maximum.
CONTRIBUTIONS = {
    "Q1": {"FA": {"tier": "Large", "value": 10}, "FB": {"tier": "Medium", "value": 5}},
    "Q2": {"FB": {"tier": "Small", "value": 2}},
    "Q3": {"FB": {"tier": "Medium", "value": 4}},
}

DRIVERS = [
    {
        "id": "D1",
        "name": "Driver 1",
        "description": "Test driver 1",
        "priorityRange": {"min": 1, "max": 5},
        "factorWeights": {"FA": {"weight": 0.5, "rationale": ""}, "FB": {"weight": -0.3, "rationale": ""}},
    },
    {
        "id": "D2",
        "name": "Driver 2",
        "description": "Test driver 2",
        "priorityRange": {"min": 1, "max": 5},
        "factorWeights": {"FA": {"weight": 0.4, "rationale": ""}, "FB": {"weight": 0.6, "rationale": ""}},
    },
]

SYNERGIES = [
    {
        "id": "SYN1",
        "name": "Test synergy",
        "conditions": [{"factorId": "FA", "operator": ">", "threshold": 5}],
        "bonus": 5.0,
        "affectedDrivers": ["D1"],
    },
]

# Answers: Q1=Yes, Q2=No, Q3=Yes
RESPONSES = [
    {"question_id": "Q1", "answer": True},
    {"question_id": "Q2", "answer": False},
    {"question_id": "Q3", "answer": True},
]

PRIORITIES = {"D1": 5, "D2": 3}
DIFFICULTY = {"D1": 1, "D2": 5}
DIVISOR = 20
EXPONENT = 1.0
# The readiness bands every model configuration carries; these tests change only the driver assessment.
READINESS = json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())["readiness"]
MODEL_CONFIG = {
    "driver_assessment": {"difficulty_divisor": DIVISOR, "priority_exponent": EXPONENT},
    "readiness": READINESS,
}
# The gravity section the gravity tests use: scale 20 on the bands the factors use.
GRAVITY_CONFIG = {"gravity": {"scale": 20, "tier_bands": _BANDS}}


# ============================================================================
# Hand-calculated expected values
# ============================================================================
#
# Step 1: Factor scores (additive from question impacts)
#   Q1=Yes: FA += 10,  FB += -5   (AI values 10 and 5; directions increase / decrease)
#   Q2=No:  FA += 10,  FB += -2   (FA is a POSITIVE 'no' → tier maximum 10;
#                                   FB 'no' decreases, AI value 2 → -2)
#   Q3=Yes: FA += 0,   FB += 4
#   ─────────────────────────────
#   FA = 10 + 10     = 20
#   FB = -5 + -2 + 4 = -3
#   (A positive 'no', the absence of the harm, earns the factor's tier maximum.
#    FA/FB Large.max = 10.)
#
# Step 2: Compute driver bounds
#   The bound is the reachable tier envelope, see Step 4 / EXPECTED_BOUNDS.
#
# Step 3: Driver factor adjustments
#   D1: FA*0.5 + FB*(-0.3) = 20*0.5 + (-3)*(-0.3) = 10.0 + 0.9 = 10.9
#       Synergy: FA=20 > 5 → fires → +5.0
#       Total: 10.9 + 5.0 = 15.9
#
#   D2: FA*0.4 + FB*0.6 = 20*0.4 + (-3)*0.6 = 8.0 + (-1.8) = 6.2
#       No synergy for D2
#       Total: 6.2
#
# Step 4: Base scores (linear value function)
#   The driver bound is the reachable envelope: per factor, the tier ceiling (Large.max,
#   default 10) carrying each linked question's authored sign, × driver weight.
#   D1: adjustment=15.9, max=24.0 → base = 50 + (15.9/24.0)*50 = 50 + 33.1250 = 83.1250
#   D2: adjustment=6.2,  max=26.0 → base = 50 + (6.2/26.0)*50  = 50 + 11.9231 = 61.9231
#
# Step 5: Difficulty penalty: score × 1/(1 + difficulty/divisor)
#   D1: difficulty=1, divisor=20 → mult = 1/(1+1/20) = 1/1.05 = 0.952381
#       alignment = 83.1250 * 0.952381 = 79.1667
#   D2: difficulty=5, divisor=20 → mult = 1/(1+5/20) = 1/1.25 = 0.8
#       alignment = 61.9231 * 0.8 = 49.5385
#
# Step 6: Overall alignment (weighted average)
#   D1: priority=5 → weight = (5/5)^1.0 = 1.0
#   D2: priority=3 → weight = (3/5)^1.0 = 0.6
#   overall = (79.1667*1.0 + 49.5385*0.6) / (1.0 + 0.6)
#           = (79.1667 + 29.7231) / 1.6
#           = 108.8897 / 1.6
#           = 68.0561 -> shown and used as 68.1 (rounded to one decimal before band and gate)

EXPECTED_FACTOR_SCORES = {"FA": 20.0, "FB": -3.0}

# Bounds use the reachable tier envelope (ceiling 10 per linked question, authored sign):
#   FA best = +10 (Q1) + +10 (Q2) = 20 ; FA worst = -10 + -10 = -20
#   FB best = +10 (Q1) + +10 (Q2) + +10 (Q3) = 30 ; FB worst = -10 -10 -10 = -30
#   D1 (FA 0.5, FB -0.3): max = max(20*.5,-20*.5)+max(30*-.3,-30*-.3) = 10 + 9 = 19 ; +5 synergy = 24
#                         min = -10 + -9 = -19
#   D2 (FA 0.4, FB 0.6):  max = max(20*.4,-20*.4)+max(30*.6,-30*.6) = 8 + 18 = 26 ; min = -8 + -18 = -26
EXPECTED_BOUNDS = {
    "D1": {"min": -19.0, "max": 24.0},
    "D2": {"min": -26.0, "max": 26.0},
}

EXPECTED_D1_ADJUSTMENT = 15.9  # 10.9 base + 5.0 synergy
EXPECTED_D2_ADJUSTMENT = 6.2

EXPECTED_D1_BASE = 83.1250
EXPECTED_D2_BASE = 61.9231

EXPECTED_D1_ALIGNMENT = 79.1667
EXPECTED_D2_ALIGNMENT = 49.5385

EXPECTED_OVERALL = 68.1  # 68.0561 rounded once to the shown precision


# ============================================================================
# Tests
# ============================================================================


class TestStaticPipeline:
    """Full pipeline with fake data. Every expected value is hand-calculated."""

    def test_factor_scores(self):
        """Question answers produce expected factor scores."""
        assessments = calculate_factor_assessments(QUESTIONS, RESPONSES, FACTORS, factor_contributions=CONTRIBUTIONS)
        scores = {fa.factor_id: fa.score for fa in assessments}
        assert scores["FA"] == pytest.approx(EXPECTED_FACTOR_SCORES["FA"], abs=0.01)
        assert scores["FB"] == pytest.approx(EXPECTED_FACTOR_SCORES["FB"], abs=0.01)

    def test_compute_bounds(self):
        """Bounds derived from questions, drivers, synergies match hand calc."""
        bounds = compute_driver_bounds(DRIVERS, QUESTIONS, SYNERGIES, FACTORS)
        assert bounds["D1"]["min"] == pytest.approx(EXPECTED_BOUNDS["D1"]["min"], abs=0.01)
        assert bounds["D1"]["max"] == pytest.approx(EXPECTED_BOUNDS["D1"]["max"], abs=0.01)
        assert bounds["D2"]["min"] == pytest.approx(EXPECTED_BOUNDS["D2"]["min"], abs=0.01)
        assert bounds["D2"]["max"] == pytest.approx(EXPECTED_BOUNDS["D2"]["max"], abs=0.01)

    def test_full_pipeline(self):
        """Full pipeline: answers → factors → bounds → drivers → overall."""
        # Factor assessments
        fas = calculate_factor_assessments(QUESTIONS, RESPONSES, FACTORS, factor_contributions=CONTRIBUTIONS)

        # Driver assessments
        das = calculate_driver_assessments(
            DRIVERS,
            fas,
            DIFFICULTY,
            PRIORITIES,
            synergies_config=SYNERGIES,
            model_config=MODEL_CONFIG,
            questions=QUESTIONS,
            factors=FACTORS,
        )

        d1 = next(da for da in das if da.driver_id == "D1")
        d2 = next(da for da in das if da.driver_id == "D2")

        # Factor adjustments (includes synergy bonus)
        assert d1.factor_adjustment == pytest.approx(EXPECTED_D1_ADJUSTMENT, abs=0.01)
        assert d2.factor_adjustment == pytest.approx(EXPECTED_D2_ADJUSTMENT, abs=0.01)

        # Synergy bonus isolated
        assert d1.synergy_bonus == pytest.approx(5.0, abs=0.01)
        assert d2.synergy_bonus == pytest.approx(0.0, abs=0.01)

        # Base scores (before difficulty)
        assert d1.base_score == pytest.approx(EXPECTED_D1_BASE, abs=0.01)
        assert d2.base_score == pytest.approx(EXPECTED_D2_BASE, abs=0.01)

        # Alignment scores (after difficulty)
        assert d1.alignment_score == pytest.approx(EXPECTED_D1_ALIGNMENT, abs=0.01)
        assert d2.alignment_score == pytest.approx(EXPECTED_D2_ALIGNMENT, abs=0.01)

        # Computed bounds stored on the assessment
        assert d1.driver_min == pytest.approx(EXPECTED_BOUNDS["D1"]["min"], abs=0.01)
        assert d1.driver_max == pytest.approx(EXPECTED_BOUNDS["D1"]["max"], abs=0.01)
        assert d2.driver_min == pytest.approx(EXPECTED_BOUNDS["D2"]["min"], abs=0.01)
        assert d2.driver_max == pytest.approx(EXPECTED_BOUNDS["D2"]["max"], abs=0.01)

        # Overall alignment
        result = calculate_overall_alignment(
            das,
            PRIORITIES,
            DRIVERS,
            model_config=MODEL_CONFIG,
        )
        assert result.overall_score == pytest.approx(EXPECTED_OVERALL, abs=0.01)


# ============================================================================
# Static synergy bonus test
# ============================================================================


class TestStaticSynergyBonuses:
    """Synergy condition evaluation with fully static rules."""

    SYNERGIES = [
        {
            "id": "S1",
            "conditions": [
                {"factorId": "X", "operator": ">", "threshold": 10},
                {"factorId": "Y", "operator": ">", "threshold": 5},
            ],
            "bonus": 8.0,
            "affectedDrivers": ["DA", "DB"],
        },
    ]

    def _fa(self, scores: dict) -> list:
        return [
            FactorAssessment(factor_id=fid, score=s, contributing_questions=[], interpretation="")
            for fid, s in scores.items()
        ]

    def test_fires_when_both_conditions_met(self):
        """X=15 > 10 AND Y=8 > 5 → bonus 8.0 to DA and DB."""
        bonuses = _calculate_synergy_bonuses(self._fa({"X": 15, "Y": 8}), self.SYNERGIES)
        assert bonuses["DA"] == pytest.approx(8.0, abs=0.01)
        assert bonuses["DB"] == pytest.approx(8.0, abs=0.01)

    def test_does_not_fire_when_one_condition_fails(self):
        """X=15 > 10 but Y=5 NOT > 5 → no bonus."""
        bonuses = _calculate_synergy_bonuses(self._fa({"X": 15, "Y": 5}), self.SYNERGIES)
        assert bonuses == {}

    def test_does_not_fire_below_threshold(self):
        """X=10 NOT > 10 → no bonus (strict inequality)."""
        bonuses = _calculate_synergy_bonuses(self._fa({"X": 10, "Y": 8}), self.SYNERGIES)
        assert bonuses == {}


# ============================================================================
# Static driver difficulty test
# ============================================================================


class TestStaticDriverDifficulty:
    """Max-difficulty-wins logic with static requirements and assessments."""

    REQUIREMENTS = [
        {"id": "R1", "affectedDrivers": ["DA", "DB"], "text": "r1", "category": "c", "difficultyLevel": 5},
        {"id": "R2", "affectedDrivers": ["DA"], "text": "r2", "category": "c", "difficultyLevel": 8},
        {"id": "R3", "affectedDrivers": ["DC"], "text": "r3", "category": "c", "difficultyLevel": 3},
    ]
    for _requirement in REQUIREMENTS:  # every requirement's Large band tops out at its difficultyLevel
        _requirement["tierBands"] = {"Large": {"min": 1, "max": _requirement["difficultyLevel"]}}
    DRIVERS = [
        {"id": "DA", "name": "A", "factorWeights": {}},
        {"id": "DB", "name": "B", "factorWeights": {}},
        {"id": "DC", "name": "C", "factorWeights": {}},
    ]

    def test_max_difficulty_wins(self):
        """DA gets max(5, 8)=8. DB gets 5. DC gets 3."""
        # R1 (diff=5) → DA, DB.  R2 (diff=8) → DA.  R3 (diff=3) → DC.
        assessments = [
            {
                "requirement_id": "R1",
                "applicable": True,
                "difficulty_level": 5,
                "informing_question_scores": {"WCQ001": 5},
            },
            {
                "requirement_id": "R2",
                "applicable": True,
                "difficulty_level": 8,
                "informing_question_scores": {"WCQ001": 8},
            },
            {
                "requirement_id": "R3",
                "applicable": True,
                "difficulty_level": 3,
                "informing_question_scores": {"WCQ001": 3},
            },
        ]
        result = calculate_driver_difficulty(self.REQUIREMENTS, assessments, self.DRIVERS)
        assert result["DA"] == 8
        assert result["DB"] == 5
        assert result["DC"] == 3

    def test_non_applicable_ignored(self):
        """applicable=False → driver gets default 0 (no requirement detected)."""
        assessments = [
            {"requirement_id": "R2", "applicable": False, "difficulty_level": 8},
        ]
        result = calculate_driver_difficulty(self.REQUIREMENTS, assessments, self.DRIVERS)
        assert result["DA"] == 0
        assert result["DB"] == 0


# ============================================================================
# Static gravity calculation tests
# ============================================================================


def _empty_provider_gravity(provider: str) -> dict:
    """Create an empty provider_gravity entry for mutation-based gravity functions."""
    return {provider: {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": [], "unmet_constraints": []}}


def _gravity_question(qid: str = "Q1", inverted: bool = False) -> dict:
    return {
        "id": qid,
        "text": "Test question",
        "providerGravity": {"extracts_provider": True, "inverted": inverted, "affected_drivers": {"D1": "rationale"}},
    }


# A question knowledge file with 1 Large, 2 Medium and 1 Small authored constraints. Its ROC on the
# default gravity bands: 0.611x5 + 0.278x8.5 + 0.111x2 = 5.64 -> 6 (Medium).
KNOWLEDGE = (
    "### Large Constraints\n**Synopsis**: a\n### Medium Constraints\n**Synopsis**: b\n**Synopsis**: c\n"
    "### Small Constraints\n**Synopsis**: d\n"
)


def _run(responses, priorities, inverted=False, **kwargs):
    kwargs.setdefault("question_knowledge", {"Q1": KNOWLEDGE})
    # The on-premises estate in these answers is the current provider (not a target).
    kwargs.setdefault("current_provider", "on-premises")
    return extract_comprehensive_gravity(
        responses,
        [_gravity_question(inverted=inverted)],
        priorities,
        [{"id": "D1", "name": "Driver 1"}],
        model_config=GRAVITY_CONFIG,
        target_platforms=["aws", "azure", "gcp"],
        **kwargs,
    )


class TestStaticProviderScoreGravity:
    """Gravity link = score × (priority / Σ priorities) × scale."""

    def test_ai_provider_scores_differ_per_provider(self):
        """Analysis AI scores (the provider scoring stage), priority=4, total=10, scale=20.
        aws score 3   → 3 × 0.4 × 20 = 24.0
        on-prem 9 in Medium band 4-6 → clamped to 6 → 6 × 0.4 × 20 = 48.0
        """
        gravity = _run(
            [
                {
                    "question_id": "Q1",
                    "answer": True,
                    "provider_answers": {"aws": "8TB", "on-premises": "20TB"},
                    "provider_tiers": [
                        {"provider": "aws", "severity_tier": "Small"},
                        {"provider": "on-premises", "severity_tier": "Medium"},
                    ],
                }
            ],
            {"D1": 4, "D2": 6},
            ai_scores={
                ("Q1", "aws"): {"score": 3, "tier": "Small"},
                ("Q1", "on-premises"): {"score": 9, "tier": "Medium"},
            },
        )
        assert gravity["aws"]["total_gravity"] == pytest.approx(24.0)
        assert gravity["on-premises"]["total_gravity"] == pytest.approx(48.0)
        source = gravity["aws"]["gravity_by_driver"]["D1"]["sources"][0]
        assert source["score"] == 3 and source["tier"] == "Small"
        assert source["score_source"] == "ai_provider_score"

    def test_validated_link_without_an_ai_score_fails(self):
        """No fallback number: Pass 1 validated the tier, so the AI must place the score in it."""
        with pytest.raises(AnalysisFailed) as failed:
            _run(
                [
                    {
                        "question_id": "Q1",
                        "answer": True,
                        "provider_answers": {"aws": "8TB", "on-premises": "20TB"},
                        "provider_tiers": [
                            {"provider": "aws", "severity_tier": "Small"},
                            {"provider": "on-premises", "severity_tier": "Medium"},
                        ],
                    }
                ],
                {"D1": 4, "D2": 6},
            )
        assert [(c.code, c.items) for c in failed.value.causes] == [("no_ai_score", ("Q1/aws",))]

    def test_single_provider_answer_tier_counts_as_validated(self):
        with pytest.raises(AnalysisFailed):
            _run(
                [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "dep"}, "severity_tier": "Large"}],
                {"D1": 3, "D2": 12},
            )
        gravity = _run(
            [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "dep"}, "severity_tier": "Large"}],
            {"D1": 3, "D2": 12},
            ai_scores={("Q1", "aws"): {"score": 8, "tier": "Large"}},
        )
        assert gravity["aws"]["total_gravity"] == pytest.approx(8 * 0.2 * 20)

    def test_unvalidated_link_is_scored_by_the_question_roc(self):
        """No Pass 1 tier for that provider -> ROC 6 (Medium): 6 x 0.2 x 20 = 24.0, with the reason."""
        gravity = _run(
            [
                {
                    "question_id": "Q1",
                    "answer": True,
                    "provider_answers": {"aws": "a", "azure": "b"},
                    "severity_tier": "Large",
                }
            ],
            {"D1": 3, "D2": 12},
        )
        assert gravity["aws"]["total_gravity"] == pytest.approx(24.0)
        assert gravity["azure"]["total_gravity"] == pytest.approx(24.0)
        source = gravity["aws"]["gravity_by_driver"]["D1"]["sources"][0]
        assert source["score_source"] == "roc_unvalidated" and source["tier"] == "Medium"
        assert "Not validated" in source["score_rationale"] and "-> 6 (Medium)" in source["score_rationale"]

    def test_unvalidated_link_without_tiered_knowledge_fails_as_configuration(self):
        with pytest.raises(AnalysisFailed) as failed:
            _run(
                [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "dep"}}],
                {"D1": 3, "D2": 12},
                question_knowledge={},
            )
        assert failed.value.kind == "config" and failed.value.causes[0].code == "roc_unavailable"

    def test_user_override_wins_and_zero_removes(self):
        """Override aws=9 → 9 × 0.2 × 20 = 36.0; azure=0 → no link."""
        gravity = _run(
            [
                {
                    "question_id": "Q1",
                    "answer": True,
                    "provider_answers": {"aws": "a", "azure": "b"},
                    "provider_tiers": [{"provider": "aws", "severity_tier": "Small", "score": 2}],
                }
            ],
            {"D1": 3, "D2": 12},
            gravity_overrides={("Q1", "aws"): {"score": 9}, ("Q1", "azure"): {"score": 0}},
        )
        assert gravity["aws"]["total_gravity"] == pytest.approx(36.0)
        assert "azure" not in gravity
        assert gravity["aws"]["gravity_by_driver"]["D1"]["sources"][0]["score_source"] == "user"

    def test_inverted_sends_named_score_to_alternatives(self):
        """AWS named on a concentration-risk question, AI score 8 inside Large → 8 × 0.2 × 20 = 32.0
        to azure and gcp, nothing to aws."""
        gravity = _run(
            [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "conc"}, "severity_tier": "Large"}],
            {"D1": 3, "D2": 12},
            inverted=True,
            ai_scores={("Q1", "aws"): {"score": 8, "tier": "Large"}},
        )
        assert set(gravity) == {"azure", "gcp"}
        assert gravity["azure"]["total_gravity"] == pytest.approx(32.0)

    def test_provider_named_inside_a_response_never_creates_a_link(self):
        """Links come only from provider_answers keys: 'does not include AWS, GCP' inside the on-premises
        response is that response's words, never an AWS or GCP link."""
        gravity = _run(
            [
                {
                    "question_id": "Q1",
                    "answer": True,
                    "provider_answers": {"on-premises": "licence does not include AWS, GCP, or cloud"},
                }
            ],
            {"D1": 3, "D2": 12},
        )
        assert set(gravity) == {"on-premises"}

    def test_only_a_yes_answer_creates_links(self):
        """answer is the definitive Yes/No: a No creates no link, whatever else the response holds."""
        assert (
            _run([{"question_id": "Q1", "answer": False, "provider_answers": {"aws": "dep"}}], {"D1": 3, "D2": 12})
            == {}
        )


class TestMaxPossibleGravity:
    """Strength index denominator: every answered link at the top score (10)."""

    @staticmethod
    def _max(responses, inverted=False):
        return max_possible_gravity(
            responses,
            [_gravity_question(inverted=inverted)],
            {"D1": 3, "D2": 12},
            model_config=GRAVITY_CONFIG,
            target_platforms=["aws", "azure", "gcp"],
        )

    def test_one_answered_question(self):
        """10 × 3/15 × 20 = 40.0, whatever the actual score."""
        assert self._max(
            [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "dep"}, "severity_tier": "Small"}]
        ) == pytest.approx(40.0)

    def test_multi_provider_normal_question_counts_once(self):
        """Each provider gets at most one link from a normal question → 40.0."""
        assert self._max(
            [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "a", "azure": "b"}}]
        ) == pytest.approx(40.0)

    def test_inverted_with_two_named_providers_counts_twice(self):
        """AWS and Azure named → GCP can receive two links → 2 × 40.0 = 80.0, and the
        actual GCP total (unvalidated: 2 × ROC 6 × 0.2 × 20 = 48.0) stays within it."""
        responses = [{"question_id": "Q1", "answer": True, "provider_answers": {"aws": "a", "azure": "b"}}]
        assert self._max(responses, inverted=True) == pytest.approx(80.0)
        assert _run(responses, {"D1": 3, "D2": 12}, inverted=True)["gcp"]["total_gravity"] == pytest.approx(48.0)

    def test_unanswered_or_unlinked_questions_add_nothing(self):
        assert self._max([{"question_id": "Q1", "answer": False}]) == 0.0
        assert self._max([]) == 0.0


# ============================================================================
# Static migration complexity test
# ============================================================================


class TestStaticMigrationComplexity:
    """Migration complexity formula with static inputs.

    Formula: complexity = (100 - portability) × portability_weight
                        + normalized_gravity × gravity_weight
    """

    def test_low_complexity(self):
        """High portability (score=80), low gravity → low complexity.
        (100 - 80) × 0.7 + 0 × 0.3 = 14.0 → "low" (< 33)
        """
        result = _calculate_migration_complexity(
            current_provider_lower="aws",
            overall_score=80.0,
            provider_gravity={"aws": {"total_gravity": 0, "gravity_by_driver": {}}},
            driver_priorities={"D1": 3},
            questions=[],
            model_config={
                **GRAVITY_CONFIG,
                "migration_complexity": {
                    "portability_weight": 0.7,
                    "gravity_weight": 0.3,
                    "bands": {"low": 33, "medium": 66},
                },
            },
        )
        assert result["complexity_details"]["score"] == pytest.approx(14.0, abs=0.1)
        assert result["migration_complexity"] == "low"

    def test_high_complexity(self):
        """Low portability (score=20) → high complexity.
        (100 - 20) × 0.7 + 0 × 0.3 = 56.0 → "medium" (33-66)
        """
        result = _calculate_migration_complexity(
            current_provider_lower="aws",
            overall_score=20.0,
            provider_gravity={"aws": {"total_gravity": 0, "gravity_by_driver": {}}},
            driver_priorities={"D1": 3},
            questions=[],
            model_config={
                **GRAVITY_CONFIG,
                "migration_complexity": {
                    "portability_weight": 0.7,
                    "gravity_weight": 0.3,
                    "bands": {"low": 33, "medium": 66},
                },
            },
        )
        assert result["complexity_details"]["score"] == pytest.approx(56.0, abs=0.1)
        assert result["migration_complexity"] == "medium"


class TestLeavingCostFixedMaximum:
    """Leaving cost = current-provider gravity from flagged questions / fixed maximum x 100.

    Fixed maximum = every flagged question answered for the current provider at score 10:
    10 x (sum of affected-driver priorities / total priority) x scale.
    """

    CONFIG = {
        **GRAVITY_CONFIG,
        "migration_complexity": {"portability_weight": 0.7, "gravity_weight": 0.3, "bands": {"low": 33, "medium": 66}},
    }
    PRIORITIES = {"D1": 3, "D2": 1}  # total 4
    QUESTIONS = [
        {"id": "Q1", "influencesMigrationComplexity": True, "providerGravity": {"affected_drivers": {"D1": ""}}},
        {"id": "Q2", "influencesMigrationComplexity": True, "providerGravity": {"affected_drivers": {"D1": ""}}},
        {"id": "Q3", "providerGravity": {"affected_drivers": {"D1": ""}}},  # not flagged
    ]

    def _gravity(self, *links):
        """Current-provider gravity with one source per (question_id, weighted_gravity) link."""
        sources = [{"question_id": q, "weighted_gravity": g} for q, g in links]
        return {"aws": {"gravity_by_driver": {"D1": {"sources": sources}}}}

    def _run(self, *links):
        return _calculate_migration_complexity(
            "aws", 100.0, self._gravity(*links), self.PRIORITIES, self.QUESTIONS, self.CONFIG
        )["complexity_details"]

    def test_maximum_is_fixed_by_the_flagged_questions(self):
        """Two flagged questions on D1: 2 x 10 x 3/4 x 20 = 300; the unflagged one does not count."""
        from src.engine.provider_gravity_summary import leaving_cost_maximum_breakdown

        rows = leaving_cost_maximum_breakdown(self.QUESTIONS, self.PRIORITIES, self.CONFIG)
        assert sum(r["maximum"] for r in rows) == pytest.approx(300.0)

    def test_one_strong_tie_is_modest_and_ties_accumulate(self):
        """One link at score 10 (150 points) = 50; both at 10 = 100; an unflagged link adds nothing."""
        assert self._run(("Q1", 150.0))["normalized_gravity"] == pytest.approx(50.0)
        assert self._run(("Q1", 150.0), ("Q2", 150.0))["normalized_gravity"] == pytest.approx(100.0)
        assert self._run(("Q1", 150.0), ("Q3", 150.0))["normalized_gravity"] == pytest.approx(50.0)

    def test_no_saturation_for_moderate_ties(self):
        """100 points of leaving-cost gravity is 33.3 of the fixed maximum (300), not saturated at 100."""
        details = self._run(("Q1", 100.0))
        assert details["normalized_gravity"] == pytest.approx(33.3, abs=0.1)
        assert details["max_leaving_cost"] == pytest.approx(300.0)
