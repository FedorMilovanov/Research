#!/usr/bin/env python3
"""Check the non-canonical ``holds`` vocabulary against the mapping proposal.

``data/repository-holds-inventory-v1.json`` counts what the machine registries
actually say. Non-canonical spellings inside ``holds`` arrays are not canonical
flags of ``data/repository-evidence-policy-v2.json``: some are axis values of
that same policy, some are statuses, some glue two facts into one string, and
some require a record-by-record reading.

``data/hold-value-mapping-proposal-v1.json`` proposes a home for each spelling.
It is a **proposal**, not a rewrite: no registry value is changed here or
anywhere else. This script is the guard rail around it:

* coverage - every non-canonical spelling in the inventory is mapped, and no
  mapping is stale;
* counts - total and per-class occurrence counts equal measured counts;
* vocabulary - every axis proposal names an existing axis and an existing value
  of that axis in policy v2;
* class - every entry is one of ``canonical`` | ``axis`` | ``split`` |
  ``status`` | ``manual``;
* manual coverage - every measured occurrence of a ``manual`` spelling has one
  record-keyed resolution, with no invented or stale resolution;
* rendering - ``--render`` prints the table used in the register, so the human
  document cannot drift from the machine file.

Usage::

    python3 scripts/check_hold_vocabulary.py --check
    python3 scripts/check_hold_vocabulary.py --render
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "repository-holds-inventory-v1.json"
POLICY = ROOT / "data" / "repository-evidence-policy-v2.json"
PROPOSAL = ROOT / "data" / "hold-value-mapping-proposal-v1.json"
REGISTER = ROOT / "docs" / "research" / "HOLDS_REGISTER_2026-11-18.md"
CLASS_BEGIN, CLASS_END = "<!-- hold-classes:begin -->", "<!-- hold-classes:end -->"
VALUES_BEGIN, VALUES_END = "<!-- hold-values:begin -->", "<!-- hold-values:end -->"

# The register used to carry these two tables retyped by hand. They were the tool's own
# output, copied - which is the defect this whole file guards against, one level up.
CLASS_DESCRIPTIONS = {
    "canonical": "по смыслу это канонический HOLD, записанный своим именем",
    "axis": "это значение оси policy v2 (`accessState` / `rightsState` / `publicationState` / `locatorState`), а не HOLD",
    "split": "в одной строке склеены две вещи (флаг + статус, два флага)",
    "status": "статус записи, а не удержание: `OPEN`, `RESOLVED-BY-TEXT`, `RESEARCH / NOT PRODUCT`",
    "manual": "из одной строки не выводится (`HOLD`, `FORBIDDEN`); каждое употребление требует чтения записи",
}

CLASSES = ("canonical", "axis", "split", "status", "manual")
AXES = ("accessStates", "locatorStates", "rightsStates", "publicationStates")


class VocabularyError(Exception):
    pass


def canonical_flags(policy: dict) -> set[str]:
    return set(policy.get("holds", []))


def axis_values(policy: dict) -> dict[str, str]:
    """axisName -> singular key ("accessState"), plus name -> allowed values."""
    out: dict[str, str] = {}
    for axis in AXES:
        if axis in policy:
            out[axis] = axis[:-1] if axis.endswith("s") else axis
    return out


def measured_spellings(inventory: dict, canonical: set[str]) -> dict[str, dict]:
    acc: dict[str, dict] = {}
    for item in inventory.get("jsonHolds", []):
        for value in item.get("values", []):
            if value in canonical:
                continue
            slot = acc.setdefault(value, {"count": 0, "files": set()})
            slot["count"] += 1
            slot["files"].add(item.get("path", ""))
    return acc


def measured_manual_occurrences(inventory: dict, manual_spellings: set[str]) -> set[tuple[str, str, str]]:
    """Return ``(path, JSON pointer, spelling)`` for every manual occurrence."""
    out: set[tuple[str, str, str]] = set()
    for item in inventory.get("jsonHolds", []):
        path = str(item.get("path", ""))
        pointer = str(item.get("pointer", ""))
        for value in item.get("values", []):
            if value in manual_spellings:
                out.add((path, pointer, value))
    return out


def check(inventory: dict, policy: dict, proposal: dict) -> list[str]:
    problems: list[str] = []
    canonical = canonical_flags(policy)
    if not canonical:
        problems.append("policy has no canonical holds list")
    measured = measured_spellings(inventory, canonical)

    proposed = proposal.get("values", [])
    proposed_by_value = {v["value"]: v for v in proposed}
    if len(proposed_by_value) != len(proposed):
        problems.append("duplicate spellings in proposal")

    for spelling in sorted(set(measured) - set(proposed_by_value)):
        problems.append(f"unmapped spelling in inventory: {spelling!r} ({measured[spelling]['count']} values)")
    for spelling in sorted(set(proposed_by_value) - set(measured)):
        problems.append(f"stale mapping (spelling no longer in inventory): {spelling!r}")

    axis_singular = axis_values(policy)
    for entry in proposed:
        spelling = entry.get("value")
        cls = entry.get("class")
        if cls not in CLASSES:
            problems.append(f"{spelling!r}: unknown class {cls!r}")
            continue
        if not str(entry.get("justification", "")).strip():
            problems.append(f"{spelling!r}: missing justification")
        if spelling in measured and entry.get("count") != measured[spelling]["count"]:
            problems.append(f"{spelling!r}: count {entry.get('count')} != measured {measured[spelling]['count']}")
        if spelling in measured and sorted(entry.get("files", [])) != sorted(measured[spelling]["files"]):
            problems.append(f"{spelling!r}: file list drifted from inventory")
        target = str(entry.get("proposedRepresentation", ""))
        for axis, singular in axis_singular.items():
            for token in re.findall(rf"{singular}=([A-Z_]+)", target):
                if token not in policy.get(axis, []):
                    problems.append(f"{spelling!r}: {singular}={token} is not a value of {axis}")
        if cls == "canonical":
            named = re.findall(r"\b[A-Z]+_HOLD\b", target)
            if not named:
                problems.append(f"{spelling!r}: canonical class without a canonical flag")
            for flag in named:
                if flag not in canonical:
                    problems.append(f"{spelling!r}: {flag} is not a canonical flag")

    manual_spellings = {str(v.get("value", "")) for v in proposed if v.get("class") == "manual"}
    measured_manual = measured_manual_occurrences(inventory, manual_spellings)
    resolutions = proposal.get("manualResolutions", [])
    resolution_keys = [
        (str(v.get("path", "")), str(v.get("pointer", "")), str(v.get("value", "")))
        for v in resolutions
    ]
    if len(resolution_keys) != len(set(resolution_keys)):
        problems.append("duplicate record keys in manualResolutions")
    for key in sorted(measured_manual - set(resolution_keys)):
        problems.append(f"manual occurrence has no record resolution: {key!r}")
    for key in sorted(set(resolution_keys) - measured_manual):
        problems.append(f"stale manual resolution (occurrence not measured): {key!r}")
    for resolution, key in zip(resolutions, resolution_keys):
        if resolution.get("classification") not in {"canonical", "axis", "split", "status"}:
            problems.append(f"manual resolution {key!r}: invalid classification")
        for field in ("proposedRepresentation", "sourceLocator", "justification"):
            if not str(resolution.get(field, "")).strip():
                problems.append(f"manual resolution {key!r}: missing {field}")

    review = proposal.get("counts", {}).get("manualReview")
    if measured_manual or resolutions or review is not None:
        if not isinstance(review, dict):
            problems.append("counts.manualReview is required when manual occurrences exist")
        else:
            resolved = len(set(resolution_keys) & measured_manual)
            if review.get("occurrences") != len(measured_manual):
                problems.append("counts.manualReview.occurrences does not match the inventory")
            if review.get("resolvedByRecordContext") != resolved:
                problems.append("counts.manualReview.resolvedByRecordContext does not match resolutions")
            if review.get("unresolved") != len(measured_manual - set(resolution_keys)):
                problems.append("counts.manualReview.unresolved does not match resolutions")

    if proposal.get("status") != "PROPOSAL_ONLY":
        problems.append("proposal must stay PROPOSAL_ONLY: nothing here rewrites registries")
    counts = proposal.get("counts", {})
    if type(counts.get("spellings")) is not int or counts.get("spellings") != len(measured):
        problems.append("counts.spellings does not match the inventory")

    # These are occurrence totals, not counts of distinct spelling rows.
    measured_values = sum(slot["count"] for slot in measured.values())
    if type(counts.get("values")) is not int or counts.get("values") != measured_values:
        problems.append("counts.values does not match the inventory")

    actual_by_class = {cls: 0 for cls in CLASSES}
    for spelling, entry in proposed_by_value.items():
        cls = entry.get("class")
        if cls in actual_by_class:
            actual_by_class[cls] += measured.get(spelling, {}).get("count", 0)
    reported_by_class = counts.get("byClass")
    if not isinstance(reported_by_class, dict):
        problems.append("counts.byClass is required and must be an object")
    else:
        if set(reported_by_class) != set(CLASSES):
            problems.append("counts.byClass must contain exactly the five proposal classes")
        for cls in CLASSES:
            value = reported_by_class.get(cls)
            if type(value) is not int or value != actual_by_class[cls]:
                problems.append(f"counts.byClass.{cls} does not match the inventory")
    return problems


def render_classes(proposal: dict) -> str:
    counts = proposal.get("counts", {}).get("byClass", {})
    lines = [CLASS_BEGIN, "| Класс | Значений | Что означает |", "|---|---:|---|"]
    for cls in CLASSES:
        lines.append(f"| `{cls}` | {counts.get(cls, 0)} | {CLASS_DESCRIPTIONS[cls]} |")
    lines.append(CLASS_END)
    return "\n".join(lines)


def render_values(proposal: dict) -> str:
    return "\n".join([VALUES_BEGIN, render(proposal), VALUES_END])


def replace_block(text: str, begin: str, end: str, block: str) -> tuple[str, bool]:
    start, stop = text.find(begin), text.find(end)
    if start == -1 or stop == -1 or stop < start:
        return text, False
    return text[:start] + block + text[stop + len(end):], True


def register_problems(register: Path, proposal: dict) -> list[str]:
    """The register may not retype what this script renders."""
    if not register.is_file():
        return [f"register not found: {register}"]
    text = register.read_text(encoding="utf-8")
    problems: list[str] = []
    for begin, end, block, name in (
        (CLASS_BEGIN, CLASS_END, render_classes(proposal), "hold-classes"),
        (VALUES_BEGIN, VALUES_END, render_values(proposal), "hold-values"),
    ):
        start, stop = text.find(begin), text.find(end)
        if start == -1 or stop == -1 or stop < start:
            problems.append(f"register has no {name} block")
            continue
        if text[start:stop + len(end)] != block:
            problems.append(f"register {name} block drifted from the proposal")
    return problems


def write_register(register: Path, proposal: dict) -> bool:
    text = register.read_text(encoding="utf-8")
    changed = False
    for begin, end, block in (
        (CLASS_BEGIN, CLASS_END, render_classes(proposal)),
        (VALUES_BEGIN, VALUES_END, render_values(proposal)),
    ):
        before = text
        text, found = replace_block(text, begin, end, block)
        changed = changed or (found and text != before)
    register.write_text(text, encoding="utf-8")
    return changed


def render(proposal: dict) -> str:
    lines = [
        "| Написание в `holds` | Значений | Класс | Предлагаемое место |",
        "|---|---:|---|---|",
    ]
    for entry in sorted(proposal.get("values", []), key=lambda v: (-v["count"], v["value"])):
        lines.append(
            f"| `{entry['value']}` | {entry['count']} | {entry['class']} | {entry['proposedRepresentation']} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check / render the non-canonical holds mapping proposal")
    parser.add_argument("--check", action="store_true", help="validate coverage, counts and vocabulary")
    parser.add_argument("--render", action="store_true", help="print the Markdown table")
    parser.add_argument("--write", action="store_true", help="regenerate both register tables")
    parser.add_argument("--register", default=str(REGISTER))
    parser.add_argument("--inventory", default=str(INVENTORY))
    parser.add_argument("--policy", default=str(POLICY))
    parser.add_argument("--proposal", default=str(PROPOSAL))
    args = parser.parse_args(argv)

    try:
        inventory = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
        policy = json.loads(Path(args.policy).read_text(encoding="utf-8"))
        proposal = json.loads(Path(args.proposal).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"hold vocabulary: cannot read inputs: {exc}", file=sys.stderr)
        return 2

    if args.write:
        wrote = write_register(Path(args.register), proposal)
        print(f"hold vocabulary: {'wrote' if wrote else 'nothing to write in'} {args.register}")
    if args.render:
        print(render(proposal))
    problems = check(inventory, policy, proposal)
    if not args.render and not args.write:
        problems += register_problems(Path(args.register), proposal)
    if problems:
        for problem in problems:
            print(f"hold vocabulary: {problem}", file=sys.stderr)
        return 1
    if args.check or not args.render:
        canonical = canonical_flags(policy)
        measured = measured_spellings(inventory, canonical)
        total = sum(v["count"] for v in measured.values())
        review = proposal.get("counts", {}).get("manualReview", {})
        manual = ""
        if review:
            manual = (f"; manual context {review.get('resolvedByRecordContext', 0)}/"
                      f"{review.get('occurrences', 0)} resolved, {review.get('unresolved', 0)} unresolved")
        print(f"hold vocabulary: PASS — {len(measured)} non-canonical spellings / {total} values, "
              f"all mapped{manual}; proposal stays PROPOSAL_ONLY (no registry rewritten)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
