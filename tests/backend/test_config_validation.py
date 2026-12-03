"""Tests for configuration validation and persistence (app/config_validation.py, app/config_loader.py).

What is tested:
    - the strict schema: undeclared fields are rejected; gravity and factor tier bands stay within 1 to 10,
      are contiguous and start at 1; a requirement's Large max equals its difficultyLevel; the five fixed
      drivers, each with a boolean gravityIsRisk; factor assessmentType; a No answer cannot decrease a factor; every providers.json entry has id, name, isCurrent and isTarget
    - the configuration read from data/ (no bucket): its file inventory, a deterministic hash, and documents that
      round-trip unchanged
    - the configuration bucket: the deployed files read from base/, an administrator's save stored only as
      overrides in config-overrides.json (one unconditional PUT, no If-Match or If-None-Match; base/ never
      written), a value set back to the base dropping its override, an oversized or invalid configuration
      rejected before any write, a missing bucket or base file failing closed, an override that no longer
      applies left out on read and removed by the prune route, and providers.json read from base/ every time
    - analysis and answer validation force a fresh configuration read at the start of each request
    - the config routes: a synergy save is stored as an override and reads back, an invalid one is 422, the
      prune and reset routes need write access, reset removes every saved change, and /api/v1/config/provenance returns the live hash (503 when the
      configuration cannot load)

How: a FakeS3 in this file stands in for the configuration bucket; no AWS calls are made.
"""

import asyncio
import copy
import io
import json
from pathlib import Path

import pytest
from botocore.exceptions import ClientError
from fastapi import HTTPException
from pydantic import ValidationError

from app import config_loader, config_overrides, main
from app.config_validation import (
    ConfigValidationError,
    DriversDocument,
    FactorsDocument,
    ModelConfigDocument,
    ProvidersDocument,
    QuestionsDocument,
    RequirementsDocument,
    validate_config_bundle,
)
from app.models import requests as requests_models
from app.routes import validation as validation_routes
from app.services import _config, analysis_service

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def _not_found():
    return ClientError(
        {"Error": {"Code": "NoSuchKey", "Message": "missing"}, "ResponseMetadata": {"HTTPStatusCode": 404}},
        "GetObject",
    )


def _not_found_head():
    """The error S3 gives a HeadObject on a missing key when the caller may list the bucket (code "404", no body)."""
    return ClientError(
        {"Error": {"Code": "404", "Message": "Not Found"}, "ResponseMetadata": {"HTTPStatusCode": 404}}, "HeadObject"
    )


class FakeS3:
    """A configuration bucket in memory: ``objects`` maps a key to its JSON body; each PUT gets a new ETag."""

    def __init__(self, configs=None):
        self.objects = {
            config_loader.BASE_PREFIX + name: (DATA_DIR / name).read_bytes() for name in config_loader.BASE_FILES
        }
        for name, document in (configs or {}).items():
            self.objects[config_loader.BASE_PREFIX + name] = json.dumps(document).encode("utf-8")
        self.etags = dict.fromkeys(self.objects, "etag-base")
        self.writes = 0
        self.get_calls = []
        self.head_calls = []
        self.put_calls = []

    def get_object(self, **kwargs):
        self.get_calls.append(kwargs)
        if kwargs["Key"] not in self.objects:
            raise _not_found()
        return {"Body": io.BytesIO(self.objects[kwargs["Key"]]), "ETag": f'"{self.etags[kwargs["Key"]]}"'}

    def head_object(self, **kwargs):
        self.head_calls.append(kwargs)
        if kwargs["Key"] not in self.objects:
            raise _not_found_head()
        return {"ETag": f'"{self.etags[kwargs["Key"]]}"'}

    def put_object(self, **kwargs):
        self.put_calls.append(kwargs)
        # Writes are unconditional (single writer, last write wins): no If-Match or If-None-Match precondition.
        assert "IfMatch" not in kwargs, "unexpected conditional write (IfMatch)"
        assert "IfNoneMatch" not in kwargs, "unexpected conditional write (IfNoneMatch)"
        self.writes += 1
        self.objects[kwargs["Key"]] = kwargs["Body"]
        self.etags[kwargs["Key"]] = f"etag-{self.writes}"
        return {"ETag": f'"etag-{self.writes}"'}

    def overrides(self):
        return json.loads(self.objects[config_loader.OVERRIDES_KEY])["overrides"]

    def set_base(self, name, document):
        self.objects[config_loader.BASE_PREFIX + name] = json.dumps(document).encode("utf-8")


@pytest.fixture
def bucket(monkeypatch):
    """A FakeS3 holding the deployed files under base/ and no overrides, wired in as the configuration bucket."""
    fake = FakeS3()
    monkeypatch.setattr(config_loader, "CONFIG_BUCKET", "test-bucket")
    monkeypatch.setattr(config_loader, "_s3_client", lambda: fake)
    config_loader.clear_cache()
    yield fake
    config_loader.clear_cache()


