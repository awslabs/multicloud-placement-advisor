"""Tests for requirement analysis (2-pass: src/engine/requirement_critique.py + requirement_linking.py).

Here pass 1 is the link step (one call per requirement) and pass 2 the critique and score step.

What is tested: pass 1 link calls ask for a justification and keep only links whose quote is verbatim;
a failed link call is not retried in our code (botocore has already retried it) and fails the stage
with its cause instead of reading as "no requirements apply"; pass 2 sees only the linked requirements
with their proposed links, and code drops invalid, unproposed and uncritiqued links; no links means no
pass 2 call; output that fails a check is retried with the failed checks listed, up to
AI_CONTENT_ATTEMPTS (default 3) when the time budget allows, then the stage fails; link assessments
record why each Yes answer is or is not linked.
How: a fake caller answering by stage name; real requirements/questions fixtures (conftest).
"""

import threading

import pytest

from engine import ai_requirement_analyzer as ra
from src.engine import requirement_critique as rc
from src.engine import requirement_linking as rl

RESPONSES = [
    {"question_id": "WCQ001", "answer": True, "workload_answer": "Yes: the compute is tied to GPUs on one provider"},
    {"question_id": "DPQ_O003", "answer": True, "provider_answers": {"aws": "infra code is Terraform for AWS"}},
]
# Each answer's separate texts (src/engine/answers.answer_texts), as the linker's quote check reads them.
ANSWERS = {
    "WCQ001": {"workload": "Yes: the compute is tied to GPUs on one provider"},
    "DPQ_O003": {"aws": "infra code is Terraform for AWS"},
}
CRITIQUE = "requirement_critique"


def _flat_questions(questions_data):
    qs = list(questions_data.get("workloadContextQuestions", []))
    for group in questions_data.get("decisionPointQuestions", {}).values():
        qs.extend(group)
    return qs


@pytest.fixture
def data(requirements_data, questions_data):
    return requirements_data["requirements"], _flat_questions(questions_data)


def _crit_row(
    rid,
    qid,
    valid,
    critique='The answer says "compute is tied to GPUs": meets (a)(b)(c).',
    quote="compute is tied to GPUs",
):
    return {
        "requirement_id": rid,
        "informing_questions": [
            {
                "critique": critique,
                "link_valid": valid,
                "question_id": qid,
                "activation_quote": quote,
                "condition_met": "c",
                "severity_tier": "Medium",
                "rationale": "r",
                "placement": "middle",
                "score": 5,
            }
        ],
        "reasoning": "why",
        "activated_drivers": {"DRV001": "d"},
        "fact_sources": [qid],
    }


class CritiqueCaller:
    """Pass 1: WCQ001 links to REQ001 only, with a justification. Pass 2: each item of ``script`` in turn
    (a list of rows, or an exception to raise); a valid REQ001 row when the script is empty.
    ``fail``: stage -> how many times that stage raises before it answers."""

    def __init__(self, script=(), fail=None):
        self.stages, self.prompts, self.guarded, self.tools, self.lock = [], [], [], {}, threading.Lock()
        self.script, self.fail = list(script), dict(fail or {})

    def call(self, prompt, tool, stage, guarded=None):
        with self.lock:
            self.stages.append(stage)
            self.tools[stage] = tool
            if stage == CRITIQUE:
                self.prompts.append(prompt)
                self.guarded.append(guarded)
            if self.fail.get(stage, 0) > 0:
                self.fail[stage] -= 1
                raise RuntimeError("throttled")
        if stage.startswith("link:"):
            applies = stage == "link:REQ001"
            return {
                "links": [
                    {
                        "question_id": "WCQ001",
                        "activation_quote": "compute is tied to GPUs" if applies else "",
                        "condition_met": "c" if applies else "",
                        "applies": applies,
                        "justification": "JUSTIFY-MARKER" if applies else "",
                    },
                    {
                        "question_id": "DPQ_O003",
                        "activation_quote": "",
                        "condition_met": "",
                        "applies": False,
                        "justification": "",
                    },
                ]
            }
        item = self.script.pop(0) if self.script else [_crit_row("REQ001", "WCQ001", True)]
        if isinstance(item, Exception):
            raise item
        return {"assessments": item}


VALIDATED = {"WCQ001": {"tier": "Medium", "evidence": ""}, "DPQ_O003": {"tier": "Medium", "evidence": ""}}


def _run(data, caller, **kwargs):
    reqs, qs = data
    responses = [dict(r) for r in RESPONSES]
    kwargs.setdefault("validated", VALIDATED)  # the fixture answers passed Pass 1
    return ra.AIRequirementAnalyzer(caller=caller).analyze_requirements(responses, qs, reqs, **kwargs)


