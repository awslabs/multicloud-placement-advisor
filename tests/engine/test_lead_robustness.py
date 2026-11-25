"""Tests for src/engine/lead_robustness.py: how solid the highest-gravity lead is, and gravity spread.

What is being tested
--------------------
analyse_lead: rank acceptability (SMAA-2, Stochastic Multicriteria Acceptability Analysis: every AI score drawn uniformly within its tier band, user
and ROC scores fixed, seeded from the workload name) plus one-at-a-time leave-one-answer-out; gravity_spread — each
provider's share of total gravity against an equal share; firm_lead_threshold — the config read; draw_seed —
the seed from the workload name.

How the tests work
------------------
provider_gravity inputs are built in the shape gravity_extractor produces
({provider: {total_gravity, gravity_by_driver: {driver: {score, sources: [...]}}}}), with each source's
weighted_gravity = score x a per-point weight, so the expected totals and ranges are hand-checkable.
"""

import pytest

from src.engine.lead_robustness import analyse_lead, draw_seed, firm_lead_threshold, gravity_spread

BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}
THRESHOLD = 0.9
WORKLOAD = "Payments platform"  # the workload name every draw here is seeded from
CANDIDATES = ["aws", "azure", "gcp"]
PER_POINT = 10.0  # gravity per score point for every link (priority / total priority x scale)


def _source(question_id, score, tier, *, source="ai_provider_score", scored=None, inverted=False):
    """One gravity source as gravity_extractor records it."""
    return {
        "question_id": question_id,
        "short_label": f"label {question_id}",
        "weighted_gravity": score * PER_POINT,
        "score": score,
        "tier": tier,
        "score_source": source,
        "scored_provider": scored,
        "inverted": inverted,
        "priority": 3,
    }


def _gravity(**sources_by_provider):
    """provider_gravity with every source on one driver; total_gravity is the sum of the sources."""
    gravity = {}
    for provider, sources in sources_by_provider.items():
        total = sum(s["weighted_gravity"] for s in sources)
        gravity[provider] = {
            "total_gravity": total,
            "gravity_sources": [],
            "gravity_by_driver": {"DRV001": {"score": total, "sources": sources}},
        }
    return gravity


def _analyse(gravity, candidates=CANDIDATES, workload=WORKLOAD):
    return analyse_lead(gravity, candidates, BANDS, THRESHOLD, seed=draw_seed(workload))


def _shares(result):
    return {row["provider"]: row["share"] for row in result["acceptability"]}


# Close lead: AWS 6 vs Azure 5, both AI scores in the Medium band (4-6), so the bands overlap.
CLOSE = {"aws": [_source("Q1", 6, "Medium")], "azure": [_source("Q2", 5, "Medium")]}


def test_same_input_gives_identical_result():
    """The same workload and gravity always give the same result, so a saved report never changes."""
    assert _analyse(_gravity(**CLOSE)) == _analyse(_gravity(**CLOSE))


def test_a_lead_that_cannot_flip_within_the_bands_is_firm():
    """AWS Large (70-100 over its band) vs Azure Small (10-30): AWS leads in every draw."""
    result = _analyse(_gravity(aws=[_source("Q1", 9, "Large")], azure=[_source("Q2", 2, "Small")]))
    assert result["leaders"] == ["aws"]
    assert result["leader_share"] == 1.0
    assert result["firm"] is True
    assert result["runner_up"] == "azure"
    assert result["draws"] == 5000 and result["threshold"] == THRESHOLD


def test_a_close_lead_with_overlapping_bands_is_not_firm():
    """Both scores can land anywhere in 4-6, so AWS does not lead in every draw."""
    result = _analyse(_gravity(**CLOSE))
    assert result["leaders"] == ["aws"]
    assert 0.0 < result["leader_share"] < 1.0
    assert result["leader_share"] == _shares(result)["aws"]
    assert result["firm"] is False
    assert result["runner_up"] == "azure"
    assert all(row["varied"] for row in result["links"])
    assert sum(_shares(result).values()) == pytest.approx(1.0)


