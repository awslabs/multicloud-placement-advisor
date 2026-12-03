"""Load, validate, cache and save the model configuration.

The configuration is the seven JSON documents in ``CONFIG_FILES``, read together and validated together by
``config_validation.validate_config_bundle``. It has two layers:

- the **base**: the deployed ``data/*.json`` files. With ``CONFIG_BUCKET`` set, each deploy uploads them to the
  configuration bucket under ``BASE_PREFIX`` and they are read from there; without it (a local run) they are read
  from the ``data/`` folder on disk;
- the **overrides**: the administrators' changes (``config_overrides``), stored in the configuration bucket as
  ``OVERRIDES_KEY``. A deploy never writes it. Without a bucket there are none.

Entry points:

- ``get_config_snapshot``: the base with the overrides applied, as a ``ConfigSnapshot``. It is cached per process;
  a cached read first checks the overrides object's ETag (one ``HeadObject``) and reads everything again when it has
  changed, so a save made by another process is seen. ``force_refresh`` always reads again. An override that no
  longer applies is left out and logged.
- ``save_config``: replaces one document and stores the difference from the base as the overrides. It is the only
  writer of ``OVERRIDES_KEY``.
- ``prune_overrides``: removes the overrides that no longer apply and returns them.
- ``reset_overrides``: removes every override, so the configuration is the deployed files again.
- ``read_providers``: ``providers.json``, read from the same place as the base on every call; it has no overrides.
"""

from __future__ import annotations

import copy
import hashlib
import json
import logging
import threading
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import boto3
import botocore.config
from botocore.exceptions import ClientError

from app import config_overrides
from app.config_validation import ConfigValidationError, ProvidersDocument, validate_config_bundle
from app.settings import get_settings

logger = logging.getLogger(__name__)

_PACKAGED_DATA_DIR = Path(__file__).parent.parent / "data"
_REPOSITORY_DATA_DIR = Path(__file__).parents[3] / "data"
DATA_DIR = _PACKAGED_DATA_DIR if _PACKAGED_DATA_DIR.exists() else _REPOSITORY_DATA_DIR
CONFIG_BUCKET = get_settings().CONFIG_BUCKET or ""
BASE_PREFIX = "base/"  # the deployed configuration files: base/drivers.json, ..., base/providers.json
OVERRIDES_KEY = "config-overrides.json"
PROVIDERS_FILE = "providers.json"
OVERRIDES_SCHEMA_VERSION = 1
MAX_CONFIG_BYTES = 150_000  # the merged configuration, as compact JSON
MAX_OVERRIDES_BYTES = 1_000_000
CONFIG_FILES = [
    "drivers.json",
    "factors.json",
    "questions.json",
    "requirements.json",
    "model_config.json",
    "synergies.json",
    "explanations.json",
]
# Every file a deploy uploads under BASE_PREFIX (scripts/deploy.py CONFIG_UPLOAD_FILES is the same list).
BASE_FILES = [*CONFIG_FILES, PROVIDERS_FILE]

_snapshot_cache: ConfigSnapshot | None = None
_lock = threading.RLock()


@dataclass(frozen=True)
class ConfigSnapshot:
    """One validated version of the full configuration: the base with the overrides that apply.

    Frozen, but ``configs`` is a plain dict, so callers must not mutate it; ``get_config_snapshot`` hands out
    deep copies. ``source`` is ``deployed`` (the base in the bucket) or ``repository`` (``data/`` on disk);
    ``overrides`` is how many administrator changes it includes. ``generation`` is the overrides object's ETag
    (``base:<hash>`` when there are none). ``overrides_etag`` is that ETag as S3 returns it (None when there is no
    overrides object, or no bucket): a cached read compares it with the object's current ETag.
    """

    configs: Mapping[str, Any]
    config_hash: str
    source: str
    generation: str
    overrides: int = 0
    orphaned: int = 0
    overrides_etag: str | None = None

    @property
    def provenance(self) -> dict[str, Any]:
        """Return the identifying details of this configuration (source, SHA-256 hash, files, changes applied)."""
        return {
            "schema_version": OVERRIDES_SCHEMA_VERSION,
            "generation": self.generation,
            "hash": self.config_hash,
            "algorithm": "sha256",
            "source": self.source,
            "overrides": self.overrides,
            "files": list(CONFIG_FILES),
        }


class ConfigPersistenceError(RuntimeError):
    """Raised when the configuration cannot be read from or written to the configuration bucket."""


