"""Tests for the recompute service (app/services/recompute_service.py): re-scoring from the final
Review & Adjust numbers with no AI calls.

What is tested:
    - recompute runs the deterministic chain and returns a complete response, including the readiness block
    - it makes no AI call: the AI requirement analyzer is replaced with a function that fails if called
    - user factor contributions, requirement assessments and gravity scores drive the scores; AI values
      sent with source "ai" stay AI values and user values are marked source "user"
    - compounding_difficulty_k from model_config.json reaches the driver difficulty
    - a validated link without its AI value fails instead of using a fallback number
    - driver priorities must name exactly the configured drivers, as for an analysis
    - per-question values and link assessments pass through; POST /api/v1/recompute
      returns the {data, meta} envelope
"""

import pytest

from app import main
from app.models.requests import RecomputeRequest
from app.services import _config
from app.services.recompute_service import recompute

RUN_RECORD = {
    "analysis_at": "2026-11-14T10:00:00Z",
    "bedrock_model_id": "us.anthropic.claude-sonnet-4-6",
    "app_version": "abc1234",
}


def _recompute_request(**overrides):
    defaults = {
        "workload_context": {
            "name": "test-workload",
            "description": "A test workload for recompute tests",
            "current_provider": "aws",
            "target_platforms": ["azure", "gcp"],
            "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
        },
        "question_responses": [
            {"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound training on one provider"},
        ],
        "driver_priorities": {
            "DRV001": 3,
            "DRV002": 3,
            "DRV003": 3,
            "DRV004": 3,
            "DRV005": 3,
        },
        "factor_contributions": [],
        "requirement_assessments": [],
        "run_record": RUN_RECORD,
    }
    defaults.update(overrides)
    return RecomputeRequest(**defaults)


def _boom(*a, **k):  # pragma: no cover - never runs when recompute is correct
    raise AssertionError("recompute must not invoke the AI analyzer")


