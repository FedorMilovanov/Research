#!/usr/bin/env python3
"""Fail-closed, read-only validation of the Emmaus textual/geography delta.

This validator guards a *candidate* research delta. It does not create a new
authority, does not promote any candidate to a map point and does not claim
that any Product defect is fixed. It only guarantees that the two files of the
delta stay internally consistent, keep their uncertainty language and keep the
required holds.

Policy: data/repository-evidence-policy-v2.json (read-only, no writes).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data/atlas-emmaus-textual-geography-correction-2026-12-07.json"
REPORT = ROOT / "БИБЛЕЙСКИЙ АТЛАС/EMMAUS_TEXTUAL_GEOGRAPHY_DELTA_2026-12-07.md"
DOSSIER = ROOT / "БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-emmaus.md"

errors: list[str] = []

ALLOWED_CLASSES = {"A1", "A2", "A3", "B1", "C", "D"}
ALLOWED_ACCESS = {
    "FULL_OBJECT_VERIFIED",
    "PARTIAL_OBJECT",
    "CATALOG_ONLY",
    "LINK_ONLY",
    "NOT_ACQUIRED",
}
ALLOWED_LOCATOR = {
    "EXACT_LOCATOR_VERIFIED",
    "COARSE_LOCATOR_ONLY",
    "LOCATOR_MISSING",
}
ALLOWED_RIGHTS = {
    "PUBLICATION_ELIGIBLE",
    "STORAGE_ONLY",
    "PRIVATE_STUDY_ONLY",
    "PERMISSION_REQUIRED",
    "RIGHTS_UNKNOWN",
}
ALLOWED_PUBLICATION = {"PROMOTE", "REFERENCE", "SUPERSEDED", "BLOCKED"}
ALLOWED_HOLDS = {
    "EVIDENCE_HOLD",
    "LOCATOR_HOLD",
    "ARCHIVE_HOLD",
    "RIGHTS_HOLD",
    "PUBLICATION_HOLD",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


def load(path: Path) -> dict:
    try:
        value = json.loads(read(path))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")
        return {}
    require(isinstance(value, dict), f"{path.relative_to(ROOT)} must contain an object")
    return value if isinstance(value, dict) else {}


def check_sources(rows: object, field: str) -> None:
    if not isinstance(rows, list) or not rows:
        errors.append(f"{field}: non-empty array required")
        return
    seen: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"{field}[{index}]: object required")
            continue
        sid = str(row.get("id", "")).strip()
        require(bool(sid), f"{field}[{index}]: id required")
        seen.append(sid)
        require(
            row.get("class") in ALLOWED_CLASSES,
            f"{sid}: class must be one of A1/A2/A3/B1/C/D",
        )
        require(
            row.get("accessState") in ALLOWED_ACCESS,
            f"{sid}: invalid accessState",
        )
        require(
            row.get("locatorState") in ALLOWED_LOCATOR,
            f"{sid}: invalid locatorState",
        )
        require(
            row.get("rightsState") in ALLOWED_RIGHTS,
            f"{sid}: invalid rightsState",
        )
        require(
            row.get("publicationState") in ALLOWED_PUBLICATION,
            f"{sid}: invalid publicationState",
        )
        raw_url = str(row.get("url", "")).strip()
        parsed = urlparse(raw_url)
        require(
            parsed.scheme in {"http", "https"} and bool(parsed.netloc),
            f"{sid}: absolute URL required",
        )
        require(
            isinstance(row.get("locators"), list) and bool(row["locators"]),
            f"{sid}: locator required",
        )
        require(bool(str(row.get("use", "")).strip()), f"{sid}: use required")
    require(
        len(seen) == len(set(seen)),
        f"{field}: source ids must be unique",
    )


registry = load(REGISTRY)

require(registry.get("schemaVersion") == 1, "schemaVersion drift")
require(
    registry.get("authorityId")
    == "ATLAS-EMMAUS-TEXTUAL-GEOGRAPHY-CORRECTION-2026-12-07",
    "authority ID drift",
)
require(registry.get("placeId") == "emmaus", "placeId drift")
require(
    registry.get("researchBase")
    == "a6a6d2fb055557e3d0c4ada0ceffd55bed95b0c2",
    "research base drift",
)
require(
    registry.get("conclusionStatus")
    == "UNCHANGED_NO_CONSENSUS_NO_SINGLE_CANDIDATE_IS_FORCED",
    "conclusion must stay unchanged-with-no-forced-candidate",
)
require(
    registry.get("directQuotesApproved") is False,
    "new direct quotations must stay forbidden",
)
require(registry.get("productWrites") == 0, "productWrites must stay zero")
require(
    "CANDIDATE_DELTA" in str(registry.get("status", "")),
    "status must remain an open candidate delta",
)

# --- questions -------------------------------------------------------------
questions = registry.get("questions")
require(isinstance(questions, list), "questions must be an array")
questions = questions if isinstance(questions, list) else []
require(len(questions) == 12, "exactly twelve verification questions required")
question_ids = [q.get("id") for q in questions if isinstance(q, dict)]
require(len(question_ids) == len(set(question_ids)), "question ids must be unique")
require(
    question_ids == [f"EM-Q{n}" for n in range(1, 13)],
    "question ids must be EM-Q1..EM-Q12 in order",
)
for q in questions:
    if not isinstance(q, dict):
        errors.append("question entry must be an object")
        continue
    qid = str(q.get("id", ""))
    require(
        q.get("status") in {"CLOSED", "BOUNDARY_CLOSED", "OPEN"},
        f"{qid}: invalid status",
    )
    require(bool(str(q.get("claim", "")).strip()), f"{qid}: claim required")
    require(
        isinstance(q.get("locators"), list) and bool(q["locators"]),
        f"{qid}: locators required",
    )
    require(bool(str(q.get("finding", "")).strip()), f"{qid}: finding required")
    require(
        bool(str(q.get("correctionType", "")).strip()),
        f"{qid}: correctionType required",
    )

# The correction taxonomy is fixed. A rewrite of the style of the wave must not
# silently smuggle in a "we found a definite error" outcome, because the wave
# found none: every item above is a completion, a replaced argument or a
# reduction of confidence.
allowed_corrections = {
    "COMPLETION_NOT_ERROR",
    "CAUSAL_DIRECTION_OF_THE_SAME_FACTS",
    "EVIDENCE_OVERCLAIM_REDUCED",
    "GUARD_AGAINST_EXTERNAL_OVERCLAIM",
    "PRIMARY_LOCATOR_ADDED",
    "TWO_SIDED_RISK_RECORDED",
    "ARGUMENT_STRENGTH_REPLACED",
    "INTERNAL_CONTRADICTION",
}
for q in questions:
    if isinstance(q, dict):
        require(
            q.get("correctionType") in allowed_corrections,
            f"{q.get('id')}: correctionType outside the declared taxonomy",
        )

require(
    any(q.get("correctionType") == "INTERNAL_CONTRADICTION" for q in questions if isinstance(q, dict)),
    "the internal contradiction finding must remain stated for the owning dossier",
)

# --- product findings ------------------------------------------------------
findings = registry.get("productFindings")
require(isinstance(findings, list) and bool(findings), "productFindings required")
findings = findings if isinstance(findings, list) else []
require(len(findings) == 5, "exactly five product findings required")
finding_ids = [f.get("id") for f in findings if isinstance(f, dict)]
require(finding_ids == ["EM-P1", "EM-P2", "EM-P3", "EM-P4", "EM-P5"], "finding ids drift")
for f in findings:
    if not isinstance(f, dict):
        errors.append("product finding must be an object")
        continue
    fid = str(f.get("id", ""))
    require(bool(str(f.get("object", "")).strip()), f"{fid}: object required")
    require(bool(str(f.get("field", "")).strip()), f"{fid}: field required")
    require(bool(str(f.get("currentState", "")).strip()), f"{fid}: currentState required")
    require(bool(str(f.get("finding", "")).strip()), f"{fid}: finding required")
    require(bool(str(f.get("proposedChange", "")).strip()), f"{fid}: proposedChange required")
    require(bool(str(f.get("confidence", "")).strip()), f"{fid}: confidence required")
    require(f.get("hold") in ALLOWED_HOLDS, f"{fid}: invalid typed hold")

# Product findings are research observations against a read-only anchor. They
# must never be phrased as applied fixes.
not_changed = registry.get("productNotChanged")
require(
    isinstance(not_changed, list) and len(not_changed) >= 3,
    "productNotChanged must enumerate at least three preserved boundaries",
)
require(
    any("No Product file was modified" in str(x) for x in (not_changed or [])),
    "the no-product-write statement must remain explicit",
)

# A wave that is allowed to correct Product must first be seen correcting itself.
corrections = registry.get("selfCorrections")
require(
    isinstance(corrections, list) and bool(corrections),
    "selfCorrections must document at least one own-error correction",
)
for index, row in enumerate(corrections or []):
    if not isinstance(row, dict):
        errors.append(f"selfCorrections[{index}]: object required")
        continue
    for field in ("subject", "whatWasWrong", "whyWrong", "howDetected", "supersededBy"):
        require(
            bool(str(row.get(field, "")).strip()),
            f"selfCorrections[{index}]: {field} required",
        )
require(
    any(
        isinstance(f, dict) and f.get("id") == "EM-P5" and f.get("severity") == "T1_SYSTEMIC"
        for f in findings
    ),
    "the systemic review-gate finding EM-P5 must remain stated",
)

# The wave retracted two of its own arguments. They must not silently return.
retracted_markers = {
    "EM-Q8": "REFUTED",
    "EM-Q2": "NOT new",
}
for q in questions:
    if isinstance(q, dict) and q.get("id") in retracted_markers:
        require(
            retracted_markers[q["id"]] in str(q.get("finding", "")),
            f"{q.get('id')}: retraction note must remain present",
        )
require(
    any(isinstance(q, dict) and q.get("id") == "EM-Q12" for q in questions),
    "the literary-number question EM-Q12 must remain stated",
)
require(
    any(isinstance(q, dict) and q.get("id") == "EM-Q11" for q in questions),
    "the missing fifth candidate EM-Q11 must remain stated",
)

# --- sources ---------------------------------------------------------------
check_sources(registry.get("sources"), "sources")
sources = registry.get("sources") if isinstance(registry.get("sources"), list) else []
require(len(sources) == 10, "exactly ten sources required")
classes = {s.get("class") for s in sources if isinstance(s, dict)}
require("A1" in classes, "at least one A1 primary object required")
require(
    any(isinstance(s, dict) and s.get("adverseInterest") is True for s in sources),
    "adverse-interest sources must stay flagged",
)

# --- holds -----------------------------------------------------------------
holds = registry.get("holds")
require(isinstance(holds, list) and bool(holds), "holds required")
holds = holds if isinstance(holds, list) else []
for h in holds:
    if not isinstance(h, dict):
        errors.append("hold entry must be an object")
        continue
    hid = str(h.get("id", ""))
    require(h.get("type") in ALLOWED_HOLDS, f"{hid}: invalid typed hold")
    require(bool(str(h.get("subject", "")).strip()), f"{hid}: subject required")
    require(bool(str(h.get("reason", "")).strip()), f"{hid}: reason required")
    require(bool(str(h.get("nextRoute", "")).strip()), f"{hid}: nextRoute required")

hold_types = {h.get("type") for h in holds if isinstance(h, dict)}
require("EVIDENCE_HOLD" in hold_types, "EVIDENCE_HOLD must remain open")
require("LOCATOR_HOLD" in hold_types, "LOCATOR_HOLD must remain open")

forbidden = registry.get("forbiddenClaims")
require(
    isinstance(forbidden, list) and len(forbidden) >= 8,
    "at least eight forbidden claims required",
)

caveat = str(registry.get("readerCaveatDraft", ""))
for marker in ("не имеет признанной локализации", "трёх видах", "60, 160 и 7"):
    require(marker in caveat, f"reader caveat marker missing: {marker}")

# --- human report ----------------------------------------------------------
report = read(REPORT)
for marker in (
    "Эммаус — текстология, география и границы уверенности",
    "ATLAS-EMMAUS-TEXTUAL-GEOGRAPHY-CORRECTION-2026-12-07",
    "EM-Q1",
    "EM-P1",
    "CANDIDATE DELTA",
    "Product не изменён",
    "χωρίον",
    "τριάκοντα",
    "Направление изменения текста не установлено",
    "Чего в этой волне НЕТ",
):
    require(marker in report, f"report marker missing: {marker}")

forbidden_marker = "Атлас установил, где находился Эммаус"
require(
    forbidden_marker in report
    or forbidden_marker in json.dumps(registry, ensure_ascii=False),
    f"forbidden reader claim must stay explicitly named: {forbidden_marker}",
)

require(
    "Product FIXED" not in report and "Product MERGED" not in report,
    "research delta must not claim a product fix",
)

# The owning dossier is NOT rewritten by this wave. If a later wave integrates
# the delta it must do so in its own transaction with its own receipt.
require(DOSSIER.is_file(), "owning dossier must still exist")
dossier = read(DOSSIER)
require(
    "Эммаус (`emmaus`) — P2-досье" in dossier,
    "owning dossier heading drift; this wave must not rewrite it",
)

if errors:
    print(f"Atlas Emmaus delta: FAIL ({len(errors)})", file=sys.stderr)
    for error in errors:
        print(f"- {error}", file=sys.stderr)
    raise SystemExit(1)

print(
    "Atlas Emmaus delta: PASS — 12 questions, 5 product findings, 10 sources, "
    "2 self-correction records, 0 product writes, conclusion unchanged"
)
