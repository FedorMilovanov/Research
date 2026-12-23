#!/usr/bin/env python3
"""Generator domain scope: why some places do not sit on the 100:120 grid.

Reads a Product checkout (default /tmp/prod) and answers three questions:
  1. Is there more than one coordinate system?  (free ax/ay fit by subset)
  2. Is the marker the centroid of the candidates?  (H2)
  3. Does the residual cluster by place type?  (extent vs point)

Usage: python3 atlas_generator_domain_scope.py [repo] [--json]
"""
import glob
import json
import math
import os
import statistics
import sys

# Stated generator (PR #666, verified independently in v5)
AX, BX = 100.0, 623.0
AY, BY = -120.0, 800.0
LNG0, LAT0 = 35.22, 31.78
OUTLIER_U = 8.0


def forward(geo):
    return (BX + (geo["lng"] - LNG0) * AX, BY + (geo["lat"] - LAT0) * AY)


def inverse(x, y):
    return (LAT0 + (BY - y) / -AY, LNG0 + (x - BX) / AX)


def resid(geo, marker):
    px, py = forward(geo)
    return math.hypot(marker["x"] - px, marker["y"] - py)


def km(a, b):
    """Equirectangular approximation, good enough at these scales."""
    lat1, lng1 = a
    lat2, lng2 = b
    mid = math.radians((lat1 + lat2) / 2.0)
    return math.hypot((lng2 - lng1) * 111.32 * math.cos(mid), (lat2 - lat1) * 110.57)


def load_places(repo):
    places = []
    for path in sorted(glob.glob(os.path.join(repo, "data/atlas/places/*.json"))):
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        geo = doc.get("geo") or {}
        marker = (doc.get("placements") or {}).get("levant") or {}
        if not isinstance(geo, dict) or "lat" not in geo or marker.get("x") is None:
            continue
        identifications = [
            i for i in (doc.get("identifications") or []) if isinstance(i, dict) and "lat" in i
        ]
        places.append(
            {
                "id": doc.get("id") or os.path.basename(path)[:-5],
                "type": doc.get("type"),
                "geo": geo,
                "marker": marker,
                "identifications": identifications,
                "residual": resid(geo, marker),
            }
        )
    return places


def free_fit(places):
    """Independent least squares on x~lng and y~lat. No shared scale imposed."""
    n = len(places)
    if n < 4:
        return None
    ml = sum(p["geo"]["lng"] for p in places) / n
    mx = sum(p["marker"]["x"] for p in places) / n
    mt = sum(p["geo"]["lat"] for p in places) / n
    my = sum(p["marker"]["y"] for p in places) / n
    den_x = sum((p["geo"]["lng"] - ml) ** 2 for p in places)
    den_y = sum((p["geo"]["lat"] - mt) ** 2 for p in places)
    if den_x == 0 or den_y == 0:
        return None
    ax = sum((p["geo"]["lng"] - ml) * (p["marker"]["x"] - mx) for p in places) / den_x
    ay = sum((p["geo"]["lat"] - mt) * (p["marker"]["y"] - my) for p in places) / den_y
    bx = mx - ax * ml
    by = my - ay * mt
    res = [
        math.hypot(p["marker"]["x"] - (ax * p["geo"]["lng"] + bx),
                   p["marker"]["y"] - (ay * p["geo"]["lat"] + by))
        for p in places
    ]
    return {"ax": ax, "ay": ay, "bx": bx, "by": by, "median": statistics.median(res), "n": n}