def _codes(result):
    return [(c.code, c.kind, c.items) for c in result.failures]


# ── Pass 1: link calls ──────────────────────────────────────────────────────────


def test_every_requirement_gets_one_link_call_asking_for_a_justification(data):
    caller = CritiqueCaller()
    _run(data, caller)
    assert len([s for s in caller.stages if s.startswith("link:")]) == len(data[0])
    entry = caller.tools["link:REQ001"]["input_schema"]["properties"]["links"]["items"]
    assert "justification" in entry["required"]


def test_a_link_whose_quote_is_not_in_the_answer_is_not_kept():
    raw = {
        "links": [
            {"question_id": "WCQ001", "activation_quote": "invented words here", "condition_met": "c", "applies": True}
        ]
    }
    assert rl.linked_answers(raw, ANSWERS) == []


def test_a_failed_link_call_is_not_retried_here_and_fails_the_stage(data):
    """botocore has already retried the request, so our code does not wrap another retry around it.
    An unchecked requirement must never read as "does not apply", so the stage fails with the cause."""
    caller = CritiqueCaller(fail={"link:REQ001": 1})
    result = _run(data, caller)
    assert caller.stages.count("link:REQ001") == 1 and CRITIQUE not in caller.stages
    assert result.outcome == "failed" and result.assessments == []
    assert _codes(result) == [("call_failed", "transport", ("REQ001",))]


def test_every_failed_link_call_is_listed_in_one_cause_per_code(data):
    caller = CritiqueCaller(fail={f"link:{r['id']}": 1 for r in data[0]})
    result = _run(data, caller)
    assert result.outcome == "failed" and len(result.failures) == 1
    assert set(result.failures[0].items) == {r["id"] for r in data[0]}


def test_a_throttled_link_call_is_a_transport_cause(data):
    from botocore.exceptions import ClientError

    class Throttled(CritiqueCaller):
        def call(self, prompt, tool, stage, guarded=None):
            if stage == "link:REQ002":
                raise ClientError({"Error": {"Code": "ThrottlingException"}}, "InvokeModel")
            return super().call(prompt, tool, stage, guarded=guarded)

    result = _run(data, Throttled())
    assert _codes(result) == [("throttled", "transport", ("REQ002",))]
    assert result.metadata["failures"][0]["message"].startswith("The AI service was busy")


def test_no_links_means_no_critique_call(data):
    class NoLinks(CritiqueCaller):
        def call(self, prompt, tool, stage, guarded=None):
            if stage.startswith("link:"):
                return {
                    "links": [
                        {
                            "question_id": q,
                            "activation_quote": "",
                            "condition_met": "",
                            "applies": False,
                            "justification": "",
                        }
                        for q in ANSWERS
                    ]
                }
            return super().call(prompt, tool, stage, guarded=guarded)

    caller = NoLinks()
    result = _run(data, caller)
    assert CRITIQUE not in caller.stages and result.assessments == [] and not result.degraded


def test_no_yes_answers_means_no_calls_and_an_empty_result(data):
    caller = CritiqueCaller()
    reqs, qs = data
    result = ra.AIRequirementAnalyzer(caller=caller).analyze_requirements([], qs, reqs)
    assert caller.stages == [] and result.outcome == "success_empty" and not result.degraded


def test_parallel_cap_reads_the_environment(monkeypatch):
    monkeypatch.setenv("REQUIREMENT_PARALLEL", "12")
    assert rl.parallel_cap() == 12
    monkeypatch.setenv("REQUIREMENT_PARALLEL", "x")
    assert rl.parallel_cap() == rl.DEFAULT_PARALLEL


# ── Pass 2: critique and score ────────────────────────────────────────────────────


def test_critique_call_sees_only_linked_requirements_with_their_justifications(data):
    caller = CritiqueCaller()
    result = _run(data, caller)
    guarded, tool = caller.guarded[0], caller.tools[CRITIQUE]
    assert "<proposed_links>" in guarded and "JUSTIFY-MARKER" in guarded and "<requirement_descriptions>" in guarded
    row = tool["input_schema"]["properties"]["assessments"]["items"]
    assert row["properties"]["requirement_id"]["enum"] == ["REQ001"]
    link = row["properties"]["informing_questions"]["items"]
    assert list(link["properties"])[:2] == ["critique", "link_valid"] and link["required"][:2] == [
        "critique",
        "link_valid",
    ]
    assert caller.stages.count(CRITIQUE) == 1
    assert [a["requirement_id"] for a in result.assessments] == ["REQ001"] and not result.degraded