def test_an_exact_tie_names_both_leaders_and_no_share():
    result = _analyse(
        _gravity(aws=[_source("Q1", 5, "Medium", source="user")], azure=[_source("Q2", 5, "Medium", source="user")])
    )
    assert result["leaders"] == ["aws", "azure"]
    assert result["leader_share"] is None
    assert result["firm"] is False
    assert result["runner_up"] is None
    # A tie in every draw splits the draw between the tied providers.
    assert _shares(result)["aws"] == pytest.approx(0.5) and _shares(result)["azure"] == pytest.approx(0.5)


def test_no_gravity_has_no_leader_and_no_acceptability():
    result = _analyse({})
    assert result["leaders"] == []
    assert result["leader_share"] is None and result["firm"] is False and result["runner_up"] is None
    assert all(share == 0.0 for share in _shares(result).values())
    assert {row["provider"] for row in result["acceptability"]} == set(CANDIDATES)
    assert result["links"] == [] and result["leave_one_out"] == [] and result["deciding"] == []


def test_user_and_roc_scores_stay_fixed():
    """A lead built only on a user-set score and a ROC score cannot move: share 1.0, nothing varied."""
    result = _analyse(
        _gravity(
            aws=[_source("Q1", 5, "Medium", source="user")],
            azure=[_source("Q2", 4, "Medium", source="roc_unvalidated")],
        )
    )
    assert result["leader_share"] == 1.0 and result["firm"] is True
    for row in result["links"]:
        assert row["varied"] is False
        assert row["range_min"] == row["range_max"] == row["score"]


def test_an_ai_score_without_a_known_tier_stays_fixed():
    result = _analyse(_gravity(aws=[_source("Q1", 6, None)], azure=[_source("Q2", 5, "Medium")]))
    by_question = {row["question_id"]: row for row in result["links"]}
    assert by_question["Q1"]["varied"] is False
    assert by_question["Q2"]["varied"] is True
    assert (by_question["Q2"]["range_min"], by_question["Q2"]["range_max"]) == (4, 6)


def test_an_inverted_link_credited_to_several_targets_is_one_link():
    """Concentration risk on AWS credits Azure and GCP from one scored (question, AWS) link: it is drawn
    once per draw and moves both targets together (per_point), so Azure and GCP always tie."""
    inverted = _source("Q3", 6, "Medium", scored="aws", inverted=True)
    result = _analyse(_gravity(aws=[_source("Q1", 2, "Small")], azure=[dict(inverted)], gcp=[dict(inverted)]))
    q3 = [row for row in result["links"] if row["question_id"] == "Q3"]
    assert len(q3) == 1
    assert q3[0]["scored_provider"] == "aws" and q3[0]["inverted"] is True
    assert q3[0]["credited_to"] == ["azure", "gcp"]
    assert result["totals"] == {"aws": 20.0, "azure": 60.0, "gcp": 60.0}
    assert result["leaders"] == ["azure", "gcp"]
    # Azure and GCP move together, so the draws split evenly between them and AWS (max 30) never leads.
    shares = _shares(result)
    assert shares["azure"] == pytest.approx(shares["gcp"]) and shares["aws"] == 0.0


def test_leave_one_out_marks_the_answer_the_lead_depends_on():
    """AWS 60 (Q1) + 20 (Q2) = 80 vs Azure 50 (Q3): without Q1 Azure leads; without Q2 or Q3 AWS still does."""
    result = _analyse(
        _gravity(
            aws=[_source("Q1", 6, "Medium", source="user"), _source("Q2", 2, "Small", source="user")],
            azure=[_source("Q3", 5, "Medium", source="user")],
        )
    )
    rows = {row["question_id"]: row for row in result["leave_one_out"]}
    assert rows["Q1"]["changes_lead"] is True and rows["Q1"]["leaders"] == ["azure"]
    assert rows["Q1"]["totals"] == {"aws": 20.0, "azure": 50.0, "gcp": 0.0}
    assert rows["Q2"]["changes_lead"] is False and rows["Q3"]["changes_lead"] is False
    assert result["deciding"] == ["Q1"]
    assert rows["Q1"]["short_label"] == "label Q1"


