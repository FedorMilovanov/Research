#!/usr/bin/env python3
"""Read-only validator for the Emmaus candidate evidence packet (2026-12-07).

Checks:
  1. packet identity and schema invariants;
  2. every claim carries the mandatory evidence-policy axes with legal values;
  3. no packet claim is presented as a corpus authority (subordination guard);
  4. the embedded geometry matches a fresh recomputation (anti-drift);
  5. the product-defect claims still reference real Product paths, but only
     where a Product checkout is explicitly provided via --product.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "data/atlas-emmaus-evidence-2026-12-07.json"
POLICY = ROOT / "data/repository-evidence-policy-v2.json"
GEOMETRY = ROOT / "scripts/atlas_emmaus_geometry.py"

errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def load(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"cannot load {path.name}: {exc}")
        return {}
    require(isinstance(value, dict), f"{path.name} must contain an object")
    return value if isinstance(value, dict) else {}


def load_geometry_module():
    import importlib.util

    spec = importlib.util.spec_from_file_location("atlas_emmaus_geometry", GEOMETRY)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


policy = load(POLICY)
packet = load(PACKET)

require(packet.get("schemaVersion") == 1, "schemaVersion drift")
require(packet.get("authorityId") == "ATLAS-EMMAUS-EVIDENCE-2026-12-07", "authority ID drift")
require(
    packet.get("status") == "CANDIDATE_EVIDENCE_PACKET_NOT_CORPUS_AUTHORITY",
    "status must mark the packet as a non-authority candidate packet",
)
require(packet.get("placeId") == "emmaus", "place ID drift: packet must stay scoped to 'emmaus'")
authority_note = str(packet.get("authorityNote", ""))
for token in ("NOT a corpus authority", "NOT a second source of truth", "does not override"):
    require(token in authority_note, f"subordination guard missing phrase: {token!r}")

claims = packet.get("claims")
require(isinstance(claims, list) and claims, "claims must be a non-empty list")
claims = claims if isinstance(claims, list) else []

ids = [c.get("id") for c in claims if isinstance(c, dict)]
require(len(ids) == len(set(ids)), "claim IDs must be unique")

classes = set(policy.get("sourceClasses", {}))
access = set(policy.get("accessStates", []))
locators = set(policy.get("locatorStates", []))
rights = set(policy.get("rightsStates", []))
publication = set(policy.get("publicationStates", []))
holds = set(policy.get("holds", []))
# A claim may be explicitly marked as computed rather than sourced; the policy
# allows no such class, so computed claims must say so in their kind and must
# carry evidenceClass not drawn from the source-class list only by the
# COMPUTED_* sentinel.
computed_sentinels = {"COMPUTED", "COMPUTED_FROM_PRODUCT_COORDINATES"}

for claim in claims:
    require(isinstance(claim, dict), "each claim must be an object")
    if not isinstance(claim, dict):
        continue
    cid = claim.get("id", "<missing>")
    for field in ("kind", "statementRu", "verificationState", "evidenceClass",
                  "accessState", "locatorState", "rightsState", "publicationState"):
        require(claim.get(field), f"{cid}: missing mandatory field {field}")
    ec = claim.get("evidenceClass")
    require(
        ec in classes or ec in computed_sentinels,
        f"{cid}: evidenceClass {ec!r} is neither a policy class nor a declared computed sentinel",
    )
    require(claim.get("accessState") in access, f"{cid}: illegal accessState {claim.get('accessState')!r}")
    require(claim.get("locatorState") in locators, f"{cid}: illegal locatorState {claim.get('locatorState')!r}")
    require(claim.get("rightsState") in rights, f"{cid}: illegal rightsState {claim.get('rightsState')!r}")
    require(
        claim.get("publicationState") in publication,
        f"{cid}: illegal publicationState {claim.get('publicationState')!r}",
    )
    residual = claim.get("residualHold")
    if residual is not None:
        require(residual in holds, f"{cid}: illegal hold {residual!r}")

# Quote-safety contract: nothing with a non-exact locator may be promoted.
for claim in claims:
    if not isinstance(claim, dict):
        continue
    if claim.get("publicationState") == "PROMOTE":
        errors.append(f"{claim.get('id')}: packet must not PROMOTE anything; only the owner may promote")

# Anti-drift geometry check against a fresh recomputation.
try:
    geometry = load_geometry_module()
    fresh = {row["id"]: row for row in geometry.build()["candidates"]}
    recorded = packet.get("claims", [])
    geo_claim = next((c for c in recorded if isinstance(c, dict) and c.get("id") == "EMM-GEO-01"), None)
    require(geo_claim is not None, "EMM-GEO-01 geometry claim missing")
    if isinstance(geo_claim, dict):
        targets = geo_claim.get("computed", {}).get("targets", {})
        require(bool(targets), "EMM-GEO-01 must embed its computed targets")
        for key, value in targets.items():
            require(key in fresh, f"EMM-GEO-01 references unknown candidate {key!r}")
            if key in fresh:
                expected = fresh[key]["km"]
                actual = value.get("km")
                require(
                    isinstance(actual, (int, float)) and abs(actual - expected) < 0.01,
                    f"EMM-GEO-01 drift for {key}: recorded {actual} vs recomputed {expected}",
                )
except Exception as exc:  # pragma: no cover - defensive
    errors.append(f"geometry recomputation failed: {exc}")

# Conservation of uncertainty: the packet must not assert a single answer.
require(packet.get("summary", {}).get("noSingleAnswer") is True, "packet must keep noSingleAnswer=true")
held = packet.get("summary", {}).get("heldUnconfirmed")
require(isinstance(held, list) and held, "heldUnconfirmed must list what stays unproven")

parser_args = argparse.ArgumentParser(description=__doc__)
parser_args.add_argument("--product", type=Path, default=None, help="optional path to a gb-is-my-strength checkout")
args = parser_args.parse_args()
if args.product:
    for rel in ("data/atlas/places/emmaus.json", "data/atlas/coordinate-spaces.json"):
        require((args.product / rel).is_file(), f"product path missing: {rel}")

if errors:
    for message in errors:
        print(f"FAIL {message}", file=sys.stderr)
    raise SystemExit(1)
print("Emmaus evidence packet: PASS (schema, policy axes, subordination guard, geometry)")
raise SystemExit(0)