def test_recompute_produces_complete_response(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    # If recompute tries the AI path, this makes it fail loudly.
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    resp = recompute(_recompute_request())

    assert resp is not None
    assert resp.factor_assessments
    assert resp.driver_assessments
    assert isinstance(resp.overall_score, float)
    assert resp.readiness["band"]["category"]  # recompute returns the readiness block


def test_recompute_honours_factor_contribution_override(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    # WCQ001 "yes" decreases F001 in questions.json, so a user magnitude of 9 gives -9.
    req = _recompute_request(
        factor_contributions=[
            {"question_id": "WCQ001", "factor_id": "F001", "tier": "Large", "value": 9},
        ],
    )
    resp = recompute(req)
    assert resp.factor_assessments["F001"]["score"] == pytest.approx(-9.0, abs=0.01)


def test_recompute_carries_user_factor_rationale(config_snapshot, monkeypatch):
    """A user-authored factor rationale must reach the response's
    contributing_questions so the analysis UI can show it with a 'user set' label."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    req = _recompute_request(
        factor_contributions=[
            {
                "question_id": "WCQ001",
                "factor_id": "F001",
                "tier": "Large",
                "value": 9,
                "rationale": "No compute lock-in; portability enables switching.",
            },
        ],
    )
    resp = recompute(req)
    cqs = resp.factor_assessments["F001"]["contributing_questions"]
    entry = next(c for c in cqs if c["question_id"] == "WCQ001")
    assert entry["source"] == "user"
    assert entry["rationale"] == "No compute lock-in; portability enables switching."


def test_recompute_never_constructs_the_ai_analyzer(config_snapshot, monkeypatch):
    """The whole recompute path must not construct the AI analyzer."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    constructed = []

    def record_and_fail(*args, **kwargs):
        constructed.append((args, kwargs))
        raise AssertionError("recompute must not invoke the AI analyzer")

    monkeypatch.setattr(_config, "AIRequirementAnalyzer", record_and_fail)
    resp = recompute(_recompute_request())
    # The recorder catches a construction even if recompute swallowed the raised error.
    assert constructed == []
    assert resp.factor_assessments


def test_recompute_carries_the_ai_link_rationale_for_an_ai_value(config_snapshot, monkeypatch):
    """Why the analysis linked a pair travels with its AI value through recompute, and only for an AI value."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    def entry_for(source):
        req = _recompute_request(
            question_responses=[
                {
                    "question_id": "WCQ001",
                    "answer": True,
                    "severity_tier": "Large",
                    "workload_answer": "GPU-bound training on one provider",
                }
            ],
            factor_contributions=[
                {
                    "question_id": "WCQ001",
                    "factor_id": fid,
                    "tier": "Large",
                    "value": 9,
                    "source": source,
                    "rationale": "Sizing reason.",
                    "link_rationale": "The response states a datastore tie, so it bears on F001.",
                }
                for fid in ("F001", "F007")
            ],
        )
        cqs = recompute(req).factor_assessments["F001"]["contributing_questions"]
        return next(c for c in cqs if c["question_id"] == "WCQ001")

    ai = entry_for("ai")
    assert ai["source"] == "ai"
    assert ai["link_rationale"] == "The response states a datastore tie, so it bears on F001."
    assert "link_rationale" not in entry_for("user")


def test_recompute_uses_supplied_requirement_difficulty(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    req = _recompute_request(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 9,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {"WCQ001": 9},
                "informing_question_tiers": {"WCQ001": "Large"},
                "activated_drivers": {"DRV001": "rationale"},
            }
        ],
    )
    resp = recompute(req)
    # REQ001 affects DRV001, so its difficulty reaches that driver.
    assert resp.driver_assessments["DRV001"]["difficulty"] == 9


def _snapshot_with_compounding_k(config_snapshot, k):
    """Return a copy of the config snapshot with model_config.driver_assessment.compounding_difficulty_k set."""
    import copy
    import dataclasses

    configs = copy.deepcopy(dict(config_snapshot.configs))
    configs.setdefault("model_config.json", {}).setdefault("driver_assessment", {})["compounding_difficulty_k"] = k
    return dataclasses.replace(config_snapshot, configs=configs)


@pytest.mark.parametrize(
    "k, expected",
    [
        (0.0, 10),  # highest wins: max(10, 9)
        (1.0, 19),  # plain sum: 10 + 9
        (0.5, 14),  # dampened: 10 + 0.5*9 = 14.5 -> int(round) half-to-even -> 14
    ],
)
def test_recompute_applies_compounding_difficulty_k_from_config(config_snapshot, monkeypatch, k, expected):
    """compounding_difficulty_k on model_config.driver_assessment flows through recompute into the engine.

    DRV002 is affected by both REQ001 (10) and REQ002 (9) per requirements.json, so its difficulty is the
    diminishing-returns sum D = d1 + k*d2 at the configured k.
    """
    snap = _snapshot_with_compounding_k(config_snapshot, k)
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: snap)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    req = _recompute_request(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 10,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {"WCQ001": 10},
            },
            {
                "requirement_id": "REQ002",
                "applicable": True,
                "difficulty_level": 9,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {"WCQ001": 9},
            },
        ],
    )
    resp = recompute(req)
    assert resp.driver_assessments["DRV002"]["difficulty"] == expected


def test_recompute_response_carries_provenance(config_snapshot, monkeypatch):
    """contributing_questions (with their source) reach the response, so they are saved in the
    downloaded report and feed the Review & Adjust screen."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    req = _recompute_request(
        factor_contributions=[
            {"question_id": "WCQ001", "factor_id": "F001", "tier": "Large", "value": 9},
        ],
    )
    resp = recompute(req)
    f001 = resp.factor_assessments["F001"]
    assert "contributing_questions" in f001
    entry = next(c for c in f001["contributing_questions"] if c["question_id"] == "WCQ001")
    assert entry["source"] == "user"
    # A user override supplies the magnitude; the configured sign for this answer is kept
    # (questions.json sets WCQ001 "yes" to decrease F001, so the value is negative).
    assert entry["impact"] == pytest.approx(-9.0, abs=0.01)


def test_recompute_requirement_carries_user_source(config_snapshot, monkeypatch):
    """A requirement the user changed carries source='user' through to the response
    (any user change in Review & Adjust is user-sourced); untouched ones do not."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    req = _recompute_request(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 7,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "activated_drivers": {},
                "notes": "",
                "source": "user",
            },
        ],
    )
    resp = recompute(req)
    reqs = resp.requirement_assessments
    entry = next(r for r in reqs if r["requirement_id"] == "REQ001")
    assert entry.get("source") == "user"


def test_recompute_result_keeps_each_linked_questions_tier_score_and_rationale(config_snapshot, monkeypatch):
    """The recomputed result keeps every per-question value, so a later Review & Adjust starts from these, never a default."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    req = _recompute_request(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 7,
                "difficulty_tier": "Large",
                "informing_questions": ["WCQ001"],
                "activated_drivers": {},
                "notes": "",
                "informing_question_tiers": {"WCQ001": "Large"},
                "informing_question_scores": {"WCQ001": 7},
                "informing_question_rationales": {"WCQ001": "GPU-bound"},
                "informing_question_unvalidated": ["WCQ001"],
            }
        ]
    )
    entry = next(r for r in recompute(req).requirement_assessments if r["requirement_id"] == "REQ001")
    assert entry["informing_question_tiers"] == {"WCQ001": "Large"}
    assert entry["informing_question_scores"] == {"WCQ001": 7}
    assert entry["informing_question_rationales"] == {"WCQ001": "GPU-bound"}
    assert entry["informing_question_unvalidated"] == ["WCQ001"]


