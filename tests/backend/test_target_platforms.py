"""Tests for target platforms and the current provider through validation, gravity and provider ranking.

What is tested:
    - WorkloadInfoRequest: provider names become ids from the name alone; a repeated id, and empty, single,
      invalid or too many targets are rejected; any listed provider (including Not Deployed and On-Premises)
      can be current or target; the engine, answer validation and analysis refuse invalid or single targets
    - provider fit and the gravity summary rank only the selected targets; the current provider is never
      ranked or named when it is not a target; ties are reported as ties in either target order
    - gravity sources record their provenance; a validated link without an AI score fails; concentration
      risk credits the other targets and names providers by the workload's names; the firm-lead threshold
      comes from the configuration

How: the engine functions are called directly with the real config snapshot; no AWS calls are made.
"""

import asyncio
import copy
import json
from pathlib import Path

import pytest
from fastapi import HTTPException

from app.models import requests as requests_models
from app.models.requests import WorkloadInfoRequest
from app.routes import validation as validation_routes
from src.engine.gravity_extractor import extract_comprehensive_gravity, recognised_providers
from src.engine.provider_analyzer import analyze_provider_fit
from src.engine.provider_scorer import calculate_provider_fit

# The shipped model configuration with gravity scale 20, so one score-5 link on the only prioritised driver
# gives a total of 100.
MODEL_CONFIG = copy.deepcopy(
    json.loads((Path(__file__).resolve().parents[2] / "data" / "model_config.json").read_text())
)
MODEL_CONFIG["gravity"]["scale"] = 20


@pytest.fixture(autouse=True)
def _question_roc_is_five(monkeypatch):
    """Pin the question ROC score to 5 for every test in this file.

    These tests exercise gravity with answers Pass 1 did not validate per provider, which are ROC-scored.
    The question ROC is fixed to the result for authored constraints Large 1, Medium 3, Small 2 (score 5 on
    the configured gravity bands), so the expected totals do not depend on the knowledge files.
    """
    import sys

    from src.engine.unvalidated import roc_on_bands

    for name in ("src.engine.gravity_extractor", "engine.gravity_extractor"):  # imported under both names
        if name in sys.modules:
            monkeypatch.setattr(
                sys.modules[name],
                "question_roc",
                lambda _md, bands: roc_on_bands({"Large": 1, "Medium": 3, "Small": 2}, bands),
            )


def test_target_platforms_become_ids_from_the_name_alone():
    """No name is converted to another provider's id: "Amazon Web Services" is its own provider."""
    model = WorkloadInfoRequest(
        name="workload",
        description="description",
        target_platforms=["AWS", "Amazon Web Services", "Oracle Cloud  Infrastructure", "IBM_Cloud (EU)"],
        provider_labels={
            "aws": "AWS",
            "amazon-web-services": "Amazon Web Services",
            "oracle-cloud-infrastructure": "Oracle Cloud Infrastructure",
            "ibm-cloud-eu": "IBM Cloud (EU)",
        },
    )
    assert model.target_platforms == ["aws", "amazon-web-services", "oracle-cloud-infrastructure", "ibm-cloud-eu"]


def test_target_platforms_reject_a_repeated_provider_id():
    with pytest.raises(ValueError, match="target_platforms lists aws, gcp more than once"):
        WorkloadInfoRequest(
            name="workload",
            description="description",
            target_platforms=["AWS", "gcp", "aws", "GCP", "azure"],
            provider_labels={"aws": "AWS", "gcp": "GCP", "azure": "Azure"},
        )


def test_a_listed_provider_id_keeps_the_label_given():
    """provider_labels are display names: a listed id under another name is accepted as it is."""
    model = WorkloadInfoRequest(
        name="workload",
        description="description",
        target_platforms=["aws", "gcp"],
        provider_labels={"aws": "Amazon Web Services", "gcp": "Google Cloud"},
    )
    assert model.provider_labels == {"aws": "Amazon Web Services", "gcp": "Google Cloud"}


