"""Tests for the parallel AI analysis stages: factor tiering and provider scoring.

What is tested:
    - factor tiering: pairs are Yes answers x linked factors; values are clamped
      into the factor's tier band; unrequested pairs are ignored; pairs are batched one factor per call;
      cross-provider balance factors see every target and the current provider
    - provider scoring: the Pass 1 tier (the tier answer validation set per provider) is enforced and
      scores are clamped into its band from gravity.tier_bands
    - evidence checks: a quote or statement number that fails the check is retried with the failures
      listed, up to three attempts, then dropped and counted; a cut-off batch is split and both halves run
    - run_stages: every unit runs; a failed or timed-out unit carries its cause (no fallback values)
    - run_analysis: AI factor values reach factor scores (source "ai") and AI
      provider scores reach gravity (score_source "ai_provider_score"); any failed stage fails the
      analysis (AnalysisFailed); an unvalidated answer is ROC-scored (Rank Order Centroid), never sent to the AI

How: a fake Bedrock caller answers from the requested items; the real config snapshot is used.
"""

import threading

from app.models.requests import AnalysisRequest
from app.services import _config
from app.services.accept_service import accept_unchanged
from app.services.analysis_service import run_analysis
from app.services.analysis_stages import StageInputs, run_stages
from src.engine import factor_tiering, provider_scoring
from src.engine.ai_requirement_analyzer import AIRequirementAnalysisResult

DPQ_G001_RESPONSE = {
    "question_id": "DPQ_G001",
    "answer": True,
    "severity_tier": "Medium",  # Pass 1 validated the answer (its highest provider tier)
    "provider_answers": {"aws": "8TB in S3", "on-premises": "20TB in historian DBs"},
    "provider_tiers": [
        {"provider": "aws", "severity_tier": "Small", "is_sufficient": True},
        {"provider": "on-premises", "severity_tier": "Medium", "is_sufficient": True},
    ],
}


ALL_FACTORS = tuple(f"F{n:03d}" for n in range(1, 13))  # answers every requested pair (extras are ignored)


class FakeCaller:
    """Answers each stage call from the requested items; records concurrency."""

    def __init__(self, fail_stage: str = ""):
        self.fail_stage = fail_stage
        self.stages = []
        self.guarded = []
        self._lock = threading.Lock()

    def call(self, prompt, tool, stage, guarded=None):
        with self._lock:
            self.stages.append(stage)
            self.guarded.append(guarded or "")
        if self.fail_stage and stage.startswith(self.fail_stage):
            raise RuntimeError("boom")
        if tool["name"] == factor_tiering.TOOL_NAME:
            return {
                "contributions": [
                    {
                        "question_id": "DPQ_G001",
                        "factor_id": fid,
                        "link_valid": True,
                        "critique": "data volume",
                        "tier": "Large",
                        "criterion_id": _large_primary_only(guarded or "", fid),
                        "secondaries": [],
                        "primary_quote": "20TB in historian DBs",
                        "primary_relation": "SUPPORTS",
                        "ranked_statements": [2],
                        "selected_statements": [2],
                        "value": 99,
                        "rationale": "large data",
                    }
                    for fid in ALL_FACTORS
                ]
            }
        return {
            "scores": [
                {
                    "question_id": "DPQ_G001",
                    "provider": "aws",
                    "evidence_quote": "8TB in S3",
                    "tier": "Large",
                    "score": 9,
                    "rationale": "8TB",
                },
                {
                    "question_id": "DPQ_G001",
                    "provider": "on-premises",
                    "evidence_quote": "20TB in historian DBs",
                    "tier": "Medium",
                    "score": 6,
                    "rationale": "20TB",
                },
                {
                    "question_id": "DPQ_X",
                    "provider": "gcp",
                    "evidence_quote": "x y z",
                    "tier": "Small",
                    "score": 2,
                    "rationale": "not requested",
                },
            ]
        }


def _large_primary_only(guarded: str, factor_id: str) -> str:
    """Return the first Large criterion with no secondary in the prompt's criteria list for ``factor_id`` ("" when none)."""
    import re

    block = guarded.split(f"#### Criteria of {factor_id} ", 1)
    if len(block) < 2:
        return ""
    for line in block[1].split("\n")[1:]:
        m = re.match(r"^(C\d+) \[Large\] primary: ", line)
        if not line.startswith("C"):
            break
        if m and "| secondary" not in line:
            return m.group(1)
    return ""


