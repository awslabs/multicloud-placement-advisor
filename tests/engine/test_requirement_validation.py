"""Tests for the requirement-analysis stage (src/engine/ai_requirement_analyzer.py).

What is being tested
--------------------
- ``validate``: the gate between the AI's tool output and the engine: the validated (Pass 1)
  tier is kept, each score is clamped into this requirement's band for that tier, a link with
  no score is a failed check (no fallback number), the difficulty is the highest score, No answers
  and unknown ids are dropped, an invalid row is dropped (never the whole result), and
  activated drivers stay inside affectedDrivers.
- ``build_prompt``: the prompt carries the design's inputs: Yes answers only, each with its
  validated tier and evidence, the Severity Test per question, and each requirement's
  activationCriteria and tierBands. It never carries the stored difficultyLevel.
The 2-pass stage itself (link calls, critique, retry and degrade) is tested in
test_requirement_critique.py.

Why these tests exist
---------------------
The AI must score inside each requirement's bands and see each answer's Pass 1 tier and
evidence; the stored difficultyLevel must not reach it. These tests pin that design, and that
code, not the AI, enforces the bands and the requirement's drivers.

How the tests work
------------------
Real requirements.json / questions.json fixtures (conftest). No Bedrock: the analyzer is
given a fake caller that returns tool inputs or raises.
"""

import pytest

from engine.ai_requirement_analyzer import (
    REQUIREMENT_RULES,
    build_prompt,
    validate,
)


def _flat_questions(questions_data):
    """Flatten questions.json into a single list of question dicts."""
    qs = list(questions_data.get("workloadContextQuestions", []))
    for category_questions in questions_data.get("decisionPointQuestions", {}).values():
        qs.extend(category_questions)
    return qs


# Each answer's separate texts, as ctx["answers"] holds them (src/engine/answers.answer_texts).
ANSWERS = {
    "WCQ001": {"workload": "Yes: the compute is tied to GPUs on one provider"},
    "DPQ_O003": {"aws": "infra code is Terraform for AWS"},
    "WCQ002": {},
}
QUOTE = {"WCQ001": "compute is tied to GPUs", "DPQ_O003": "Terraform for AWS", "WCQ002": "No"}


VALIDATED = {"WCQ001": {"tier": "Medium"}, "DPQ_O003": {"tier": "Medium"}}


def _ctx(questions, yes=("WCQ001", "DPQ_O003"), validated=None, knowledge=None):
    """Validation context: which answers are Yes, their text, their Pass 1 tiers (validated Medium by
    default) and the question knowledge (the ROC source for an unvalidated answer)."""
    return {
        "yes_ids": set(yes),
        "validated": VALIDATED if validated is None else validated,
        "question_ids": {q["id"] for q in questions},
        "answers": ANSWERS,
        "knowledge": knowledge or {},
    }


def _row(requirement_id="REQ001", links=None, drivers=None, reasoning="Criteria met."):
    """One tool-output row."""
    return {
        "requirement_id": requirement_id,
        "informing_questions": links
        if links is not None
        else [
            {
                "question_id": "WCQ001",
                "activation_quote": QUOTE["WCQ001"],
                "condition_met": "c",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "r",
            }
        ],
        "activated_drivers": drivers if drivers is not None else {"DRV001": "d"},
        "reasoning": reasoning,
    }


@pytest.fixture
def data(requirements_data, questions_data):
    """(requirements, questions)."""
    return requirements_data["requirements"], _flat_questions(questions_data)


