"""Admin changes to the configuration, kept as overrides on the deployed configuration files.

The deployed files (``data/*.json``) are the base. An administrator's saves are stored as overrides: one entry per
changed value, so a deploy can replace the base and every value an administrator did not change follows it.

An override is a dict:

- ``document``: the configuration file it changes, such as ``"drivers.json"``;
- ``path``: where in that file, as a list of segments. A string segment is a key of an object; ``{"id": "X"}``
  is the item with that id in a list of items that all have ids (drivers, factors, questions, requirements,
  synergies). Any other list is one value;
- ``op``: ``"set"`` (the value at ``path``; a key that is not in the base is added), ``"remove"`` (the key or
  item at ``path``) or ``"add"`` (a new item in the id list at ``path``, placed after the item ``after`` names,
  or first when ``after`` is None);
- ``value``: the new value (``set`` and ``add``);
- ``base``: the base value when the change was made (``set`` and ``remove``), so a later base can be compared;
- ``changed_at`` and ``changed_by``: when, and by whom (the caller's principal), it was made.

Entry points: ``diff`` builds the overrides that turn the base into a target configuration; ``apply`` lays them
on the base. An override that no longer applies, because what it changes is gone from the base or because it
makes the configuration break a rule, is left out by ``apply`` and returned as orphaned.
"""

from __future__ import annotations

import copy
from collections.abc import Callable, Mapping
from typing import Any

SET, REMOVE, ADD = "set", "remove", "add"
OVERRIDE_FIELDS = ("document", "path", "op", "value", "after", "base", "changed_at", "changed_by")


class OverrideDoesNotApply(Exception):
    """Raised while applying an override whose path does not exist in the configuration it is applied to."""


# ── Paths ───────────────────────────────────────────────────────────────────


def _is_id_list(value: Any) -> bool:
    """Return True for a non-empty list whose items are all objects with an ``id``."""
    return isinstance(value, list) and bool(value) and all(isinstance(i, dict) and "id" in i for i in value)


def _id_lists(base: Any, target: Any) -> bool:
    """Return True when two lists are compared item by item: both are id lists, or one is and the other empty."""
    if not isinstance(base, list) or not isinstance(target, list):
        return False
    return (_is_id_list(base) or not base) and (_is_id_list(target) or not target) and bool(base or target)


def _child(node: Any, segment: Any) -> Any:
    """Return the child of ``node`` a path segment names; raise OverrideDoesNotApply when there is none."""
    if isinstance(segment, dict):
        if isinstance(node, list):
            for item in node:
                if isinstance(item, dict) and item.get("id") == segment.get("id"):
                    return item
        raise OverrideDoesNotApply(f"no item with id {segment.get('id')!r}")
    if isinstance(node, dict) and segment in node:
        return node[segment]
    raise OverrideDoesNotApply(f"no key {segment!r}")


def _walk(root: Any, path: list[Any]) -> Any:
    """Return the node at ``path`` under ``root``; raise OverrideDoesNotApply when any segment is missing."""
    node = root
    for segment in path:
        node = _child(node, segment)
    return node


def _index_of(items: list[Any], item_id: Any) -> int:
    """Return the position of the item with ``item_id`` in an id list, or -1."""
    return next((i for i, item in enumerate(items) if isinstance(item, dict) and item.get("id") == item_id), -1)


# ── Diff ────────────────────────────────────────────────────────────────────


def _diff_value(base: Any, target: Any, path: list[Any], out: list[dict[str, Any]]) -> None:
    """Append the overrides that turn ``base`` into ``target`` at ``path``."""
    if base == target:
        return
    if isinstance(base, dict) and isinstance(target, dict):
        for key, value in target.items():
            if key in base:
                _diff_value(base[key], value, [*path, key], out)
            else:
                out.append({"path": [*path, key], "op": SET, "value": copy.deepcopy(value), "base": None})
        out.extend(
            {"path": [*path, key], "op": REMOVE, "base": copy.deepcopy(base[key])} for key in base if key not in target
        )
        return
    if _id_lists(base, target):
        _diff_id_list(base, target, path, out)
        return
    out.append({"path": path, "op": SET, "value": copy.deepcopy(target), "base": copy.deepcopy(base)})


def _diff_id_list(base: list[Any], target: list[Any], path: list[Any], out: list[dict[str, Any]]) -> None:
    """Append item-by-item overrides for an id list; a reordering of shared items replaces the whole list."""
    base_ids = [item["id"] for item in base]
    target_ids = [item["id"] for item in target]
    shared = set(base_ids) & set(target_ids)
    if [i for i in target_ids if i in shared] != [i for i in base_ids if i in shared]:
        out.append({"path": path, "op": SET, "value": copy.deepcopy(target), "base": copy.deepcopy(base)})
        return
    by_id = {item["id"]: item for item in base}
    for position, item in enumerate(target):
        if item["id"] in by_id:
            _diff_value(by_id[item["id"]], item, [*path, {"id": item["id"]}], out)
        else:
            after = target_ids[position - 1] if position else None
            out.append({"path": path, "op": ADD, "value": copy.deepcopy(item), "after": after})
    out.extend(
        {"path": [*path, {"id": item["id"]}], "op": REMOVE, "base": copy.deepcopy(item)}
        for item in base
        if item["id"] not in set(target_ids)
    )