def _questions(config_snapshot):
    from app.questions import flatten_questions

    return flatten_questions(config_snapshot.configs["questions.json"])


def _inputs(config_snapshot, caller, requirements=None):
    factors = config_snapshot.configs["factors.json"]["factors"]
    return StageInputs(
        responses=[DPQ_G001_RESPONSE],
        questions=_questions(config_snapshot),
        factors=factors,
        factor_knowledge={f["id"]: "## Magnitude Test\nTiers..." for f in factors},
        target_platforms=["aws", "azure", "gcp"],
        # The on-premises estate is the current provider (not a target): its answers are still scored.
        current_provider="on-premises",
        run_requirements=requirements
        or (lambda: ([], {"component": "requirement_analysis", "outcome": "success_empty", "degraded": False})),
        caller_factory=lambda: caller,
        gravity_tier_bands=config_snapshot.configs["model_config.json"]["gravity"]["tier_bands"],
    )


def test_factor_pairs_are_yes_answers_by_linked_factor(config_snapshot):
    pairs = factor_tiering.collect_pairs(
        [DPQ_G001_RESPONSE, {"question_id": "DPQ_G002", "answer": False}], _questions(config_snapshot)
    )
    assert pairs and {p.question_id for p in pairs} == {"DPQ_G001"}
    assert dict(pairs[0].texts) == {"aws": "8TB in S3", "on-premises": "20TB in historian DBs"}
    assert (
        '{"provider": "aws", "statements": [{"n": 1, "statement": "8TB in S3"}]}' in pairs[0].response
    )  # JSON, never "aws: ..."


def test_provider_scoring_enforces_pass1_tier_and_clamps(config_snapshot):
    items = provider_scoring.collect_items(
        [DPQ_G001_RESPONSE], _questions(config_snapshot), {"aws", "on-premises", "azure", "gcp"}
    )
    assert {(i.provider, i.pass1_tier) for i in items} == {("aws", "Small"), ("on-premises", "Medium")}
    bands = config_snapshot.configs["model_config.json"]["gravity"]["tier_bands"]
    scores, failures = provider_scoring.validate(
        FakeCaller().call("", {"name": provider_scoring.TOOL_NAME}, "p"), items, bands
    )
    assert failures == {}
    # The AI said Large 9 for aws, but Pass 1 validated Small: tier kept, score clamped to 3.
    assert scores[("DPQ_G001", "aws")] == {"score": 3, "tier": "Small", "rationale": "8TB"}
    assert scores[("DPQ_G001", "on-premises")]["score"] == 6
    assert ("DPQ_X", "gcp") not in scores


def test_provider_scoring_clamps_to_the_configured_bands(config_snapshot):
    """The AI stage clamps into gravity.tier_bands as configured, not a hard-coded copy."""
    items = provider_scoring.collect_items(
        [DPQ_G001_RESPONSE], _questions(config_snapshot), {"aws", "on-premises", "azure", "gcp"}
    )
    bands = {"Small": {"min": 1, "max": 2}, "Medium": {"min": 3, "max": 5}, "Large": {"min": 6, "max": 10}}
    scores, failures = provider_scoring.validate(
        FakeCaller().call("", {"name": provider_scoring.TOOL_NAME}, "p"), items, bands
    )
    assert failures == {}
    assert scores[("DPQ_G001", "aws")]["score"] == 2  # Small, clamped to the configured max of 2
    assert scores[("DPQ_G001", "on-premises")]["score"] == 5  # Medium, clamped to the configured max of 5


def test_run_stages_passes_the_configured_gravity_bands_to_the_prompt(config_snapshot):
    caller = FakeCaller()
    bands = {"Small": {"min": 1, "max": 2}, "Medium": {"min": 3, "max": 5}, "Large": {"min": 6, "max": 10}}
    inputs = _inputs(config_snapshot, caller)
    run_stages(type(inputs)(**{**inputs.__dict__, "gravity_tier_bands": bands}))
    sent = [g for stage, g in zip(caller.stages, caller.guarded, strict=False) if stage.startswith("provider_scoring")]
    assert sent and "tier band: 1-2" in sent[0] and "tier band: 3-5" in sent[0]


