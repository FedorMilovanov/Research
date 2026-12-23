#!/usr/bin/env python3
"""Read-only: does each Atlas marker sit on the identification the registry ranks first?

Why this test and not another distance test
-------------------------------------------
Earlier scripts measured how far a marker is from its TOP-scored identification.
That produced a ranking, but it could not say WHY a place was anomalous: a
marker that sits exactly on its second-ranked identification is a different
kind of problem from a marker that sits on nothing at all. This script
distinguishes the two by inverting the fitted map.

Method
------
1. Fit a similarity transform from marker (x, y) to local km (see
   `atlas_placement_similarity_fit.py`). SVG y is negated: the base geography
   in `karty/_engine/base-geo.svg` puts north at low y.
2. Invert it: given a marker, predict where on the earth it points.
3. For every place that has more than one identification, measure the distance
   from that predicted point to EVERY identification, not just the top one.
4. Classify the place:
   - CONSISTENT: nearest identification is the top-scored one.
   - PLACED_ON_LOWER: the marker sits on a lower-ranked identification while
     missing the top-scored one by a wide margin. Placement and scoring
     disagree; this is an internal inconsistency, not a geography question.
   - ORPHAN: the marker sits on no identification at all.
5. Self-test: verify that `score` is monotonic in `status`. If scores did not
   track status, the whole ranking notion would be meaningless and this test
   would have no baseline. Reported so the reader can check it.

What this does NOT do
---------------------
It does not decide which identification is historically correct. If the marker
sits on a lower-ranked candidate, that may mean the data was updated and the
score was not, or the reverse. The script reports the disagreement and names
both sides; it does not arbitrate.

No writes, no network.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from atlas_placement_similarity_fit import (  # noqa: E402
    eq_km,
    fit_similarity,
    load_places,
    top_id,
)

# A marker within this distance of an identification is treated as sitting on it.
ON_TARGET_KM = 3.0
# How far it must miss the top-scored identification to count as a real
# disagreement rather than proximity noise.
MISS_TOP_KM = 5.0

STATUS_ORDER = ["consensus", "primary", "candidate", "alternative", "minor", "rejected"]


def fit_model(places):
    rows = []
    for pid, d in places.items():
        pl = (d.get("placements") or {}).get("levant") or {}
        if "x" not in pl or "y" not in pl:
            continue
        t = top_id(d)
        if not t:
            continue
        east, north = eq_km(t["lat"], t["lng"])
        rows.append((pl["x"], pl["y"], east, north, pid))
    if len(rows) < 12:
        return None
    a, b, tx, ty = fit_similarity([(x, -y, e, n) for x, y, e, n, _ in rows])
    return a, b, tx, ty, len(rows)


def predict(model, pl):
    a, b, tx, ty, _ = model
    yy = -pl["y"]
    return a * pl["x"] - b * yy + tx, b * pl["x"] + a * yy + ty


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("product")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--top", type=int, default=12)
    args = ap.parse_args()

    if not os.path.isdir(os.path.join(args.product, "data", "atlas", "places")):
        print(f"FAIL: no data/atlas/places under {args.product}", file=sys.stderr)
        return 2

    places = load_places(args.product)
    model = fit_model(places)
    if not model:
        print("FAIL: not enough places to fit a model", file=sys.stderr)
        return 2

    # --- self-test: is score monotonic in status? ------------------------
    score_by_status = defaultdict(list)
    for d in places.values():
        for i in (d.get("identifications") or []):
            if i.get("score") is not None and i.get("status"):
                score_by_status[i["status"]].append(i["score"])
    band = {}
    for st in STATUS_ORDER:
        v = score_by_status.get(st)
        if v:
            band[st] = {"n": len(v), "min": min(v), "max": max(v)}
    # Strict monotonicity means every band lies entirely below the band above it.
    monotonic = True
    overlaps = []
    seen = [st for st in STATUS_ORDER if st in band]
    for hi, lo in zip(seen, seen[1:]):
        if band[lo]["max"] >= band[hi]["min"]:
            monotonic = False
            overlaps.append({
                "higherStatus": hi, "lowerStatus": lo,
                "higherMin": band[hi]["min"], "lowerMax": band[lo]["max"],
            })

    consistent, placed_on_lower, orphan = [], [], []
    for pid, d in places.items():
        pl = (d.get("placements") or {}).get("levant") or {}
        if "x" not in pl or "y" not in pl:
            continue
        ids = [i for i in (d.get("identifications") or [])
               if i.get("lat") is not None and i.get("lng") is not None]
        if not ids:
            continue
        pe, pn = predict(model, pl)
        measured = []
        for i in ids:
            east, north = eq_km(i["lat"], i["lng"])
            measured.append({
                "label": i.get("label"),
                "status": i.get("status"),
                "score": i.get("score"),
                "residual_km": math.hypot(pe - east, pn - north),
            })
        by_score = sorted(measured, key=lambda m: -(m["score"] or 0))
        nearest = min(measured, key=lambda m: m["residual_km"])
        top = by_score[0]
        rec = {
            "id": pid,
            "type": d.get("type"),
            "n_identifications": len(ids),
            "nearest": nearest,
            "top": top,
            "top_residual_km": round(top["residual_km"], 2),
            "nearest_residual_km": round(nearest["residual_km"], 2),
        }
        if nearest["residual_km"] > ON_TARGET_KM:
            orphan.append(rec)
        elif nearest is top:
            consistent.append(rec)
        elif top["residual_km"] > MISS_TOP_KM:
            placed_on_lower.append(rec)
        else:
            consistent.append(rec)

    placed_on_lower.sort(key=lambda r: -r["top_residual_km"])

    out = {
        "product": os.path.abspath(args.product),
        "placesWithMarkerAndId": len(consistent) + len(placed_on_lower) + len(orphan),
        "model": {"placesFitted": model[4],
                  "note": "SVG y negated (north at low y, per base-geo.svg anchors)"},
        "selfTest_scoreMonotonicInStatus": monotonic,
        "scoreBandOverlaps": overlaps,
        "scoreBands": band,
        "classification": {
            "placedOnLowerRated": len(placed_on_lower),
            "orphan": len(orphan),
            "consistent": len(consistent),
        },
        "placedOnLowerRated": placed_on_lower[: args.top],
        "orphans": sorted(orphan, key=lambda r: -r["nearest_residual_km"])[: args.top],
    }

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print(f"product: {out['product']}")
    print(f"places with a marker and at least one identification: {out['placesWithMarkerAndId']}")
    print(f"self-test, score strictly monotonic in status: {monotonic}")
    for st, v in band.items():
        print(f"   {st:12} n={v['n']:3d} score {v['min']:6}..{v['max']:6}")
    for o in overlaps:
        print(f"   ! overlap: {o['lowerStatus']} max {o['lowerMax']} >= "
              f"{o['higherStatus']} min {o['higherMin']}")
    print()
    print(f"CLASSIFICATION (on-target < {ON_TARGET_KM} km, miss-top > {MISS_TOP_KM} km)")
    print(f"   consistent           : {len(consistent)}")
    print(f"   placed on lower-rated: {len(placed_on_lower)}")
    print(f"   orphan (on nothing)  : {len(orphan)}")
    print()
    if placed_on_lower:
        print("MARKER SITS ON A LOWER-RATED IDENTIFICATION THAN THE TOP ONE")
        print(f"   {'place':16} {'top res':>8} {'near res':>9}  {'top (score)':30} -> {'nearest (status)':28}")
        for r in placed_on_lower[: args.top]:
            t, n = r["top"], r["nearest"]
            print(f"   {r['id']:16} {r['top_residual_km']:8.2f} {r['nearest_residual_km']:9.2f}  "
                  f"{str(t['label'])[:22]}({t['score']}) -> {str(n['label'])[:20]}({n['status']})")
        print()
        print("   Placement and scoring disagree. This is an internal inconsistency:")
        print("   it needs no historical judgment, only a decision which field is current.")
    if orphan:
        print()
        print("ORPHAN MARKERS (nearest identification is still far)")
        for r in sorted(orphan, key=lambda r: -r["nearest_residual_km"])[: args.top]:
            n = r["nearest"]
            print(f"   {r['id']:16} nearest {r['nearest_residual_km']:7.2f} km  {n['label']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