def test_invalid_link_drops_the_requirement(data):
    result = _run(data, CritiqueCaller(script=[[_crit_row("REQ001", "WCQ001", False)]]))
    assert result.assessments == [] and not result.degraded


def test_keep_valid_drops_unproposed_and_uncritiqued_links():
    proposed = {"REQ001": [{"question_id": "WCQ001", "quote": "q", "condition": "c", "justification": "j"}]}
    raw = {"assessments": [_crit_row("REQ001", "DPQ_O003", True), _crit_row("REQ001", "WCQ001", True, critique=" ")]}
    kept, counts = rc.keep_valid(raw, proposed)
    assert kept["assessments"] == [] and counts == {"invalid": 0, "not_proposed": 1, "no_critique": 1}
    kept, _ = rc.keep_valid({"assessments": [_crit_row("REQ001", "WCQ001", True)]}, proposed)
    assert "critique" not in kept["assessments"][0]["informing_questions"][0]


def test_keep_valid_logs_rejected_links_by_id_and_bucket(caplog):
    # A dropped link is logged with its requirement id, question id and bucket (ids only, no answer
    # content), so a rejection can be traced in the logs.
    proposed = {"REQ001": [{"question_id": "WCQ001", "quote": "q", "condition": "c", "justification": "j"}]}
    raw = {"assessments": [_crit_row("REQ001", "WCQ001", False)]}  # link_valid=False -> invalid bucket
    with caplog.at_level("INFO", logger="src.engine.requirement_critique"):
        rc.keep_valid(raw, proposed)
    msgs = [r.getMessage() for r in caplog.records]
    assert any(
        "requirement_link_rejected" in m and "rid=REQ001" in m and "qid=WCQ001" in m and "bucket=invalid" in m
        for m in msgs
    ), msgs


class TestCritiqueRetry:
    """Pass 2: up to 3 content attempts when the output fails a check; a failed call is not
    retried here; whatever still fails fails the stage."""

    def test_clean_first_attempt_is_not_retried(self, data):
        caller = CritiqueCaller()
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 1 and result.outcome == "success_nonempty" and not result.degraded

    def test_a_failed_call_is_not_retried_here_and_fails_the_stage(self, data):
        caller = CritiqueCaller(script=[RuntimeError("connection reset")])
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 1 and result.outcome == "failed"
        assert _codes(result) == [("call_failed", "transport", ("REQ001",))]

    def test_unusable_output_is_a_content_failure_retried_up_to_three_times(self, data):
        caller = CritiqueCaller(
            script=[ValueError("no tool_use"), ValueError("no tool_use"), ValueError("no tool_use")]
        )
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 3 and result.outcome == "failed"
        assert _codes(result) == [("no_tool_output", "content", ("REQ001",))]

    def test_unusable_output_then_a_clean_answer_succeeds(self, data):
        caller = CritiqueCaller(script=[ValueError("no tool_use")])
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 2 and result.outcome == "success_nonempty"

    def test_attempts_follow_the_setting(self, data, monkeypatch):
        monkeypatch.setenv("AI_CONTENT_ATTEMPTS", "2")
        bad = [_crit_row("REQ001", "WCQ001", True, quote="not in answer at all")]
        caller = CritiqueCaller(script=[bad, bad, bad])
        _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 2

    def test_retry_lists_the_failed_checks(self, data):
        bad = [_crit_row("REQ001", "WCQ001", True, quote="not in answer at all")]
        caller = CritiqueCaller(script=[bad])
        result = _run(data, caller)
        assert "YOUR PREVIOUS ANSWER FAILED THESE CHECKS" in caller.prompts[1] and "REQ001/WCQ001" in caller.prompts[1]
        assert len(result.assessments) == 1 and not result.degraded

    def test_no_retry_when_the_budget_cannot_fit_one(self, data, monkeypatch):
        ticks = iter([0.0])
        monkeypatch.setattr(rc.time, "monotonic", lambda: next(ticks, 300.0))  # pass 1 + 2 take 300 s of the default
        bad = [_crit_row("REQ001", "WCQ001", True, quote="not in answer at all")]
        caller = CritiqueCaller(script=[bad, bad])
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 1 and result.assessments == [] and result.degraded

    def test_the_callers_budget_decides_whether_a_retry_fits(self, data, monkeypatch):
        bad = [_crit_row("REQ001", "WCQ001", True, quote="not in answer at all")]
        ticks = iter([0.0])
        monkeypatch.setattr(rc.time, "monotonic", lambda: next(ticks, 100.0))  # 100 s used
        tight = CritiqueCaller(script=[bad, bad])
        _run(data, tight, budget_s=150.0)  # 50 s left: below the retry minimum
        assert tight.stages.count(CRITIQUE) == 1
        ticks = iter([0.0])
        roomy = CritiqueCaller(script=[bad, bad])
        _run(data, roomy, budget_s=540.0)  # 440 s left: every retry fits (3 attempts, the third clean)
        assert roomy.stages.count(CRITIQUE) == 3

    def test_a_check_that_keeps_failing_fails_the_stage_after_three_attempts(self, data):
        # A link whose activation_quote is not in the answer can never validate, so the stage keeps
        # failing and, after the bounded retries, fails as a content failure.
        bad = [_crit_row("REQ001", "WCQ001", True, quote="this phrase is not anywhere in the answer")]
        caller = CritiqueCaller(script=[bad, bad, bad])
        result = _run(data, caller)
        assert caller.stages.count(CRITIQUE) == 3 and result.assessments == []
        assert result.outcome == "failed" and _codes(result)[0][:2] == ("checks_failed", "content")


