"""Provider fit ranking (``calculate_provider_fit``, called by provider_analyzer).

Ranks providers by total score (gravity + capability) and builds each provider's
benefits and driver risks from the gravity sources gravity_extractor produced.
"""

import logging
from typing import Any

from src.engine.gravity_extractor import _require_target_platforms
from src.engine.provider_models import ProviderFitScore
from src.engine.provider_names import provider_display_name

logger = logging.getLogger(__name__)


def calculate_provider_fit(
    provider_gravity: dict[str, dict[str, Any]],
    drivers: list[dict[str, Any]] = None,
    target_platforms: list[str] | None = None,
    provider_labels: dict[str, str] | None = None,
) -> list[ProviderFitScore]:
    """Calculate how well each provider fits the workload from its driver-weighted gravity.

    A provider's total score is its total gravity, so gravity alone sets the ranking.

    Args:
        provider_gravity: Gravity from extract_comprehensive_gravity (weighted by driver priorities)
        drivers: Driver definitions (drivers.json): the driver names in benefits and risks, and which drivers'
            gravity is a risk (gravityIsRisk)
        target_platforms: The target provider ids (required)
        provider_labels: The workload's provider names (Workload Context), used in the risk lines

    Returns:
        A ProviderFitScore for each target, highest total first; equal totals are ordered by provider id.
    """
    candidates = _require_target_platforms(target_platforms)
    driver_names = {d["id"]: d["name"] for d in drivers} if drivers else {}
    risk_drivers = _gravity_risk_drivers(drivers)

    provider_scores = []

    for provider_name in candidates:
        # Gravity alone sets the ranking, for built-in and user-typed providers alike. The gravity bonus
        # (weighted by customer priorities) is uncapped, so a stronger recorded pull is never flattened
        # against a weaker one.
        gravity_bonus = 0.0
        if provider_name in provider_gravity:
            gravity_data = provider_gravity[provider_name]
            gravity_bonus = gravity_data["total_gravity"]
            logger.info("%s: Gravity %.1f", provider_name.upper(), gravity_bonus)

        total_score = gravity_bonus

        gravity_data = provider_gravity.get(provider_name, {})
        gravity_by_driver = gravity_data.get("gravity_by_driver", {})
        # gravity_score is the sum of the driver scores, so it matches the per-driver breakdown.
        gravity_score = sum(d.get("score", 0.0) for d in gravity_by_driver.values())

        # Benefits and risks from gravity data. Every driver-keyed risk is a structured record naming the
        # question it comes from (risk_sources), and its consideration text is built from those records.
        benefits, risk_sources = _own_benefits_and_risks(provider_name, gravity_by_driver, driver_names, risk_drivers)
        risk_sources += _concentration_risks(provider_name, provider_gravity, driver_names)
        risk_sources += _missing_gravity_risks(
            provider_name, provider_gravity, gravity_by_driver, driver_names, risk_drivers
        )
        risks = [
            constraint.get("rationale", "Target concentration risk has no eligible alternative")
            for constraint in gravity_data.get("unmet_constraints", [])
        ] + _risk_lines(provider_display_name(provider_name, provider_labels), risk_sources)

        provider_scores.append(
            ProviderFitScore(
                provider=provider_name,
                gravity_bonus=gravity_bonus,
                total_score=total_score,
                strengths=benefits,
                considerations=risks,
                gravity_score=gravity_score,
                gravity_details=gravity_by_driver,
                risk_sources=risk_sources,
            )
        )

    # Ordering equal scores by provider id keeps the result independent of request order.
    provider_scores.sort(key=lambda x: (-x.total_score, x.provider))

    return provider_scores


# ── Driver risks: each one names the question it comes from ──
# A risk record: {"driver_id", "driver_name", "kind", "question_id", "short_label", "provider", "gravity",
# "rationale", "config_rationale"}.
#   kind "own": one of this provider's own sources is a risk (a driver with gravityIsRisk, is_risk, or negative
#     gravity);
#   kind "concentration": a concentration-risk answer named this provider, so its gravity goes to the others;
#   kind "missing_gravity": another provider has gravity on a driver where this provider has none.
# ``provider`` is where the risk comes from: the provider with the gravity (missing_gravity), this provider (own), or
# the provider the answer named (concentration, which also carries ``credited_to``: every provider its gravity went to).
# ``gravity`` is that source's weighted gravity.


def _risk_record(driver_id: str, driver_name: str, kind: str, source: dict[str, Any], provider: str) -> dict[str, Any]:
    """Build one structured driver risk from a gravity source."""
    return {
        "driver_id": driver_id,
        "driver_name": driver_name,
        "kind": kind,
        "question_id": source.get("question_id", ""),
        "short_label": source.get("short_label") or source.get("question_id", ""),
        "provider": provider,
        "gravity": round(float(source.get("weighted_gravity", 0.0) or 0.0), 1),
        "rationale": source.get("score_rationale") or source.get("rationale") or "",
        # The driver's configured rationale for this question: the basis of the plain summary line (_risk_lines).
        "config_rationale": source.get("rationale") or "",
    }


def _gravity_risk_drivers(drivers: list[dict[str, Any]] | None) -> set[str]:
    """Return the ids of the drivers whose gravity is a risk (``gravityIsRisk`` in drivers.json)."""
    return {d["id"] for d in drivers or [] if d["gravityIsRisk"]}