def diff(base: Mapping[str, Any], target: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Return the overrides that turn the base configuration into ``target``, document by document.

    Args:
        base: the deployed configuration, {filename: document}.
        target: the configuration wanted, with the same filenames.

    Returns:
        The overrides, without ``changed_at`` or ``changed_by`` (the caller stamps them).
    """
    out: list[dict[str, Any]] = []
    for document in target:
        changes: list[dict[str, Any]] = []
        _diff_value(base.get(document), target[document], [], changes)
        out.extend({"document": document, **change} for change in changes)
    return out


# ── Apply ───────────────────────────────────────────────────────────────────


def _apply_add(document: Any, override: Mapping[str, Any]) -> None:
    """Insert (or replace) the item of an ``add`` override in the id list at its path.

    The item goes after the one ``after`` names; first when ``after`` is None; last when that item is gone.
    """
    items = _walk(document, list(override["path"]))
    if not isinstance(items, list):
        raise OverrideDoesNotApply("not a list")
    item = copy.deepcopy(override["value"])
    existing = _index_of(items, item.get("id"))
    if existing >= 0:
        items[existing] = item
        return
    after = override.get("after")
    if after is None:
        items.insert(0, item)
        return
    position = _index_of(items, after)
    items.insert(position + 1 if position >= 0 else len(items), item)


def _apply_one(configs: dict[str, Any], override: Mapping[str, Any]) -> None:
    """Apply one override to ``configs`` in place; raise OverrideDoesNotApply when its path is gone."""
    document, path, op = override["document"], list(override["path"]), override["op"]
    if document not in configs:
        raise OverrideDoesNotApply(f"no document {document!r}")
    if op == ADD:
        _apply_add(configs[document], override)
        return
    if not path:
        if op != SET:
            raise OverrideDoesNotApply("a whole document cannot be removed")
        configs[document] = copy.deepcopy(override["value"])
        return
    parent = _walk(configs[document], path[:-1])
    last = path[-1]
    if isinstance(last, dict):
        position = _index_of(parent, last.get("id")) if isinstance(parent, list) else -1
        if position < 0:
            raise OverrideDoesNotApply(f"no item with id {last.get('id')!r}")
        if op == REMOVE:
            del parent[position]
        else:
            parent[position] = copy.deepcopy(override["value"])
        return
    if not isinstance(parent, dict):
        raise OverrideDoesNotApply("not an object")
    if op == REMOVE:
        if last not in parent:
            raise OverrideDoesNotApply(f"no key {last!r}")
        del parent[last]
    else:
        parent[last] = copy.deepcopy(override["value"])


def _valid(configs: Mapping[str, Any], validate: Callable[[Mapping[str, Any]], None]) -> bool:
    """Return True when ``configs`` passes ``validate``."""
    try:
        validate(configs)
    except Exception:  # noqa: BLE001 - any rule broken makes the configuration invalid
        return False
    return True


def _apply_all(base: Mapping[str, Any], overrides: list[Mapping[str, Any]]):
    """Apply each override whose path exists; return (configs, applied, missing), with no validation."""
    configs = copy.deepcopy(dict(base))
    applied: list[Mapping[str, Any]] = []
    missing: list[Mapping[str, Any]] = []
    for override in overrides:
        trial = copy.deepcopy(configs)
        try:
            _apply_one(trial, override)
        except (OverrideDoesNotApply, KeyError, TypeError):
            missing.append(override)
            continue
        configs = trial
        applied.append(override)
    return configs, applied, missing


def _leave_one_out(base, overrides, validate):
    """Return (configs, kept, dropped) for the first single override whose removal leaves a valid result, or None."""
    for index, override in enumerate(overrides):
        rest = overrides[:index] + overrides[index + 1 :]
        configs, kept, missing = _apply_all(base, rest)
        if _valid(configs, validate):
            return configs, kept, [override, *missing]
    return None


def _one_at_a_time(base, overrides, validate):
    """Apply the overrides one at a time, keeping each that leaves the configuration valid, until none more apply."""
    configs = copy.deepcopy(dict(base))
    applied: list[Mapping[str, Any]] = []
    pending = list(overrides)
    progress = True
    while pending and progress:
        progress = False
        for override in list(pending):
            trial, kept, _ = _apply_all(configs, [override])
            if kept and _valid(trial, validate):
                configs = trial
                applied.append(override)
                pending.remove(override)
                progress = True
    return configs, [o for o in overrides if any(o is a for a in applied)], pending


def apply(
    base: Mapping[str, Any],
    overrides: list[Mapping[str, Any]],
    validate: Callable[[Mapping[str, Any]], None],
) -> tuple[dict[str, Any], list[Mapping[str, Any]], list[Mapping[str, Any]]]:
    """Lay the overrides on the base configuration; leave out the ones that no longer apply.

    The base must be valid (``validate`` raises otherwise). The overrides whose path is gone from the base are left
    out first. When the rest give a valid configuration, that is the result. Otherwise the first single override
    whose removal gives a valid result is left out too, so changes that are only valid together (two weights that
    must sum to a total) stay together. When no single removal is enough, the overrides are applied one at a time,
    each kept only when the configuration stays valid, repeated until no more apply.

    Args:
        base: the deployed configuration, {filename: document}.
        overrides: the stored overrides, in order.
        validate: raises when a configuration breaks a rule (``config_validation.validate_config_bundle``).

    Returns:
        ``(configs, applied, orphaned)``: the merged configuration, the overrides it includes and the ones left out.
    """
    validate(base)
    configs, applied, missing = _apply_all(base, list(overrides))
    if _valid(configs, validate):
        return configs, applied, missing
    found = _leave_one_out(base, applied, validate)
    if found is not None:
        configs, kept, dropped = found
        return configs, kept, [*missing, *dropped]
    configs, kept, dropped = _one_at_a_time(base, applied, validate)
    return configs, kept, [*missing, *dropped]
