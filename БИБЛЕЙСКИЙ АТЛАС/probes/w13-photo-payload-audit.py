#!/usr/bin/env python3
"""Read-only audit of the currently selected W13 photo payload.

No HTTP requests are made. This verifies the checked-in edition, route digest,
route-level photo records, source/thumb requested identities, registry coverage,
and the renderer's visible-credit wiring. It does NOT verify Commons/LOC/Ritmeyer
source pages or image bytes; those require source access outside this session's
GitHub-only egress allowlist.

Usage:
  python3 w13-photo-payload-audit.py /path/to/gb-is-my-strength
"""
from __future__ import annotations

import collections
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, parse_qs

W53_COMMENT = (
    "https://github.com/FedorMilovanov/gb-is-my-strength/pull/2570"
    "#issuecomment-7737454524"
)
OWNER_ROUTING = (
    "https://github.com/FedorMilovanov/AuditRepo/issues/609"
    "#issuecomment-7740869418"
)
PRIOR_SOURCE_REPORTS = {
    ("kadesh", 1): {
        "verdict_this_run": "PARTIAL",
        "reported_creator": "Benno Rothenberg",
        "reported_source": "Meitar Collection / National Library of Israel / The Pritzker Family National Photography Collection",
        "reported_license": "CC BY 4.0",
        "reported_by": W53_COMMENT,
        "limitation": "Prior W53 reports direct file-page verification; this run did not refetch the page.",
    },
    ("kadesh", 2): {
        "verdict_this_run": "PARTIAL",
        "reported_creator": "Benno Rothenberg",
        "reported_source": "Meitar Collection / National Library of Israel / The Pritzker Family National Photography Collection",
        "reported_license": "CC BY 4.0",
        "reported_by": W53_COMMENT,
        "limitation": "Prior W53 reports direct file-page verification; this run did not refetch the page.",
    },
    ("lahairoi", 2): {
        "verdict_this_run": "PARTIAL",
        "reported_creator": "Little Savage",
        "reported_source": "own work",
        "reported_license": "Public domain",
        "reported_by": W53_COMMENT,
        "limitation": "Prior W53 reports direct file-page verification; this run did not refetch the page.",
    },
}


def fail(message: str) -> None:
    raise SystemExit(f"W13 photo audit: {message}")


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # emit path-bearing diagnostics for the owner
        fail(f"cannot read JSON {path}: {exc}")


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        fail(f"git {' '.join(args)} failed in {root}: {result.stderr.strip()}")
    return result.stdout.strip()


def canon_commons_title(url: str):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != "commons.wikimedia.org":
        return None
    prefix = "/wiki/Special:FilePath/"
    if not parsed.path.startswith(prefix):
        return None
    raw = parsed.path[len(prefix):]
    if not raw or "/" in raw:
        return None
    title = unicodedata.normalize("NFC", unquote(raw).replace("_", " ").strip())
    if title.startswith("File:"):
        title = title[5:]
    if title:
        title = title[0].upper() + title[1:]
    return title


def candidate_page_url(title: str) -> str:
    # Constructed from the route's requested filename only; not fetched and not
    # evidence that Commons resolves this spelling to that canonical page.
    return "https://commons.wikimedia.org/wiki/File:" + quote(
        title.replace(" ", "_"), safe="-_.!:,"
    )


def collect_photos(route):
    rows = []
    for place in route.get("places", []):
        photos = place.get("photos") or []
        if isinstance(photos, dict):
            photos = [photos]
        for index, photo in enumerate(photos, 1):
            src = str(photo.get("src") or "")
            thumb = str(photo.get("thumb") or "")
            title = canon_commons_title(src)
            thumb_title = canon_commons_title(thumb)
            if title is not None:
                source_type = "commons"
                identity_equal = title == thumb_title
                requested_identity = title
                query_src = parse_qs(urlsplit(src).query)
                query_thumb = parse_qs(urlsplit(thumb).query)
                widths = {
                    "src": query_src.get("width", [None])[0],
                    "thumb": query_thumb.get("width", [None])[0],
                }
                page_candidate = candidate_page_url(title)
            else:
                source_type = "external"
                identity_equal = bool(src) and src == thumb
                requested_identity = src or None
                widths = {"src": None, "thumb": None}
                page_candidate = None

            prior = PRIOR_SOURCE_REPORTS.get((place.get("id"), index))
            rows.append({
                "record_id": f"{place.get('id')}#{index}",
                "place_id": place.get("id"),
                "photo_index_1based": index,
                "source_type": source_type,
                "requested_identity_from_route": requested_identity,
                "commons_file_page_candidate_unverified": page_candidate,
                "source_asset_url": src,
                "thumbnail_asset_url": thumb,
                "alt_text_from_route": photo.get("alt"),
                "actual_visible_credit_from_route": photo.get("credit"),
                "src_thumb_same_requested_identity": identity_equal,
                "src_thumb_requested_widths": widths,
                "binary_same_image_check": "NOT_TESTED (no image fetch in this run)",
                "commons_registry_key": title if title is not None else None,
                "commons_registry_entry_present": None,
                "creator": "NOT_TESTED",
                "license": "NOT_TESTED",
                "required_credit": "NOT_TESTED",
                "original_source_page_status": "NOT_FETCHED",
                "verdict": "PARTIAL" if prior else "NOT_TESTED",
                "prior_W53_source_report": prior,
                "exact_next_owner": (
                    "MAX ATLAS — recheck original source page, then update the identity-bound W13 source/export"
                ),
            })
    return rows