def test_repository_inventory_is_strict_and_hash_is_deterministic(config_snapshot):
    second = config_loader.get_config_snapshot()
    assert config_snapshot.config_hash == second.config_hash
    assert set(config_snapshot.configs) == set(config_loader.CONFIG_FILES)
    assert config_snapshot.source == "repository"
    assert config_snapshot.generation == f"base:{config_snapshot.config_hash}"
    assert config_snapshot.overrides == 0
    assert "synergies.json" in config_loader.CONFIG_FILES


def test_strict_document_rejects_unknown_fields(config_snapshot):
    document = copy.deepcopy(config_snapshot.configs["drivers.json"])
    document["unexpected"] = True
    with pytest.raises(ValidationError):
        DriversDocument.model_validate(document)


def test_gravity_tier_bands_may_not_exceed_the_1_to_10_scale(config_snapshot):
    """The Large max in gravity.tier_bands (the top of the gravity scale) may be at most 10.

    The prompts, the scoring tool schema and the API are written for a 1 to 10 scale.
    """
    document = copy.deepcopy(config_snapshot.configs["model_config.json"])
    document["gravity"]["tier_bands"] = {
        "Small": {"min": 1, "max": 2},
        "Medium": {"min": 3, "max": 5},
        "Large": {"min": 6, "max": 8},
    }
    ModelConfigDocument.model_validate(document)
    document["gravity"]["tier_bands"]["Large"]["max"] = 11
    with pytest.raises(ValidationError, match="Large.max"):
        ModelConfigDocument.model_validate(document)


def test_model_config_must_have_gravity_tier_bands(config_snapshot):
    """gravity.tier_bands is required: the gravity scores, the AI scoring tool and the lead analysis use them."""
    document = copy.deepcopy(config_snapshot.configs["model_config.json"])
    del document["gravity"]["tier_bands"]
    with pytest.raises(ValidationError, match="tier_bands"):
        ModelConfigDocument.model_validate(document)


def test_a_gravity_driver_must_have_a_rationale(config_snapshot):
    """Every driver a gravity question affects carries rationale text: Results shows it as the source's explanation."""
    from app.config_validation import QuestionsDocument

    document = copy.deepcopy(config_snapshot.configs["questions.json"])
    question = next(q for q in document["decisionPointQuestions"]["gravity"] if q.get("providerGravity"))
    driver = next(iter(question["providerGravity"]["affected_drivers"]))
    question["providerGravity"]["affected_drivers"][driver] = "  "
    with pytest.raises(ValidationError, match=f"no rationale for {driver}"):
        QuestionsDocument.model_validate(document)


def test_every_provider_states_which_lists_it_is_in():
    """Each providers.json entry has an id, a name and the two required list flags; none is current only."""
    from pathlib import Path

    document = json.loads((Path(__file__).resolve().parents[2] / "data" / "providers.json").read_text())
    assert all(set(p) == {"id", "name", "isCurrent", "isTarget"} for p in document["providers"])
    ProvidersDocument.model_validate(document)
    flags = {p["id"]: (p["isCurrent"], p["isTarget"]) for p in document["providers"]}
    assert flags.pop("none") == (True, False)
    assert set(flags.values()) == {(True, True)}


@pytest.mark.parametrize("missing", ["isCurrent", "isTarget"])
def test_a_provider_without_a_list_flag_is_rejected(missing):
    """Both flags are required: a provider without one fails validation."""
    entry = {"id": "aws", "name": "AWS", "isCurrent": True, "isTarget": True}
    del entry[missing]
    with pytest.raises(ValidationError, match=missing):
        ProvidersDocument.model_validate({"providers": [entry]})


def test_a_provider_flag_must_be_a_boolean():
    """A flag in quotes is not a boolean (strict types)."""
    with pytest.raises(ValidationError):
        ProvidersDocument.model_validate(
            {"providers": [{"id": "aws", "name": "AWS", "isCurrent": "true", "isTarget": True}]}
        )


@pytest.mark.parametrize(
    "document, path",
    [
        ("drivers.json", lambda d: d["drivers"][0]),
        ("factors.json", lambda d: d["factors"][0]),
        ("synergies.json", lambda d: d),
        ("model_config.json", lambda d: d),
    ],
)
def test_a_field_the_schema_does_not_declare_is_rejected(config_snapshot, document, path):
    """Validation checks what should be there: any undeclared field fails (StrictConfigModel extra="forbid")."""
    candidate = copy.deepcopy(dict(config_snapshot.configs))
    path(candidate[document])["notAField"] = True
    with pytest.raises(ConfigValidationError):
        validate_config_bundle(candidate)


