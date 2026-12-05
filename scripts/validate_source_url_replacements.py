#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "data/source-url-replacements-2026-08-02.json"
DOC = ROOT / "SOURCE_LIBRARY/CURRENT_SOURCE_URL_AUTHORITY_2026-08-02.md"
BASELINE_IDS = {f"URLR-{i:03d}" for i in range(1, 9)}
BASELINE_ROWS_SHA256 = "8e50950aebf0813b5b7ac6a34a8bde0583aa57d7bd9c424d54ac96b496b335b8"
BASELINE_RIGHTS_SHA256 = "9a025a71ec83f5c7c90613bf99fc944a6c59238af2ed5a83a2cbe1daa2aa5b05"
STATUSES = {"REPLACE", "REPLACE_WITH_RIGHTS_HOLD", "REPLACE_WITH_VERSION_PIN", "ADD_VERSION_HISTORY"}


def validate(data: dict, text: str) -> list[str]:
    errors: list[str] = []

    def req(condition, message):
        if not condition:
            errors.append(message)

    req(data.get("schemaVersion") == 1, "schema drift")
    req(data.get("authorityId") == "SOURCE-URL-REPLACEMENTS-2026-08-02", "authority drift")
    rows = data.get("records")
    if not isinstance(rows, list):
        return errors + ["records must be a list"]
    ids, old, new = [], [], []
    counts = dict(confirmedReplacements=0, addedVersionHistory=0, rightsHoldsPreserved=0, versionPins=0)
    for row in rows:
        if not isinstance(row, dict):
            errors.append("record object required")
            continue
        rid = str(row.get("id", ""))
        ids.append(rid)
        req(bool(re.fullmatch(r"URLR-[0-9]{3,}", rid)), f"{rid}: bad id")
        status = row.get("status")
        req(status in STATUSES, f"{rid}: bad status")
        old_url = str(row.get("oldUrl", ""))
        new_url = str(row.get("newUrl", ""))
        if old_url:
            old.append(old_url)
        new.append(new_url)
        p = urlparse(new_url)
        req(p.scheme == "https" and bool(p.netloc), f"{rid}: HTTPS replacement required")
        req(row.get("sourceClass") in {"A1", "A2"}, f"{rid}: source class drift")
        req(row.get("rightsEffect") is not None, f"{rid}: rights effect required")
        req(len(str(row.get("note", ""))) >= 35, f"{rid}: note too weak")
        if status == "ADD_VERSION_HISTORY":
            counts["addedVersionHistory"] += 1
            req(not old_url, f"{rid}: version-history companion must not replace an old URL")
        elif status in STATUSES:
            counts["confirmedReplacements"] += 1
            parsed_old = urlparse(old_url)
            req(parsed_old.scheme in {"http", "https"} and bool(parsed_old.netloc) and old_url != new_url,
                f"{rid}: distinct original HTTP(S) URL required")
        if status == "REPLACE_WITH_RIGHTS_HOLD":
            counts["rightsHoldsPreserved"] += 1
            req(row.get("rightsEffect") == "ITEM_LEVEL_RIGHTS_REVIEW_REQUIRED", f"{rid}: item rights hold missing")
        if status == "REPLACE_WITH_VERSION_PIN":
            counts["versionPins"] += 1
            req(bool(row.get("version")) and str(row["version"]) in new_url, f"{rid}: version pin missing")
        if rid not in BASELINE_IDS:
            verified = row.get("verifiedOn")
            try:
                valid_date = isinstance(verified, str) and date.fromisoformat(verified).isoformat() == verified
            except ValueError:
                valid_date = False
            req(valid_date, f"{rid}: new replacement requires verification date")
            matching = [line for line in text.splitlines() if line.startswith(f"| {rid} |")]
            cells = matching[0].split("|") if len(matching) == 1 else []
            req(len(cells) == 6 and f"]({new_url})" in cells[3],
                f"{rid}: replacement target missing from matching authority document row")
            if status in {"REPLACE", "REPLACE_WITH_VERSION_PIN", "ADD_VERSION_HISTORY"}:
                req(row.get("rightsEffect") == "NONE", f"{rid}: transport-only rights effect required")
        req(f"| {rid} |" in text, f"{rid}: missing authority document row")
    req(BASELINE_IDS.issubset(ids), "original eight decision IDs must be preserved")
    baseline = sorted((row for row in rows if isinstance(row, dict) and row.get("id") in BASELINE_IDS),
                      key=lambda row: row["id"])
    canonical = json.dumps(baseline, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    req(hashlib.sha256(canonical).hexdigest() == BASELINE_ROWS_SHA256,
        "original eight decision records must remain unchanged")
    req(len(ids) == len(set(ids)), "duplicate IDs")
    req(len(old) == len(set(old)), "duplicate old URLs")
    req(len(new) == len(set(new)), "duplicate new URLs")
    req(data.get("counts") == counts, "count drift")
    rights = data.get("rightsBoundaries", {})
    rights_bytes = json.dumps(rights, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    req(hashlib.sha256(rights_bytes).hexdigest() == BASELINE_RIGHTS_SHA256,
        "original rights boundaries must remain unchanged")
    for marker in ["SOURCE-URL-REPLACEMENTS-2026-08-02", "RIGHTS UNCHANGED",
                   "ITEM_LEVEL_RIGHTS_REVIEW_REQUIRED", "НЕ ФАКСИМИЛЕ",
                   "REMAINING TRUE-DEAD QUEUE = ACTIVE ITEM-BY-ITEM RESEARCH"]:
        req(marker in text, f"document marker missing: {marker}")
    for bad in ["TODO", "TBD", "PUBLICATION_HOLD"]:
        req(bad not in text, f"unresolved marker: {bad}")
    return errors


def main() -> int:
    try:
        data = json.loads(REG.read_text(encoding="utf-8"))
        text = DOC.read_text(encoding="utf-8")
        errors = validate(data, text)
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        errors = [str(exc)]
    if errors:
        print(f"Source URL replacements: FAIL ({len(errors)})", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    counts = data["counts"]
    print(f"Source URL replacements: PASS — {counts['confirmedReplacements']} replacements, "
          f"{counts['addedVersionHistory']} version-history endpoint(s), rights preserved")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