def test_gravity_spread_shares_against_an_equal_share():
    gravity = {"aws": {"total_gravity": 60.0}, "azure": {"total_gravity": 30.0}, "gcp": {"total_gravity": 10.0}}
    spread = gravity_spread(gravity, CANDIDATES)
    assert spread["total"] == 100.0
    assert spread["equal_share"] == pytest.approx(100.0 / 3, abs=0.05)
    assert [row["provider"] for row in spread["shares"]] == ["aws", "azure", "gcp"]  # largest share first
    assert sum(row["share"] for row in spread["shares"]) == pytest.approx(100.0, abs=0.2)
    for row in spread["shares"]:
        assert row["difference"] == pytest.approx(row["share"] - 100.0 / 3, abs=0.1)
    assert spread["shares"][0] == {"provider": "aws", "gravity": 60.0, "share": 60.0, "difference": 26.7}


def test_gravity_spread_without_gravity_is_all_zero():
    spread = gravity_spread({}, ["aws", "azure"])
    assert spread["total"] == 0.0 and spread["equal_share"] == 50.0
    assert all(row["share"] == 0.0 and row["difference"] == 0.0 for row in spread["shares"])


def test_the_draw_seed_comes_from_the_workload_name():
    """The same name (trimmed) always gives the same seed and the same draws; another name gives other draws."""
    assert draw_seed("Payments platform") == draw_seed("  Payments platform ")
    assert draw_seed("Payments platform") != draw_seed("Customer portal")
    assert 0 <= draw_seed("Payments platform") < 2**32
    gravity = _gravity(azure=[_source("Q1", 5, "Medium")], gcp=[_source("Q2", 5, "Medium")])
    first, again = _analyse(gravity), _analyse(gravity)
    assert first["seed"] == draw_seed(WORKLOAD) and first["acceptability"] == again["acceptability"]
    assert _analyse(gravity, workload="Customer portal")["acceptability"] != first["acceptability"]


def test_firm_lead_threshold_reads_the_config():
    gravity = {"scale": 20, "tier_bands": {"Large": {"min": 7, "max": 10}}, "firm_lead_threshold": 0.75}
    assert firm_lead_threshold({"gravity": gravity}) == 0.75


def test_the_analysis_summary_carries_lead_robustness_and_gravity_spread(monkeypatch, model_config_data):
    """Integration: analyze_provider_fit stores both results on the ProviderGravitySummary."""
    import sys

    from src.engine.provider_analyzer import analyze_provider_fit
    from src.engine.unvalidated import roc_on_bands

    for name in ("src.engine.gravity_extractor", "engine.gravity_extractor"):
        if name in sys.modules:  # pin the question ROC (no knowledge file for this synthetic question)
            monkeypatch.setattr(
                sys.modules[name],
                "question_roc",
                lambda _md, bands: roc_on_bands({"Large": 1, "Medium": 3, "Small": 2}, bands),
            )
    question = {
        "id": "Q-GRAVITY",
        "text": "Where is the dependency?",
        "shortLabel": "Dependency",
        "providerGravity": {
            "extracts_provider": True,
            "inverted": False,
            "affected_drivers": {"DRV001": "Dependency rationale"},
        },
    }
    summary = analyze_provider_fit(
        question_responses=[{"question_id": "Q-GRAVITY", "answer": True, "provider_answers": {"aws": "dependency"}}],
        questions=[question],
        current_provider="none",
        overall_score=70.0,
        driver_priorities={"DRV001": 3},
        drivers=[],
        model_config=model_config_data,
        target_platforms=["aws", "azure"],
        workload_name="Payments platform",
    )
    assert summary.highest_gravity_provider == "aws"
    lead = summary.lead_robustness
    assert lead["leaders"] == ["aws"] and lead["runner_up"] == "azure"
    assert lead["leader_share"] == 1.0 and lead["firm"] is True  # ROC-scored link: fixed, cannot move
    assert lead["deciding"] == ["Q-GRAVITY"]
    assert summary.gravity_spread["shares"][0]["provider"] == "aws"
    assert summary.gravity_spread["shares"][0]["share"] == 100.0