def test_run_stages_runs_every_unit_and_clamps_factor_values(config_snapshot):
    caller = FakeCaller()
    outcome = run_stages(_inputs(config_snapshot, caller))
    assert {s.split(":")[0] for s in caller.stages} == {"factor_tiering", "provider_scoring"}
    f005 = outcome.factor_contributions["DPQ_G001"]["F005"]
    assert f005["tier"] == "Large" and f005["value"] == 10  # 99 clamped to the Large band max
    assert outcome.provider_scores[("DPQ_G001", "on-premises")]["score"] == 6
    meta = outcome.ai_metadata()
    assert meta["degraded"] is False and len(meta["stages"]) == 3


def test_a_failed_stage_carries_its_cause_and_no_fallback_values(config_snapshot):
    outcome = run_stages(_inputs(config_snapshot, FakeCaller(fail_stage="provider_scoring")))
    assert outcome.provider_scores == {}
    assert outcome.provider_metadata["outcome"] == "failed" and outcome.provider_metadata["degraded"] is True
    assert outcome.factor_contributions and outcome.factor_metadata["outcome"] == "success"
    causes = outcome.failures()
    assert [(c.stage, c.code, c.kind) for c in causes] == [("provider_scoring", "call_failed", "transport")]
    assert set(causes[0].items) == {"DPQ_G001/aws", "DPQ_G001/on-premises"}


def test_budget_is_a_hard_limit_for_a_hung_call(config_snapshot, monkeypatch):
    """A call still running at the budget is abandoned, not waited for."""
    import time

    from app.services import analysis_stages

    monkeypatch.setattr(analysis_stages, "STAGES_TIMEOUT_S", 0.5)
    release = threading.Event()

    def hung_requirements():
        release.wait(10)
        return [], {"component": "requirement_analysis", "outcome": "success_empty", "degraded": False}

    started = time.monotonic()
    outcome = run_stages(_inputs(config_snapshot, FakeCaller(), requirements=hung_requirements))
    elapsed = time.monotonic() - started
    release.set()
    assert elapsed < 3
    assert [(c.stage, c.code) for c in outcome.failures()] == [("requirement_analysis", "stage_timeout")]
    assert outcome.provider_scores  # the fast stages finished


def test_run_analysis_applies_ai_factor_values_and_provider_scores(config_snapshot, monkeypatch):
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "BedrockToolCaller", FakeCaller)

    class _NoRequirements:
        def analyze_requirements(self, *args, **kwargs):
            return AIRequirementAnalysisResult(assessments=[], outcome="success_empty")

    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _NoRequirements)
    request = AnalysisRequest(
        workload_context={
            "name": "w",
            "description": "d",
            "current_provider": "aws",
            "target_platforms": ["aws", "azure", "gcp"],
            "provider_labels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
        },
        question_responses=[DPQ_G001_RESPONSE],
        driver_priorities={"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3},
    )
    response = run_analysis(request)

    f005 = next(
        c for c in response.factor_assessments["F005"]["contributing_questions"] if c["question_id"] == "DPQ_G001"
    )
    assert f005["source"] == "ai" and abs(f005["impact"]) == 10 and f005["rationale"] == "large data"
    # Review stage: the per-question, per-provider gravity that Review & Adjust shows.
    source = response.review_gravity["aws"]["DRV001"]["sources"][0]
    # AI said Large 9 for aws; Pass 1 validated Small, so score 3 × (priority 3 / total priority 15) × scale.
    scale = config_snapshot.configs["model_config.json"]["gravity"]["scale"]
    assert source["score"] == 3 and source["score_source"] == "ai_provider_score"
    assert abs(source["weighted_gravity"] - 3 * (3 / 15) * scale) < 1e-9
    assert response.ai_metadata["stages"][2]["component"] == "provider_scoring"
    # Accepted unchanged, the full calculation ranks with the same AI score.
    accepted = accept_unchanged(request, response)
    rankings = {r["provider"]: r for r in accepted.provider_gravity["provider_rankings"]}
    ranked = rankings["aws"]["gravity_details"]["DRV001"]["sources"][0]
    assert ranked["score"] == 3 and ranked["score_source"] == "ai_provider_score"
    assert abs(ranked["weighted_gravity"] - source["weighted_gravity"]) < 1e-9


def _request(responses):
    return AnalysisRequest(
        workload_context={
            "name": "w",
            "description": "d",
            "current_provider": "aws",
            "target_platforms": ["aws", "azure", "gcp"],
            "provider_labels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
        },
        question_responses=responses,
        driver_priorities={"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3},
    )


class _NoRequirements:
    def analyze_requirements(self, *args, **kwargs):
        return AIRequirementAnalysisResult(assessments=[], outcome="success_empty")


def test_any_failed_stage_fails_the_analysis_with_its_causes(config_snapshot, monkeypatch):
    """A failed AI stage raises AnalysisFailed instead of scoring defaults (no fallback numbers)."""
    import pytest

    from src.engine.ai_failure import AnalysisFailed

    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "BedrockToolCaller", lambda: FakeCaller(fail_stage="factor_tiering"))
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _NoRequirements)
    with pytest.raises(AnalysisFailed) as failed:
        run_analysis(_request([DPQ_G001_RESPONSE]))
    assert failed.value.kind == "transport"
    assert {c.stage for c in failed.value.causes} == {"factor_tiering"}
    assert "factor_tiering: The AI call failed" in failed.value.summary()