def _own_benefits_and_risks(
    provider_name: str,
    gravity_by_driver: dict[str, Any],
    driver_names: dict[str, str],
    risk_drivers: set[str],
) -> tuple[list[str], list[dict[str, Any]]]:
    """Split this provider's own sources into benefit lines and risk records.

    Every source on a driver in ``risk_drivers`` (gravityIsRisk) is a risk, as is any source marked is_risk or
    with negative gravity.
    """
    benefits: list[str] = []
    risks: list[dict[str, Any]] = []
    for driver_id, driver_gravity in gravity_by_driver.items():
        driver_name = driver_gravity.get("driver_name", driver_names.get(driver_id, driver_id))
        for source in driver_gravity.get("sources", []):
            if driver_id in risk_drivers or source.get("is_risk") or source.get("weighted_gravity", 0) < 0:
                risks.append(_risk_record(driver_id, driver_name, "own", source, provider_name))
            else:
                benefits.append(f"{driver_name}: {source.get('rationale', '')}")
    return benefits, risks


def _concentration_risks(
    provider_name: str,
    provider_gravity: dict[str, dict[str, Any]],
    driver_names: dict[str, str],
) -> list[dict[str, Any]]:
    """Return the concentration-risk links scored on this (named) provider and credited to every other target.

    Each is a risk for this provider.

    Keyed on the source's own ``inverted`` / ``scored_provider`` fields (gravity_extractor), one record per
    (driver, question); ``provider`` is this (named) provider and ``credited_to`` lists every provider that received
    the gravity (all the other targets, in the order they appear).
    """
    by_key: dict[tuple[str, str], dict[str, Any]] = {}
    for other, pg in provider_gravity.items():
        if other == provider_name:
            continue
        for did, dg in pg.get("gravity_by_driver", {}).items():
            dname = dg.get("driver_name", driver_names.get(did, did))
            for source in dg.get("sources", []):
                if not source.get("inverted") or source.get("scored_provider") != provider_name:
                    continue
                key = (did, source.get("question_id", ""))
                if key not in by_key:
                    # The risk comes from the named provider (this one); its gravity is credited to the others.
                    by_key[key] = _risk_record(did, dname, "concentration", source, provider_name)
                    by_key[key]["credited_to"] = []
                if other not in by_key[key]["credited_to"]:
                    by_key[key]["credited_to"].append(other)
    return list(by_key.values())


def _missing_gravity_risks(
    provider_name: str,
    provider_gravity: dict[str, dict[str, Any]],
    gravity_by_driver: dict[str, Any],
    driver_names: dict[str, str],
    risk_drivers: set[str],
) -> list[dict[str, Any]]:
    """Return the drivers where another provider has gravity and this one has none: one record per other provider's source.

    Drivers in ``risk_drivers`` (gravityIsRisk) are excluded (their gravity is itself a risk) and concentration-risk
    links are handled by ``_concentration_risks``. Only positive gravity counts.
    """
    risks: list[dict[str, Any]] = []
    for other, pg in provider_gravity.items():
        if other == provider_name:
            continue
        for did, dg in pg.get("gravity_by_driver", {}).items():
            if did in risk_drivers or did in gravity_by_driver:
                continue
            dname = driver_names.get(did, dg.get("driver_name", did))
            risks += [
                _risk_record(did, dname, "missing_gravity", s, other)
                for s in dg.get("sources", [])
                if not s.get("inverted") and s.get("weighted_gravity", 0) > 0
            ]
    return risks


# Plain-language summary of a missing-gravity risk, chosen from the cited source's configured rationale.
# (keywords in that rationale, summary): the first match wins; the per-driver Risks rows carry the exact sources.
_MISSING_GRAVITY_SUMMARIES = (
    (("concentration risk", "distributing across"), "reduced by concentrating workloads on the same provider"),
    (("regulatory", "multi-cloud distribution"), "potential gap in meeting multi-provider distribution requirements"),
    (("data locality", "latency"), "degraded by cross-provider data access latency and transfer overhead"),
    (("cost", "transfer"), "increased by cross-provider data transfer and egress charges"),
    (("discount", "commitment"), "missed opportunity to leverage provider-specific commercial advantages"),
)
_MISSING_GRAVITY_DEFAULT = "reduced due to lack of provider-specific advantages for this driver"


def _missing_gravity_summary(config_rationale: str) -> str:
    """Return the plain summary for a driver this provider has no gravity on, from the first cited source's rationale."""
    text = config_rationale.lower()
    return next(
        (summary for keys, summary in _MISSING_GRAVITY_SUMMARIES if any(k in text for k in keys)),
        _MISSING_GRAVITY_DEFAULT,
    )


def _risk_lines(provider_label: str, risk_sources: list[dict[str, Any]]) -> list[str]:
    """Return the Benefits & Risks summary lines for the risk records; each starts "<Driver>:".

    Plain language, one line per own/concentration risk and one per driver for missing gravity. The question,
    provider and gravity behind each are in ``risk_sources`` (shown per driver in the UI).
    """
    lines: list[str] = []
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for r in risk_sources:
        grouped.setdefault((r["driver_name"], r["kind"]), []).append(r)
    for (dname, kind), records in grouped.items():
        if kind == "own":
            lines += [f"{dname}: {r['config_rationale']}" for r in records]
        elif kind == "concentration":
            lines += [
                f"{dname}: concentration risk — this workload is concentrated on {provider_label}, "
                f"creating pressure to place it on a different provider. {r['rationale'] or 'concentration risk'}"
                for r in records
            ]
        else:
            lines.append(f"{dname}: {_missing_gravity_summary(records[0]['config_rationale'])}")
    return lines