def test_factor_tier_bands_may_not_exceed_the_1_to_10_scale(config_snapshot):
    """A factor's Large max above 10 is rejected: recompute would fail on it (the API caps values at 10)."""
    from app.config_validation import FactorsDocument

    document = copy.deepcopy(config_snapshot.configs["factors.json"])
    FactorsDocument.model_validate(document)
    document["factors"][0]["tierBands"]["Large"]["max"] = 15
    with pytest.raises(ValidationError, match="Large.max"):
        FactorsDocument.model_validate(document)


def test_a_synergy_must_name_at_least_one_driver(config_snapshot):
    candidate = copy.deepcopy(dict(config_snapshot.configs))
    candidate["synergies.json"]["synergies"][0]["affectedDrivers"] = []
    with pytest.raises(ConfigValidationError):
        validate_config_bundle(candidate)


def test_a_requirement_must_have_tier_bands(config_snapshot):
    """A requirement without tierBands is rejected on save (ai_requirement_analyzer cannot score it)."""
    candidate = copy.deepcopy(dict(config_snapshot.configs))
    del candidate["requirements.json"]["requirements"][0]["tierBands"]
    with pytest.raises(ConfigValidationError):
        validate_config_bundle(candidate)


def test_drivers_are_the_five_fixed_drivers(config_snapshot):
    """Adding or removing a driver is rejected: the app is built on DRV001..DRV005."""
    document = copy.deepcopy(config_snapshot.configs["drivers.json"])
    DriversDocument.model_validate(document)
    extra = copy.deepcopy(document)
    extra["drivers"].append({**copy.deepcopy(document["drivers"][0]), "id": "DRV006"})
    with pytest.raises(ValidationError, match="exactly"):
        DriversDocument.model_validate(extra)
    fewer = copy.deepcopy(document)
    fewer["drivers"] = fewer["drivers"][:4]
    with pytest.raises(ValidationError, match="exactly"):
        DriversDocument.model_validate(fewer)


def test_every_driver_states_gravity_is_risk_as_a_boolean(config_snapshot):
    """gravityIsRisk is required on every driver and must be a boolean (no coercion)."""
    document = copy.deepcopy(config_snapshot.configs["drivers.json"])
    missing = copy.deepcopy(document)
    del missing["drivers"][2]["gravityIsRisk"]
    with pytest.raises(ValidationError, match="gravityIsRisk"):
        DriversDocument.model_validate(missing)
    not_bool = copy.deepcopy(document)
    not_bool["drivers"][2]["gravityIsRisk"] = "false"
    with pytest.raises(ValidationError, match="gravityIsRisk"):
        DriversDocument.model_validate(not_bool)


def test_priority_range_is_one_range_starting_at_1_or_more(config_snapshot):
    document = copy.deepcopy(config_snapshot.configs["drivers.json"])
    DriversDocument.model_validate(document)
    zero = copy.deepcopy(document)
    for d in zero["drivers"]:
        d["priorityRange"] = {"min": 0, "max": 5}
    with pytest.raises(ValidationError, match="min >= 1"):
        DriversDocument.model_validate(zero)
    mixed = copy.deepcopy(document)
    mixed["drivers"][0]["priorityRange"] = {"min": 1, "max": 10}
    with pytest.raises(ValidationError, match="same priorityRange"):
        DriversDocument.model_validate(mixed)


def test_cross_reference_validation_rejects_unknown_driver(config_snapshot):
    candidate = copy.deepcopy(dict(config_snapshot.configs))
    candidate["requirements.json"]["requirements"][0]["affectedDrivers"] = ["DRV999"]
    with pytest.raises(ConfigValidationError, match="unknown IDs"):
        validate_config_bundle(candidate)


def test_snapshot_reads_the_base_files_and_the_overrides(bucket, config_snapshot):
    """With a bucket, the seven documents come from base/ and the overrides from config-overrides.json."""
    bucket.get_calls.clear()
    snapshot = config_loader.get_config_snapshot(force_refresh=True)

    keys = [call["Key"] for call in bucket.get_calls]
    assert keys == [config_loader.BASE_PREFIX + name for name in config_loader.CONFIG_FILES] + [
        config_loader.OVERRIDES_KEY
    ]
    assert snapshot.config_hash == config_snapshot.config_hash
    assert snapshot.provenance == {
        "schema_version": 1,
        "generation": f"base:{config_snapshot.config_hash}",
        "hash": config_snapshot.config_hash,
        "algorithm": "sha256",
        "source": "deployed",
        "overrides": 0,
        "files": config_loader.CONFIG_FILES,
    }


def test_a_missing_base_file_fails_closed(bucket):
    del bucket.objects[config_loader.BASE_PREFIX + "drivers.json"]
    with pytest.raises(config_loader.ConfigPersistenceError, match="base/drivers.json"):
        config_loader.get_config_snapshot(force_refresh=True)


