"""End-to-end scenario tests for the full calculation pipeline.

What is being tested:
    The complete scoring pipeline from question responses through factor score
    calculation, driver assessment (with difficulty and synergy), overall
    alignment scoring, gravity extraction, and the highest-gravity lead analysis.
    Two complementary scenarios exercise the pipeline:
    1. All-No: every question answered No (best-case portability, zero gravity)
    2. Complex mixed: selective Yes answers with AWS-specific answers and frozen
       requirement assessments (high difficulty, dominant AWS gravity)

    Scoring lives in calculator.py, gravity extraction in gravity_extractor.py and the
    lead analysis (rank acceptability) in lead_robustness.py.

Why these tests exist:
    Unit tests verify calculate_factor_assessments, calculate_driver_assessments,
    etc. in isolation. These verify the functions compose correctly end-to-end:
    that factor scores flow through to driver scores, difficulty attenuates the
    right drivers, synergy bonuses fire when conditions are met, and gravity
    accumulates from real question configurations.

How the tests work:
    Constructs response dicts matching the 41-question schema and calls real engine
    functions with real config data. No AI is called: requirement assessments are
    frozen as constants. Results are checked against values calculated from the
    configuration and against relationships and invariants.

What is NOT covered:
    - AI requirement analysis (requirement assessments are frozen constants)
    - API layer (FastAPI routes, Lambda handler, async job polling)
    - Provider gravity summary (depends on which provider is current)
    - Benefits/risks narrative text generation
    - UI rendering of results
"""

import pytest

from engine.calculator import (
    calculate_driver_assessments,
    calculate_driver_difficulty,
    calculate_factor_assessments,
    calculate_overall_alignment,
)
from engine.gravity_extractor import extract_comprehensive_gravity, tier_bands
from engine.lead_robustness import analyse_lead, draw_seed, firm_lead_threshold

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _flatten_questions(questions_data: dict) -> list[dict]:
    """Return flat list of all 41 questions."""
    qs = list(questions_data.get("workloadContextQuestions", []))
    for category_qs in questions_data.get("decisionPointQuestions", {}).values():
        qs.extend(category_qs)
    return qs


def _build_all_no_responses(all_questions: list[dict]) -> list[dict]:
    """All 41 questions answered No (a No carries no text)."""
    return [{"question_id": q["id"], "answer": False} for q in all_questions]


def _build_complex_responses(all_questions: list[dict]) -> list[dict]:
    """Mixed scenario: some Yes with provider-specific answers, rest No.

    Three WCQ questions answered Yes (architecture portability signals),
    plus eight decision-point questions with AWS-specific provider_answers that create
    gravity toward AWS.  All other questions answered No.
    """
    yes_wcq = {"WCQ001", "WCQ002", "WCQ004"}
    yes_aws = {
        "DPQ_G001": "50TB S3 in us-east-1",
        "DPQ_G004": "tightly coupled API calls to existing service",
        "DPQ_G005": "sub-50ms latency requirement",
        "DPQ_D002": "Mobile channel already hosted in AWS",
        "DPQ_D005": "proven ML/AI expertise with SageMaker",
        "DPQ_C001": "3-year enterprise discount program",
        "DPQ_C003": "Enterprise support with dedicated TAM",
        "DPQ_O001": "Deep team expertise across EC2, Lambda, S3",
    }
    responses = []
    for q in all_questions:
        qid = q["id"]
        if qid in yes_wcq:
            responses.append({"question_id": qid, "answer": True, "workload_answer": "portability signal"})
        elif qid in yes_aws:
            responses.append({"question_id": qid, "answer": True, "provider_answers": {"aws": yes_aws[qid]}})
        else:
            responses.append({"question_id": qid, "answer": False})
    return responses


# Frozen requirement assessments, standing in for the AI requirement analysis.
# REQ010: portability (moderate difficulty 5), activating DRV001 and DRV002.
# REQ016: concentration risk (high difficulty 9), activating DRV001 and DRV002.
# Freezing these keeps the test deterministic and independent of Bedrock.
COMPLEX_REQUIREMENT_ASSESSMENTS = [
    {
        "requirement_id": "REQ010",
        "applicable": True,
        "difficulty_level": 5,
        "informing_questions": ["DPQ_G001", "DPQ_G004"],
        # The difficulty is the highest linked question score (resolve_requirement_assessment).
        "informing_question_scores": {"DPQ_G001": 5, "DPQ_G004": 4},
        "informing_question_tiers": {"DPQ_G001": "Medium", "DPQ_G004": "Medium"},
        "activated_drivers": {
            "DRV001": "Abstraction layers needed for portability add latency",
            "DRV002": "Portable tooling and multi-provider skills add cost",
        },
    },
    {
        "requirement_id": "REQ016",
        "applicable": True,
        "difficulty_level": 9,
        "informing_questions": ["DPQ_D002", "DPQ_D005"],
        "informing_question_scores": {"DPQ_D002": 9, "DPQ_D005": 7},
        "informing_question_tiers": {"DPQ_D002": "Large", "DPQ_D005": "Large"},
        "activated_drivers": {
            "DRV001": "Services split across providers talk over inter-cloud links",
            "DRV002": "Duplicate platform foundations across providers add cost",
        },
    },
]