@pytest.mark.parametrize(
    "maps, reason",
    [
        ({"informing_question_tiers": {"WCQ002": "Large"}}, "unlinked questions"),
        ({"informing_question_scores": {"WCQ001": 11}}, "1-10"),
    ],
)
def test_recompute_rejects_per_question_values_that_cannot_stand(maps, reason):
    from pydantic import ValidationError

    from app.models.requests import RequirementAssessmentOverride

    with pytest.raises(ValidationError, match=reason):
        RequirementAssessmentOverride(
            requirement_id="REQ001", difficulty_level=7, informing_questions=["WCQ001"], **maps
        )


# ── Gravity scores ──


def _gravity_by_provider(resp) -> dict:
    rankings = resp.provider_gravity["provider_rankings"]
    return {r["provider"]: r for r in rankings}


def test_recompute_uses_reviewed_gravity_scores(config_snapshot, monkeypatch):
    """A user's gravity score replaces the AI score; a score of 0 removes the link."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    responses = [
        {
            "question_id": "DPQ_G001",
            "answer": True,
            "provider_answers": {"azure": "200TB", "gcp": "2TB"},
            "provider_tiers": [
                {"provider": "azure", "severity_tier": "Large"},
                {"provider": "gcp", "severity_tier": "Small"},
            ],
        }
    ]
    # Recompute makes no AI calls: the analysis AI scores travel with it (source "ai"), as the UI sends them.
    ai = [
        {"question_id": "DPQ_G001", "provider": "azure", "tier": "Large", "score": 8, "source": "ai"},
        {"question_id": "DPQ_G001", "provider": "gcp", "tier": "Small", "score": 2, "source": "ai"},
    ]
    base = _gravity_by_provider(recompute(_recompute_request(question_responses=responses, gravity_scores=ai)))
    edited = _gravity_by_provider(
        recompute(
            _recompute_request(
                question_responses=responses,
                gravity_scores=[
                    {"question_id": "DPQ_G001", "provider": "azure", "tier": "Small", "score": 2, "rationale": "r"},
                    {"question_id": "DPQ_G001", "provider": "gcp", "score": 0},
                ],
            )
        )
    )
    # DPQ_G001 affects DRV001 and DRV002 (providerGravity in questions.json), each at priority 3 of 15 (0.2):
    # base azure 8 × 0.2 × scale × 2 drivers; edited azure 2; gcp 0 removes the link.
    scale = config_snapshot.configs["model_config.json"]["gravity"]["scale"]
    assert base["azure"]["gravity_score"] == pytest.approx(8 * 0.2 * scale * 2)
    assert base["gcp"]["gravity_score"] == pytest.approx(2 * 0.2 * scale * 2)
    assert edited["azure"]["gravity_score"] == pytest.approx(2 * 0.2 * scale * 2)
    assert (edited.get("gcp") or {}).get("gravity_score", 0) == pytest.approx(0.0)
    source = edited["azure"]["gravity_details"]["DRV001"]["sources"][0]
    assert source["score_source"] == "user" and source["score_rationale"] == "r"


# ── AI and user values, and the recompute route ──


def test_recompute_keeps_ai_values_and_applies_user_changes(config_snapshot, monkeypatch):
    """source="ai" values survive a recompute as AI values; source="user" wins."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    responses = [
        {
            "question_id": "WCQ001",
            "answer": True,
            "workload_answer": "GPU-bound training on one provider",
            "severity_tier": "Large",
        },  # validated with detail: its factor value is the AI's
        {"question_id": "DPQ_G001", "answer": True, "provider_answers": {"azure": "200TB", "gcp": "2TB"}},
    ]
    resp = recompute(
        _recompute_request(
            question_responses=responses,
            factor_contributions=[
                {"question_id": "WCQ001", "factor_id": "F001", "tier": "Large", "value": 8, "source": "ai"},
                {"question_id": "WCQ001", "factor_id": "F007", "tier": "Medium", "value": 5, "source": "ai"},
            ],
            gravity_scores=[
                {"question_id": "DPQ_G001", "provider": "azure", "tier": "Large", "score": 9, "source": "ai"},
                {"question_id": "DPQ_G001", "provider": "gcp", "tier": "Medium", "score": 5, "source": "user"},
            ],
        )
    )
    f001 = next(c for c in resp.factor_assessments["F001"]["contributing_questions"] if c["question_id"] == "WCQ001")
    assert f001["source"] == "ai" and abs(f001["impact"]) == 8
    rankings = {r["provider"]: r for r in resp.provider_gravity["provider_rankings"]}
    azure_src = rankings["azure"]["gravity_details"]["DRV001"]["sources"][0]
    gcp_src = rankings["gcp"]["gravity_details"]["DRV001"]["sources"][0]
    assert azure_src["score_source"] == "ai_provider_score" and azure_src["score"] == 9
    assert gcp_src["score_source"] == "user" and gcp_src["score"] == 5


