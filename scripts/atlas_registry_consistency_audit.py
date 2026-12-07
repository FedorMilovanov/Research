#!/usr/bin/env python3
"""Read-only system-wide audit: are Atlas markers placed at their own identifications?

Method
------
For every place in `<product>/data/atlas/places/*.json` that has both a
`placements.levant` point and at least one geographic identification, compute:

  * the great-circle distance implied by the marker, in km, using the declared
    `kmPerUnit` of the `levant` coordinate space;
  * the great-circle distance from the highest-ranked identification to a
    reference set of neighbour places, in real km.

Because the `levant` space is declared `legacy-artistic` (no inverse x/y ->
lat/lng), the audit does NOT assert an exact mapping. Instead it uses *ratios*:
the quantity

    r = (implied_km(marker -> reference) ) / ( real_km(top_id -> reference) )

should be ~1.0 for every place if the marker sits on its top identification.
The distribution of r over many places simultaneously estimates the effective
scale of the space and exposes individual places whose marker contradicts
their own data.

No writes, no network. Exits non-zero only on unusable input.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import statistics
import sys

EARTH_KM = 6371.0088

# Reference places with well-established identification coordinates. These are
# used only as geometric anchors, not as claims about the Atlas.
REFERENCE_IDS = ("jerusalem", "beth-horon", "beit-shean", "alexandria", "antioch", "babylon")


def haversine_km(a, b):
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_KM * math.asin(math.sqrt(h))


def load_places(root: str):
    out = {}
    for path in glob.glob(os.path.join(root, "data", "atlas", "places", "*.json")):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict) or "id" not in data:
            continue
        out[data["id"]] = data
    return out


def km_per_unit(root: str) -> float | None:
    path = os.path.join(root, "data", "atlas", "coordinate-spaces.json")
    try:
        data = json.load(open(path, encoding="utf-8"))
        return data["spaces"]["levant"].get("kmPerUnit")
    except (OSError, KeyError, json.JSONDecodeError):
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("product", help="path to a gb-is-my-strength checkout")
    parser.add_argument("--top", type=int, default=15, help="how many worst offenders to print")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = args.product
    if not os.path.isdir(os.path.join(root, "data", "atlas", "places")):
        print(f"FAIL: no data/atlas/places under {root}", file=sys.stderr)
        return 2

    places = load_places(root)
    scale = km_per_unit(root)
    if not scale:
        print("FAIL: kmPerUnit for 'levant' unavailable", file=sys.stderr)
        return 2

    # Anchor geometry: reference place -> its own projection point, and the
    # real coordinates of its top identification.
    anchors = {}
    for rid in REFERENCE_IDS:
        d = places.get(rid)
        if not d:
            continue
        pl = (d.get("placements") or {}).get("levant") or {}
        ids = [i for i in (d.get("identifications") or []) if isinstance(i, dict) and "lat" in i]
        if "x" not in pl or not ids:
            continue
        anchors[rid] = {"x": pl["x"], "y": pl["y"], "lat": ids[0]["lat"], "lng": ids[0]["lng"]}

    rows = []
    for pid, d in places.items():
        pl = (d.get("placements") or {}).get("levant") or {}
        ids = [i for i in (d.get("identifications") or []) if isinstance(i, dict) and "lat" in i and "lng" in i]
        if "x" not in pl or not ids:
            continue
        best = ids[0]
        for rid, a in anchors.items():
            if rid == pid:
                continue
            if a["x"] == pl["x"] and a["y"] == pl["y"]:
                continue
            implied = math.dist((pl["x"], pl["y"]), (a["x"], a["y"])) * scale
            if implied < 1.0:
                continue
            real = haversine_km((best["lat"], best["lng"]), (a["lat"], a["lng"]))
            if real < 1.0:
                continue
            rows.append({"id": pid, "ref": rid, "implied_km": implied, "real_km": real,
                         "ratio": implied / real, "status": best.get("status"),
                         "label": best.get("label")})
            break

    if not rows:
        print("FAIL: no comparable rows", file=sys.stderr)
        return 2

    ratios = [r["ratio"] for r in rows]
    median = statistics.median(ratios)
    # Normalised residual: how far each place is from the systematic scale.
    for r in rows:
        r["normalised"] = r["ratio"] / median

    worst = sorted(rows, key=lambda r: abs(math.log(r["normalised"])), reverse=True)

    summary = {
        "product": os.path.abspath(root),
        "kmPerUnit": scale,
        "placesAudited": len(rows),
        "medianRatio": round(median, 3),
        "effectiveKmPerUnit": round(scale / median, 3) if median else None,
        "quartiles": {
            "p25": round(statistics.quantiles(ratios, n=4)[0], 3),
            "p75": round(statistics.quantiles(ratios, n=4)[2], 3),
        },
        "worstConsistency": [
            {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()} for r in worst[: args.top]
        ],
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    print(f"product: {summary['product']}")
    print(f"declared kmPerUnit(levant) = {summary['kmPerUnit']}")
    print(f"places audited             = {summary['placesAudited']}")
    print(f"median implied/real ratio  = {summary['medianRatio']}")
    print(f"=> effective kmPerUnit     = {summary['effectiveKmPerUnit']}")
    print(f"IQR of ratio               = {summary['quartiles']['p25']} .. {summary['quartiles']['p75']}")
    print()
    print("Places whose marker contradicts their own top identification")
    print(f"(normalised ratio = ratio / median; 1.0 = consistent with the system scale)")
    print()
    print(f"{'place':26s} {'ref':14s} {'implied_km':>10s} {'real_km':>8s} {'normalised':>10s}")
    for r in worst[: args.top]:
        print(f"{r['id']:26s} {r['ref']:14s} {r['implied_km']:10.1f} {r['real_km']:8.1f} {r['normalised']:10.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