def _run_pipeline(
    config_data: dict,
    responses: list[dict],
    driver_priorities: dict[str, int],
    requirement_assessments: list[dict],
) -> dict:
    """Run the full scoring pipeline and return structured results."""
    questions_data = config_data["questions"]
    drivers = config_data["drivers"]["drivers"]
    factors = config_data["factors"]["factors"]
    synergies = config_data["synergies"]["synergies"]
    requirements = config_data["requirements"]["requirements"]
    model_config = config_data["model_config"]
    all_questions = _flatten_questions(questions_data)

    # Step 1: Factor assessments: aggregate question impacts into per-factor scores. On the no-AI
    # path (questions.json holds only impact directions) the answers carry no Pass 1 tier, so each
    # "yes" is ROC-sized from the factor's knowledge and a positive "no" earns its tier maximum.
    from pathlib import Path

    factor_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "factors"
    factor_knowledge = {
        f["id"]: (factor_dir / f"{f['id']}.md").read_text(encoding="utf-8")
        for f in factors
        if (factor_dir / f"{f['id']}.md").exists()
    }
    fa = calculate_factor_assessments(
        all_questions, responses, factors, factor_knowledge=factor_knowledge, unvalidated_roc=True
    )

    # Step 2: Driver difficulty: map requirement assessments to per-driver difficulty levels.
    driver_difficulty = calculate_driver_difficulty(
        requirements,
        requirement_assessments,
        drivers,
    )

    # Step 3: Driver assessments: combine factor scores, difficulty and synergies into 0-100 per driver.
    da = calculate_driver_assessments(
        drivers,
        fa,
        driver_difficulty,
        driver_priorities,
        synergies,
        model_config,
        questions=all_questions,
        factors=factors,
    )

    # Step 4: Overall alignment: priority-weighted average of driver scores.
    result = calculate_overall_alignment(
        da,
        driver_priorities,
        drivers,
        model_config=model_config,
    )

    # Step 5: Gravity extraction: identify provider-specific dependencies from responses.
    # The scenario answers have no Pass 1 tiers, so every gravity link is ROC-scored from the
    # question's authored constraints.
    from pathlib import Path

    knowledge_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "questions"
    question_knowledge = {
        q["id"]: (knowledge_dir / f"{q['id']}.md").read_text()
        for q in all_questions
        if (knowledge_dir / f"{q['id']}.md").exists()
    }
    gravity = extract_comprehensive_gravity(
        responses,
        all_questions,
        driver_priorities,
        drivers,
        model_config=model_config,
        target_platforms=["aws", "azure", "gcp"],
        question_knowledge=question_knowledge,
    )

    # Step 6: Lead analysis: which provider has the most gravity, and how solid that lead is.
    lead = analyse_lead(
        gravity,
        ["aws", "azure", "gcp"],
        tier_bands(model_config),
        firm_lead_threshold(model_config),
        seed=draw_seed("E2E scenario"),
    )

    return {
        "factor_assessments": {f.factor_id: f.score for f in fa},
        "driver_assessments": {
            d.driver_id: {
                "alignment_score": d.alignment_score,
                "base_score": d.base_score,
                "factor_adjustment": d.factor_adjustment,
                "difficulty": d.difficulty,
                "synergy_bonus": d.synergy_bonus,
            }
            for d in da
        },
        "overall_score": result.overall_score,
        "driver_contributions": {
            did: {"score": dc.score, "weight": dc.weight, "contribution": dc.contribution}
            for did, dc in result.driver_contributions.items()
        },
        "gravity": {
            provider: {
                "total_gravity": data["total_gravity"],
                "by_driver": {did: dd["score"] for did, dd in data.get("gravity_by_driver", {}).items()},
            }
            for provider, data in gravity.items()
            if data["total_gravity"] > 0 or data.get("gravity_by_driver")
        },
        "lead": lead,
    }


def _assert_close(actual: float, expected: float, label: str, tol: float = 0.01):
    """Assert two floats are close with a clear message."""
    assert (
        abs(actual - expected) < tol
    ), f"{label}: expected {expected:.4f}, got {actual:.4f} (delta={actual - expected:.6f})"


# ---------------------------------------------------------------------------
# Scenario 1: All-No answers
# ---------------------------------------------------------------------------

# All-No means maximum portability (no provider dependencies, no lock-in).
# Factor scores are not negative: a "no" with an "increase" impact earns the factor's tier maximum, a neutral one 0.
# The tests check values calculated from the configuration, and relationships and invariants.