def test_a_new_base_keeps_the_administrators_changes(bucket, config_snapshot):
    """A deploy replaces base/: a value an administrator changed keeps the change; every other value follows."""
    drivers = copy.deepcopy(config_snapshot.configs["drivers.json"])
    drivers["drivers"][0]["description"] = "changed by an administrator"
    config_loader.save_config("drivers.json", drivers, changed_by="admin-user")

    deployed = copy.deepcopy(config_snapshot.configs["drivers.json"])
    deployed["drivers"][0]["description"] = "new deployed description"
    deployed["drivers"][1]["description"] = "new deployed description 2"
    bucket.set_base("drivers.json", deployed)

    refreshed = config_loader.get_config_snapshot(force_refresh=True)
    assert refreshed.configs["drivers.json"]["drivers"][0]["description"] == "changed by an administrator"
    assert refreshed.configs["drivers.json"]["drivers"][1]["description"] == "new deployed description 2"
    assert refreshed.overrides == 1


def test_invalid_write_is_rejected_before_s3_persistence(bucket, config_snapshot):
    candidate = copy.deepcopy(config_snapshot.configs["requirements.json"])
    candidate["requirements"][0]["affectedDrivers"] = ["DRV999"]

    with pytest.raises(ConfigValidationError):
        config_loader.save_config("requirements.json", candidate)
    assert bucket.put_calls == []


def test_a_save_stores_only_the_difference_and_updates_the_cache(bucket, config_snapshot):
    candidate = copy.deepcopy(config_snapshot.configs["drivers.json"])
    candidate["drivers"][0]["description"] = "writer candidate"

    committed = config_loader.save_config("drivers.json", candidate, changed_by="admin-user")

    # One unconditional PUT, of the overrides only; the base is never written.
    assert [call["Key"] for call in bucket.put_calls] == [config_loader.OVERRIDES_KEY]
    [override] = bucket.overrides()
    assert override["document"] == "drivers.json"
    assert override["path"] == ["drivers", {"id": candidate["drivers"][0]["id"]}, "description"]
    assert override["op"] == "set"
    assert override["value"] == "writer candidate"
    assert override["base"] == config_snapshot.configs["drivers.json"]["drivers"][0]["description"]
    assert override["changed_by"] == "admin-user"
    assert override["changed_at"].endswith("Z")
    assert committed.source == "deployed"
    assert committed.overrides == 1
    assert committed.generation == "etag-1"
    assert (
        config_loader.get_config_snapshot().configs["drivers.json"]["drivers"][0]["description"] == "writer candidate"
    )


def test_setting_a_value_back_to_the_base_drops_its_override(bucket, config_snapshot):
    candidate = copy.deepcopy(config_snapshot.configs["drivers.json"])
    candidate["drivers"][0]["description"] = "temporary"
    config_loader.save_config("drivers.json", candidate)
    config_loader.save_config("drivers.json", copy.deepcopy(config_snapshot.configs["drivers.json"]))

    assert bucket.overrides() == []
    assert config_loader.get_config_snapshot(force_refresh=True).config_hash == config_snapshot.config_hash


def test_an_unchanged_override_keeps_when_and_by_whom_it_was_made(bucket, config_snapshot):
    drivers = copy.deepcopy(config_snapshot.configs["drivers.json"])
    drivers["drivers"][0]["description"] = "first change"
    config_loader.save_config("drivers.json", drivers, changed_by="first-admin")
    first = bucket.overrides()[0]
    synergies = copy.deepcopy(config_snapshot.configs["synergies.json"])
    synergies["synergies"][0]["bonus"] = 21.5
    config_loader.save_config("synergies.json", synergies, changed_by="second-admin")

    by_document = {o["document"]: o for o in bucket.overrides()}
    assert by_document["drivers.json"]["changed_by"] == "first-admin"
    assert by_document["drivers.json"]["changed_at"] == first["changed_at"]
    assert by_document["synergies.json"]["changed_by"] == "second-admin"


def test_an_orphaned_override_is_left_out_on_read_and_removed_by_prune(bucket, config_snapshot):
    """An override whose target is gone from the base is skipped on read (logged) and deleted by prune."""
    drivers = copy.deepcopy(config_snapshot.configs["drivers.json"])
    drivers["drivers"][0]["description"] = "kept"
    config_loader.save_config("drivers.json", drivers)
    stored = bucket.overrides()
    orphan = {
        "document": "drivers.json",
        "path": ["drivers", {"id": "DRV999"}, "description"],
        "op": "set",
        "value": "orphan",
        "base": "gone",
        "changed_at": "2026-01-01T00:00:00Z",
        "changed_by": "someone",
    }
    bucket.objects[config_loader.OVERRIDES_KEY] = json.dumps(
        {"schema_version": 1, "overrides": [*stored, orphan]}
    ).encode("utf-8")

    snapshot = config_loader.get_config_snapshot(force_refresh=True)
    assert snapshot.configs["drivers.json"]["drivers"][0]["description"] == "kept"
    assert (snapshot.overrides, snapshot.orphaned) == (1, 1)

    assert config_loader.prune_overrides() == [orphan]
    assert bucket.overrides() == stored
    assert config_loader.prune_overrides() == []


