"""Tests for analysis request validation: the request models (app/models/requests.py) and
analysis_service._validate_analysis_request.

What is tested:
    - an answer is a strict boolean; a Yes answer's text goes in workload_answer or provider_answers, chosen
      by the list the question sits in (questions.json), never both; a No answer carries no text
    - size bounds: answer text length, response count and the serialised question_responses total
      (TOTAL_ANSWER_MAX_CHARS), which still admits a dense, evidence-laden upload
    - question ids are checked against the configuration read at run time; target platforms must name at
      least two distinct providers; driver priorities are a strict map of whole numbers, must name exactly the
      configured driver ids and sit inside drivers[].priorityRange
    - the answer-check request takes the named text object and nothing else

How: requests go through the FastAPI TestClient (the API answers 400 for a model validation error) or
straight to the validator (422); the real config snapshot is used.
"""

import copy

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app import main
from app.models import requests as requests_models
from app.questions import flatten_questions
from app.services import _config, analysis_service

DRIVER_PRIORITIES = {
    "DRV001": 3,
    "DRV002": 3,
    "DRV003": 3,
    "DRV004": 3,
    "DRV005": 3,
}


def _payload(responses):
    return {
        "workload_context": {
            "name": "validation test",
            "description": "test",
            "target_platforms": ["aws", "azure"],
            "provider_labels": {"aws": "AWS", "azure": "Azure"},
        },
        "question_responses": responses,
        "driver_priorities": DRIVER_PRIORITIES,
    }


@pytest.mark.parametrize("invalid_answer", [{"nested": ["value"]}, ["nested"], 1, None, "provider details", "true"])
def test_structured_and_non_contract_answers_return_400(invalid_answer):
    response = TestClient(main.app).post(
        "/api/v1/analyses",
        json=_payload([{"question_id": "WCQ001", "answer": invalid_answer}]),
    )
    assert response.status_code == 400


def test_a_repeated_target_provider_id_returns_400_naming_it():
    payload = _payload([{"question_id": "WCQ001", "answer": False}])
    payload["workload_context"]["target_platforms"] = ["aws", "azure", "AWS"]
    response = TestClient(main.app).post("/api/v1/analyses", json=payload)
    assert response.status_code == 400
    assert "target_platforms lists aws more than once" in response.text


def test_oversized_answer_text_returns_400():
    client = TestClient(main.app)
    for response_item in (
        {"question_id": "WCQ001", "answer": True, "workload_answer": "x" * 2001},
        {"question_id": "DPQ_G001", "answer": True, "provider_answers": {"aws": "x" * 2001}},
    ):
        response = client.post("/api/v1/analyses", json=_payload([response_item]))
        assert response.status_code == 400


def test_response_count_is_bounded_at_model_boundary():
    responses = [{"question_id": "WCQ001", "answer": False} for _ in range(101)]
    response = TestClient(main.app).post("/api/v1/analyses", json=_payload(responses))
    assert response.status_code == 400


def test_duplicate_and_unknown_question_ids_are_rejected(config_snapshot):
    duplicate = requests_models.AnalysisRequest(
        **_payload(
            [
                {"question_id": "WCQ001", "answer": False},
                {"question_id": "WCQ001", "answer": False},
            ]
        )
    )
    with pytest.raises(HTTPException, match="Duplicate") as duplicate_error:
        analysis_service._validate_analysis_request(duplicate)
    assert duplicate_error.value.status_code == 422

    unknown = requests_models.AnalysisRequest(**_payload([{"question_id": "NOT_A_QUESTION", "answer": False}]))
    with pytest.raises(HTTPException, match="Unknown") as unknown_error:
        analysis_service._validate_analysis_request(unknown)
    assert unknown_error.value.status_code == 422


def test_total_serialized_prompt_input_is_bounded(config_snapshot):
    """The size gate rejects a serialised question_responses payload over the cap.

    A payload that respects the per-answer (2000) and per-field (5000) limits across the real
    question set cannot reach the cap (TOTAL_ANSWER_MAX_CHARS), so this builds an oversized
    request directly (bypassing field validation) to exercise the guard itself.
    """
    question_ids = [question["id"] for question in flatten_questions(config_snapshot.configs["questions.json"])]
    assert len(question_ids) >= 20
    # One oversized response whose serialized form alone exceeds the cap.
    oversized = requests_models.QuestionResponseRequest.model_construct(
        question_id=question_ids[0],
        answer=True,
        workload_answer="x" * (requests_models.TOTAL_ANSWER_MAX_CHARS + 1000),
        confidence="high",
    )
    request = requests_models.AnalysisRequest.model_construct(
        workload_context=requests_models.WorkloadInfoRequest(
            name="validation test",
            description="test",
            target_platforms=["aws", "azure"],
            provider_labels={"aws": "AWS", "azure": "Azure"},
        ),
        question_responses=[oversized],
        driver_priorities=requests_models.DriverPrioritiesRequest(**DRIVER_PRIORITIES),
    )
    with pytest.raises(HTTPException, match="Serialized") as error:
        analysis_service._validate_analysis_request(request)
    assert error.value.status_code == 422


