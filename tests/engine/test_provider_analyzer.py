"""Tests for the provider placement pipeline (the modules analyze_provider_fit in provider_analyzer.py runs).

What is being tested
--------------------
  extract_comprehensive_gravity (gravity_extractor.py): the gravity formula
      (score × driver priority / total priority × gravity scale), the per-provider AI score inside
      the Pass 1 tier, inverted-question routing to alternative providers, and zero gravity on
      a No answer.

  calculate_provider_fit (provider_scorer.py): ranking providers by total_score
      (the gravity bonus), with alphabetical tiebreak; the risk
      records for concentration links and missing gravity; the driver whose gravity is
      a risk comes from drivers.json gravityIsRisk.

  summarise_provider_gravity (provider_gravity_summary.py): the highest-gravity
      provider (None on an exact tie, which is reported through
      equivalent_candidates), the lead-robustness and gravity-spread results it
      carries, and the migration complexity formula with its band thresholds
      (low / medium / high), computed only when there is a current provider,
      and the leaving-cost working.

ProviderFitScore lives in provider_models.py.

Why these tests exist
---------------------
Gravity extraction decides which provider a workload is tied to. The summary must never
resolve a tie by a fallback pick, and migration complexity is the cost of leaving
the current provider, so it only exists when there is one.

How the tests work
------------------
Gravity tests use real questions.json data loaded via session-scoped
pytest fixtures, exercising the full extraction pipeline with production
question metadata (affected_drivers, inverted flags, providerGravity config).
Fit and summary tests construct minimal dicts and
ProviderFitScore objects to isolate the function under test from upstream
extraction. All floating-point comparisons use pytest.approx.

What is NOT covered
-------------------
- Lead robustness internals (tests/engine/test_lead_robustness.py)
- On-premises as a current or target provider
- Custom target platforms (covered in tests/backend/test_target_platforms.py)
"""

import copy

import pytest

from engine.gravity_extractor import extract_comprehensive_gravity
from engine.provider_gravity_summary import summarise_provider_gravity
from engine.provider_models import ProviderFitScore
from engine.provider_scorer import calculate_provider_fit

# ---------------------------------------------------------------------------
# Shared helpers & constants
# ---------------------------------------------------------------------------

# The three cloud providers under evaluation. On-premises and custom target
# platforms are not tested here (see tests/backend/test_target_platforms.py).
TARGET_PLATFORMS = ["aws", "azure", "gcp"]

# DPQ_G001: "Does the workload require frequent access to data already hosted
# in a provider?" extracts_provider=true, affected_drivers DRV001+DRV002,
# influencesMigrationComplexity=true. A real question from questions.json.
# Used for the basic gravity, AI score and No-answer tests.
GRAVITY_QUESTION_ID = "DPQ_G001"

# DPQ_D002: inverted=true (concentration risk mitigation). When a provider
# is named, gravity flows to the alternative providers, not the named one.
INVERTED_QUESTION_ID = "DPQ_D002"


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


def _flat_questions(questions_data):
    """Flatten all questions from the nested questions.json structure."""
    qs = list(questions_data.get("workloadContextQuestions", []))
    for cat_qs in questions_data.get("decisionPointQuestions", {}).values():
        qs.extend(cat_qs)
    return qs


def _equal_priorities():
    """Return every driver at priority 3 (total 15)."""
    return {"DRV001": 3, "DRV002": 3, "DRV003": 3, "DRV004": 3, "DRV005": 3}


def _drivers_list(drivers_data):
    """Return the drivers list from the loaded drivers.json."""
    return drivers_data["drivers"]


def _gravity_with_sources(**totals):
    """Return provider_gravity in the gravity_extractor shape: one fixed (user-set) link per provider carrying
    its whole total, so the lead analysis reads the same totals as total_gravity."""
    gravity = {}
    for provider in TARGET_PLATFORMS:
        total = totals.get(provider, 0.0)
        sources = (
            [
                {
                    "question_id": f"Q_{provider}",
                    "short_label": f"Q {provider}",
                    "weighted_gravity": total,
                    "score": 5,
                    "tier": "Medium",
                    "score_source": "user",
                    "scored_provider": provider,
                    "inverted": False,
                    "priority": 3,
                }
            ]
            if total > 0
            else []
        )
        gravity[provider] = {
            "total_gravity": total,
            "gravity_sources": [],
            "gravity_by_driver": {"DRV001": {"score": total, "sources": sources}} if sources else {},
        }
    return gravity


# ---------------------------------------------------------------------------
# Gravity Tests
# ---------------------------------------------------------------------------