def test_an_invalid_overrides_file_fails_closed(bucket):
    bucket.objects[config_loader.OVERRIDES_KEY] = b'{"schema_version": 2, "overrides": []}'
    bucket.etags[config_loader.OVERRIDES_KEY] = "etag-x"
    with pytest.raises(ConfigValidationError, match="not a valid overrides file"):
        config_loader.get_config_snapshot(force_refresh=True)


def test_without_a_bucket_saves_and_prune_are_unavailable(config_snapshot):
    assert config_loader.save_config("drivers.json", copy.deepcopy(config_snapshot.configs["drivers.json"])) is False
    assert config_loader.prune_overrides() is None


def test_providers_are_read_from_the_base_on_every_call(bucket):
    providers = json.loads((DATA_DIR / "providers.json").read_text())
    assert config_loader.read_providers() == providers
    providers["providers"][0]["name"] = "Renamed by a deploy"
    bucket.set_base("providers.json", providers)
    assert config_loader.read_providers()["providers"][0]["name"] == "Renamed by a deploy"
    assert [c["Key"] for c in bucket.get_calls] == [config_loader.BASE_PREFIX + "providers.json"] * 2


def test_invalid_providers_are_refused(bucket):
    bucket.set_base("providers.json", {"providers": [{"id": "aws", "name": "AWS"}]})
    with pytest.raises(ConfigValidationError, match="providers.json"):
        config_loader.read_providers()


def test_analysis_and_answer_validation_force_request_start_refresh(monkeypatch):
    calls = []

    def observe_refresh(force_refresh=False):
        calls.append(force_refresh)
        raise RuntimeError("stop after refresh boundary")

    monkeypatch.setattr(_config, "get_config_snapshot", observe_refresh)
    with pytest.raises(RuntimeError):
        asyncio.run(
            validation_routes.validate_answer(
                requests_models.AIFollowUpRequest(question_id="WCQ001", workload_answer="enough details")
            )
        )
    with pytest.raises(HTTPException):
        analysis_service.run_analysis(
            requests_models.AnalysisRequest(
                workload_context={
                    "name": "test",
                    "description": "test",
                    "target_platforms": ["aws", "azure"],
                    "provider_labels": {"aws": "AWS", "azure": "Azure"},
                },
                question_responses=[],
                driver_priorities={key: 3 for key in ["DRV001", "DRV002", "DRV003", "DRV004", "DRV005"]},
            )
        )
    assert calls == [True, True]


def test_writable_documents_preserve_exact_json_shape(config_snapshot):
    models = {
        "drivers.json": DriversDocument,
        "questions.json": QuestionsDocument,
        "requirements.json": RequirementsDocument,
        "model_config.json": ModelConfigDocument,
    }
    for filename, model in models.items():
        original = config_snapshot.configs[filename]
        parsed = model.model_validate(original)
        assert parsed.model_dump(by_alias=True, exclude_unset=True) == original


def test_config_read_returns_the_current_document_body(config_snapshot):
    from app.routes.config import _get_config_document

    body = _get_config_document("drivers.json")
    assert body == config_snapshot.configs["drivers.json"]


def test_save_then_read_round_trips_without_a_precondition(bucket, config_snapshot):
    """Single-writer flow: a save with no If-Match succeeds, and a GET (served from the same snapshot) returns the
    newly saved value."""
    from app.routes.config import _get_config_document

    candidate = copy.deepcopy(config_snapshot.configs["drivers.json"])
    candidate["drivers"][0]["description"] = "saved by the single writer"

    committed = config_loader.save_config("drivers.json", candidate)
    assert committed.source == "deployed"
    assert len(bucket.put_calls) == 1

    body = _get_config_document("drivers.json")
    assert body["drivers"][0]["description"] == "saved by the single writer"


def test_missing_config_bucket_fails_closed(monkeypatch):
    class MissingBucket:
        def get_object(self, **kwargs):
            raise ClientError(
                {
                    "Error": {"Code": "NoSuchBucket", "Message": "missing"},
                    "ResponseMetadata": {"HTTPStatusCode": 404},
                },
                "GetObject",
            )

    monkeypatch.setattr(config_loader, "CONFIG_BUCKET", "missing-bucket")
    monkeypatch.setattr(config_loader, "_s3_client", lambda: MissingBucket())
    with pytest.raises(config_loader.ConfigPersistenceError):
        config_loader.get_config_snapshot(force_refresh=True)


