"""Every retry of an analysis-stage AI call says what was wrong with the attempt before it.

What is tested:
    - factor tiering and provider scoring: when every item of a batch fails its checks, the retry lists the
      failures (a batch where nothing has passed yet is not resent unchanged); when a response has no usable
      tool output, the retry says it could not be used and why.
    - requirement critique (pass 2): a retry after an output that broke its contract names what broke; a
      retry after a response with no usable output says so.
    - requirement link check (pass 1): a link the AI says applies but whose quote is not the answer's words
      is retried with the failure listed; a link verified on an earlier attempt is kept; a link still failing
      after every attempt is not proposed; a transport failure fails the requirement without a retry.

How: the stages' attempt loops run against scripted callers that record each prompt; the checks are replaced
where the test needs a given failure. No Bedrock calls.
"""

from __future__ import annotations

from typing import Any

import pytest

from src.engine import ai_requirement_analyzer as ra
from src.engine import factor_tiering as ft
from src.engine import provider_scoring as ps
from src.engine import requirement_critique as rc
from src.engine.converse_transport import StructuredOutputError

FEEDBACK = "YOUR PREVIOUS ANSWER FAILED THESE CHECKS"
UNUSABLE = "your previous response could not be used (The AI did not return a usable response)"


class Recorder:
    """A caller that records every prompt and returns (or raises) the scripted outputs in turn."""

    def __init__(self, *outputs: Any):
        self.outputs = list(outputs)
        self.prompts: list[str] = []

    def call(self, prompt, tool, stage, guarded=None):
        self.prompts.append(prompt)
        out = self.outputs.pop(0)
        if isinstance(out, BaseException):
            raise out
        return out


PAIR = ft.FactorPair("Q1", "F1", "q", (("aws", "answer"),))
ITEM = ps.ProviderItem("Q1", "aws", "q", "answer", "Medium", False)
BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}


def test_factor_tiering_lists_the_failures_when_no_pair_has_passed(monkeypatch):
    monkeypatch.setattr(ft, "validate", lambda *a: ({}, {("Q1", "F1"): "Q1/F1: tier must be C31's tier"}))
    caller = Recorder({"contributions": []}, {"contributions": []}, {"contributions": []})
    ft._attempt_batch(caller, "F1#1", [PAIR], {}, "PROMPT", "guarded", ft.StageResult(requested=1))
    assert caller.prompts[0] == "PROMPT"
    assert all(FEEDBACK in p and "Q1/F1: tier must be C31's tier" in p for p in caller.prompts[1:])


def test_factor_tiering_says_an_unusable_response_could_not_be_used(monkeypatch):
    monkeypatch.setattr(ft, "validate", lambda *a: ({"Q1": {"F1": {"tier": "Small", "value": 2}}}, {}))
    caller = Recorder(StructuredOutputError("no tool output"), {"contributions": []})
    result = ft._attempt_batch(caller, "F1#1", [PAIR], {}, "PROMPT", "guarded", ft.StageResult(requested=1))
    assert UNUSABLE in caller.prompts[1] and result.values["Q1"]["F1"]["value"] == 2


def test_provider_scoring_lists_the_failures_when_no_link_has_passed(monkeypatch):
    monkeypatch.setattr(ps, "validate", lambda *a: ({}, {("Q1", "aws"): "Q1/aws: evidence_quote is not words"}))
    caller = Recorder({"scores": []}, {"scores": []}, {"scores": []})
    ps._attempt_batch(caller, "gravity#1", [ITEM], "PROMPT", "guarded", ps.ScoringResult(requested=1), BANDS)
    assert caller.prompts[0] == "PROMPT"
    assert all(FEEDBACK in p and "Q1/aws: evidence_quote is not words" in p for p in caller.prompts[1:])


def test_provider_scoring_says_an_unusable_response_could_not_be_used(monkeypatch):
    monkeypatch.setattr(ps, "validate", lambda *a: ({("Q1", "aws"): {"score": 5}}, {}))
    caller = Recorder(StructuredOutputError("no tool output"), {"scores": []})
    ps._attempt_batch(caller, "gravity#1", [ITEM], "PROMPT", "guarded", ps.ScoringResult(requested=1), BANDS)
    assert UNUSABLE in caller.prompts[1]