def test_dense_evidence_laden_payload_within_cap_is_accepted(config_snapshot):
    """A realistic dense upload passes the size gate.

    Every question is answered with its Pass 1 severity metadata (severity_tier, supporting_finding_id
    and supporting_evidence), as a thorough interactive session or a re-uploaded scenario carries.
    """
    question_ids = [question["id"] for question in flatten_questions(config_snapshot.configs["questions.json"])]
    responses = [
        {
            "question_id": qid,
            "answer": True,
            **(
                {"provider_answers": {"aws": "detailed answer establishing a provider constraint " * 30}}
                if qid.startswith("DPQ")
                else {"workload_answer": "detailed answer establishing a provider constraint " * 30}
            ),  # ~1500 chars
            "severity_tier": "Medium",
            "supporting_finding_id": f"{qid}-M1",
            "supporting_evidence": "gate reasoning chain " * 200,  # ~4200 chars, < 5000 cap
        }
        for qid in question_ids
    ]
    request = requests_models.AnalysisRequest(**_payload(responses))
    # Must not raise: the dense but valid payload is under the cap.
    assert analysis_service._validate_analysis_request(request) is not None


def test_answer_is_a_strict_boolean_with_its_text_in_the_named_object():
    assert requests_models.QuestionResponseRequest(question_id="WCQ001", answer=False).answer is False
    assert (
        requests_models.QuestionResponseRequest(question_id="WCQ001", answer=True, workload_answer="t").workload_answer
        == "t"
    )
    assert requests_models.QuestionResponseRequest(
        question_id="DPQ_G001", answer=True, provider_answers={"aws": "t"}
    ).provider_answers == {"aws": "t"}
    for answer in ("provider details", "true", "AWS: 8TB", 1):
        with pytest.raises(ValidationError):
            requests_models.QuestionResponseRequest(question_id="WCQ001", answer=answer, workload_answer="t")


@pytest.mark.parametrize(
    "item, reason",
    [
        (
            {"question_id": "DPQ_G001", "answer": True, "provider_answers": {"aws": "t"}, "workload_answer": "t"},
            "not both",
        ),
        ({"question_id": "WCQ001", "answer": False, "workload_answer": "t"}, "a No answer carries no text"),
        ({"question_id": "DPQ_G001", "answer": False, "provider_answers": {"aws": "t"}}, "a No answer carries no text"),
        ({"question_id": "WCQ001", "answer": True, "workload_answer": "t", "notes": "t"}, "Extra inputs"),
    ],
)
def test_answer_text_lives_in_one_object(item, reason):
    with pytest.raises(ValidationError, match=reason):
        requests_models.QuestionResponseRequest(**item)


@pytest.mark.parametrize(
    "item, reason",
    [
        ({"question_id": "DPQ_G001", "answer": True}, "a Yes decision answer needs provider_answers"),
        ({"question_id": "WCQ001", "answer": True}, "a Yes workload answer needs workload_answer"),
        ({"question_id": "WCQ001", "answer": True, "provider_answers": {"aws": "t"}}, "goes in workload_answer"),
        ({"question_id": "DPQ_G001", "answer": True, "workload_answer": "t"}, "goes in provider_answers"),
    ],
)
def test_answer_text_object_follows_the_questions_configured_type(config_snapshot, item, reason):
    """Which object a question's text goes in comes from its type in config (the list it sits in), not its id."""
    request = requests_models.AnalysisRequest(**_payload([item]))
    with pytest.raises(HTTPException, match=reason) as error:
        analysis_service._validate_analysis_request(request, config_snapshot)
    assert error.value.status_code == 422


def test_a_question_moved_to_the_other_list_takes_the_other_object(config_snapshot):
    """With WCQ001 moved into a decision list in config, its answer needs provider_answers, whatever its id."""
    snapshot = copy.deepcopy(config_snapshot)
    questions = snapshot.configs["questions.json"]
    moved = next(q for q in questions["workloadContextQuestions"] if q["id"] == "WCQ001")
    questions["workloadContextQuestions"].remove(moved)
    questions["decisionPointQuestions"]["gravity"].append({**moved, "category": "decision_point"})
    ok = requests_models.AnalysisRequest(
        **_payload([{"question_id": "WCQ001", "answer": True, "provider_answers": {"aws": "t"}}])
    )
    analysis_service._validate_analysis_request(ok, snapshot)
    wrong = requests_models.AnalysisRequest(
        **_payload([{"question_id": "WCQ001", "answer": True, "workload_answer": "t"}])
    )
    with pytest.raises(HTTPException, match="goes in provider_answers"):
        analysis_service._validate_analysis_request(wrong, snapshot)


def test_answer_check_request_takes_the_named_object_not_notes():
    assert requests_models.AIFollowUpRequest(
        question_id="DPQ_G001", provider_answers={"aws": "t"}
    ).provider_answers == {"aws": "t"}
    with pytest.raises(ValidationError, match="Extra inputs"):
        requests_models.AIFollowUpRequest(question_id="WCQ001", notes="AWS: t")
    with pytest.raises(ValidationError, match="needs the answer's text"):
        requests_models.AIFollowUpRequest(question_id="WCQ001")