def test_target_platforms_reject_empty_invalid_and_omitted():
    for kwargs in (
        {"target_platforms": []},
        {"target_platforms": ["aws"]},
        {"target_platforms": ["AWS", "aws"]},
        {"target_platforms": ["!!!", "aws"]},
        {"target_platforms": [f"custom-{index}" for index in range(11)]},
        {},
    ):
        try:
            WorkloadInfoRequest(name="workload", description="description", **kwargs)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected rejection for {kwargs}")


def test_any_listed_provider_can_be_current_or_target():
    """providers.json only fills the Workload Context lists; after that the selection is used as it is:
    Not Deployed and On-Premises may be targets, and a configured or typed provider may be current."""
    model = WorkloadInfoRequest(
        name="w",
        description="d",
        target_platforms=["none", "on-premises", "aws"],
        current_provider="Oracle Cloud",
        provider_labels={
            "oracle-cloud": "Oracle Cloud",
            "on-premises": "On-Premises",
            "none": "Not Deployed",
            "aws": "AWS",
        },
    )
    assert model.target_platforms == ["none", "on-premises", "aws"]
    assert model.current_provider == "oracle-cloud"
    assert (
        WorkloadInfoRequest(
            name="w",
            description="d",
            target_platforms=["aws", "gcp"],
            current_provider="none",
            provider_labels={"aws": "AWS", "gcp": "GCP", "none": "Not Deployed"},
        ).current_provider
        == "none"
    )


def test_provider_fit_only_ranks_selected_targets_including_custom(config_snapshot):
    scores = calculate_provider_fit(
        provider_gravity={},
        target_platforms=["oracle-cloud", "gcp"],
    )
    assert [score.provider for score in scores] == ["gcp", "oracle-cloud"]


def test_summary_never_names_an_unselected_incumbent(config_snapshot):
    """The current provider is not a target: it is never ranked or credited, and with no gravity no
    provider is named (no fallback pick)."""
    summary = analyze_provider_fit(
        question_responses=[],
        questions=[],
        current_provider="aws",
        overall_score=75.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider is None
    assert summary.equivalent_candidates == []
    assert {score.provider for score in summary.provider_rankings} == {"gcp", "azure"}
    assert {row["provider"] for row in summary.gravity_spread["shares"]} == {"gcp", "azure"}
    assert all(row["share"] == 0.0 for row in summary.gravity_spread["shares"])
    assert summary.lead_robustness["leaders"] == []
    assert summary.migration_complexity in {"low", "medium", "high"}


def test_engine_rejects_empty_singleton_duplicate_or_invalid_targets(config_snapshot):
    for targets in (
        [],
        ["aws"],
        ["aws", "aws"],
        ["Not Canonical", "gcp"],
    ):
        try:
            analyze_provider_fit(
                question_responses=[],
                questions=[],
                current_provider="aws",
                overall_score=75.0,
                driver_priorities={"DRV001": 3},
                drivers=[],
                model_config=MODEL_CONFIG,
                target_platforms=targets,
                workload_name="Payments platform",
            )
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected engine rejection for {targets}")


@pytest.mark.parametrize(
    "target_platforms",
    [
        '["aws"]',
        '["AWS", "aws"]',
    ],
)
def test_answer_validation_rejects_invalid_nested_targets_before_ai(
    target_platforms,
):
    request = requests_models.AIFollowUpRequest(
        question_id="WCQ001",
        workload_answer="Enough detail to reach provider validation",
        workload_info=('{"currentProvider":"AWS","targetPlatforms":' + target_platforms + "}"),
    )
    with pytest.raises(HTTPException) as error:
        asyncio.run(validation_routes.validate_answer(request))
    assert error.value.status_code == 422


@pytest.mark.parametrize(
    ("current_provider", "overall_score", "target"),
    [
        ("aws", 75.0, "gcp"),
        ("aws", 40.0, "gcp"),
        ("aws", 75.0, "aws"),
    ],
)
def test_single_target_analyses_are_rejected(config_snapshot, current_provider, overall_score, target):
    with pytest.raises(ValueError, match="at least two distinct providers"):
        analyze_provider_fit(
            question_responses=[],
            questions=[],
            current_provider=current_provider,
            overall_score=overall_score,
            driver_priorities={"DRV001": 3},
            drivers=[],
            model_config=MODEL_CONFIG,
            target_platforms=[target],
            workload_name="Payments platform",
        )


def _gravity_question(inverted=False):
    return {
        "id": "Q-GRAVITY",
        "text": "Where is the dependency?",
        "shortLabel": "Dependency",
        "providerGravity": {
            "extracts_provider": True,
            "inverted": inverted,
            "affected_drivers": {"DRV001": "Dependency rationale"},
        },
    }


def test_inverted_gravity_moves_evidence_to_the_selected_alternative():
    gravity = extract_comprehensive_gravity(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"gcp": "concentration"}}],
        questions=[_gravity_question(inverted=True)],
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
    )
    assert set(gravity) == {"azure"}
    assert gravity["azure"]["total_gravity"] == 100.0
    assert gravity["azure"]["gravity_sources"][0]["question_id"] == "Q-GRAVITY"
    source = gravity["azure"]["gravity_by_driver"]["DRV001"]["sources"][0]
    assert source["weighting_source"] == "roc_unvalidated"
    assert source["rationale_source"] == "configuration"
    assert source["requirement_ids"] == []