def test_an_unvalidated_answer_is_roc_scored_and_never_sent_to_the_ai(config_snapshot, monkeypatch):
    """An answer with no Pass 1 tier is ROC-scored and not sent to the AI.

    Its gravity link and factor contributions have source "roc_unvalidated" and a rationale that says
    "Not validated".
    """
    unvalidated = {k: v for k, v in DPQ_G001_RESPONSE.items() if k not in ("severity_tier", "provider_tiers")}
    caller = FakeCaller()
    monkeypatch.setattr(_config, "get_config_snapshot", lambda **kwargs: config_snapshot)
    monkeypatch.setattr(_config, "BedrockToolCaller", lambda: caller)
    monkeypatch.setattr(_config, "AIRequirementAnalyzer", _NoRequirements)
    response = run_analysis(_request([unvalidated]))
    assert caller.stages == []  # nothing asked of the AI for this answer
    source = response.review_gravity["aws"]["DRV001"]["sources"][0]
    assert source["score_source"] == "roc_unvalidated" and "Not validated" in source["score_rationale"]
    f005 = next(
        c for c in response.factor_assessments["F005"]["contributing_questions"] if c["question_id"] == "DPQ_G001"
    )
    assert f005["source"] == "roc_unvalidated" and "Not validated" in f005["rationale"]


# ── Evidence checks: failed items are retried with the failures listed, then dropped and counted ──


class ScriptedCaller:
    """Returns each scripted tool input in turn and records the prompts."""

    def __init__(self, *outputs):
        self.outputs, self.prompts = list(outputs), []

    def call(self, prompt, tool, stage, guarded=None):
        self.prompts.append(prompt)
        return self.outputs.pop(0)


def _gravity_items(config_snapshot):
    return provider_scoring.collect_items(
        [DPQ_G001_RESPONSE], _questions(config_snapshot), {"aws", "on-premises", "azure", "gcp"}
    )


def _gravity_bands(config_snapshot):
    return config_snapshot.configs["model_config.json"]["gravity"]["tier_bands"]


def _score(provider, quote, score):
    return {
        "question_id": "DPQ_G001",
        "provider": provider,
        "evidence_quote": quote,
        "tier": "Small",
        "score": score,
        "rationale": "r",
    }


def test_gravity_unverified_quote_is_retried_with_the_failures_listed(config_snapshot):
    items = _gravity_items(config_snapshot)
    bad = {"scores": [_score("aws", "20TB in historian DBs", 2), _score("on-premises", "20TB in historian DBs", 5)]}
    good = {"scores": [_score("aws", "8TB in S3", 3), _score("on-premises", "20TB in historian DBs", 4)]}
    caller = ScriptedCaller(bad, good)
    result = provider_scoring.run_batch(caller, "DPQ_G", items, {}, _gravity_bands(config_snapshot))
    assert len(caller.prompts) == 2 and "YOUR PREVIOUS ANSWER FAILED THESE CHECKS" in caller.prompts[1]
    assert result.scores[("DPQ_G001", "aws")]["score"] == 3
    assert result.scores[("DPQ_G001", "on-premises")]["score"] == 5  # first attempt kept where it passed
    assert result.verify_dropped == 0


def test_gravity_still_unverified_after_three_attempts_fails_the_stage(config_snapshot):
    items = _gravity_items(config_snapshot)
    bad = {"scores": [_score("aws", "nothing like the answer", 2), _score("on-premises", "20TB in historian DBs", 5)]}
    caller = ScriptedCaller(bad, bad, bad)
    result = provider_scoring.run_batch(caller, "DPQ_G", items, {}, _gravity_bands(config_snapshot))
    assert len(caller.prompts) == 3 and ("DPQ_G001", "aws") not in result.scores and result.verify_dropped == 1
    meta = provider_scoring.metadata(result)
    assert meta["outcome"] == "failed" and meta["failures"][0]["code"] == "checks_failed"
    assert meta["failures"][0]["items"] == ["DPQ_G001/aws"]