def test_an_oversized_configuration_is_rejected_before_persistence(bucket, config_snapshot):
    candidate = copy.deepcopy(config_snapshot.configs["drivers.json"])
    candidate["drivers"][0]["description"] = "x" * config_loader.MAX_CONFIG_BYTES

    with pytest.raises(ConfigValidationError, match="exceeds"):
        config_loader.save_config("drivers.json", candidate)
    assert bucket.put_calls == []


# ── Tier bands validation (factor and requirement editing) ──


_GOOD_BANDS = {
    "Large": {"min": 7, "max": 10},
    "Medium": {"min": 4, "max": 6},
    "Small": {"min": 1, "max": 3},
}


def _factor(tier_bands):
    return {
        "id": "F001",
        "name": "Factor One",
        "type": "technology",
        "assessmentType": "workload_coupling",
        "description": "d",
        "positiveImpactDescription": "p",
        "negativeImpactDescription": "n",
        "tierBands": tier_bands,
    }


def test_factors_document_accepts_valid_tier_bands():
    """A factor with contiguous 1..max tier bands validates."""
    doc = FactorsDocument.model_validate({"factors": [_factor(_GOOD_BANDS)]})
    assert doc.factors[0].tier_bands.Large.max == 10


def test_factor_assessment_type_is_required_and_has_two_values():
    """assessmentType tells the factor stage how to judge the factor; only the two classes are valid."""
    for value in ("cross_provider_balance", "workload_coupling"):
        assert FactorsDocument.model_validate({"factors": [dict(_factor(_GOOD_BANDS), assessmentType=value)]})
    missing = {k: v for k, v in _factor(_GOOD_BANDS).items() if k != "assessmentType"}
    for bad in (missing, dict(_factor(_GOOD_BANDS), assessmentType="balance")):
        with pytest.raises(ValidationError):
            FactorsDocument.model_validate({"factors": [bad]})


def test_shipped_factors_are_classified():
    """Multicloud Maturity (F003), Multicloud Skills (F004) and Controls Maturity (F008) are cross-provider
    balance; the other shipped factors are workload coupling."""
    import json
    from pathlib import Path

    data = json.loads((Path(__file__).resolve().parents[2] / "data" / "factors.json").read_text())
    got = {f["id"]: f["assessmentType"] for f in data["factors"]}
    assert {k for k, v in got.items() if v == "cross_provider_balance"} == {"F003", "F004", "F008"}
    assert all(v == "workload_coupling" for k, v in got.items() if k not in ("F003", "F004", "F008"))


def test_factors_document_rejects_non_contiguous_bands():
    """Bands with a gap (Medium.min != Small.max + 1) are rejected."""
    bad = {
        "Large": {"min": 8, "max": 10},
        "Medium": {"min": 5, "max": 7},  # gap: Small.max is 3, Medium.min should be 4
        "Small": {"min": 1, "max": 3},
    }
    with pytest.raises(ValidationError):
        FactorsDocument.model_validate({"factors": [_factor(bad)]})


def test_factors_document_rejects_small_not_starting_at_one():
    bad = {
        "Large": {"min": 8, "max": 10},
        "Medium": {"min": 5, "max": 7},
        "Small": {"min": 2, "max": 4},  # Small.min must be 1
    }
    with pytest.raises(ValidationError):
        FactorsDocument.model_validate({"factors": [_factor(bad)]})


def test_requirement_tier_bands_large_max_must_equal_difficulty():
    """A requirement's Large.max must equal its difficultyLevel."""
    req = {
        "id": "REQ001",
        "text": "t",
        "category": "c",
        "affectedDrivers": ["DRV001"],
        "difficultyLevel": 9,
        "justification": "j",
        "examples": [],
        "verificationMethod": "v",
        "activationCriteria": "a",
        "tierBands": {  # Large.max 10 != difficultyLevel 9 -> invalid
            "Large": {"min": 7, "max": 10},
            "Medium": {"min": 4, "max": 6},
            "Small": {"min": 1, "max": 3},
        },
    }
    with pytest.raises(ValidationError):
        RequirementsDocument.model_validate({"requirements": [req]})


def test_synergy_save_is_stored_as_an_override_and_read_back(bucket, monkeypatch, config_snapshot):
    """A synergy saved on the Configure Model page is stored as an override and returned by GET.

    config-overrides.json is the only S3 key written.
    """
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    document = copy.deepcopy(config_snapshot.configs["synergies.json"])
    document["synergies"][0]["bonus"] = 21.5

    client = TestClient(main.app)
    saved = client.put("/api/v1/config/synergies", json=document)
    read_back = client.get("/api/v1/config/synergies")

    assert saved.status_code == 200, saved.text
    assert [call["Key"] for call in bucket.put_calls] == [config_loader.OVERRIDES_KEY]
    assert [(o["document"], o["value"]) for o in bucket.overrides()] == [("synergies.json", 21.5)]
    assert read_back.json()["data"]["synergies"][0]["bonus"] == 21.5