# ── Link assessments: why each Yes answer is, or is not, linked (Review & Adjust "Link assessment") ──────────


def test_link_assessments_give_the_critique_for_a_link_and_pass_1_reason_for_the_rest(data):
    result = _run(data, CritiqueCaller())
    req1 = result.link_assessments["REQ001"]
    assert req1["WCQ001"] == {
        "linked": True,
        "decided_by": "critique",
        "reason": 'The answer says "compute is tied to GPUs": meets (a)(b)(c).',
    }
    assert req1["DPQ_O003"]["linked"] is False and req1["DPQ_O003"]["decided_by"] == "link"
    # A requirement the link step did not propose anything for still records why each Yes answer is not linked.
    other = next(rid for rid in result.link_assessments if rid != "REQ001")
    assert set(result.link_assessments[other]) == {"WCQ001", "DPQ_O003"}
    assert all(not v["linked"] and v["decided_by"] == "link" for v in result.link_assessments[other].values())


def test_a_link_the_critique_refuses_is_not_linked_with_the_critique_as_its_reason(data):
    refusal = 'The answer says "compute is tied to GPUs": that is hardware, not this requirement\'s condition.'
    result = _run(data, CritiqueCaller(script=[[_crit_row("REQ001", "WCQ001", False, critique=refusal)]]))
    assert result.link_assessments["REQ001"]["WCQ001"] == {"linked": False, "reason": refusal, "decided_by": "critique"}


def test_no_links_at_all_still_records_why_each_answer_is_not_linked(data):
    class NoneApply(CritiqueCaller):
        def call(self, prompt, tool, stage, guarded=None):
            if stage.startswith("link:"):
                return {
                    "links": [
                        {
                            "question_id": q,
                            "activation_quote": "",
                            "condition_met": "",
                            "applies": False,
                            "justification": f"{q} states no activation condition",
                        }
                        for q in ("WCQ001", "DPQ_O003")
                    ]
                }
            return super().call(prompt, tool, stage, guarded)

    result = _run(data, NoneApply())
    assert result.assessments == []
    assert result.link_assessments["REQ001"]["WCQ001"] == {
        "linked": False,
        "reason": "WCQ001 states no activation condition",
        "decided_by": "link",
    }


def test_pass_1_reasons_name_a_quote_that_is_not_the_answers_words_as_a_code_check():
    entries = [
        {"question_id": "A", "applies": True, "justification": "j"},
        {"question_id": "B", "applies": False, "justification": "B does not meet it"},
        {"question_id": "C", "applies": True, "justification": "j"},
    ]
    judged = rc.pass1_not_proposed(entries, ok={"C"})
    assert judged == {
        "A": {"linked": False, "reason": rc.QUOTE_NOT_IN_ANSWER, "decided_by": "check"},
        "B": {"linked": False, "reason": "B does not meet it", "decided_by": "link"},
    }


def test_a_proposed_link_the_critique_did_not_assess_is_not_linked_by_a_code_check():
    proposed = {"REQ001": [{"question_id": "WCQ001", "quote": "q", "condition": "c", "justification": "j"}]}
    merged = rc.merge_link_assessments({}, proposed, verdicts={})
    assert merged == {"REQ001": {"WCQ001": {"linked": False, "reason": rc.NOT_CRITIQUED, "decided_by": "check"}}}
    verdicts = rc.link_verdicts({"assessments": [_crit_row("REQ001", "WCQ001", True, critique=" ")]}, proposed)
    assert verdicts == {}  # an empty critique is no verdict