def test_worker_revalidates_question_ids_against_refreshed_generation(monkeypatch, config_snapshot):
    changed_configs = copy.deepcopy(dict(config_snapshot.configs))
    changed_configs["questions.json"]["workloadContextQuestions"] = [
        question
        for question in changed_configs["questions.json"]["workloadContextQuestions"]
        if question["id"] != "WCQ001"
    ]
    refreshed = type(config_snapshot)(
        configs=changed_configs,
        config_hash="changed-hash",
        source="deployed",
        generation="changed-generation",
    )
    monkeypatch.setattr(_config, "get_config_snapshot", lambda force_refresh=False: refreshed)
    request = requests_models.AnalysisRequest(**_payload([{"question_id": "WCQ001", "answer": False}]))
    with pytest.raises(HTTPException, match="Unknown") as error:
        analysis_service.run_analysis(request)
    assert error.value.status_code == 422


def test_run_analysis_rejects_mutated_repeated_target_with_422(monkeypatch, config_snapshot):
    request = requests_models.AnalysisRequest(**_payload([]))
    request.workload_context.target_platforms = ["AWS", "aws"]
    monkeypatch.setattr(
        main,
        "get_config_snapshot",
        lambda force_refresh=False: config_snapshot,
    )

    with pytest.raises(HTTPException, match="at least two distinct providers") as error:
        analysis_service.run_analysis(request)

    assert error.value.status_code == 422


def test_driver_priorities_are_checked_against_the_configured_priority_range(config_snapshot):
    """The API's 1-10 is an outer bound; the analysis rejects a priority outside drivers[].priorityRange (1-5)."""
    request = requests_models.AnalysisRequest(
        **{
            **_payload([{"question_id": "WCQ001", "answer": False}]),
            "driver_priorities": {**DRIVER_PRIORITIES, "DRV003": 6},
        }
    )
    with pytest.raises(HTTPException, match="configured priority range is 1 to 5") as error:
        analysis_service._validate_analysis_request(request, config_snapshot)
    assert error.value.status_code == 422
    analysis_service._validate_analysis_request(
        requests_models.AnalysisRequest(**_payload([{"question_id": "WCQ001", "answer": False}])), config_snapshot
    )


def test_driver_priorities_are_a_strict_map_of_whole_numbers_within_the_outer_bounds():
    """The request takes a map of driver id to priority; strings, floats, booleans, out-of-range values, bad ids
    and an empty map are refused (no coercion)."""
    model = requests_models.DriverPrioritiesRequest
    assert model.model_validate({"DRV001": 1, "ANY_ID": 10}).model_dump() == {"DRV001": 1, "ANY_ID": 10}
    for invalid in (
        {"DRV001": "3"},
        {"DRV001": 3.0},
        {"DRV001": True},
        {"DRV001": 0},
        {"DRV001": 11},
        {"bad id": 3},
        {},
        {f"D{i}": 3 for i in range(requests_models.MAX_DRIVER_PRIORITIES + 1)},
    ):
        with pytest.raises(ValidationError):
            model.model_validate(invalid)
    response = TestClient(main.app).post(
        "/api/v1/analyses", json={**_payload([]), "driver_priorities": {**DRIVER_PRIORITIES, "DRV001": "3"}}
    )
    assert response.status_code == 400


@pytest.mark.parametrize(
    "priorities, message",
    [
        ({k: v for k, v in DRIVER_PRIORITIES.items() if k != "DRV004"}, "missing DRV004"),
        ({**DRIVER_PRIORITIES, "DRV006": 3}, "unknown DRV006"),
    ],
)
def test_driver_priorities_must_name_exactly_the_configured_drivers(config_snapshot, priorities, message):
    """A missing or unknown driver id is a 422 naming the id, checked against the configured drivers."""
    request = requests_models.AnalysisRequest(**{**_payload([]), "driver_priorities": priorities})
    with pytest.raises(HTTPException, match=message) as error:
        analysis_service._validate_analysis_request(request, config_snapshot)
    assert error.value.status_code == 422


def test_driver_ids_come_from_the_configuration(config_snapshot):
    """The ids are read from drivers.json: with a driver renamed in the snapshot, the old id is unknown."""
    snapshot = copy.deepcopy(config_snapshot)
    snapshot.configs["drivers.json"]["drivers"][0]["id"] = "PERF"
    request = requests_models.AnalysisRequest(**_payload([]))
    with pytest.raises(HTTPException, match="missing PERF; unknown DRV001"):
        analysis_service._validate_analysis_request(request, snapshot)
    renamed = {"PERF" if k == "DRV001" else k: v for k, v in DRIVER_PRIORITIES.items()}
    analysis_service._validate_analysis_request(
        requests_models.AnalysisRequest(**{**_payload([]), "driver_priorities": renamed}), snapshot
    )