# ── Ties: what the draws say when providers have exactly the same gravity as scored ─────────────────


def _scaled_source(question_id, score, tier, gravity):
    """A source whose weighted gravity is set directly, so two different scores can give equal totals."""
    return {**_source(question_id, score, tier), "weighted_gravity": gravity}


def test_a_tie_from_one_shared_answer_moves_together_and_never_leans():
    """One concentration-risk answer credited to both: they are equal in every draw, exactly 50/50."""
    inverted = _source("Q1", 9, "Large", scored="aws", inverted=True)
    tie = _analyse(_gravity(azure=[dict(inverted)], gcp=[dict(inverted)]))["tie"]
    assert tie["reason"] == "move_together" and tie["lean"] is None


def test_a_coincidental_tie_outside_the_margin_without_a_cause_is_not_a_lean():
    """Different answers, same score in the same tier: no provider has more room to rise. For this workload
    Azure's sampled share (51.7%) is just outside the margin, which is noise: the reading says so
    ("no_cause") instead of claiming the shares are within the margin."""
    result = _analyse(
        _gravity(azure=[_source("Q1", 5, "Medium")], gcp=[_source("Q2", 5, "Medium")]), workload="Customer portal"
    )
    shares = _shares(result)
    assert shares["azure"] - 0.5 > result["tie"]["margin"]
    assert result["tie"]["reason"] == "no_cause" and result["tie"]["lean"] is None
    assert result["tie"]["expected_shift"] == {"azure": 0.0, "gcp": 0.0}


def test_a_tie_with_shares_inside_the_margin_is_within_the_margin():
    """Two answers each with the same scores and tiers: for this workload the sampled shares stay inside
    the margin."""
    result = _analyse(
        _gravity(
            azure=[_source("Q1", 5, "Medium"), _source("Q3", 5, "Medium")],
            gcp=[_source("Q2", 5, "Medium"), _source("Q4", 5, "Medium")],
        )
    )
    shares = _shares(result)
    assert abs(max(shares["azure"], shares["gcp"]) - 0.5) <= result["tie"]["margin"]
    assert result["tie"]["reason"] == "within_margin" and result["tie"]["lean"] is None


def test_the_leader_share_is_the_gravity_leaders_even_when_another_provider_wins_more_draws():
    """AWS leads as scored (61 vs 60) but its 6 sits at the top of Medium and can only fall, while GCP's 7
    sits at the bottom of Large and can only rise: GCP wins almost every draw. The share reported for
    the lead is AWS's, not GCP's, so the lead is not firm."""
    result = _analyse(
        _gravity(aws=[_scaled_source("Q1", 6, "Medium", 61.0)], gcp=[_scaled_source("Q2", 7, "Large", 60.0)])
    )
    assert result["leaders"] == ["aws"]
    assert result["leader_share"] == _shares(result)["aws"] < 0.01
    assert result["firm"] is False


def test_a_tie_where_one_provider_has_more_room_to_rise_leans_to_it():
    """Equal totals (70 each): Azure's 7 sits low in Large (midpoint 8.5) so it tends to rise; GCP's 6 sits
    at the top of Medium (midpoint 5) so it tends to fall. Azure comes out on top far more often."""
    result = _analyse(
        _gravity(azure=[_scaled_source("Q1", 7, "Large", 70.0)], gcp=[_scaled_source("Q2", 6, "Medium", 70.0)])
    )
    assert result["leaders"] == ["azure", "gcp"] and result["leader_share"] is None and result["firm"] is False
    tie = result["tie"]
    assert tie["reason"] == "lean" and tie["lean"] == "azure"
    assert tie["expected_shift"]["azure"] > 0 > tie["expected_shift"]["gcp"]
    assert tie["margin"] == pytest.approx(2 * (0.5 * 0.5 / 5000) ** 0.5)


def test_no_tie_reading_without_a_tie():
    assert _analyse(_gravity(**CLOSE))["tie"] is None