def test_invalid_synergy_save_is_rejected(bucket, monkeypatch, config_snapshot):
    """A synergy naming an unknown factor fails the configuration's cross-reference validation (422)."""
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    document = copy.deepcopy(config_snapshot.configs["synergies.json"])
    document["synergies"][0]["conditions"][0]["factorId"] = "F999"

    response = TestClient(main.app).put("/api/v1/config/synergies", json=document)

    assert response.status_code == 422
    assert bucket.put_calls == []


def test_prune_route_lists_what_it_removed(bucket, monkeypatch):
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    orphan = {"document": "drivers.json", "path": ["gone"], "op": "remove", "base": 1}
    bucket.objects[config_loader.OVERRIDES_KEY] = json.dumps({"schema_version": 1, "overrides": [orphan]}).encode()
    bucket.etags[config_loader.OVERRIDES_KEY] = "etag-x"

    response = TestClient(main.app).post("/api/v1/config/overrides/prune")

    assert response.status_code == 200, response.text
    assert response.json()["data"] == {"removed": [orphan]}
    assert bucket.overrides() == []


def test_prune_route_is_503_without_a_bucket(monkeypatch):
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    assert TestClient(main.app).post("/api/v1/config/overrides/prune").status_code == 503


def test_prune_route_needs_write_access(monkeypatch):
    from fastapi.testclient import TestClient

    from app.routes import config as config_routes

    def refuse(_request):
        raise HTTPException(status_code=403, detail="Model administrator access required")

    monkeypatch.setattr(config_routes, "require_config_write_access", refuse)
    assert TestClient(main.app).post("/api/v1/config/overrides/prune").status_code == 403


def test_providers_cannot_be_saved_through_the_api(monkeypatch):
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    response = TestClient(main.app).put("/api/v1/config/providers", json={"providers": []})
    assert response.status_code == 405


def test_a_no_answer_cannot_decrease_a_factor(config_snapshot):
    """A No has no size source when it decreases a factor (the analysis would fail with no_magnitude),
    so the configuration refuses it; increase and neutral stay valid."""
    questions = copy.deepcopy(config_snapshot.configs["questions.json"])
    question = questions["workloadContextQuestions"][0]
    factor_id = next(iter(question["affectedFactors"]))
    question["affectedFactors"][factor_id]["no"] = {"impact": "decrease"}
    with pytest.raises(ValidationError, match="a No answer cannot decrease a factor"):
        QuestionsDocument.model_validate(questions)
    for allowed in ("increase", "neutral"):
        question["affectedFactors"][factor_id]["no"] = {"impact": allowed}
        QuestionsDocument.model_validate(questions)


def test_decision_point_group_is_the_list_a_question_sits_in(config_snapshot):
    """A decision question's group is the decisionPointQuestions list it sits in; a workload question has none."""
    from app.questions import flatten_questions

    questions = config_snapshot.configs["questions.json"]
    flat = {q["id"]: q for q in flatten_questions(questions)}
    for group, items in questions["decisionPointQuestions"].items():
        assert all(flat[q["id"]]["group"] == group for q in items)
    assert all("group" not in q for q in questions["workloadContextQuestions"])


def test_config_provenance_returns_the_live_fingerprint_and_follows_a_save(bucket, monkeypatch, config_snapshot):
    """GET /api/v1/config/provenance returns the live configuration's hash, read fresh: it equals the deployed
    files' hash before a save and changes after one (the frontend compares it with the result's
    config_provenance.hash)."""
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    client = TestClient(main.app)

    before = client.get("/api/v1/config/provenance")
    assert before.status_code == 200, before.text
    assert before.json()["data"]["hash"] == config_snapshot.config_hash

    document = copy.deepcopy(config_snapshot.configs["synergies.json"])
    document["synergies"][0]["bonus"] = 21.5
    assert client.put("/api/v1/config/synergies", json=document).status_code == 200
    after = client.get("/api/v1/config/provenance").json()["data"]["hash"]
    assert after != config_snapshot.config_hash


def test_config_provenance_is_503_when_the_configuration_cannot_load(monkeypatch):
    from fastapi.testclient import TestClient

    from app.routes import config as config_routes

    def broken(**_kwargs):
        raise config_loader.ConfigPersistenceError("unavailable")

    monkeypatch.setattr(config_routes, "get_config_snapshot", broken)
    response = TestClient(main.app).get("/api/v1/config/provenance")
    assert response.status_code == 503