def test_factor_ai_chosen_tier_is_returned_as_given(config_snapshot):
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}
    raw = {
        "contributions": [
            {
                "question_id": p.question_id,
                "factor_id": p.factor_id,
                "link_valid": True,
                "criterion_has_and": False,
                "critique": "c",
                "ranked_statements": [1],
                "selected_statements": [1],
                "tier": "Large",
                "value": 9,
                "rationale": "r",
            }
            for p in pairs
        ]
    }
    values, failures = factor_tiering.validate(raw, pairs, factors)
    assert failures == {}
    assert {v["tier"] for by_factor in values.values() for v in by_factor.values()} == {"Large"}


def test_factor_bad_statement_number_fails_after_three_attempts(config_snapshot):
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}
    bad = {
        "contributions": [
            {
                "question_id": p.question_id,
                "factor_id": p.factor_id,
                "link_valid": True,
                "criterion_has_and": False,
                "critique": "c",
                "ranked_statements": [9],
                "selected_statements": [9],
                "tier": "Small",
                "value": 2,
                "rationale": "r",
            }
            for p in pairs
        ]
    }
    caller = ScriptedCaller(bad, bad, bad)
    result = factor_tiering.run_batch(caller, "DPQ_G", pairs, factors, {})
    assert len(caller.prompts) == 3 and result.values == {} and result.verify_dropped == len(pairs)
    assert factor_tiering.metadata(result)["outcome"] == "failed"
    assert {c.code for c in result.failures} == {"checks_failed"}


def test_factor_pair_missing_from_the_output_is_a_failed_check(config_snapshot):
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}
    values, failures = factor_tiering.validate({"contributions": []}, pairs, factors)
    assert values == {} and len(failures) == len(pairs)
    assert all("no result returned" in msg for msg in failures.values())


def test_categories_are_chunked_without_splitting_a_question():
    from src.engine.bedrock_tool import chunk_by_question

    pairs = [
        factor_tiering.FactorPair(f"WCQ{q:03d}", f"F00{f}", "q", (("workload", "a"),))
        for q in range(1, 9)
        for f in range(1, 5)
    ]
    chunks = chunk_by_question(pairs, 12)
    assert [len(c) for c in chunks] == [12, 12, 8]
    assert all(len({p.question_id for p in c}) * 4 == len(c) for c in chunks)


def test_cut_off_batch_is_split_and_both_halves_run(config_snapshot):
    from src.engine.bedrock_tool import OutputTruncated

    pairs = [
        factor_tiering.FactorPair(q, "F001", "q", (("workload", "we keep ten servers here"),))
        for q in ("WCQ001", "WCQ002")
    ]
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}

    class CutOnce:
        """Cuts the first call off: the batch splits at a question boundary and runs both halves."""

        def __init__(self):
            self.calls = 0

        def call(self, prompt, tool, stage, guarded=None):
            self.calls += 1
            if self.calls == 1:
                raise OutputTruncated("cut")
            qid = "WCQ001" if "question_id: WCQ001" in guarded else "WCQ002"
            return {
                "contributions": [
                    {
                        "question_id": qid,
                        "factor_id": "F001",
                        "link_valid": True,
                        "criterion_has_and": False,
                        "critique": "c",
                        "ranked_statements": [1],
                        "selected_statements": [1],
                        "tier": "Small",
                        "value": 2,
                        "rationale": "r",
                    }
                ]
            }

    caller = CutOnce()
    result = factor_tiering.run_batch(caller, "WCQ#1", pairs, factors, {})
    assert caller.calls == 3 and set(result.values) == {"WCQ001", "WCQ002"} and not result.degraded_batches