class TestGravityFormula:
    """Gravity extraction from question responses."""

    def test_gravity_formula_basic(self, questions_data, drivers_data, model_config_data):
        """No Pass 1 tier → ROC score (5, pinned by the fixture); gravity = 5 × (priority / Σ) × scale."""
        questions = _flat_questions(questions_data)
        drivers = _drivers_list(drivers_data)
        priorities = _equal_priorities()
        scale = model_config_data["gravity"]["scale"]  # from model_config.json gravity.scale
        total_priority = sum(priorities.values())  # 15

        # A True answer to DPQ_G001 (affected drivers DRV001, DRV002)
        # naming AWS, with no tier from the answer check → ROC score 5.
        responses = [
            {"question_id": GRAVITY_QUESTION_ID, "answer": True, "provider_answers": {"aws": "50TB in S3 us-east-1"}},
        ]
        gravity = extract_comprehensive_gravity(
            responses,
            questions,
            priorities,
            drivers,
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
        )
        # 5 × (3/15) × scale per driver (ROC score 5).
        expected_per_driver = 5 * (3 / total_priority) * scale
        aws_gravity = gravity["aws"]
        assert aws_gravity["gravity_by_driver"]["DRV001"]["score"] == pytest.approx(expected_per_driver)
        assert aws_gravity["gravity_by_driver"]["DRV002"]["score"] == pytest.approx(expected_per_driver)
        assert aws_gravity["total_gravity"] == pytest.approx(2 * expected_per_driver)

    def test_ai_provider_score_sets_link_strength(
        self,
        questions_data,
        drivers_data,
        model_config_data,
    ):
        """The analysis AI's per-provider score, inside the Pass 1 tier, sets the link strength."""
        questions = _flat_questions(questions_data)
        drivers = _drivers_list(drivers_data)
        priorities = _equal_priorities()
        scale = model_config_data["gravity"]["scale"]
        responses = [
            {
                "question_id": GRAVITY_QUESTION_ID,
                "answer": True,
                "provider_answers": {"aws": "8TB", "azure": "200TB"},
                "provider_tiers": [
                    {"provider": "aws", "severity_tier": "Small", "score": 2},
                    {"provider": "azure", "severity_tier": "Large", "score": 9},
                ],
            }
        ]
        gravity = extract_comprehensive_gravity(
            responses,
            questions,
            priorities,
            drivers,
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            ai_scores={
                (GRAVITY_QUESTION_ID, "aws"): {"score": 2, "tier": "Small"},
                (GRAVITY_QUESTION_ID, "azure"): {"score": 9, "tier": "Large"},
            },
        )
        # aws 2 × 0.2 × scale and azure 9 × 0.2 × scale per driver (0.2 = priority 3 / total 15).
        assert gravity["aws"]["gravity_by_driver"]["DRV001"]["score"] == pytest.approx(2 * 0.2 * scale)
        assert gravity["azure"]["gravity_by_driver"]["DRV001"]["score"] == pytest.approx(9 * 0.2 * scale)

    def test_inverted_gravity_goes_to_alternatives(
        self,
        questions_data,
        drivers_data,
        model_config_data,
    ):
        """Inverted question sends gravity to azure and gcp, not aws."""
        questions = _flat_questions(questions_data)
        drivers = _drivers_list(drivers_data)
        priorities = _equal_priorities()

        # DPQ_D002 is an inverted question (concentration risk mitigation).
        # When the answer names AWS as the provider, gravity should flow to
        # the alternative providers (azure, gcp) instead, representing the
        # incentive to diversify away from the named provider.
        responses = [
            {
                "question_id": INVERTED_QUESTION_ID,
                "answer": True,
                "provider_answers": {"aws": "Mobile channel for online service already in AWS"},
            },
        ]

        gravity = extract_comprehensive_gravity(
            responses,
            questions,
            priorities,
            drivers,
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
        )

        # Both alternative providers receive positive gravity from
        # the inverted question.  This proves the inversion mechanic routes
        # gravity away from the named provider.
        assert gravity["azure"]["total_gravity"] > 0
        assert gravity["gcp"]["total_gravity"] > 0

    def test_inverted_gravity_excludes_named_provider(
        self,
        questions_data,
        drivers_data,
        model_config_data,
    ):
        """Aws gets zero gravity from inverted question naming aws."""
        questions = _flat_questions(questions_data)
        drivers = _drivers_list(drivers_data)
        priorities = _equal_priorities()

        # The same inverted question as test_inverted_gravity_goes_to_alternatives. This test
        # checks the named provider (AWS), which receives zero gravity: the complement of that
        # test's assertion about the alternatives.
        responses = [
            {
                "question_id": INVERTED_QUESTION_ID,
                "answer": True,
                "provider_answers": {"aws": "Mobile channel for online service already in AWS"},
            },
        ]

        gravity = extract_comprehensive_gravity(
            responses,
            questions,
            priorities,
            drivers,
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
        )

        # The named provider (AWS) must receive exactly zero gravity.
        # Together with test_inverted_gravity_goes_to_alternatives, this proves inverted questions route gravity
        # exclusively to alternative providers.
        aws_data = gravity.get("aws", {})
        aws_total = aws_data.get("total_gravity", 0.0)
        assert aws_total == pytest.approx(0.0)

    def test_no_gravity_from_no_answer(
        self,
        questions_data,
        drivers_data,
        model_config_data,
    ):
        """Answering False to a providerGravity question → no gravity."""
        questions = _flat_questions(questions_data)
        drivers = _drivers_list(drivers_data)
        priorities = _equal_priorities()

        # A False answer to DPQ_G001 means the workload does NOT have
        # data gravity toward any provider.  No gravity should be generated
        # for any provider regardless of question metadata.
        responses = [
            {"question_id": GRAVITY_QUESTION_ID, "answer": False},
        ]

        gravity = extract_comprehensive_gravity(
            responses,
            questions,
            priorities,
            drivers,
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
        )

        # Every provider has zero gravity.  This confirms that the
        # False answer path exits before any gravity calculation.
        for provider, data in gravity.items():
            assert data.get("total_gravity", 0.0) == pytest.approx(0.0), f"{provider} should have zero gravity"


