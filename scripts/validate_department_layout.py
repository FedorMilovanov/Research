#!/usr/bin/env python3
"""Fail-closed, read-only validation of the Research department layout.

Every top-level directory in this repository must be declared in
`data/research-departments-registry-v1.json` with a kind, a status, a purpose and a
source for that purpose. The map `DEPARTMENTS.md` is generated from the registry, never
hand-written, and `--check` refuses a map that no longer matches it.

Why this exists: departments appeared one PR at a time, each with its own authority act,
so "where does this subject live" was answered by memory. This gate answers it from one
file, and refuses an undeclared directory instead of quietly growing a second lane for a
subject that already has one.

Overlaps are declared debt, not approvals: the registry names each same-subject group it
knows about, and the count cannot grow without a new entry. Resolving them is an owner
decision, not a validator's call.

Read-only: `--check` (the default) writes nothing. `--write` regenerates the map.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data/research-departments-registry-v1.json"
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def purpose_source_exists(value: str) -> bool:
    rel = Path(value)
    if rel.is_absolute() or ".." in rel.parts:
        return False
    return (ROOT / rel).exists()


def top_level_directories() -> list[str]:
    return sorted(
        entry.name
        for entry in ROOT.iterdir()
        if entry.is_dir() and entry.name != ".git"
    )


def render(registry: dict, declared: dict[str, dict], overlaps: list[dict]) -> str:
    kinds = registry["kindVocabulary"]
    order = {kind: index for index, kind in enumerate(kinds)}
    lines = [
        "# DEPARTMENTS — карта верхнего уровня main",
        "",
        "> Сгенерировано `scripts/validate_department_layout.py --write` из",
        f"> `data/research-departments-registry-v1.json` (срез {registry['asOf']}). Руками не править:",
        "> `--check` сверяет этот файл с реестром и падает на расхождении.",
        "",
        "Правило одно: **каталог верхнего уровня без записи в реестре — ошибка**, а не «ещё один отдел».",
        "Корневые файлы (акты власти, README, AGENTS) живут по своему реестру —",
        "`data/research-authority-registry-v1.json`.",
        "",
        f"Каталогов объявлено: **{len(declared)}**. Видов: "
        + ", ".join(f"`{kind}` — {sum(1 for d in declared.values() if d['kind'] == kind)}" for kind in kinds)
        + ".",
        "",
        "## Отделы и слои",
        "",
        "| Каталог | Вид | Состояние | Назначение | Источник назначения |",
        "|---|---|---|---|---|",
    ]
    for item in sorted(declared.values(), key=lambda d: (order.get(d["kind"], 99), d["path"])):
        lines.append(
            f"| `{item['path']}` | {item['kind']} | {item['status']} | "
            f"{item['purpose']} | `{item['purposeSource']}` |"
        )
    lines += [
        "",
        f"## Объявленные перекрытия: {len(overlaps)} (долг, а не решение)",
        "",
        "Одна тема в двух-трёх каталогах — это не «дубль файлов», а расходящиеся написания одного",
        "предмета. Число групп зафиксировано в реестре (`overlapsAcknowledged`): новая группа",
        "требует новой записи, а не тихого появления. Слияние каталогов — решение владельца.",
        "",
    ]
    for group in overlaps:
        paths = ", ".join(f"`{p}`" for p in group["paths"])
        lines += [
            f"### {group['subject']}",
            "",
            f"- каталоги: {paths}",
            f"- состояние: `{group['status']}`",
            f"- основание: {group['evidence']}",
            f"- следующий шаг: {group['nextStep']}",
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> int:
    write = "--write" in argv[1:]
    unknown = [a for a in argv[1:] if a not in {"--check", "--write"}]
    if unknown:
        print(f"unknown arguments: {unknown}", file=sys.stderr)
        return 2

    try:
        registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Research department layout: FAIL (registry unreadable: {exc})", file=sys.stderr)
        return 1

    if not isinstance(registry, dict):
        print("Research department layout: FAIL (registry must be a JSON object)", file=sys.stderr)
        return 1
    if registry.get("schemaVersion") != 1:
        fail("schemaVersion must be 1")
    if registry.get("registryId") != "RESEARCH-DEPARTMENTS-REGISTRY-V1":
        fail("registryId drift")
    if not isinstance(registry.get("asOf"), str) or len(registry.get("asOf", "")) != 10:
        fail("asOf must be an ISO date string")

    kinds = registry.get("kindVocabulary")
    statuses = registry.get("statusVocabulary")
    if not isinstance(kinds, list) or not kinds:
        fail("kindVocabulary must be a non-empty array")
        kinds = []
    if not isinstance(statuses, list) or not statuses:
        fail("statusVocabulary must be a non-empty array")
        statuses = []

    departments = registry.get("departments")
    if not isinstance(departments, list) or not departments:
        print("Research department layout: FAIL (departments must be a non-empty array)", file=sys.stderr)
        return 1

    declared: dict[str, dict] = {}
    for index, item in enumerate(departments):
        where = f"departments[{index}]"
        if not isinstance(item, dict):
            fail(f"{where} must be an object")
            continue
        path = item.get("path")
        if not isinstance(path, str) or not path:
            fail(f"{where}.path must be a non-empty relative path")
            continue
        if path.startswith("/") or ".." in Path(path).parts:
            fail(f"{where}.path must stay inside the repository: {path}")
            continue
        if path in declared:
            fail(f"duplicate declaration: {path}")
            continue
        declared[path] = item
        if item.get("kind") not in kinds:
            fail(f"{path}: kind must be one of {kinds}")
        if item.get("status") not in statuses:
            fail(f"{path}: status must be one of {statuses}")
        purpose = item.get("purpose")
        if not isinstance(purpose, str) or not purpose.strip():
            fail(f"{path}: purpose must be a non-empty string")
        elif len(purpose) > 220:
            fail(f"{path}: purpose is longer than 220 characters")
        source = item.get("purposeSource")
        if not isinstance(source, str) or not source:
            fail(f"{path}: purposeSource must name the file the purpose comes from")
        elif not purpose_source_exists(source):
            fail(f"{path}: purposeSource does not exist: {source}")
        if not (ROOT / path).is_dir():
            fail(f"declared path is not a directory: {path}")

    actual = top_level_directories()
    undeclared = [d for d in actual if d not in declared]
    missing = [d for d in sorted(declared) if d not in actual]
    for path in undeclared:
        fail(f"top-level directory is not declared in the registry: {path}")
    for path in missing:
        fail(f"declared directory does not exist: {path}")

    overlaps = registry.get("overlaps", [])
    if not isinstance(overlaps, list):
        fail("overlaps must be an array")
        overlaps = []
    acknowledged = registry.get("overlapsAcknowledged")
    if not isinstance(acknowledged, int) or acknowledged < 0:
        fail("overlapsAcknowledged must be a non-negative integer")
    elif acknowledged != len(overlaps):
        fail(
            "overlapsAcknowledged must equal the number of declared overlap groups: "
            f"{acknowledged} != {len(overlaps)}"
        )
    seen_subjects: set[str] = set()
    for index, group in enumerate(overlaps):
        where = f"overlaps[{index}]"
        if not isinstance(group, dict):
            fail(f"{where} must be an object")
            continue
        subject = group.get("subject")
        if not isinstance(subject, str) or not subject.strip():
            fail(f"{where}.subject must be a non-empty string")
        elif subject in seen_subjects:
            fail(f"{where}: duplicate overlap subject: {subject}")
        else:
            seen_subjects.add(subject)
        paths = group.get("paths")
        if not isinstance(paths, list) or len(paths) < 2:
            fail(f"{where}.paths must list at least two declared directories")
            continue
        for path in paths:
            if path not in declared:
                fail(f"{where}.paths names an undeclared directory: {path}")
        for field in ("evidence", "nextStep", "status"):
            value = group.get(field)
            if not isinstance(value, str) or not value.strip():
                fail(f"{where}.{field} must be a non-empty string")

    policy = registry.get("policy")
    expected_flags = (
        "everyTopLevelDirectoryMustBeDeclared",
        "declaredPathMustExist",
        "purposeMustNameItsSource",
        "overlapCountCannotGrowSilently",
        "mapIsGeneratedNotHandWritten",
        "validatorMustBeReadOnly",
    )
    if not isinstance(policy, dict):
        fail("policy must be an object")
    else:
        for flag in expected_flags:
            if policy.get(flag) is not True:
                fail(f"policy.{flag} must be true")

    map_document = registry.get("mapDocument")
    if not isinstance(map_document, str) or not map_document.endswith(".md"):
        fail("mapDocument must name a Markdown file")
        map_document = "DEPARTMENTS.md"
    elif not write and not (ROOT / map_document).is_file():
        fail(f"mapDocument does not exist: {map_document}")

    entrypoint = ROOT / "CURRENT_AUTHORITY.md"
    entrypoint_text = entrypoint.read_text(encoding="utf-8") if entrypoint.is_file() else ""
    if f"({map_document})" not in entrypoint_text:
        fail(f"CURRENT_AUTHORITY.md must link {map_document} so the map is reachable from the entrypoint")

    if errors:
        print(f"Research department layout: FAIL ({len(errors)})", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    rendered = render(registry, declared, overlaps)
    target = ROOT / map_document
    current = target.read_text(encoding="utf-8") if target.is_file() else ""
    if write:
        target.write_text(rendered, encoding="utf-8")
        print(f"Research department layout: wrote {map_document}")
        return 0
    if current != rendered:
        print(
            f"Research department layout: FAIL ({map_document} is out of date — "
            "run scripts/validate_department_layout.py --write)",
            file=sys.stderr,
        )
        return 1

    kinds_line = ", ".join(
        f"{kind} {sum(1 for d in declared.values() if d['kind'] == kind)}" for kind in kinds
    )
    print(
        f"Research department layout: PASS ({len(declared)} top-level directories declared, "
        f"{len(overlaps)} acknowledged overlap group(s), {map_document} in sync)"
    )
    print(f"  kinds: {kinds_line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
