#!/usr/bin/env python3
"""Read-only conformance checks for the Emmaus and Mount of Beatitudes dossiers."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "БИБЛЕЙСКИЙ АТЛАС"
DOSSIERS = {
    "emmaus": ATLAS / "GEO-DOSSIER-emmaus.md",
    "mount-beatitudes": ATLAS / "GEO-DOSSIER-mount-beatitudes.md",
}
EVIDENCE_CLASSES = {"A1", "A2", "A3", "B1", "C", "D"}
ACCESS_STATES = {"FULL_OBJECT_VERIFIED", "PARTIAL_OBJECT", "NOT_ACQUIRED", "CATALOG_ONLY"}
LOCATOR_STATES = {"EXACT_LOCATOR_VERIFIED", "COARSE_LOCATOR_ONLY", "LOCATOR_MISSING"}
RIGHTS_STATES = {
    "PUBLICATION_ELIGIBLE",
    "RIGHTS_UNKNOWN",
    "STORAGE_ONLY",
    "PERMISSION_REQUIRED",
    "PRIVATE_STUDY_ONLY",
}
PUBLICATION_STATES = {"REFERENCE", "BLOCKED"}
LOCALIZATION_STATUSES = {
    "consensus",
    "primary",
    "candidate",
    "alternative",
    "caveat",
    "minor",
    "rejected",
}
HOLDS = {
    "EVIDENCE_HOLD",
    "LOCATOR_HOLD",
    "ARCHIVE_HOLD",
    "RIGHTS_HOLD",
    "PUBLICATION_HOLD",
}
REQUIRED_SECTIONS = (
    "Суть вопроса",
    "Кандидаты локализации",
    "источники, локаторы и evidence classes",
    "Анализ и отрицательные данные",
    "Решение для Атласа",
    "Хронология вопроса",
    "Rights / publication boundary",
    "Следующее проверяемое действие",
)
REQUIRED_MARKERS = {
    "emmaus": (
        "e522af445ec4b6ca684ed920853a364c346ada03",
        "60 / 160 / 7",
        "man_10000000.0x000492",
        "340941",
        "340772",
        "340773.jp2",
        "entry 457",
        "Greenhut",
        "17.3460",
        "needsReview:false",
        *sorted(HOLDS),
    ),
    "mount-beatitudes": (
        "e522af445ec4b6ca684ed920853a364c346ada03",
        "32.882,35.5556",
        "dossierConfirmed",
        "Cove of the Sower",
        "Багатти",
        "Петра Диакона",
        "EVIDENCE_HOLD",
        "RIGHTS_HOLD",
        "PUBLICATION_HOLD",
    ),
}

errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


def table_rows(text: str, header_marker: str) -> list[list[str]]:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("|") or header_marker not in line:
            continue
        if index + 1 >= len(lines) or not re.match(r"^\|(?:\s*:?-+:?\s*\|)+$", lines[index + 1]):
            continue
        rows: list[list[str]] = []
        cursor = index + 2
        while cursor < len(lines) and lines[cursor].startswith("|"):
            rows.append([cell.strip() for cell in lines[cursor].strip().strip("|").split("|")])
            cursor += 1
        return rows
    return []


def validate_evidence_table(place_id: str, text: str) -> int:
    rows = table_rows(text, "| ID | Источник")
    require(bool(rows), f"{place_id}: evidence table not found")
    ids: set[str] = set()
    expected_prefix = "EM-" if place_id == "emmaus" else "MB-"
    for row_number, row in enumerate(rows, start=1):
        require(len(row) == 8, f"{place_id}: evidence row {row_number} must have 8 columns")
        if len(row) != 8:
            continue
        source_id, _, evidence_class, access_state, locator_state, rights_state, publication_state, note = row
        require(source_id.startswith(expected_prefix), f"{place_id}: invalid source ID {source_id!r}")
        require(source_id not in ids, f"{place_id}: duplicate source ID {source_id}")
        ids.add(source_id)
        require(evidence_class in EVIDENCE_CLASSES, f"{source_id}: invalid evidenceClass {evidence_class!r}")
        require(access_state in ACCESS_STATES, f"{source_id}: invalid accessState {access_state!r}")
        require(locator_state in LOCATOR_STATES, f"{source_id}: invalid locatorState {locator_state!r}")
        require(rights_state in RIGHTS_STATES, f"{source_id}: invalid rightsState {rights_state!r}")
        require(publication_state in PUBLICATION_STATES, f"{source_id}: invalid publicationState {publication_state!r}")
        require(bool(note), f"{source_id}: evidence note required")
        row_holds = {hold for hold in HOLDS if hold in note}
        if access_state in {"NOT_ACQUIRED", "CATALOG_ONLY"}:
            require(bool(row_holds), f"{source_id}: unacquired/catalogue row must name a HOLD")
        if publication_state == "BLOCKED":
            require("PUBLICATION_HOLD" in row_holds, f"{source_id}: blocked row must carry PUBLICATION_HOLD")
    return len(rows)


def validate_candidate_table(place_id: str, text: str) -> int:
    rows = table_rows(text, "| Кандидат |")
    require(bool(rows), f"{place_id}: candidate table not found")
    for row_number, row in enumerate(rows, start=1):
        require(len(row) >= 5, f"{place_id}: candidate row {row_number} must have at least 5 columns")
        if len(row) < 5:
            continue
        status_cell = row[4] if place_id == "emmaus" else row[2]
        statuses = set(re.findall(r"`([^`]+)`", status_cell))
        require(bool(statuses), f"{place_id}: candidate row {row_number} has no explicit status")
        require(statuses <= LOCALIZATION_STATUSES, f"{place_id}: candidate row {row_number} has invalid status {statuses - LOCALIZATION_STATUSES}")
        require("primary" not in statuses, f"{place_id}: candidate row {row_number} must not claim primary")
    return len(rows)


def validate_dossier(place_id: str, path: Path) -> tuple[int, int]:
    text = read(path)
    if not text:
        return 0, 0
    require(text.startswith("# "), f"{place_id}: H1 title required")
    require(f"`{place_id}`" in text, f"{place_id}: canonical place ID missing")
    for section in REQUIRED_SECTIONS:
        require(section.lower() in text.lower(), f"{place_id}: required section missing: {section}")
    for marker in REQUIRED_MARKERS[place_id]:
        require(marker in text, f"{place_id}: required marker missing: {marker}")

    before_supersession = text.split("## 🧾 Supersession", 1)[0]
    require(not re.search(r"\bLevel\s+[ABC]\b|уровень\s+[ABC]\b", before_supersession, re.IGNORECASE), f"{place_id}: legacy Level notation before Supersession")
    for forbidden in ("TODO", "TBD", "FIXME"):
        require(forbidden not in text, f"{place_id}: unresolved marker {forbidden}")

    evidence_count = validate_evidence_table(place_id, text)
    candidate_count = validate_candidate_table(place_id, text)
    return evidence_count, candidate_count


def main() -> int:
    counts: dict[str, tuple[int, int]] = {}
    for place_id, path in DOSSIERS.items():
        counts[place_id] = validate_dossier(place_id, path)

    if errors:
        print(f"Atlas dossier conformance: FAIL ({len(errors)})", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    summary = ", ".join(
        f"{place_id}: {evidence} evidence rows / {candidates} candidate rows"
        for place_id, (evidence, candidates) in counts.items()
    )
    print(f"Atlas dossier conformance: PASS — {summary}; read-only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