def test_recompute_fails_for_a_validated_factor_link_without_its_ai_value(config_snapshot, monkeypatch):
    """No fallback number for factors either: a validated "yes" must carry its AI (or user) value
    for every linked factor into recompute, or scoring fails loudly."""
    from src.engine.ai_failure import AnalysisFailed

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    responses = [
        {"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound training", "severity_tier": "Large"}
    ]
    with pytest.raises(AnalysisFailed) as exc:
        recompute(
            _recompute_request(
                question_responses=responses,
                factor_contributions=[
                    {"question_id": "WCQ001", "factor_id": "F001", "tier": "Large", "value": 8, "source": "ai"},
                ],
            )
        )
    assert exc.value.causes[0].code == "no_magnitude"


def test_recompute_fails_for_a_validated_gravity_link_without_its_ai_score(config_snapshot, monkeypatch):
    """No fallback number: a validated link must carry its AI (or user) score into recompute."""
    from src.engine.ai_failure import AnalysisFailed

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    responses = [
        {
            "question_id": "DPQ_G001",
            "answer": True,
            "provider_answers": {"azure": "200TB"},
            "provider_tiers": [{"provider": "azure", "severity_tier": "Large"}],
        }
    ]
    with pytest.raises(AnalysisFailed):
        recompute(_recompute_request(question_responses=responses))


def test_recompute_route_returns_envelope(config_snapshot, monkeypatch):
    """POST /api/v1/recompute is wired, runs, and returns the {data, meta} envelope."""
    from fastapi.testclient import TestClient

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)

    client = TestClient(main.app)
    resp = client.post(
        "/api/v1/recompute",
        json={
            "workload_context": {
                "name": "wl",
                "description": "d",
                "current_provider": "aws",
                "target_platforms": ["azure", "gcp"],
                "provider_labels": {"azure": "Azure", "gcp": "GCP", "aws": "AWS"},
            },
            "question_responses": [
                {"question_id": "WCQ001", "answer": True, "workload_answer": "GPU-bound training on one provider"}
            ],
            "driver_priorities": {"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3},
            "factor_contributions": [],
            "requirement_assessments": [],
            "run_record": RUN_RECORD,
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert "data" in body and "meta" in body
    assert isinstance(body["data"]["overall_score"], int | float)


def test_recompute_carries_requirement_link_assessments_including_unlinked_answers(config_snapshot, monkeypatch):
    """A requirement's link assessments (linked or not, with reasons) pass through recompute unchanged; their keys
    are not limited to informing_questions (a not-linked or user-unlinked answer keeps its reason)."""
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _boom)
    assessments = {
        "WCQ001": {"linked": True, "reason": "critique text", "decided_by": "critique"},
        "DPQ_G001": {"linked": False, "reason": "no condition stated", "decided_by": "link"},
    }
    req = _recompute_request(
        requirement_assessments=[
            {
                "requirement_id": "REQ001",
                "applicable": True,
                "difficulty_level": 5,
                "difficulty_tier": "Medium",
                "informing_questions": ["WCQ001"],
                "informing_question_scores": {"WCQ001": 5},
                "informing_question_tiers": {"WCQ001": "Medium"},
                "activated_drivers": {"DRV001": ""},
                "link_assessments": assessments,
            }
        ]
    )
    resp = recompute(req)
    by_id = {r["requirement_id"]: r for r in resp.requirement_assessments}
    assert by_id["REQ001"]["link_assessments"] == assessments


def test_a_link_assessment_must_say_which_step_decided_it():
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        _recompute_request(
            requirement_assessments=[
                {
                    "requirement_id": "REQ001",
                    "applicable": False,
                    "difficulty_level": 0,
                    "link_assessments": {"WCQ001": {"linked": False, "reason": "r", "decided_by": "guess"}},
                }
            ]
        )


def test_recompute_rejects_driver_priorities_that_miss_a_configured_driver(config_snapshot):
    """Recompute applies the analysis check: one priority for each configured driver."""
    from fastapi import HTTPException

    request = _recompute_request(driver_priorities={"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3})
    with pytest.raises(HTTPException, match="missing DRV005") as error:
        recompute(request)
    assert error.value.status_code == 422