def test_pairs_judged_not_linked_contribute_nothing_and_keep_the_reason(config_snapshot):
    """One call judges every candidate: a pair judged not linked is a not_linked value with its reason (no second call)."""
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}
    judged = {
        "contributions": [
            {
                "question_id": p.question_id,
                "factor_id": p.factor_id,
                "link_valid": False,
                "critique": "c",
                "ranked_statements": [],
                "selected_statements": [],
                "tier": "Small",
                "value": 1,
                "rationale": "",
            }
            for p in pairs
        ]
    }
    caller = ScriptedCaller(judged)
    result = factor_tiering.run_batch(caller, "DPQ_G", pairs, factors, {})
    assert len(caller.prompts) == 1 and not result.failures
    assert all(
        v == {"not_linked": True, "rationale": "c", "dropped_by": "judgement"}
        for by_f in result.values.values()
        for v in by_f.values()
    )
    assert factor_tiering.metadata(result)["not_linked"] == len(pairs)


def test_judgement_drops_an_invalid_link_and_sizes_the_rest(config_snapshot):
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    factors = {f["id"]: f for f in config_snapshot.configs["factors.json"]["factors"]}
    sized = {
        "contributions": [
            {
                "question_id": p.question_id,
                "factor_id": p.factor_id,
                "link_valid": i > 0,
                "criterion_has_and": False,
                "critique": "why",
                "ranked_statements": [1],
                "selected_statements": [1],
                "tier": "Small",
                "value": 2,
                "rationale": "r",
            }
            for i, p in enumerate(pairs)
        ]
    }
    result = factor_tiering.run_batch(ScriptedCaller(sized), "DPQ_G", pairs, factors, {})
    first = result.values[pairs[0].question_id][pairs[0].factor_id]
    assert first == {"not_linked": True, "rationale": "why", "dropped_by": "judgement"} and not result.failures
    assert all("tier" in result.values[p.question_id][p.factor_id] for p in pairs[1:])


def test_factor_stage_batches_by_factor_so_each_factor_is_judged_together(config_snapshot):
    """Every candidate of a factor is in one batch, so the factor is judged as a whole; batch names start with the factor id."""
    pairs = factor_tiering.collect_pairs([DPQ_G001_RESPONSE], _questions(config_snapshot))
    batches = factor_tiering.batch_by_factor(pairs)
    assert sorted(batches) == sorted(f"{fid}#1" for fid in {p.factor_id for p in pairs})
    assert all({p.factor_id for p in b} == {name.split("#")[0]} for name, b in batches.items())


def test_balance_factor_pairs_carry_every_target_and_coupling_pairs_do_not(config_snapshot):
    """Cross-provider balance factors see every target and the current provider; coupling factors get no target list.

    A factor is cross-provider balance when its factors.json assessmentType is "cross_provider_balance".
    """
    questions = _questions(config_snapshot)
    factors = config_snapshot.configs["factors.json"]["factors"]
    balance = factor_tiering.balance_factor_ids(factors)
    assert set(balance) == {"F003", "F004", "F008"}
    o001 = {
        "question_id": "DPQ_O001",
        "answer": True,
        "severity_tier": "Medium",
        "provider_answers": {"azure": "Six engineers certified here."},
        "provider_tiers": [{"provider": "azure", "severity_tier": "Medium", "is_sufficient": True}],
    }
    pairs = factor_tiering.collect_pairs(
        [o001, DPQ_G001_RESPONSE], questions, ["aws", "azure", "gcp"], "azure", balance
    )
    by = {(p.question_id, p.factor_id): p for p in pairs}
    f004 = by[("DPQ_O001", "F004")]
    assert f004.targets == ("aws", "azure", "gcp") and f004.current == "azure"
    assert '"answer": "No (not selected)"' in f004.response and f004.response.count('"provider"') == 3
    coupling = [p for (q, f), p in by.items() if f not in balance]
    assert coupling and all(p.targets == () for p in coupling)


def test_run_stages_passes_targets_and_current_provider_to_the_factor_stage(config_snapshot):
    """DPQ_G001 maps to F003 (cross-provider balance): its batch shows the unselected targets and the current provider."""
    import dataclasses

    seen = {}

    class Recorder(FakeCaller):
        def call(self, prompt, tool, stage, guarded=None):
            if tool["name"] == factor_tiering.TOOL_NAME:
                seen[stage.split(":")[1].split("#")[0]] = guarded
            return super().call(prompt, tool, stage, guarded)

    run_stages(dataclasses.replace(_inputs(config_snapshot, Recorder()), current_provider="on-premises"))
    assert '"provider": "azure", "role": "target", "answer": "No (not selected)"' in seen["F003"]
    assert '"role": "current provider, not a target"' in seen["F003"]
    assert '"answer": "No (not selected)"' not in seen["F005"]  # a coupling factor: rendered without the target rows