@pytest.fixture
def critique(monkeypatch):
    """Requirement critique with one proposed link and a scripted pass 2; returns the prompts it sent."""
    monkeypatch.setattr(rc.CritiqueRunner, "propose", lambda self, *a: {"REQ1": [{"question_id": "Q1"}]})
    monkeypatch.setattr(rc, "critique_prompt", lambda *a: ("PROMPT", "guarded"))
    monkeypatch.setattr(ra, "_retry_fits", lambda *a: True)
    prompts: list[str] = []

    def run(*outcomes):
        script = list(outcomes)

        def assess(self, responses, questions, requirements, ctx, proposed, attempt, prompt, guarded):
            prompts.append(prompt)
            outcome = script.pop(0)
            if outcome == "contract":
                self.contract_problem = "assessment REQ1 has no applicable field"
                return None, None
            if isinstance(outcome, BaseException):
                return None, outcome
            return outcome, None

        monkeypatch.setattr(rc.CritiqueRunner, "assess", assess)
        rc.run(ra, None, [], [], [{"id": "REQ1"}], {})
        return prompts

    return run


def test_a_critique_retry_names_the_broken_contract(critique):
    prompts = critique("contract", ([], [], ra._Quality()))
    assert prompts[0] == "PROMPT"
    assert "broke the output contract: assessment REQ1 has no applicable field" in prompts[1]


def test_a_critique_retry_after_an_unusable_response_says_so(critique):
    prompts = critique(StructuredOutputError("no tool output"), ([], [], ra._Quality()))
    assert UNUSABLE in prompts[1]


# ── Requirement link check (pass 1): one call per requirement ──────────────────────────────────────


@pytest.fixture
def link_runner(monkeypatch):
    """A CritiqueRunner whose link prompt is fixed; the caller is scripted per test."""
    from src.engine import requirement_linking as rl

    monkeypatch.setattr(rl, "link_prompt", lambda req, yes: ("PROMPT", "guarded"))
    monkeypatch.setattr(rl, "link_schema", lambda qids: {"name": "link"})

    def make(*outputs):
        caller = Recorder(*outputs)
        return rc.CritiqueRunner(caller, ra), caller

    return make


LINK_CTX = {"answers": {"Q1": {"workload": "We run forty VMs on AWS today."}, "Q2": {"workload": "Two regions."}}}


def _link(qid, quote, applies=True):
    return {
        "question_id": qid,
        "applies": applies,
        "activation_quote": quote,
        "condition_met": "c",
        "justification": "j",
    }


def test_a_link_whose_quote_fails_is_retried_with_the_failure_listed(link_runner):
    runner, caller = link_runner(
        {"links": [_link("Q1", "forty VMs on Azure"), _link("Q2", "Two regions")]},
        {"links": [_link("Q1", "forty VMs on AWS today")]},
    )
    rid, links, not_proposed = runner._propose_one({"id": "REQ1"}, [("Q1", "a"), ("Q2", "b")], LINK_CTX)
    assert caller.prompts[0] == "PROMPT"
    assert FEEDBACK in caller.prompts[1] and "Q1: activation_quote is not words copied" in caller.prompts[1]
    assert [link["question_id"] for link in links] == ["Q2", "Q1"]  # Q2 verified first, kept; Q1 fixed on retry
    assert not_proposed == {} and runner.failed == []


def test_a_link_still_failing_after_every_attempt_is_not_proposed(link_runner):
    bad = {"links": [_link("Q1", "forty VMs on Azure")]}
    runner, caller = link_runner(bad, bad, bad)
    _, links, not_proposed = runner._propose_one({"id": "REQ1"}, [("Q1", "a")], LINK_CTX)
    assert len(caller.prompts) == 3 and links == []
    assert not_proposed["Q1"]["decided_by"] == "check"


def test_a_link_call_with_no_usable_output_is_retried_saying_why(link_runner):
    runner, caller = link_runner(StructuredOutputError("no tool output"), {"links": [_link("Q1", "forty VMs on AWS")]})
    _, links, _ = runner._propose_one({"id": "REQ1"}, [("Q1", "a")], LINK_CTX)
    assert UNUSABLE in caller.prompts[1] and [link["question_id"] for link in links] == ["Q1"]


def test_a_link_call_that_fails_in_transport_fails_the_requirement(link_runner):
    from botocore.exceptions import ClientError

    error = ClientError({"Error": {"Code": "ThrottlingException", "Message": "slow down"}}, "Converse")
    runner, caller = link_runner(error)
    assert runner._propose_one({"id": "REQ1"}, [("Q1", "a")], LINK_CTX) == ("REQ1", [], {})
    assert len(caller.prompts) == 1 and runner.failed[0][0] == "REQ1"