def test_a_gravity_source_records_its_provenance():
    """A gravity source carries the configured rationale, no requirement ids, and the ROC score."""
    gravity = extract_comprehensive_gravity(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"aws": "dependency"}}],
        questions=[_gravity_question()],
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["aws", "azure"],
    )
    assert gravity["aws"]["total_gravity"] == pytest.approx(100.0)
    source = gravity["aws"]["gravity_by_driver"]["DRV001"]["sources"][0]
    assert source["rationale_source"] == "configuration"
    assert source["requirement_ids"] == []
    assert source["score"] == 5.0 and source["score_source"] == "roc_unvalidated"


def test_a_validated_link_without_an_ai_score_fails_instead_of_a_fallback_number():
    """A validated link has no fallback score: Pass 1 validated AWS, so the AI must have scored it."""
    from src.engine.ai_failure import AnalysisFailed

    with pytest.raises(AnalysisFailed) as failed:
        extract_comprehensive_gravity(
            question_responses=[
                {
                    "question_id": "Q-GRAVITY",
                    "answer": True,
                    "provider_answers": {"aws": "dependency"},
                    "severity_tier": "Medium",
                }
            ],
            questions=[_gravity_question()],
            driver_priorities={"DRV001": 3},
            drivers=[],
            model_config=MODEL_CONFIG,
            target_platforms=["aws", "azure"],
        )
    assert failed.value.causes[0].code == "no_ai_score"


def test_inverted_gravity_records_sources_for_every_actual_target():
    gravity = extract_comprehensive_gravity(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"aws": "concentration"}}],
        questions=[_gravity_question(inverted=True)],
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
        # The concentration is on the current provider, which is not a target.
        current_provider="aws",
    )
    assert set(gravity) == {"gcp", "azure"}
    for provider in ("gcp", "azure"):
        assert gravity[provider]["total_gravity"] == 100.0
        assert [source["question_id"] for source in gravity[provider]["gravity_sources"]] == ["Q-GRAVITY"]


def test_labelled_gravity_preserves_provider_identity_for_subsets(config_snapshot):
    summary = analyze_provider_fit(
        question_responses=[],
        questions=[],
        current_provider="aws",
        overall_score=75.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
        workload_name="Payments platform",
    )
    assert summary.lead_robustness["totals"] == {"gcp": 0.0, "azure": 0.0}
    assert [score.provider for score in summary.provider_rankings] == ["azure", "gcp"]