# ── Storage ─────────────────────────────────────────────────────────────────


def _s3_client():
    """Return an S3 client with adaptive retries (up to 3 attempts)."""
    return boto3.client(
        "s3",
        config=botocore.config.Config(retries={"max_attempts": 3, "mode": "adaptive"}),
    )


def _read_from_disk(filename: str) -> Any:
    """Return one configuration file from the ``data/`` folder (a local run)."""
    with open(DATA_DIR / filename, encoding="utf-8") as stream:
        return json.load(stream)


def _get_object(key: str) -> tuple[bytes, str | None] | None:
    """Return (body, ETag) of one object in the configuration bucket, or None when it does not exist.

    Raises:
        ConfigPersistenceError: any other read failure (no fallback).
    """
    try:
        response = _s3_client().get_object(Bucket=CONFIG_BUCKET, Key=key)
        return response["Body"].read(), response.get("ETag")
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "unknown")
        if code in {"NoSuchKey", "404"}:
            return None
        logger.error("config_s3_read_failed key=%s code=%s", key, code)
        raise ConfigPersistenceError(f"unable to read {key} from the configuration bucket") from exc
    except Exception as exc:
        logger.error("config_s3_read_failed key=%s", key)
        raise ConfigPersistenceError(f"unable to read {key} from the configuration bucket") from exc


def _head_etag(key: str) -> str | None:
    """Return the ETag of one object in the configuration bucket, or None when it does not exist (one HeadObject).

    Raises:
        ConfigPersistenceError: any other failure.
    """
    try:
        return _s3_client().head_object(Bucket=CONFIG_BUCKET, Key=key).get("ETag")
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "unknown")
        if code in {"NoSuchKey", "404", "NotFound"}:
            return None
        raise ConfigPersistenceError(f"unable to check {key} in the configuration bucket ({code})") from exc
    except Exception as exc:
        raise ConfigPersistenceError(f"unable to check {key} in the configuration bucket") from exc


def _parse(body: bytes, name: str) -> Any:
    """Return the JSON in ``body``; raise ConfigValidationError naming ``name`` when it is not valid JSON."""
    try:
        return json.loads(body)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ConfigValidationError(f"{name} is not valid JSON") from exc


def _read_base_file(filename: str) -> Any:
    """Return one deployed configuration file: from the bucket under BASE_PREFIX, or ``data/`` without a bucket.

    Raises:
        ConfigPersistenceError: the file is missing from the bucket (the deploy uploads every base file).
    """
    if not CONFIG_BUCKET:
        return _read_from_disk(filename)
    found = _get_object(BASE_PREFIX + filename)
    if found is None:
        logger.error("config_base_missing file=%s", filename)
        raise ConfigPersistenceError(f"{BASE_PREFIX}{filename} is missing from the configuration bucket")
    return _parse(found[0], filename)


def _read_overrides() -> tuple[list[dict[str, Any]], str | None]:
    """Return the stored overrides and their object's ETag; none without a bucket or before the first save.

    Raises:
        ConfigValidationError: the object is not a valid overrides file (no fallback).
    """
    if not CONFIG_BUCKET:
        return [], None
    found = _get_object(OVERRIDES_KEY)
    if found is None:
        return [], None
    body, etag = found
    if len(body) > MAX_OVERRIDES_BYTES:
        raise ConfigValidationError(f"{OVERRIDES_KEY} is too large")
    payload = _parse(body, OVERRIDES_KEY)
    if (
        not isinstance(payload, dict)
        or payload.get("schema_version") != OVERRIDES_SCHEMA_VERSION
        or not isinstance(payload.get("overrides"), list)
    ):
        raise ConfigValidationError(f"{OVERRIDES_KEY} is not a valid overrides file")
    return payload["overrides"], etag