class TestValidate:
    """The validation gate."""

    def test_valid_row_keeps_engine_shape(self, data):
        reqs, qs = data
        out, errors, _ = validate({"assessments": [_row()]}, reqs, _ctx(qs))
        assert errors == []
        a = out[0]
        assert a["requirement_id"] == "REQ001" and a["difficulty_level"] == 5 and a["difficulty_tier"] == "Medium"
        assert a["informing_questions"] == ["WCQ001"]
        assert a["informing_question_scores"] == {"WCQ001": 5}
        assert a["notes"] == "Criteria met."

    def test_validated_tier_is_kept_over_the_model_tier(self, data):
        reqs, qs = data
        ctx = _ctx(qs, validated={"WCQ001": {"tier": "Large"}})
        out, _, quality = validate({"assessments": [_row()]}, reqs, ctx)
        assert out[0]["informing_question_tiers"] == {"WCQ001": "Large"}
        assert out[0]["difficulty_level"] == 7  # 5 clamped up into REQ001 Large 7-10
        assert quality.tier_overridden == 1 and quality.score_clamped == 1

    def test_score_inside_band_is_not_clamped(self, data):
        reqs, qs = data
        out, _, quality = validate({"assessments": [_row()]}, reqs, _ctx(qs))
        assert out[0]["difficulty_level"] == 5 and quality.score_clamped == 0

    def test_difficulty_is_the_highest_score_and_its_tier(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": QUOTE["WCQ001"],
                "condition_met": "c",
                "severity_tier": "Small",
                "score": 2,
                "rationale": "a",
            },
            {
                "question_id": "DPQ_O003",
                "activation_quote": QUOTE["DPQ_O003"],
                "condition_met": "c",
                "severity_tier": "Large",
                "score": 8,
                "rationale": "b",
            },
        ]
        ctx = _ctx(qs, validated={"WCQ001": {"tier": "Small"}, "DPQ_O003": {"tier": "Large"}})
        out, _, _ = validate({"assessments": [_row(links=links)]}, reqs, ctx)
        assert out[0]["difficulty_level"] == 8 and out[0]["difficulty_tier"] == "Large"

    def test_missing_score_is_a_failed_check_not_a_default(self, data):
        """No fallback number: a link without a score is dropped and listed as a failed check, so the
        stage retries it and, if it is still missing, fails."""
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": QUOTE["WCQ001"],
                "condition_met": "c",
                "severity_tier": "Medium",
                "rationale": "no score",
            }
        ]
        out, errors, quality = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out == [] and quality.score_missing == 1
        assert any("REQ001/WCQ001: score is missing" in f for f in quality.failures)

    def test_unvalidated_answer_takes_the_question_roc_on_the_requirements_bands(self, data):
        """For an unvalidated answer the AI decides activation only: the tier and score are the question's
        authored ROC on this requirement's bands, and the link is marked unvalidated (the UI shows a warning triangle)."""
        from src.engine.unvalidated import question_roc

        reqs, qs = data
        knowledge = {"WCQ001": open("data/knowledge/questions/WCQ001.md").read()}
        ctx = _ctx(qs, validated={}, knowledge=knowledge)
        out, errors, _ = validate({"assessments": [_row()]}, reqs, ctx)
        expected = question_roc(knowledge["WCQ001"], next(r for r in reqs if r["id"] == "REQ001")["tierBands"])
        assert errors == [] and out[0]["informing_question_scores"] == {"WCQ001": expected.score}
        assert out[0]["informing_question_tiers"] == {"WCQ001": expected.tier}
        assert out[0]["informing_question_unvalidated"] == ["WCQ001"]
        assert "Not validated" in out[0]["informing_question_rationales"]["WCQ001"]

    def test_unvalidated_answer_without_tiered_knowledge_is_a_failed_check(self, data):
        reqs, qs = data
        out, _, quality = validate({"assessments": [_row()]}, reqs, _ctx(qs, validated={}))
        assert out == [] and any("no tiered constraints" in f for f in quality.failures)

    def test_no_answer_link_is_dropped(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ002",
                "activation_quote": QUOTE["WCQ002"],
                "condition_met": "c",
                "severity_tier": "Large",
                "score": 9,
                "rationale": "No answer",
            },
            {
                "question_id": "WCQ001",
                "activation_quote": QUOTE["WCQ001"],
                "condition_met": "c",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "Yes answer",
            },
        ]
        out, _, quality = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out[0]["informing_questions"] == ["WCQ001"] and quality.links_dropped == 1

    def test_row_with_no_valid_yes_answer_is_dropped_not_fatal(self, data):
        reqs, qs = data
        bad = _row(
            requirement_id="REQ002",
            links=[
                {
                    "question_id": "WCQ002",
                    "activation_quote": QUOTE["WCQ002"],
                    "condition_met": "c",
                    "severity_tier": "Large",
                    "score": 9,
                }
            ],
        )
        out, errors, _ = validate({"assessments": [bad, _row()]}, reqs, _ctx(qs))
        assert [a["requirement_id"] for a in out] == ["REQ001"]
        assert len(errors) == 1 and "verbatim activation quote" in errors[0]

    def test_unknown_requirement_is_dropped_not_fatal(self, data):
        reqs, qs = data
        out, errors, _ = validate({"assessments": [_row(requirement_id="REQ999"), _row()]}, reqs, _ctx(qs))
        assert [a["requirement_id"] for a in out] == ["REQ001"] and "unknown requirement" in errors[0]

    def test_duplicate_requirement_keeps_the_first(self, data):
        reqs, qs = data
        second = _row(
            links=[
                {
                    "question_id": "WCQ001",
                    "activation_quote": QUOTE["WCQ001"],
                    "condition_met": "c",
                    "severity_tier": "Medium",
                    "score": 4,
                    "rationale": "x",
                }
            ]
        )
        out, errors, quality = validate({"assessments": [_row(), second]}, reqs, _ctx(qs))
        assert len(out) == 1 and out[0]["difficulty_level"] == 5 and errors == [] and quality.duplicates == 1

    @pytest.mark.parametrize(
        "raw_id,expected",
        [("WCQ001", "WCQ001"), ("WCQ001: compute tied to hardware", "WCQ001"), ("DPQ_O003-S1", "DPQ_O003")],
    )
    def test_question_ids_are_cleaned(self, data, raw_id, expected):
        reqs, qs = data
        links = [
            {
                "question_id": raw_id,
                "activation_quote": QUOTE[expected],
                "condition_met": "c",
                "severity_tier": "Small",
                "score": 2,
                "rationale": "r",
            }
        ]
        out, _, _ = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out[0]["informing_questions"] == [expected]

    def test_activated_drivers_is_the_static_affected_drivers_not_the_ai_value(self, data):
        reqs, qs = data
        # The AI's activated_drivers in the row is ignored: drivers are a static property of the
        # requirement (affectedDrivers in config). REQ001's affectedDrivers = DRV001,DRV002,DRV004,DRV005.
        # Even a nonsense driver in the row must not fail the row or leak into the output.
        out, errors, _ = validate({"assessments": [_row(drivers={"DRV999": "made up"})]}, reqs, _ctx(qs))
        assert errors == [] and len(out) == 1
        req001 = next(r for r in reqs if r["id"] == "REQ001")
        assert set(out[0]["activated_drivers"]) == set(req001["affectedDrivers"])

    def test_activated_drivers_populated_even_when_ai_omits_them(self, data):
        reqs, qs = data
        # A row without activated_drivers is fine: the engine sets the static affectedDrivers
        # because the requirement is active (has a valid link).
        row = _row()
        row.pop("activated_drivers", None)
        out, errors, _ = validate({"assessments": [row]}, reqs, _ctx(qs))
        assert errors == [] and len(out) == 1
        req001 = next(r for r in reqs if r["id"] == "REQ001")
        assert set(out[0]["activated_drivers"]) == set(req001["affectedDrivers"])

    def test_quote_not_in_the_answer_drops_the_link(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": "an explicit cost reduction target",
                "condition_met": "c",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "r",
            },
            {
                "question_id": "DPQ_O003",
                "activation_quote": QUOTE["DPQ_O003"],
                "condition_met": "c",
                "severity_tier": "Small",
                "score": 2,
                "rationale": "r",
            },
        ]
        out, _, quality = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out[0]["informing_questions"] == ["DPQ_O003"] and quality.quote_not_in_answer == 1
        assert out[0]["informing_question_quotes"] == {"DPQ_O003": "Terraform for AWS"}

    def test_quote_match_ignores_case_punctuation_and_spacing(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": '"Compute is tied   to GPUs,"',
                "condition_met": "c",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "r",
            }
        ]
        out, errors, _ = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert errors == [] and out[0]["informing_questions"] == ["WCQ001"]

    def test_missing_quote_drops_the_row_when_no_link_is_left(self, data):
        reqs, qs = data
        links = [{"question_id": "WCQ001", "severity_tier": "Medium", "score": 5, "rationale": "r"}]
        out, errors, _ = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out == [] and "verbatim activation quote" in errors[0]

    def test_missing_assessments_array_is_invalid_output(self, data):
        reqs, qs = data
        with pytest.raises(ValueError):
            validate({"rows": []}, reqs, _ctx(qs))