class TestAllNoScenario:
    """Scenario 1: every question answered No, so maximum portability and zero gravity."""

    @pytest.fixture(autouse=True)
    def _run(self, config_data, all_questions):
        priorities = {f"DRV00{i}": 3 for i in range(1, 6)}
        responses = _build_all_no_responses(all_questions)
        self.result = _run_pipeline(config_data, responses, priorities, [])
        self.all_questions = all_questions
        self.factors = config_data["factors"]["factors"]

    def test_question_count(self, all_questions):
        assert len(all_questions) == 41

    def test_factor_scores_match_no_impacts(self):
        """Each factor score is the sum, over the questions whose "no" links it, of the
        absence credit: a positive authored "no" earns the factor's tier maximum
        (tierBands.Large.max); a neutral "no" earns 0."""
        tier_max = {f["id"]: f["tierBands"]["Large"]["max"] for f in self.factors}
        expected: dict[str, float] = {}
        for q in self.all_questions:
            for fid, link in q["affectedFactors"].items():
                credit = tier_max[fid] if link["no"]["impact"] == "increase" else 0.0
                expected[fid] = expected.get(fid, 0.0) + credit
        for fid, exp in expected.items():
            _assert_close(self.result["factor_assessments"][fid], exp, fid)

    def test_all_drivers_difficulty_0(self):
        """No requirement assessments → difficulty defaults to 0 (none detected)."""
        for _did, data in self.result["driver_assessments"].items():
            assert data["difficulty"] == 0

    def test_all_driver_scores_above_50(self):
        """All-No answers are net positive → every driver above midpoint."""
        for did, data in self.result["driver_assessments"].items():
            assert data["alignment_score"] > 50.0, f"{did} should be above 50"

    def test_overall_score_above_60(self):
        """All-No should produce a healthy score (all factors positive)."""
        assert self.result["overall_score"] > 60.0

    def test_zero_gravity(self):
        """No provider named → no gravity for any provider."""
        assert len(self.result["gravity"]) == 0

    def test_no_leader_without_gravity(self):
        """Zero gravity → no highest-gravity provider and no lead to be firm about."""
        assert self.result["lead"]["leaders"] == []
        assert self.result["lead"]["firm"] is False


# ---------------------------------------------------------------------------
# Scenario 2: Complex mixed: AWS gravity, mixed answers, frozen requirements
# ---------------------------------------------------------------------------


class TestComplexScenario:
    """Scenario 2: Mixed Yes/No with AWS gravity and frozen requirement assessments.

    Tests validate relationships and invariants, not exact values from config.
    """

    PRIORITIES = {"DRV001": 4, "DRV002": 3, "DRV003": 5, "DRV004": 2, "DRV005": 3}

    @pytest.fixture(autouse=True)
    def _run(self, config_data, all_questions):
        responses = _build_complex_responses(all_questions)
        self.result = _run_pipeline(
            config_data,
            responses,
            self.PRIORITIES,
            COMPLEX_REQUIREMENT_ASSESSMENTS,
        )

    def test_high_difficulty_drivers_score_lower(self):
        """Drivers with difficulty 9 should score lower than drivers with difficulty 1."""
        for did, data in self.result["driver_assessments"].items():
            if data["difficulty"] == 9:
                for did2, data2 in self.result["driver_assessments"].items():
                    if data2["difficulty"] == 1 and data["base_score"] == pytest.approx(data2["base_score"], abs=5):
                        # Similar base scores but higher difficulty → lower alignment
                        assert (
                            data["alignment_score"] < data2["alignment_score"]
                        ), f"{did} (diff=9) should score lower than {did2} (diff=1)"

    def test_overall_score_below_50(self):
        """Mixed scenario with high difficulty should push score below 50."""
        assert self.result["overall_score"] < 50.0

    def test_aws_has_most_gravity(self):
        """AWS should have the most gravity by a wide margin."""
        aws_total = self.result["gravity"]["aws"]["total_gravity"]
        for provider in ["gcp", "azure"]:
            other = self.result["gravity"].get(provider, {}).get("total_gravity", 0)
            assert aws_total > other * 2, f"AWS gravity {aws_total:.1f} not dominant over {provider} {other:.1f}"

    def test_gravity_order_aws_first(self):
        """AWS should have highest gravity."""
        gravity_ranked = sorted(
            self.result["gravity"].items(),
            key=lambda kv: (-kv[1]["total_gravity"], kv[0]),
        )
        assert gravity_ranked[0][0] == "aws"

    def test_gcp_azure_gravity_equal(self):
        """GCP and Azure should have identical gravity (inverted from AWS)."""
        gcp_g = self.result["gravity"].get("gcp", {}).get("total_gravity", 0)
        azure_g = self.result["gravity"].get("azure", {}).get("total_gravity", 0)
        _assert_close(gcp_g, azure_g, "gcp vs azure gravity")

    def test_aws_lead_is_firm(self):
        """Strong AWS gravity → AWS leads in every draw, so the lead is firm."""
        assert self.result["lead"]["leaders"] == ["aws"]
        assert self.result["lead"]["leader_share"] == 1.0
        assert self.result["lead"]["firm"] is True

    def test_all_scores_bounded(self):
        """Every score in [0, 100]."""
        for did, data in self.result["driver_assessments"].items():
            assert 0 <= data["alignment_score"] <= 100, f"{did} out of bounds"
        assert 0 <= self.result["overall_score"] <= 100