def _write_overrides(overrides: list[Mapping[str, Any]]) -> str | None:
    """Store the overrides in the configuration bucket; return the new object's ETag."""
    body = json.dumps(
        {"schema_version": OVERRIDES_SCHEMA_VERSION, "overrides": list(overrides)},
        indent=1,
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    if len(body) > MAX_OVERRIDES_BYTES:
        raise ConfigValidationError(f"{OVERRIDES_KEY} would exceed {MAX_OVERRIDES_BYTES} bytes")
    try:
        response = _s3_client().put_object(
            Bucket=CONFIG_BUCKET, Key=OVERRIDES_KEY, Body=body, ContentType="application/json"
        )
    except Exception as exc:
        logger.error("config_overrides_write_failed")
        raise ConfigPersistenceError(f"unable to save {OVERRIDES_KEY}") from exc
    return response.get("ETag")


# ── Snapshot ────────────────────────────────────────────────────────────────


def _canonical_json(configs: Mapping[str, Any]) -> bytes:
    """Encode the configs as compact, key-sorted UTF-8 JSON, so the same content always hashes the same."""
    encoded = json.dumps(configs, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode(
        "utf-8"
    )
    if len(encoded) > MAX_CONFIG_BYTES:
        raise ConfigValidationError(f"the configuration exceeds {MAX_CONFIG_BYTES} bytes")
    return encoded


def _snapshot(configs: Mapping[str, Any], etag: str | None, applied: int, orphaned: int) -> ConfigSnapshot:
    """Return the snapshot of ``configs``: a copy, with its SHA-256 hash, its source and its generation (the ETag, else ``base:<hash>``)."""
    copied = copy.deepcopy(dict(configs))
    config_hash = hashlib.sha256(_canonical_json(copied)).hexdigest()
    return ConfigSnapshot(
        configs=copied,
        config_hash=config_hash,
        source="deployed" if CONFIG_BUCKET else "repository",
        generation=etag.strip('"') if isinstance(etag, str) and etag else f"base:{config_hash}",
        overrides=applied,
        orphaned=orphaned,
        overrides_etag=etag or None,
    )


def _read_layers() -> tuple[dict[str, Any], list[dict[str, Any]], str | None]:
    """Return the base configuration, the stored overrides and the overrides' ETag."""
    base = {filename: _read_base_file(filename) for filename in CONFIG_FILES}
    overrides, etag = _read_overrides()
    return base, overrides, etag


def _merge(base: dict[str, Any], overrides: list[dict[str, Any]]):
    """Apply the overrides to the base; log each one that no longer applies. Returns (configs, applied, orphaned)."""
    configs, applied, orphaned = config_overrides.apply(base, overrides, validate_config_bundle)
    for override in orphaned:
        logger.warning(
            "config_override_orphaned document=%s path=%s op=%s",
            override.get("document"),
            json.dumps(override.get("path")),
            override.get("op"),
        )
    return configs, applied, orphaned


def _cache_is_current(snapshot: ConfigSnapshot) -> bool:
    """Return True when the cached snapshot still has the overrides the bucket holds (its ETag is unchanged).

    Only the overrides change while the app runs: the base changes with a deploy. Without a bucket there is nothing to
    compare, so the cache is current. When the check itself fails, the failure is logged and the cache is kept: these
    are display reads, and every analysis, recompute and answer check reads the configuration again in full.
    """
    if not CONFIG_BUCKET:
        return True
    try:
        return _head_etag(OVERRIDES_KEY) == snapshot.overrides_etag
    except ConfigPersistenceError as exc:
        logger.warning("config_cache_check_failed reason=%s", exc)
        return True


def get_config_snapshot(force_refresh: bool = False) -> ConfigSnapshot:
    """Return a deep copy of the current validated configuration: the base with the overrides that apply.

    The first call (or any call with ``force_refresh=True``) reads the base and the overrides and caches the
    result for the process. A later call serves the cache when the overrides object's ETag is unchanged, and
    reads again when it has changed (another process saved, pruned or reset the configuration).

    Raises:
        ConfigValidationError: the base breaks a rule, or the overrides file is invalid.
        ConfigPersistenceError: the configuration bucket cannot be read, or a base file is missing from it.
    """
    global _snapshot_cache
    with _lock:
        if not force_refresh and _snapshot_cache is not None and _cache_is_current(_snapshot_cache):
            return copy.deepcopy(_snapshot_cache)
        base, overrides, etag = _read_layers()
        configs, applied, orphaned = _merge(base, overrides)
        _snapshot_cache = _snapshot(configs, etag, len(applied), len(orphaned))
        return copy.deepcopy(_snapshot_cache)


# ── Saving ──────────────────────────────────────────────────────────────────


def _stamped(
    changes: list[dict[str, Any]], previous: list[Mapping[str, Any]], changed_by: str | None
) -> list[dict[str, Any]]:
    """Return the overrides with ``changed_at`` and ``changed_by``: kept from an identical stored one, else now."""
    now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

    def same(a: Mapping[str, Any], b: Mapping[str, Any]) -> bool:
        return all(a.get(k) == b.get(k) for k in ("document", "path", "op", "value", "after"))

    stamped = []
    for change in changes:
        earlier = next((p for p in previous if same(p, change)), None)
        stamp = (
            {"changed_at": earlier.get("changed_at"), "changed_by": earlier.get("changed_by")}
            if earlier
            else {"changed_at": now, "changed_by": changed_by or ""}
        )
        stamped.append({**change, **stamp})
    return stamped


def save_config(filename: str, data: Any, changed_by: str | None = None) -> ConfigSnapshot | bool:
    """Replace one document and store the configuration's difference from the base as the overrides.

    The candidate configuration (the current one with ``data`` in place of ``filename``) is validated whole. The
    stored overrides become exactly what turns the base into the candidate, so a value set back to its base value
    stops being an override, and an override that no longer applied is dropped.

    Returns:
        The committed snapshot, or ``False`` when no configuration bucket is configured (a local run).

    Raises:
        ConfigValidationError: The filename is not a configuration document, or the candidate is invalid.
        ConfigPersistenceError: The bucket cannot be read or the overrides cannot be written.
    """
    global _snapshot_cache
    if filename not in CONFIG_FILES:
        raise ConfigValidationError(f"unsupported config document: {filename}")
    if not CONFIG_BUCKET:
        logger.warning("config_write_unavailable file=%s", filename)
        return False
    with _lock:
        base, stored, _ = _read_layers()
        current, _, _ = _merge(base, stored)
        candidate = {**current, filename: copy.deepcopy(data)}
        validate_config_bundle(candidate)
        _canonical_json(candidate)
        overrides = _stamped(config_overrides.diff(base, candidate), stored, changed_by)
        etag = _write_overrides(overrides)
        _snapshot_cache = _snapshot(candidate, etag, len(overrides), 0)
        logger.info("config_write_succeeded file=%s overrides=%d", filename, len(overrides))
        return copy.deepcopy(_snapshot_cache)


def prune_overrides() -> list[Mapping[str, Any]] | None:
    """Remove the stored overrides that no longer apply to the base, and return them.

    Returns:
        The removed overrides (empty when every override applies), or None when there is no configuration bucket.

    Raises:
        ConfigValidationError, ConfigPersistenceError: as ``get_config_snapshot``, or when the write fails.
    """
    global _snapshot_cache
    if not CONFIG_BUCKET:
        return None
    with _lock:
        base, stored, etag = _read_layers()
        configs, applied, orphaned = _merge(base, stored)
        if orphaned:
            etag = _write_overrides(applied)
            logger.info("config_overrides_pruned removed=%d kept=%d", len(orphaned), len(applied))
        _snapshot_cache = _snapshot(configs, etag, len(applied), 0)
        return orphaned


def reset_overrides() -> int | None:
    """Remove every saved change, so the configuration is the deployed files again; return how many were removed.

    Writes an empty overrides list rather than deleting the object (the bucket keeps the earlier version, so a
    reset can be undone by restoring it).

    Returns:
        The number of saved changes removed, or None when there is no configuration bucket.

    Raises:
        ConfigValidationError, ConfigPersistenceError: as ``get_config_snapshot``, or when the write fails.
    """
    global _snapshot_cache
    if not CONFIG_BUCKET:
        return None
    with _lock:
        base, stored, _ = _read_layers()
        configs, _, _ = _merge(base, [])
        etag = _write_overrides([])
        _snapshot_cache = _snapshot(configs, etag, 0, 0)
        logger.info("config_overrides_reset removed=%d", len(stored))
        return len(stored)


# ── Providers ───────────────────────────────────────────────────────────────


def read_providers() -> dict[str, Any]:
    """Return providers.json, read from the base on every call and validated (it has no overrides).

    Raises:
        ConfigValidationError: the file breaks a rule.
        ConfigPersistenceError: the bucket cannot be read, or the file is missing from it.
    """
    document = _read_base_file(PROVIDERS_FILE)
    try:
        ProvidersDocument.model_validate(document)
    except ValueError as exc:
        raise ConfigValidationError("invalid providers.json") from exc
    return document


def clear_cache() -> None:
    """Clear the process cache, so the next ``get_config_snapshot`` reads the configuration again (used by tests)."""
    global _snapshot_cache
    with _lock:
        _snapshot_cache = None