class TestVerifyChecks:
    """VERIFY outputs checked in code: condition_met stated, facts only from cited answers."""

    def test_link_without_condition_met_is_dropped(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": QUOTE["WCQ001"],
                "condition_met": "",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "r",
            }
        ]
        out, errors, quality = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert out == [] and quality.condition_not_stated == 1 and errors

    def test_declared_fact_source_outside_the_cited_answers_drops_the_row(self, data):
        reqs, qs = data
        row = {**_row(), "fact_sources": ["WCQ001", "DPQ_O003"]}
        out, errors, quality = validate({"assessments": [row]}, reqs, _ctx(qs))
        assert out == [] and quality.uncited_fact_rows == 1 and "DPQ_O003" in errors[0]

    def test_uncited_question_named_in_the_reasoning_drops_the_row(self, data):
        reqs, qs = data
        row = _row(reasoning="Per DPQ_O003 the IaC is AWS-only.")
        out, errors, _ = validate({"assessments": [row]}, reqs, _ctx(qs))
        assert out == [] and "uncited" in errors[0]

    def test_one_word_quote_is_not_a_quote(self, data):
        reqs, qs = data
        links = [
            {
                "question_id": "WCQ001",
                "activation_quote": "GPUs",
                "condition_met": "c",
                "severity_tier": "Medium",
                "score": 5,
                "rationale": "r",
            }
        ]
        _, _, quality = validate({"assessments": [_row(links=links)]}, reqs, _ctx(qs))
        assert quality.quote_not_in_answer == 1 and quality.failures