# ---------------------------------------------------------------------------
# Provider Fit Tests
# ---------------------------------------------------------------------------


class TestProviderFit:
    """Provider fit ranking."""

    def _make_gravity(self, aws=0.0, azure=0.0, gcp=0.0):
        """Build minimal provider_gravity dict."""
        return {
            "aws": {"total_gravity": aws, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": {"total_gravity": azure, "gravity_by_driver": {}, "gravity_sources": []},
            "gcp": {"total_gravity": gcp, "gravity_by_driver": {}, "gravity_sources": []},
        }

    def test_providers_ranked_by_gravity(self, drivers_data):
        """Provider with highest gravity ranked first."""
        # Three providers with distinct gravity scores.  No capability
        # data supplied, so ranking is purely by gravity.
        gravity = self._make_gravity(aws=80.0, azure=30.0, gcp=50.0)
        drivers = _drivers_list(drivers_data)

        scores = calculate_provider_fit(
            provider_gravity=gravity,
            drivers=drivers,
            target_platforms=TARGET_PLATFORMS,
        )
        # Providers are ranked descending by total_score (= gravity
        # when no capabilities).  Correct ranking: aws(80) > gcp(50) > azure(30).
        assert scores[0].provider == "aws"
        assert scores[1].provider == "gcp"
        assert scores[2].provider == "azure"

    def test_alphabetical_tiebreak(self, drivers_data):
        """Equal gravity → alphabetical order."""
        # All three providers have identical gravity of 50.0.
        # With no capability data, total_score is equal for all three.
        gravity = self._make_gravity(aws=50.0, azure=50.0, gcp=50.0)
        drivers = _drivers_list(drivers_data)

        scores = calculate_provider_fit(
            provider_gravity=gravity,
            drivers=drivers,
            target_platforms=TARGET_PLATFORMS,
        )
        names = [s.provider for s in scores]
        # When total_scores tie, alphabetical order is the
        # deterministic tiebreaker.  This ensures stable, reproducible output.
        assert names == ["aws", "azure", "gcp"]

    def test_total_score_equals_gravity(self, drivers_data):
        """A provider's total score is its gravity."""
        gravity = self._make_gravity(aws=42.5, azure=17.3, gcp=60.1)
        drivers = _drivers_list(drivers_data)

        scores = calculate_provider_fit(
            provider_gravity=gravity,
            drivers=drivers,
            target_platforms=TARGET_PLATFORMS,
        )
        for s in scores:
            assert s.total_score == pytest.approx(s.gravity_bonus)

    def test_inverted_link_surfaces_as_risk_on_named_provider(self, drivers_data):
        """An inverted (concentration) link is credited to the other providers' gravity, but it is a
        risk for the named provider: the reason to move the workload away from it. It appears in
        the named provider's considerations (keyed to the driver, so the UI shows that tile's warning
        triangle), even though the named provider has zero gravity for that link."""
        drivers = _drivers_list(drivers_data)
        # Azure carries the inverted DPQ_D002 source (scored on AWS, credited to Azure) on DRV003.
        gravity = {
            "aws": {
                "total_gravity": 10.0,
                "gravity_sources": [],
                "gravity_by_driver": {
                    "DRV003": {
                        "driver_name": "Resilience",
                        "score": 10.0,
                        "sources": [{"question_id": "DPQ_O001", "rationale": "team skills", "weighted_gravity": 10.0}],
                    }
                },
            },
            "azure": {
                "total_gravity": 56.75,
                "gravity_sources": [],
                "gravity_by_driver": {
                    "DRV003": {
                        "driver_name": "Resilience",
                        "score": 56.75,
                        "sources": [
                            {
                                "question_id": "DPQ_D002",
                                "rationale": "Concentration risk mitigation",
                                "score_rationale": "DORA mandate: standby must leave AWS",
                                "weighted_gravity": 56.75,
                                "inverted": True,
                                "scored_provider": "aws",
                            }
                        ],
                    }
                },
            },
            "gcp": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }
        scores = calculate_provider_fit(
            provider_gravity=gravity,
            drivers=drivers,
            target_platforms=TARGET_PLATFORMS,
        )
        by_provider = {s.provider: s for s in scores}
        aws_considerations = by_provider["aws"].considerations
        # AWS (the named provider) gets a concentration risk keyed to the driver name.
        assert any(
            c.startswith("Resilience:") and "concentration risk" in c.lower() for c in aws_considerations
        ), aws_considerations
        # Azure (credited) does not get it as a risk: it is a benefit there.
        assert not any("concentration risk" in c.lower() for c in by_provider["azure"].considerations)
        # AWS still has zero DPQ_D002 gravity (the risk is narrative only, not gravity).
        assert by_provider["aws"].gravity_bonus == pytest.approx(10.0)
        # The risk names its question and the provider the gravity was credited to.
        conc = [r for r in by_provider["aws"].risk_sources if r["kind"] == "concentration"]
        # It comes from the named provider (AWS); its gravity was credited to Azure.
        assert [(r["question_id"], r["provider"], r["credited_to"], r["driver_id"]) for r in conc] == [
            ("DPQ_D002", "aws", ["azure"], "DRV003")
        ]

    def test_concentration_risk_lists_every_credited_target(self, drivers_data):
        """A concentration answer naming AWS credits its gravity to every other target (Azure and GCP): the AWS
        risk is one record per driver, from AWS, listing both providers that received the gravity."""
        inv = {
            "question_id": "DPQ_D002",
            "short_label": "Concentration",
            "rationale": "r",
            "score_rationale": "DORA",
            "weighted_gravity": 63.8,
            "inverted": True,
            "scored_provider": "aws",
        }
        credited = {
            "total_gravity": 63.8,
            "gravity_sources": [],
            "gravity_by_driver": {"DRV003": {"driver_name": "Resilience", "score": 63.8, "sources": [inv]}},
        }
        gravity = {
            "aws": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": credited,
            "gcp": credited,
        }
        scores = calculate_provider_fit(
            provider_gravity=gravity,
            target_platforms=TARGET_PLATFORMS,
            provider_labels={"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
        )
        aws = {s.provider: s for s in scores}["aws"]
        conc = [r for r in aws.risk_sources if r["kind"] == "concentration"]
        assert [(r["provider"], r["credited_to"], r["gravity"]) for r in conc] == [("aws", ["azure", "gcp"], 63.8)]
        assert aws.considerations == [
            "Resilience: concentration risk — this workload is concentrated on AWS, "
            "creating pressure to place it on a different provider. DORA"
        ]
        # The same link is not also reported as a missing-gravity risk.
        assert not [r for r in aws.risk_sources if r["kind"] == "missing_gravity" and r["question_id"] == "DPQ_D002"]

    def test_missing_gravity_risk_names_every_source_question(self, drivers_data):
        """Azure has no Performance gravity while AWS and GCP do: Azure gets a Performance risk whose records
        name each other provider's question and gravity, and whose text cites them (no stock sentence)."""
        gravity = {
            "aws": {
                "total_gravity": 21.3,
                "gravity_sources": [],
                "gravity_by_driver": {
                    "DRV001": {
                        "driver_name": "Performance",
                        "score": 21.3,
                        "sources": [
                            {
                                "question_id": "DPQ_G001",
                                "short_label": "Data Hosted in One Provider",
                                "rationale": "data locality and latency",
                                "weighted_gravity": 21.3,
                            }
                        ],
                    }
                },
            },
            "gcp": {
                "total_gravity": 4.3,
                "gravity_sources": [],
                "gravity_by_driver": {
                    "DRV001": {
                        "driver_name": "Performance",
                        "score": 4.3,
                        "sources": [
                            {
                                "question_id": "DPQ_G006",
                                "short_label": "Data Consumed by One Provider",
                                "rationale": "data consumed in place",
                                "weighted_gravity": 4.3,
                            }
                        ],
                    }
                },
            },
            "azure": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }
        scores = calculate_provider_fit(provider_gravity=gravity, target_platforms=TARGET_PLATFORMS)
        azure = {s.provider: s for s in scores}["azure"]
        recs = sorted(
            (r["question_id"], r["provider"], r["gravity"])
            for r in azure.risk_sources
            if r["kind"] == "missing_gravity" and r["driver_id"] == "DRV001"
        )
        assert recs == [("DPQ_G001", "aws", 21.3), ("DPQ_G006", "gcp", 4.3)]
        # The summary line is plain language (the exact sources are in risk_sources, shown per driver).
        perf = [c for c in azure.considerations if c.startswith("Performance:")]
        assert perf == ["Performance: degraded by cross-provider data access latency and transfer overhead"]

    def test_driver_with_own_gravity_gets_no_missing_gravity_risk(self, drivers_data):
        """A provider that has gravity on a driver gets no 'missing gravity' risk for it."""
        src = {
            "question_id": "DPQ_G001",
            "short_label": "Data Hosted in One Provider",
            "rationale": "r",
            "weighted_gravity": 5.0,
        }
        gravity = {
            p: {
                "total_gravity": 5.0,
                "gravity_sources": [],
                "gravity_by_driver": {"DRV001": {"driver_name": "Performance", "score": 5.0, "sources": [src]}},
            }
            for p in ("aws", "azure", "gcp")
        }
        scores = calculate_provider_fit(provider_gravity=gravity, target_platforms=TARGET_PLATFORMS)
        assert all(not [r for r in s.risk_sources if r["kind"] == "missing_gravity"] for s in scores)

    @staticmethod
    def _one_source_each(driver_id):
        """AWS has one positive source on ``driver_id``; Azure and GCP have none."""
        src = {
            "question_id": "DPQ_G001",
            "short_label": "Data Hosted in One Provider",
            "rationale": "r",
            "weighted_gravity": 5.0,
        }
        empty = {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []}
        return {
            "aws": {
                "total_gravity": 5.0,
                "gravity_sources": [],
                "gravity_by_driver": {driver_id: {"driver_name": driver_id, "score": 5.0, "sources": [src]}},
            },
            "azure": empty,
            "gcp": empty,
        }

    def test_gravity_on_the_gravity_is_risk_driver_is_a_risk(self, drivers_data):
        """With the shipped drivers (gravityIsRisk on DRV005 only), a DRV005 source is a risk for its provider and
        raises no missing-gravity risk elsewhere; a DRV001 source is a benefit and raises missing-gravity risks."""
        drivers = _drivers_list(drivers_data)
        assert [d["id"] for d in drivers if d["gravityIsRisk"]] == ["DRV005"]
        by_provider = {
            s.provider: s
            for s in calculate_provider_fit(
                provider_gravity=self._one_source_each("DRV005"), drivers=drivers, target_platforms=TARGET_PLATFORMS
            )
        }
        assert [r["kind"] for r in by_provider["aws"].risk_sources] == ["own"]
        assert by_provider["aws"].strengths == []
        assert by_provider["azure"].risk_sources == [] and by_provider["gcp"].risk_sources == []
        by_provider = {
            s.provider: s
            for s in calculate_provider_fit(
                provider_gravity=self._one_source_each("DRV001"), drivers=drivers, target_platforms=TARGET_PLATFORMS
            )
        }
        assert by_provider["aws"].risk_sources == [] and len(by_provider["aws"].strengths) == 1
        assert [r["kind"] for r in by_provider["azure"].risk_sources] == ["missing_gravity"]

    def test_gravity_is_risk_is_read_from_the_drivers_config(self, drivers_data):
        """Moving gravityIsRisk from DRV005 to DRV001 moves the treatment with it: DRV001 gravity becomes a risk
        and DRV005 gravity a benefit."""
        drivers = copy.deepcopy(_drivers_list(drivers_data))
        for d in drivers:
            d["gravityIsRisk"] = d["id"] == "DRV001"
        by_provider = {
            s.provider: s
            for s in calculate_provider_fit(
                provider_gravity=self._one_source_each("DRV001"), drivers=drivers, target_platforms=TARGET_PLATFORMS
            )
        }
        assert [r["kind"] for r in by_provider["aws"].risk_sources] == ["own"]
        assert by_provider["azure"].risk_sources == []
        by_provider = {
            s.provider: s
            for s in calculate_provider_fit(
                provider_gravity=self._one_source_each("DRV005"), drivers=drivers, target_platforms=TARGET_PLATFORMS
            )
        }
        assert by_provider["aws"].risk_sources == [] and len(by_provider["aws"].strengths) == 1
        assert [r["kind"] for r in by_provider["azure"].risk_sources] == ["missing_gravity"]


# ---------------------------------------------------------------------------
# Provider Gravity Summary Tests
# ---------------------------------------------------------------------------


class TestGravitySummary:
    """Highest-gravity provider, ties, and what the summary carries."""

    @staticmethod
    def _make_scores(aws=0.0, azure=0.0, gcp=0.0):
        """Build ProviderFitScore list, sorted by total_score desc then alpha."""
        raw = [
            ProviderFitScore(
                provider="aws",
                gravity_bonus=aws,
                total_score=aws,
                strengths=[],
                considerations=[],
                gravity_score=aws,
            ),
            ProviderFitScore(
                provider="azure",
                gravity_bonus=azure,
                total_score=azure,
                strengths=[],
                considerations=[],
                gravity_score=azure,
            ),
            ProviderFitScore(
                provider="gcp",
                gravity_bonus=gcp,
                total_score=gcp,
                strengths=[],
                considerations=[],
                gravity_score=gcp,
            ),
        ]
        raw.sort(key=lambda x: (-x.total_score, x.provider))
        return raw

    @staticmethod
    def _make_gravity(aws=0.0, azure=0.0, gcp=0.0):
        return {
            "aws": {"total_gravity": aws, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": {"total_gravity": azure, "gravity_by_driver": {}, "gravity_sources": []},
            "gcp": {"total_gravity": gcp, "gravity_by_driver": {}, "gravity_sources": []},
        }

    def test_clear_leader_is_the_highest_gravity_provider(self, model_config_data):
        """The provider with the most gravity is reported; no tie, so no equivalent candidates."""
        rec = summarise_provider_gravity(
            provider_scores=self._make_scores(aws=100.0, azure=20.0, gcp=20.0),
            provider_gravity=_gravity_with_sources(aws=100.0, azure=20.0, gcp=20.0),
            current_provider="azure",
            overall_score=75.0,
            driver_priorities=_equal_priorities(),
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        assert rec.highest_gravity_provider == "aws"
        assert rec.equivalent_candidates == []

    def test_current_provider_with_most_gravity_is_reported_as_highest(self, model_config_data):
        """Being the current provider changes nothing: the highest-gravity provider is still named."""
        rec = summarise_provider_gravity(
            provider_scores=self._make_scores(aws=20.0, azure=100.0, gcp=20.0),
            provider_gravity=_gravity_with_sources(aws=20.0, azure=100.0, gcp=20.0),
            current_provider="azure",
            overall_score=80.0,
            driver_priorities=_equal_priorities(),
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        assert rec.highest_gravity_provider == "azure"

    def test_tie_on_top_is_reported_as_a_tie_not_a_pick(self, model_config_data):
        """Two providers with identical top gravity: no provider is named and both are equivalent candidates."""
        rec = summarise_provider_gravity(
            provider_scores=self._make_scores(aws=60.0, azure=60.0, gcp=20.0),
            provider_gravity=_gravity_with_sources(aws=60.0, azure=60.0, gcp=20.0),
            current_provider="gcp",
            overall_score=80.0,
            driver_priorities=_equal_priorities(),
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        # An exact tie is not resolved by a fallback (alphabetical or current provider).
        assert rec.highest_gravity_provider is None
        assert rec.equivalent_candidates == ["aws", "azure"]

    def test_no_gravity_names_no_provider(self, model_config_data):
        """With no gravity at all there is no highest-gravity provider and no tie."""
        rec = summarise_provider_gravity(
            provider_scores=self._make_scores(),
            provider_gravity=_gravity_with_sources(),
            current_provider="azure",
            overall_score=80.0,
            driver_priorities=_equal_priorities(),
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        assert rec.highest_gravity_provider is None
        assert rec.equivalent_candidates == []

    def test_summary_carries_lead_robustness_and_gravity_spread(self, model_config_data):
        """The summary stores the lead analysis and the gravity spread for the response."""
        rec = summarise_provider_gravity(
            provider_scores=self._make_scores(aws=100.0, azure=20.0, gcp=20.0),
            provider_gravity=_gravity_with_sources(aws=100.0, azure=20.0, gcp=20.0),
            current_provider=None,
            overall_score=80.0,
            driver_priorities=_equal_priorities(),
            model_config=model_config_data,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        assert rec.lead_robustness["leaders"] == ["aws"]
        assert rec.lead_robustness["threshold"] == model_config_data["gravity"]["firm_lead_threshold"]
        assert {row["provider"] for row in rec.gravity_spread["shares"]} == set(TARGET_PLATFORMS)
        assert sum(row["share"] for row in rec.gravity_spread["shares"]) == pytest.approx(100.0, abs=0.2)


# ---------------------------------------------------------------------------
# Migration Complexity Tests
# ---------------------------------------------------------------------------


class TestMigrationComplexity:
    """Migration complexity formula and bands."""

    @staticmethod
    def _make_scores(aws=0.0, azure=0.0, gcp=0.0):
        raw = [
            ProviderFitScore(
                provider="aws",
                gravity_bonus=aws,
                total_score=aws,
                strengths=[],
                considerations=[],
                gravity_score=aws,
            ),
            ProviderFitScore(
                provider="azure",
                gravity_bonus=azure,
                total_score=azure,
                strengths=[],
                considerations=[],
                gravity_score=azure,
            ),
            ProviderFitScore(
                provider="gcp",
                gravity_bonus=gcp,
                total_score=gcp,
                strengths=[],
                considerations=[],
                gravity_score=gcp,
            ),
        ]
        raw.sort(key=lambda x: (-x.total_score, x.provider))
        return raw

    def test_complexity_formula(self, drivers_data, model_config_data, questions_data):
        """Complexity = (100 - alignment) * 0.7 + leaving_cost * 0.3."""
        priorities = _equal_priorities()
        questions = _flat_questions(questions_data)

        # No gravity on the current provider (azure) → leaving_cost = 0.
        # Alignment score of 60 means the workload is moderately ready for
        # multicloud, so migration complexity comes entirely from the alignment
        # component.
        gravity = {
            "aws": {"total_gravity": 100.0, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
            "gcp": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }
        scores = self._make_scores(aws=100.0, azure=0.0, gcp=0.0)
        alignment = 60.0

        rec = summarise_provider_gravity(
            provider_scores=scores,
            provider_gravity=gravity,
            current_provider="azure",
            overall_score=alignment,
            driver_priorities=priorities,
            model_config=model_config_data,
            questions=questions,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )

        # Complexity = (100 - 60) × 0.7 + 0 × 0.3 = 28.0.
        # The alignment component is 70% of the score, leaving cost is 30%.
        details = rec.migration_complexity_details
        assert details is not None
        # The formula components are individually correct and compose
        # to the expected total.  This validates the weighted-sum structure.
        assert details["alignment_score"] == pytest.approx(alignment)
        assert details["alignment_contribution"] == pytest.approx((100 - alignment) * 0.7)
        assert details["score"] == pytest.approx(28.0)

    def test_no_current_provider_gives_no_migration_complexity(self, model_config_data, questions_data):
        """Migration complexity is the cost of leaving the current provider, so none is computed without one."""
        gravity = _gravity_with_sources(aws=100.0)
        for current in (None, "none"):
            rec = summarise_provider_gravity(
                provider_scores=self._make_scores(aws=100.0),
                provider_gravity=gravity,
                current_provider=current,
                overall_score=60.0,
                driver_priorities=_equal_priorities(),
                model_config=model_config_data,
                questions=_flat_questions(questions_data),
                target_platforms=TARGET_PLATFORMS,
                workload_name="Payments platform",
            )
            assert rec.migration_complexity is None and rec.migration_complexity_details is None

    def test_complexity_bands(self, drivers_data, model_config_data, questions_data):
        """A score below the low cut-off = low, between the cut-offs = medium, 70 = high."""
        priorities = _equal_priorities()
        questions = _flat_questions(questions_data)
        bands = model_config_data["migration_complexity"]["bands"]
        low_score = bands["low"] - 5.0
        medium_score = (bands["low"] + bands["medium"]) / 2.0

        # With zero leaving cost, the complexity score = (100 - alignment) × 0.7.
        # Alignment values are derived from the configured bands, so the test follows them; 70 stays above the
        # medium cut-off.
        test_cases = [
            (100.0 - low_score / 0.7, "low"),
            (100.0 - medium_score / 0.7, "medium"),
        ]

        gravity = {
            "aws": {"total_gravity": 100.0, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
            "gcp": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }
        scores = self._make_scores(aws=100.0, azure=0.0, gcp=0.0)

        for alignment, expected_band in test_cases:
            rec = summarise_provider_gravity(
                provider_scores=scores,
                provider_gravity=gravity,
                current_provider="azure",
                overall_score=alignment,
                driver_priorities=priorities,
                model_config=model_config_data,
                questions=questions,
                target_platforms=TARGET_PLATFORMS,
                workload_name="Payments platform",
            )
            # The computed band matches the expected band for the
            # given alignment.  This validates the band threshold boundaries.
            assert rec.migration_complexity == expected_band, (
                f"alignment={alignment:.2f} → expected {expected_band}, "
                f"got {rec.migration_complexity} "
                f"(score={rec.migration_complexity_details['score']:.1f})"
            )

        # Alignment=0 → (100 - 0) × 0.7 = 70 → high band (above the medium cut-off).
        rec_high = summarise_provider_gravity(
            provider_scores=scores,
            provider_gravity=gravity,
            current_provider="azure",
            overall_score=0.0,
            driver_priorities=priorities,
            model_config=model_config_data,
            questions=questions,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )
        assert rec_high.migration_complexity == "high"

    def test_only_flagged_questions_count(
        self,
        drivers_data,
        model_config_data,
        questions_data,
    ):
        """Only questions with influencesMigrationComplexity contribute to leaving cost."""
        priorities = _equal_priorities()
        questions = _flat_questions(questions_data)

        # Identify which questions have the influencesMigrationComplexity
        # flag.  Only these questions should contribute to the leaving-cost
        # component of migration complexity.  Unflagged gravity questions
        # contribute to provider gravity but NOT to migration difficulty.
        flagged_ids = {q["id"] for q in questions if q.get("influencesMigrationComplexity")}
        unflagged_ids = {
            q["id"] for q in questions if "providerGravity" in q and not q.get("influencesMigrationComplexity")
        }
        assert len(flagged_ids) > 0, "Need at least one flagged question"
        assert len(unflagged_ids) > 0, "Need at least one unflagged gravity question"

        # Build gravity on azure only from an unflagged question.
        # This simulates a workload that has provider affinity (gravity) on
        # the current provider, but that affinity comes from a question that
        # doesn't influence migration difficulty.
        unflagged_id = sorted(unflagged_ids)[0]
        azure_gravity = {
            "total_gravity": 50.0,
            "gravity_by_driver": {
                "DRV001": {
                    "score": 50.0,
                    "driver_name": "Performance",
                    "sources": [
                        {
                            "question_id": unflagged_id,
                            "question_text": "test",
                            "short_label": "test",
                            "weighted_gravity": 50.0,
                        }
                    ],
                },
            },
            "gravity_sources": [],
        }

        gravity = {
            "aws": {"total_gravity": 100.0, "gravity_by_driver": {}, "gravity_sources": []},
            "azure": azure_gravity,
            "gcp": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }
        scores = self._make_scores(aws=100.0, azure=50.0, gcp=0.0)

        rec = summarise_provider_gravity(
            provider_scores=scores,
            provider_gravity=gravity,
            current_provider="azure",
            overall_score=60.0,
            driver_priorities=priorities,
            model_config=model_config_data,
            questions=questions,
            target_platforms=TARGET_PLATFORMS,
            workload_name="Payments platform",
        )

        details = rec.migration_complexity_details
        # The unflagged question does NOT contribute to leaving cost,
        # even though it creates gravity on the current provider.  This is the
        # key distinction: all gravity questions move provider gravity, but only flagged
        # questions affect migration complexity.
        assert details["current_gravity"] == pytest.approx(
            0.0
        ), "Unflagged question should not contribute to leaving cost"
        assert len(details["leaving_cost_sources"]) == 0


class TestLeavingCostWorking:
    """The leaving-cost working shown in "How are leaving costs calculated?" reconciles end to end:
    each tie is score x (priority / total priority) x scale, the ties sum to the current-provider total,
    the per-question maxima sum to the fixed maximum, and total / maximum x 100 is the leaving cost."""

    PRIORITIES = {"DRV001": 3, "DRV002": 2, "DRV003": 5, "DRV004": 5, "DRV005": 3}  # total 18
    SCALE = 22.7

    def _gravity(self, ties):
        """Current-provider (aws) gravity with one source per (question, driver, score) tie."""
        total = sum(self.PRIORITIES.values())
        by_driver = {}
        for qid, driver, score in ties:
            weighted = score * self.PRIORITIES[driver] / total * self.SCALE
            bucket = by_driver.setdefault(driver, {"score": 0.0, "sources": [], "driver_name": driver})
            bucket["score"] += weighted
            bucket["sources"].append(
                {
                    "question_id": qid,
                    "short_label": qid,
                    "weighted_gravity": weighted,
                    "score": score,
                    "tier": "Medium" if score >= 4 else "Small",
                    "priority": self.PRIORITIES[driver],
                }
            )
        return {
            "aws": {
                "total_gravity": sum(b["score"] for b in by_driver.values()),
                "gravity_by_driver": by_driver,
                "gravity_sources": [],
            },
            "azure": {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": []},
        }

    def test_working_reconciles(self, drivers_data, model_config_data, questions_data):
        ties = [("DPQ_O001", d, 5) for d in ("DRV001", "DRV002", "DRV003", "DRV005")] + [("DPQ_C007", "DRV002", 2)]
        rec = summarise_provider_gravity(
            provider_scores=[
                ProviderFitScore(
                    provider=p,
                    total_score=0.0,
                    gravity_bonus=0.0,
                    strengths=[],
                    considerations=[],
                    gravity_score=0.0,
                )
                for p in ("aws", "azure")
            ],
            provider_gravity=self._gravity(ties),
            current_provider="aws",
            overall_score=41.9,
            driver_priorities=self.PRIORITIES,
            model_config=model_config_data,
            questions=_flat_questions(questions_data),
            target_platforms=["aws", "azure"],
            workload_name="Payments platform",
        )
        d = rec.migration_complexity_details
        assert d["total_priority"] == 18 and d["gravity_scale"] == pytest.approx(self.SCALE)
        for src in d["leaving_cost_sources"]:
            assert src["gravity"] == pytest.approx(src["score"] * src["priority"] / 18 * self.SCALE, abs=0.05)
        # Each row is rounded to 1 dp; the total uses unrounded values, so they agree within the rounding bound.
        rows = d["leaving_cost_sources"]
        assert sum(s["gravity"] for s in rows) == pytest.approx(d["current_gravity"], abs=0.05 * len(rows) + 0.05)
        flagged = {q["id"] for q in _flat_questions(questions_data) if q.get("influencesMigrationComplexity")}
        assert {row["question_id"] for row in d["leaving_cost_maximum"]} == flagged
        for row in d["leaving_cost_maximum"]:
            assert row["maximum"] == pytest.approx(row["top_score"] * row["priority_sum"] / 18 * self.SCALE, abs=0.05)
        maxima = d["leaving_cost_maximum"]
        assert sum(r["maximum"] for r in maxima) == pytest.approx(d["max_leaving_cost"], abs=0.05 * len(maxima) + 0.05)
        assert d["normalized_gravity"] == pytest.approx(d["current_gravity"] / d["max_leaving_cost"] * 100, abs=0.1)
        assert d["gravity_contribution"] == pytest.approx(d["normalized_gravity"] * d["gravity_weight"], abs=0.1)


def test_complexity_band_labels_match_how_scores_are_banded(model_config_data):
    """Scores are banded on the unrounded value (> low is medium, > medium is high), so the labels say 'over'."""
    from engine.provider_gravity_summary import _calculate_migration_complexity

    result = _calculate_migration_complexity(
        "aws",
        75.0,
        {},
        {"DRV001": 3},
        [],
        model_config_data,
    )
    low = model_config_data["migration_complexity"]["bands"]["low"]
    medium = model_config_data["migration_complexity"]["bands"]["medium"]
    assert result["complexity_details"]["bands"] == {
        "low": f"0–{low}",
        "medium": f"over {low} to {medium}",
        "high": f"over {medium}",
    }