def test_reset_removes_every_saved_change(bucket, monkeypatch, config_snapshot):
    """DELETE /api/v1/config/overrides writes an empty list of saved changes and returns how many it removed; the
    configuration is the deployed files again."""
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    drivers = copy.deepcopy(config_snapshot.configs["drivers.json"])
    drivers["drivers"][0]["description"] = "changed"
    drivers["drivers"][1]["description"] = "changed too"
    config_loader.save_config("drivers.json", drivers)

    response = TestClient(main.app).delete("/api/v1/config/overrides")

    assert response.status_code == 200, response.text
    assert response.json()["data"] == {"removed": 2}
    assert bucket.overrides() == []
    snapshot = config_loader.get_config_snapshot(force_refresh=True)
    assert snapshot.config_hash == config_snapshot.config_hash
    assert snapshot.overrides == 0


def test_reset_route_is_503_without_a_bucket(monkeypatch):
    from fastapi.testclient import TestClient

    monkeypatch.delenv("AUTH_ENABLED", raising=False)
    assert TestClient(main.app).delete("/api/v1/config/overrides").status_code == 503


def test_reset_route_needs_write_access(monkeypatch):
    from fastapi.testclient import TestClient

    from app.routes import config as config_routes

    def refuse(_request):
        raise HTTPException(status_code=403, detail="Model administrator access required")

    monkeypatch.setattr(config_routes, "require_config_write_access", refuse)
    assert TestClient(main.app).delete("/api/v1/config/overrides").status_code == 403


# ── A cached read checks the overrides version (several processes share one bucket) ──


def _another_process_saves(bucket, config_snapshot, description):
    """Write overrides to the bucket as another process's save would, without touching this process's cache."""
    candidate = copy.deepcopy(config_snapshot.configs)
    candidate["drivers.json"]["drivers"][0]["description"] = description
    overrides = config_overrides.diff(
        {name: json.loads(bucket.objects[config_loader.BASE_PREFIX + name]) for name in config_loader.CONFIG_FILES},
        candidate,
    )
    bucket.put_object(
        Bucket="test-bucket",
        Key=config_loader.OVERRIDES_KEY,
        Body=json.dumps({"schema_version": config_loader.OVERRIDES_SCHEMA_VERSION, "overrides": overrides}).encode(),
    )


def _description():
    return config_loader.get_config_snapshot().configs["drivers.json"]["drivers"][0]["description"]


def test_a_cached_read_sees_a_save_made_by_another_process(bucket, config_snapshot):
    base = _description()
    _another_process_saves(bucket, config_snapshot, "saved elsewhere")
    assert _description() == "saved elsewhere"
    assert base != "saved elsewhere"


def test_a_cached_read_with_an_unchanged_overrides_object_makes_one_head_call_and_no_full_read(bucket):
    config_loader.get_config_snapshot()
    gets, heads = len(bucket.get_calls), len(bucket.head_calls)

    config_loader.get_config_snapshot()

    assert len(bucket.get_calls) == gets
    assert [call["Key"] for call in bucket.head_calls[heads:]] == [config_loader.OVERRIDES_KEY]


def test_a_cached_read_sees_the_overrides_object_appear_and_go(bucket, config_snapshot):
    base = _description()
    _another_process_saves(bucket, config_snapshot, "first save elsewhere")
    assert _description() == "first save elsewhere"
    del bucket.objects[config_loader.OVERRIDES_KEY]
    assert _description() == base


def test_this_process_save_needs_no_full_read_afterwards(bucket, config_snapshot):
    candidate = copy.deepcopy(config_snapshot.configs["drivers.json"])
    candidate["drivers"][0]["description"] = "saved here"
    config_loader.save_config("drivers.json", candidate)
    gets = len(bucket.get_calls)

    assert _description() == "saved here"
    assert len(bucket.get_calls) == gets


def test_a_failed_version_check_serves_the_cache_and_logs_it(bucket, config_snapshot, monkeypatch, caplog):
    base = _description()
    _another_process_saves(bucket, config_snapshot, "saved elsewhere")

    def refuse(**kwargs):
        raise ClientError(
            {"Error": {"Code": "SlowDown", "Message": "busy"}, "ResponseMetadata": {"HTTPStatusCode": 503}},
            "HeadObject",
        )

    monkeypatch.setattr(bucket, "head_object", refuse)
    with caplog.at_level("WARNING"):
        assert _description() == base
    assert "config_cache_check_failed" in caplog.text
    assert config_loader.get_config_snapshot(force_refresh=True).configs["drivers.json"]["drivers"][0][
        "description"
    ] == ("saved elsewhere")


def test_without_a_bucket_a_cached_read_makes_no_s3_call(monkeypatch):
    def no_s3():
        raise AssertionError("no S3 client without a configuration bucket")

    monkeypatch.setattr(config_loader, "CONFIG_BUCKET", "")
    config_loader.get_config_snapshot()
    monkeypatch.setattr(config_loader, "_s3_client", no_s3)
    config_loader.get_config_snapshot()