class TestBuildPrompt:
    """The prompt carries the design's inputs and nothing it must not."""

    def _prompt(self, data):
        reqs, qs = data
        responses = [
            {
                "question_id": "DPQ_O003",
                "answer": True,
                "provider_answers": {"aws": "infra code is Terraform written for AWS"},
            },
            {"question_id": "WCQ002", "answer": False},
        ]
        ctx = {
            "yes_ids": {"DPQ_O003"},
            "priorities": {"DRV005": 4},
            "drivers": [],
            "validated": {"DPQ_O003": {"tier": "Small", "evidence": "Matches DPQ_O003-S1: Terraform."}},
            "knowledge": {"DPQ_O003": "## Question\nq\n\n## Severity Test\n| Large | rebuild |\n\n## Scope\nx"},
        }
        return build_prompt(responses, qs, reqs, ctx)

    def test_pass1_tier_and_evidence_reach_the_prompt(self, data):
        _, guarded = self._prompt(data)
        assert "validated tier: Small" in guarded
        assert "Matches DPQ_O003-S1: Terraform." in guarded

    def test_severity_test_section_reaches_the_prompt(self, data):
        instructions, guarded = self._prompt(data)
        assert "## Severity Test\n| Large | rebuild |" in guarded and "## Scope" not in instructions + guarded

    def test_only_yes_answers_are_sent(self, data):
        instructions, guarded = self._prompt(data)
        assert "question_id: DPQ_O003" in guarded and "question_id: WCQ002" not in instructions + guarded

    def test_requirements_carry_criteria_and_bands_not_difficulty_level(self, data):
        instructions, guarded = self._prompt(data)
        assert '"activationCriteria"' in guarded and '"tierBands"' in guarded
        prompt = instructions + guarded
        assert "difficultyLevel" not in prompt and "baseDifficulty" not in prompt

    def test_rules_are_the_shared_rule_text(self, data):
        instructions, guarded = self._prompt(data)
        assert REQUIREMENT_RULES in instructions
        assert "You MUST choose the score INSIDE this requirement's tierBands band for that tier." in REQUIREMENT_RULES
        assert "You MUST choose the score in the part of the band the placement names" in REQUIREMENT_RULES
        assert "<proposed_links>" in guarded and "<requirement_descriptions>" in guarded

    def test_unvalidated_answer_asks_the_ai_for_activation_only(self, data):
        """An unvalidated answer is never AI-sized; the prompt says code sets its tier and score."""
        reqs, qs = data
        ctx = {"yes_ids": {"DPQ_O003"}, "validated": {}, "knowledge": {}, "priorities": {}, "drivers": []}
        _, guarded = build_prompt(
            [{"question_id": "DPQ_O003", "answer": True, "provider_answers": {"aws": "x"}}], qs, reqs, ctx
        )
        assert "validated tier: not validated (decide activation only; code sets the tier and score)" in guarded


def test_tool_schema_constrains_ids_when_given():
    from engine.ai_requirement_analyzer import tool_schema

    row = tool_schema(["REQ001"], ["WCQ001"], ["DRV001"])["input_schema"]["properties"]["assessments"]["items"]
    assert row["properties"]["requirement_id"]["enum"] == ["REQ001"]
    assert row["properties"]["informing_questions"]["items"]["properties"]["question_id"]["enum"] == ["WCQ001"]
    assert (
        "enum"
        not in tool_schema()["input_schema"]["properties"]["assessments"]["items"]["properties"]["requirement_id"]
    )
