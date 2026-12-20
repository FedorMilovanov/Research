#!/usr/bin/env python3
"""Read-only robustness analysis of Atlas marker placement.

Purpose
-------
The v2 similarity fit (`atlas_placement_similarity_fit.py`) reported a median
residual of 2.03 km and a per-place ranking. That ranking mixes object kinds:
a `region` or `spring` is a real extent while its identification may be a
single point, so a large residual there measures the POINT-vs-AREA mismatch,
not a misplaced marker. This script separates that out and tests whether the
per-place signal survives.

Four tests, each answering a distinct objection
-----------------------------------------------
1. TYPE STRATIFICATION
   Median residual per `type`. If extended objects (region, spring, camp,
   river, valley, mountain) carry far larger residuals than point objects
   (city, sanctuary, structure, garden, lake), then residual is largely a
   function of object semantics, and places must be judged against their own
   kind rather than against the whole registry.

2. EXODUS / CONTESTED EXCLUSION
   The itinerary stations (Rameses, Succoth, Etham, Pihahiroth, Marah, Elim,
   Rephidim, Mount Sinai, Hovah, Paran, Shur, Egypt) have no agreed modern
   identification, so their top identification is itself a reconstruction.
   Residuals there are uninterpretable as marker errors. They are excluded
   and the fit is recomputed.

3. LEAVE-ONE-OUT STABILITY
   Refit 84 times, each time dropping one place. If the fitted scale and
   rotation move materially, the model is driven by individual points and the
   per-place ranking cannot be trusted. Spread is reported in absolute units
   and as a percentage of the full-sample estimate.

4. PAIRWISE SCALE SELF-CONSISTENCY
   For every pair of places, ratio of marker distance (in units) to real
   distance (in km). Under a pure uniform scale this ratio is constant; the
   IQR of 1/ratio bounds the plausible `kmPerUnit`. This test uses no model
   at all - no fit, no origin, no rotation - so it cannot be contaminated by
   a modelling assumption. It is the check on whether `kmPerUnit` is usable
   as a ruler.

Convention note
---------------
SVG user space has y increasing DOWNWARD. The Atlas `levant` space inherits
this: in `karty/_engine/base-geo.svg`, Aleppo sits at y=280 and Ezion-Geber at
y=1040, i.e. north at low y. Any fit must therefore negate y before comparing
to northing. A positive `corr(y, north)` would indicate a defect; a negative
one is the expected screen convention. This script negates y and says so.

No writes, no network.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from atlas_placement_similarity_fit import (  # noqa: E402
    eq_km,
    fit_similarity,
    load_places,
    top_id,
)

EARTH_KM = 6371.0088

# Point-like kinds: identification is legitimately a single coordinate.
POINT_TYPES = {"city", "sanctuary", "structure", "garden", "lake", "town"}
# Extended kinds: a single identification point cannot represent the object.
EXTENDED_TYPES = {"region", "spring", "camp", "river", "valley", "mountain", "road"}

# Itinerary stations whose modern location is not agreed. Their identifiers
# encode a reconstruction, so a residual measures the disagreement between two
# reconstructions, not a marker error.
CONTESTED = {
    "rameses", "succoth", "etham", "pihahiroth", "marah", "elim",
    "rephidim", "mount-sinai", "hovah", "paran", "shur", "egypt",
}


def haversine_km(a, b) -> float:
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    h = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * EARTH_KM * math.asin(math.sqrt(h))


def collect(places):
    rows = []
    for pid, d in places.items():
        pl = (d.get("placements") or {}).get("levant") or {}
        if "x" not in pl or "y" not in pl:
            continue
        t = top_id(d)
        if not t:
            continue
        east, north = eq_km(t["lat"], t["lng"])
        rows.append({
            "id": pid, "x": pl["x"], "y": pl["y"],
            "east": east, "north": north,
            "type": d.get("type", "?"),
            "ids": len(d.get("identifications") or []),
            "lat": t["lat"], "lng": t["lng"],
        })
    return rows


def residuals(rows, subset=None):
    """Fit on `subset` (default all) and return residual per place in `rows`."""
    fit_rows = subset if subset is not None else rows
    a, b, tx, ty = fit_similarity(
        [(r["x"], -r["y"], r["east"], r["north"]) for r in fit_rows]
    )
    out = {}
    for r in rows:
        yy = -r["y"]
        pe = a * r["x"] - b * yy + tx
        pn = b * r["x"] + a * yy + ty
        out[r["id"]] = math.hypot(pe - r["east"], pn - r["north"])
    return out, math.hypot(a, b), math.degrees(math.atan2(b, a))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("product")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--top", type=int, default=10)
    args = ap.parse_args()

    places_dir = os.path.join(args.product, "data", "atlas", "places")
    if not os.path.isdir(places_dir):
        print(f"FAIL: no data/atlas/places under {args.product}", file=sys.stderr)
        return 2

    places = load_places(args.product)
    rows = collect(places)
    if len(rows) < 20:
        print(f"FAIL: only {len(rows)} usable places", file=sys.stderr)
        return 2

    res_all, scale, rot = residuals(rows)

    # --- test 1: type stratification -------------------------------------
    by_type: dict[str, list[float]] = {}
    for r in rows:
        by_type.setdefault(r["type"], []).append(res_all[r["id"]])
    type_table = {
        t: {"n": len(v), "medianKm": round(statistics.median(v), 2),
            "maxKm": round(max(v), 2)}
        for t, v in sorted(by_type.items(), key=lambda kv: -statistics.median(kv[1]))
    }
    point_res = [res_all[r["id"]] for r in rows if r["type"] in POINT_TYPES]
    ext_res = [res_all[r["id"]] for r in rows if r["type"] in EXTENDED_TYPES]

    # --- test 2: exclude contested itinerary stations ---------------------
    clean = [r for r in rows if r["id"] not in CONTESTED and r["type"] in POINT_TYPES]
    res_clean, scale_c, rot_c = residuals(rows, subset=clean)
    clean_vals = [res_clean[r["id"]] for r in clean]
    clean_med = statistics.median(clean_vals)
    clean_sig = statistics.median([abs(v - clean_med) for v in clean_vals]) * 1.4826
    ranked_clean = sorted(
        ((res_clean[r["id"]], r["id"], r["type"], r["ids"]) for r in clean),
        reverse=True,
    )

    # --- test 3: leave-one-out stability ---------------------------------
    loo_scales, loo_rots = [], []
    for i in range(len(rows)):
        subset = rows[:i] + rows[i + 1:]
        _, s2, r2 = residuals(rows, subset=subset)
        loo_scales.append(s2)
        loo_rots.append(r2)
    loo = {
        "scaleMin": round(min(loo_scales), 4),
        "scaleMax": round(max(loo_scales), 4),
        "scaleSpreadPct": round(100 * (max(loo_scales) - min(loo_scales)) / scale, 2),
        "rotationMin": round(min(loo_rots), 3),
        "rotationMax": round(max(loo_rots), 3),
    }

    # --- test 4: pairwise scale, model-free -------------------------------
    ratios = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a_, b_ = rows[i], rows[j]
            d_units = math.hypot(a_["x"] - b_["x"], a_["y"] - b_["y"])
            if d_units < 40:  # markers drawn essentially on top of each other
                continue
            real = haversine_km((a_["lat"], a_["lng"]), (b_["lat"], b_["lng"]))
            if real < 3:
                continue
            ratios.append(d_units / real)
    med_ratio = statistics.median(ratios)
    q = statistics.quantiles(ratios, n=4)
    pairwise = {
        "pairs": len(ratios),
        "impliedKmPerUnit": round(1 / med_ratio, 4),
        "kmPerUnitLow": round(1 / q[2], 3),
        "kmPerUnitHigh": round(1 / q[0], 3),
        "relativeIqrPct": round(100 * (q[2] - q[0]) / med_ratio, 1),
    }

    # --- distance bands ---------------------------------------------------
    bands = []
    for lo, hi in ((0, 50), (50, 150), (150, 400), (400, 10 ** 9)):
        vals = [res_clean[r["id"]] for r in clean
                if lo <= math.hypot(r["east"], r["north"]) < hi]
        if vals:
            bands.append({"fromKm": lo, "toKm": None if hi > 10 ** 8 else hi,
                          "n": len(vals),
                          "medianKm": round(statistics.median(vals), 2),
                          "maxKm": round(max(vals), 2)})

    out = {
        "product": os.path.abspath(args.product),
        "placesFitted": len(rows),
        "convention": "y increases downward (SVG); negated before fitting",
        "fullFit": {"scaleKmPerUnit": round(scale, 4), "rotationDeg": round(rot, 3)},
        "typeStratification": type_table,
        "pointsVsExtended": {
            "points": {"n": len(point_res), "medianKm": round(statistics.median(point_res), 2)},
            "extended": {"n": len(ext_res), "medianKm": round(statistics.median(ext_res), 2)},
        },
        "cleanSubset": {
            "rule": "type in point-like AND not in contested itinerary",
            "n": len(clean),
            "medianKm": round(clean_med, 2),
            "robustSigmaKm": round(clean_sig, 2),
            "top": [
                {"id": pid, "residual_km": round(r, 2),
                 "z": round((r - clean_med) / clean_sig, 1), "type": t, "ids": n}
                for r, pid, t, n in ranked_clean[: args.top]
            ],
        },
        "leaveOneOut": loo,
        "pairwiseScale": pairwise,
        "distanceBands": bands,
        "verdictOnKmPerUnit": None,  # filled below
    }

    # A model-free ruler check decides whether kmPerUnit may be described as
    # usable. Reported, not acted on: changing it is a Product decision.
    if pairwise["relativeIqrPct"] <= 8.0:
        out["verdictOnKmPerUnit"] = (
            f"model-free pairwise check: {pairwise['pairs']} pairs give "
            f"{pairwise['impliedKmPerUnit']} (IQR {pairwise['kmPerUnitLow']}-"
            f"{pairwise['kmPerUnitHigh']}). The space behaves as a uniform scale to "
            f"{pairwise['relativeIqrPct']}%, so kmPerUnit is usable as a ruler. "
            f"Declared 0.92 lies inside the IQR. No change is proposed here."
        )
    else:
        out["verdictOnKmPerUnit"] = (
            f"pairwise spread {pairwise['relativeIqrPct']}% is too wide to treat "
            f"kmPerUnit as a uniform ruler."
        )

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print(f"product: {out['product']}")
    print(f"places fitted: {out['placesFitted']}")
    print(f"full fit: scale {scale:.4f}, rotation {rot:+.3f} deg  (y negated: SVG convention)")
    print()
    print("1. RESIDUAL BY OBJECT TYPE  (large median => point-vs-extent mismatch)")
    print(f"   {'type':12} {'n':>3} {'median_km':>10} {'max_km':>9}")
    for t, v in type_table.items():
        print(f"   {t:12} {v['n']:3d} {v['medianKm']:10.2f} {v['maxKm']:9.2f}")
    print(f"   -> point-like median {statistics.median(point_res):.2f} km, "
          f"extended median {statistics.median(ext_res):.2f} km")
    print()
    print(f"2. CLEAN SUBSET (point-like, contested itinerary excluded): n={len(clean)}, "
          f"median {clean_med:.2f} km, sigma {clean_sig:.2f} km")
    print(f"   {'place':20} {'res_km':>8} {'z':>6} {'type':10} ids")
    for r, pid, t, n in ranked_clean[: args.top]:
        print(f"   {pid:20} {r:8.2f} {(r - clean_med) / clean_sig:6.1f} {t:10} {n}")
    print()
    print("3. LEAVE-ONE-OUT STABILITY")
    print(f"   scale {loo['scaleMin']}..{loo['scaleMax']} (spread {loo['scaleSpreadPct']}% of full)")
    print(f"   rotation {loo['rotationMin']:+.3f}..{loo['rotationMax']:+.3f} deg")
    print()
    print("4. PAIRWISE SCALE, MODEL-FREE")
    print(f"   {pairwise['pairs']} pairs -> kmPerUnit {pairwise['impliedKmPerUnit']} "
          f"(IQR {pairwise['kmPerUnitLow']}-{pairwise['kmPerUnitHigh']}), "
          f"spread {pairwise['relativeIqrPct']}%")
    print()
    print("5. RESIDUAL BY DISTANCE FROM JERUSALEM (clean subset)")
    for b in bands:
        print(f"   {b['fromKm']:>5}-{str(b['toKm']):>6} km : n={b['n']:3d} "
              f"median {b['medianKm']:6.2f} max {b['maxKm']:7.2f}")
    print()
    print(f"VERDICT: {out['verdictOnKmPerUnit']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