def as_photos(route):
    result = {}
    for place in route.get("places", []):
        photos = place.get("photos") or []
        if isinstance(photos, dict):
            photos = [photos]
        for index, photo in enumerate(photos, 1):
            result[(place.get("id"), index)] = photo
    return result


def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: python3 w13-photo-payload-audit.py /path/to/gb-is-my-strength")
    root = Path(sys.argv[1]).resolve()
    if not (root / ".git").exists():
        fail(f"not a Git checkout: {root}")

    head = git(root, "rev-parse", "HEAD")
    branch = git(root, "branch", "--show-current") or "(detached HEAD)"
    edition_rel = "docs/atlas/avraam-edition.json"
    edition = read_json(root / edition_rel)
    if edition.get("selected") != "W13":
        fail(f"selected edition is {edition.get('selected')!r}, not W13")

    public_base = Path("public") / edition["route"].strip("/") / edition["package"]
    integrity_rel = public_base / "integrity.json"
    integrity = read_json(root / integrity_rel)
    route_names = sorted(name for name in integrity if re.fullmatch(r"route-[0-9a-f]+\.json", name))
    engine_names = sorted(name for name in integrity if re.fullmatch(r"[0-9a-f]+-map-engine\.js", name))
    if len(route_names) != 1 or len(engine_names) != 1:
        fail(f"expected one route and engine in {integrity_rel}; got {route_names}, {engine_names}")

    route_name = route_names[0]
    engine_name = engine_names[0]
    route_rel = public_base / route_name
    engine_rel = public_base / engine_name
    route_bytes = (root / route_rel).read_bytes()
    engine_bytes = (root / engine_rel).read_bytes()
    route_sha256 = hashlib.sha256(route_bytes).hexdigest()
    engine_sha256 = hashlib.sha256(engine_bytes).hexdigest()
    if route_sha256 != integrity[route_name]:
        fail(f"route sha256 {route_sha256} != integrity {integrity[route_name]}")
    if engine_sha256 != integrity[engine_name]:
        fail(f"engine sha256 {engine_sha256} != integrity {integrity[engine_name]}")

    route = json.loads(route_bytes)
    engine = engine_bytes.decode("utf-8")
    rows = collect_photos(route)
    commons_rows = [row for row in rows if row["source_type"] == "commons"]
    external_rows = [row for row in rows if row["source_type"] == "external"]

    registry_rel = Path("data/atlas/commons-photo-registry.json")
    registry = read_json(root / registry_rel)
    registry_files = registry.get("files", {})
    for row in commons_rows:
        row["commons_registry_entry_present"] = row["commons_registry_key"] in registry_files

    source_rel = Path("karty/avraam/route.json")
    source_route = read_json(root / source_rel)
    source_rows = as_photos(source_route)
    published_rows = as_photos(route)
    shared_keys = source_rows.keys() & published_rows.keys()
    source_only = sorted(source_rows.keys() - published_rows.keys())
    published_only = sorted(published_rows.keys() - source_rows.keys())
    field_changes = {}
    for field in ("src", "thumb", "alt", "credit", "label"):
        changed = sorted(
            f"{place}#{index}"
            for (place, index) in shared_keys
            if source_rows[(place, index)].get(field) != published_rows[(place, index)].get(field)
        )
        field_changes[field] = {"count": len(changed), "records": changed}

    verify_rel = Path("scripts/verify-avraam-edition.mjs")
    verify_text = (root / verify_rel).read_text(encoding="utf-8")
    photo_gate_rel = Path("scripts/lib/map-photo-integrity.js")
    photo_gate_text = (root / photo_gate_rel).read_text(encoding="utf-8")
    photo_contract_rel = Path("scripts/map-photo-integrity-contract-test.js")
    photo_contract_text = (root / photo_contract_rel).read_text(encoding="utf-8")
    renderer = {
        "on_demand_visible_credit_from_ph_credit": "credit.textContent=ph.credit||'';" in engine,
        "on_demand_accessible_alt_from_ph_alt": "im.alt=ph.alt||ph.label;" in engine,
        "on_demand_modal_credit_from_ph_credit": "im.dataset.credit=ph.credit||''" in engine,
        "locked_legacy_source_route_only": "new Set(['karty/avraam/route.json'])" in photo_gate_text,
        "contract_explicitly_keeps_avraam_locked": "avraam locked" in photo_contract_text,
        "edition_verifier_hashes_route_assets": "createHash('sha256')" in verify_text,
        "edition_verifier_checks_photo_count": "route.meta.stats.photos" in verify_text,
        "edition_verifier_checks_per_photo_credits_or_rights": bool(
            re.search(r"(?:photo|ph)\.(?:credit|license|artist)|Commons.*(?:credit|license)", verify_text, re.I)
        ),
    }

    title_counts = collections.Counter(row["requested_identity_from_route"] for row in commons_rows)
    report = {
        "report_kind": "read-only static witness; no network access",
        "product": {
            "branch": branch,
            "head": head,
            "selected_edition": edition.get("selected"),
            "source_commit_pin": edition.get("source"),
            "edition_metadata": edition_rel,
            "edition_package": str(public_base).replace("\\", "/"),
        },
        "published_payload": {
            "route_path": str(route_rel).replace("\\", "/"),
            "route_git_blob": git(root, "rev-parse", "HEAD:" + route_rel.as_posix()),
            "route_bytes": len(route_bytes),
            "route_sha256": route_sha256,
            "route_integrity_sha256": integrity[route_name],
            "engine_path": str(engine_rel).replace("\\", "/"),
            "engine_sha256": engine_sha256,
            "photo_count_declared": route.get("meta", {}).get("stats", {}).get("photos"),
            "photo_count_observed": len(rows),
        },
        "photo_counts": {
            "total": len(rows),
            "commons_special_filepath": len(commons_rows),
            "external_source_assets": len(external_rows),
            "unique_commons_requested_titles": len(title_counts),
            "duplicate_commons_titles": {k: v for k, v in title_counts.items() if v > 1},
            "src_thumb_same_requested_identity": sum(bool(r["src_thumb_same_requested_identity"]) for r in rows),
            "commons_exact_registry_matches": sum(bool(r["commons_registry_entry_present"]) for r in commons_rows),
            "commons_registry_files": len(registry_files),
            "commons_registry_verified_on": registry.get("verifiedOn"),
        },
        "route_source_delta": {
            "input_route": str(source_rel).replace("\\", "/"),
            "input_photo_records": len(source_rows),
            "selected_W13_photo_records": len(published_rows),
            "shared_record_keys": len(shared_keys),
            "source_only_records": [
                {
                    "record_id": f"{place}#{index}",
                    "src": source_rows[(place, index)].get("src"),
                    "credit": source_rows[(place, index)].get("credit"),
                }
                for place, index in source_only
            ],
            "W13_only_record_keys": [f"{p}#{i}" for p, i in published_only],
            "changed_fields": field_changes,
        },
        "current_gate_readback": renderer,
        "source_access": {
            "Commons_LOC_Ritmeyer_page_fetch_attempted": False,
            "status": "NOT_TESTED / outbound allowlist excludes these hosts",
            "allowed_external_hosts_for_this_session": [
                "github.com", "codeload.github.com", "api.github.com",
                "registry.npmjs.org", "pypi.org", "files.pythonhosted.org",
            ],
            "note": "Do not interpret route alt, visible credit, or a FilePath title as independent source-page verification.",
            "assignment_reference": OWNER_ROUTING,
        },
        "prior_W53_source_page_report": {
            "url": W53_COMMENT,
            "applies_to_same_route_blob": "94ff91e9b73f72c5ff4532588baaa11eafbe4389",
            "independent_refetch_in_this_run": False,
            "records": ["kadesh#1", "kadesh#2", "lahairoi#2"],
        },
        "records": rows,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