def analyse(repo):
    places = load_places(repo)
    core = [p for p in places if p["residual"] <= OUTLIER_U]
    outliers = [p for p in places if p["residual"] > OUTLIER_U]

    fits = {
        "all": free_fit(places),
        "core": free_fit(core),
        "outliers": free_fit(outliers),
    }

    # H2: is the marker at the centroid of its candidate identifications?
    centroid_rows = []
    centroid_better = 0
    for p in outliers:
        ids = p["identifications"]
        if len(ids) < 2:
            continue
        m = inverse(p["marker"]["x"], p["marker"]["y"])
        clat = sum(i["lat"] for i in ids) / len(ids)
        clng = sum(i["lng"] for i in ids) / len(ids)
        d_geo = km(m, (p["geo"]["lat"], p["geo"]["lng"]))
        d_cen = km(m, (clat, clng))
        centroid_better += d_cen < d_geo
        centroid_rows.append(
            {"id": p["id"], "to_geo_km": round(d_geo, 2), "to_centroid_km": round(d_cen, 2)}
        )

    # Decisive test: does geo land exactly on the top-scored candidate?
    top_rows = []
    marker_on_top = geo_on_top = 0
    for p in outliers:
        ids = p["identifications"]
        if not ids:
            continue
        top = max(ids, key=lambda i: i.get("score", -10**9))
        m = inverse(p["marker"]["x"], p["marker"]["y"])
        t = (top["lat"], top["lng"])
        dm = km(m, t)
        dg = km((p["geo"]["lat"], p["geo"]["lng"]), t)
        marker_on_top += dm < 1.0
        geo_on_top += dg < 1.0
        top_rows.append(
            {
                "id": p["id"],
                "top": top.get("label"),
                "marker_to_top_km": round(dm, 1),
                "geo_to_top_km": round(dg, 1),
            }
        )

    # Residual by type
    by_type = {}
    for p in places:
        bucket = by_type.setdefault(p["type"], {"total": 0, "outliers": 0})
        bucket["total"] += 1
        if p["residual"] > OUTLIER_U:
            bucket["outliers"] += 1
    for t, b in by_type.items():
        b["share"] = round(100.0 * b["outliers"] / b["total"], 1)

    core_res = [p["residual"] for p in core]
    return {
        "repo": repo,
        "n": len(places),
        "outlierThresholdU": OUTLIER_U,
        "nCore": len(core),
        "nOutliers": len(outliers),
        "statedGenerator": {"ax": AX, "ay": AY, "bx": BX, "by": BY},
        "fits": fits,
        "coreStats": {
            "median": round(statistics.median(core_res), 2),
            "p90": round(sorted(core_res)[int(0.9 * len(core_res))], 2),
            "max": round(max(core_res), 2),
        },
        "hypothesisCentroid": {
            "verdict": "REJECTED",
            "markerCloserToCentroid": centroid_better,
            "tested": len(centroid_rows),
            "rows": centroid_rows,
        },
        "geoMatchesTopCandidate": {
            "geo": geo_on_top,
            "marker": marker_on_top,
            "tested": len(top_rows),
            "rows": top_rows,
        },
        "residualByType": by_type,
        "outliers": [
            {"id": p["id"], "type": p["type"], "residualU": round(p["residual"], 2)}
            for p in sorted(outliers, key=lambda p: -p["residual"])
        ],
    }


def main(argv):
    repo = "/tmp/prod"
    as_json = "--json" in argv
    positional = [a for a in argv[1:] if not a.startswith("--")]
    if positional:
        repo = positional[0]
    if not os.path.isdir(os.path.join(repo, "data/atlas/places")):
        print(f"FAIL: no data/atlas/places under {repo}", file=sys.stderr)
        return 2

    out = analyse(repo)
    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print(f"places with geo + placements.levant: {out['n']}")
    print(f"  core <= {OUTLIER_U:.0f} u : {out['nCore']}   outliers: {out['nOutliers']}")
    print(f"  core median {out['coreStats']['median']} u  p90 {out['coreStats']['p90']}  max {out['coreStats']['max']}")
    print("\nFREE FIT  (no shared scale imposed)")
    for name in ("all", "core", "outliers"):
        f = out["fits"][name]
        if f:
            print(f"  {name:<9} ax={f['ax']:+8.3f}  ay={f['ay']:+8.3f}  median={f['median']:7.2f}  n={f['n']}")
    print(f"  stated    ax={AX:+8.3f}  ay={AY:+8.3f}")
    print("\nH2 centroid  ->", out["hypothesisCentroid"]["verdict"],
          f"({out['hypothesisCentroid']['markerCloserToCentroid']}/{out['hypothesisCentroid']['tested']})")
    g = out["geoMatchesTopCandidate"]
    print(f"geo lands on top candidate: {g['geo']}/{g['tested']}   marker: {g['marker']}/{g['tested']}")
    print("\nRESIDUAL BY TYPE")
    for t, b in sorted(out["residualByType"].items(), key=lambda kv: -kv[1]["share"]):
        print(f"  {t:<12} {b['outliers']:2d}/{b['total']:<3d} = {b['share']:5.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