@pytest.mark.parametrize("targets", [["gcp", "azure"], ["azure", "gcp"]])
def test_excluded_incumbent_tie_is_order_independent(config_snapshot, targets):
    """Equal gravity on both targets is a tie in either target order: no provider is named."""
    summary = analyze_provider_fit(
        question_responses=[
            {
                "question_id": "Q-GRAVITY",
                "answer": True,
                "provider_answers": {"gcp": "dependency", "azure": "dependency"},
            }
        ],
        questions=[_gravity_question()],
        current_provider="aws",
        overall_score=75.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=targets,
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider is None
    assert summary.equivalent_candidates == ["azure", "gcp"]
    assert summary.lead_robustness["leader_share"] is None and summary.lead_robustness["firm"] is False


@pytest.mark.parametrize("overall_score", [75.0, 40.0])
def test_two_target_concentration_risk_credits_the_selected_alternative(config_snapshot, overall_score):
    """Concentration risk on GCP credits the other target; readiness does not change who has gravity."""
    summary = analyze_provider_fit(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"gcp": "concentration"}}],
        questions=[_gravity_question(inverted=True)],
        current_provider="aws",
        overall_score=overall_score,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider == "azure"
    assert summary.equivalent_candidates == []
    assert [(ranking.provider, ranking.gravity_score) for ranking in summary.provider_rankings] == [
        ("azure", 100.0),
        ("gcp", 0),
    ]
    assert summary.gravity_spread["shares"][0] == {
        "provider": "azure",
        "gravity": 100.0,
        "share": 100.0,
        "difference": 50.0,
    }


def test_concentration_risk_line_names_the_provider_by_the_workload_name(config_snapshot):
    """The risk text names the concentrated provider by the name chosen on Workload Context (provider_labels)."""

    def risks(labels):
        summary = analyze_provider_fit(
            question_responses=[
                {"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"gcp": "concentration"}}
            ],
            questions=[_gravity_question(inverted=True)],
            current_provider="aws",
            overall_score=50.0,
            driver_priorities={"DRV001": 3},
            drivers=[],
            model_config=MODEL_CONFIG,
            target_platforms=["gcp", "azure"],
            provider_labels=labels,
            workload_name="Payments platform",
        )
        gcp = next(r for r in summary.provider_rankings if r.provider == "gcp")
        return [line for line in gcp.considerations if "concentrated on" in line]

    assert risks({"gcp": "Google Cloud"}) and all(
        "concentrated on Google Cloud," in line for line in risks({"gcp": "Google Cloud"})
    )


def test_no_current_provider_gives_no_migration_complexity(config_snapshot):
    summary = analyze_provider_fit(
        question_responses=[],
        questions=[],
        current_provider="none",
        overall_score=75.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["gcp", "azure"],
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider is None
    assert summary.migration_complexity is None
    assert summary.migration_complexity_details is None


def test_ranked_incumbent_below_tied_targets_is_a_tie(config_snapshot):
    """Concentration risk on the incumbent credits both alternatives equally: a tie, not a pick."""
    summary = analyze_provider_fit(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"aws": "concentration"}}],
        questions=[_gravity_question(inverted=True)],
        current_provider="aws",
        overall_score=75.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=MODEL_CONFIG,
        target_platforms=["aws", "gcp", "azure"],
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider is None
    assert summary.equivalent_candidates == ["azure", "gcp"]
    assert summary.lead_robustness["leaders"] == ["azure", "gcp"]


def test_result_reports_the_firm_lead_threshold_it_used(config_snapshot):
    """The lead analysis carries the configured firm-lead threshold, so the UI never assumes 0.9."""
    result = analyze_provider_fit(
        question_responses=[],
        questions=[],
        current_provider="aws",
        overall_score=60.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        target_platforms=["gcp", "azure"],
        model_config={**MODEL_CONFIG, "gravity": {**MODEL_CONFIG["gravity"], "firm_lead_threshold": 0.75}},
        workload_name="Payments platform",
    )
    assert result.lead_robustness["threshold"] == 0.75


def test_engine_gives_the_current_provider_its_id_from_the_name_alone():
    assert recognised_providers(["aws", "gcp"], "On Premises") == {"aws", "gcp", "on-premises"}
    assert recognised_providers(["aws", "gcp"], "Amazon Web Services") == {"aws", "gcp", "amazon-web-services"}
    assert recognised_providers(["aws", "gcp"], "none") == {"aws", "gcp"}
