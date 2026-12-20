#!/usr/bin/env python3
"""Read-only: fit the Atlas `levant` marker space and report per-place residuals.

Why a second method
-------------------
`atlas_registry_consistency_audit.py` compares marker-implied distance to real
distance against a single chosen anchor per place. That ratio is contaminated by
the global rotation of the marker space and by the choice of anchor, so its
"normalised" column can produce false positives for places sitting near the
rotation-neutral zone. This script removes the contamination at the source.

Method
------
1. Map each place's top-scored identification to local km offsets from Jerusalem
   (equirectangular; the choice of origin shifts nothing but the local metric).
2. Fit a similarity transform (uniform scale + rotation + translation) from
   marker (x, y) to those km offsets, by least squares over ALL places at once.
   The fit is attempted twice: orientation-preserving, and reflected in y.
   Whichever explains the data is reported, together with the other.
3. Report each place's residual in km, and in units of the robust residual
   scale (1.4826 * MAD), sorted worst-first.

A similarity transform has 4 degrees of freedom, so it absorbs the global
rotation and scale that the ratio method has to guess. Residuals are therefore
interpretable per place: a large residual means that place's marker genuinely
disagrees with its own identification, not that the space is rotated.

Why the reflection test matters
-------------------------------
If the reflected orientation fits and the other does not, the marker space has a
flipped vertical axis. That is a property of the coordinate space, worth
reporting on its own, and it is not something a similarity transform can absorb
(it is not a rotation).

No writes, no network. Read-only over a Product checkout.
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
ORIGIN = (31.7780, 35.2354)  # Jerusalem; local metric only


def eq_km(lat: float, lng: float) -> tuple[float, float]:
    """Equirectangular east/north km offsets from ORIGIN."""
    dlat = math.radians(lat - ORIGIN[0])
    dlng = math.radians(lng - ORIGIN[1])
    return dlng * EARTH_KM * math.cos(math.radians(ORIGIN[0])), dlat * EARTH_KM


def load_places(root: str) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for path in glob.glob(os.path.join(root, "data", "atlas", "places", "*.json")):
        if path.endswith("_index.json"):
            continue
        try:
            data = json.load(open(path, encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and "id" in data:
            out[data["id"]] = data
    return out


def top_id(d: dict) -> dict | None:
    ids = [
        i
        for i in (d.get("identifications") or [])
        if isinstance(i, dict) and i.get("lat") is not None and i.get("lng") is not None
    ]
    if not ids:
        return None
    return max(ids, key=lambda i: i.get("score") or 0)


def solve(a: list[list[float]], b: list[float]) -> list[float]:
    """Gaussian elimination with partial pivoting (small dense systems)."""
    n = len(a)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[piv][col]) < 1e-12:
            raise ValueError("singular system")
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        for r in range(n):
            if r == col:
                continue
            f = m[r][col] / pv
            if f:
                for c in range(col, n + 1):
                    m[r][c] -= f * m[col][c]
    return [m[i][n] / m[i][i] for i in range(n)]


def fit_similarity(pts: list[tuple[float, float, float, float]]) -> tuple[float, float, float, float]:
    """Least squares for: east = a*x - b*y + tx ; north = b*x + a*y + ty.

    Unknowns (a, b, tx, ty). Scale = hypot(a, b); rotation = atan2(b, a).
    """
    ata = [[0.0] * 4 for _ in range(4)]
    atb = [0.0] * 4
    for x, y, east, north in pts:
        for coeffs, rhs in (([x, -y, 1.0, 0.0], east), ([y, x, 0.0, 1.0], north)):
            for i in range(4):
                if coeffs[i] == 0.0:
                    continue
                atb[i] += coeffs[i] * rhs
                for j in range(4):
                    ata[i][j] += coeffs[i] * coeffs[j]
    a, b, tx, ty = solve(ata, atb)
    return a, b, tx, ty


def evaluate(rows, flip_y: bool):
    """Fit and score with the marker y-axis optionally negated."""
    sign = -1.0 if flip_y else 1.0
    pts = [(x, sign * y, east, north) for x, y, east, north, *_ in rows]
    a, b, tx, ty = fit_similarity(pts)
    residuals = []
    for x, y, east, north, pid, typ, nid in rows:
        yy = sign * y
        pe = a * x - b * yy + tx
        pn = b * x + a * yy + ty
        residuals.append((math.hypot(pe - east, pn - north), pid, typ, nid))
    med = statistics.median([r[0] for r in residuals])
    mad = statistics.median([abs(r[0] - med) for r in residuals]) * 1.4826
    return {
        "flipY": flip_y,
        "a": a,
        "b": b,
        "tx": tx,
        "ty": ty,
        "scale": math.hypot(a, b),
        "rotationDeg": math.degrees(math.atan2(b, a)),
        "medianResidualKm": med,
        "robustSigmaKm": mad,
        "residuals": residuals,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("product", help="path to a gb-is-my-strength checkout")
    ap.add_argument("--top", type=int, default=14)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = args.product
    if not os.path.isdir(os.path.join(root, "data", "atlas", "places")):
        print(f"FAIL: no data/atlas/places under {root}", file=sys.stderr)
        return 2

    places = load_places(root)

    declared = None
    try:
        cs = os.path.join(root, "data", "atlas", "coordinate-spaces.json")
        declared = json.load(open(cs, encoding="utf-8"))["spaces"]["levant"].get("kmPerUnit")
    except (OSError, KeyError, json.JSONDecodeError):
        pass

    rows = []
    for pid, d in places.items():
        pl = (d.get("placements") or {}).get("levant") or {}
        if "x" not in pl or "y" not in pl:
            continue
        t = top_id(d)
        if not t:
            continue
        east, north = eq_km(t["lat"], t["lng"])
        rows.append((pl["x"], pl["y"], east, north, pid, d.get("type", "?"),
                     len(d.get("identifications") or [])))

    if len(rows) < 12:
        print(f"FAIL: only {len(rows)} usable places", file=sys.stderr)
        return 2

    direct = evaluate(rows, flip_y=False)
    flipped = evaluate(rows, flip_y=True)
    best, other = (flipped, direct) if flipped["medianResidualKm"] < direct["medianResidualKm"] else (direct, flipped)

    residuals = best["residuals"]
    sigma = best["robustSigmaKm"]
    ranked = sorted(residuals, reverse=True)

    summary = {
        "product": os.path.abspath(root),
        "placesFitted": len(rows),
        "declaredKmPerUnit": declared,
        "fittedScaleKmPerUnit": round(best["scale"], 4),
        "fittedRotationDeg": round(best["rotationDeg"], 3),
        "yAxisReflected": best["flipY"],
        "medianResidualKm": round(best["medianResidualKm"], 2),
        "robustSigmaKm": round(sigma, 2),
        "p90ResidualKm": round(statistics.quantiles([r[0] for r in residuals], n=10)[8], 2),
        "alternativeFit": {
            "yAxisReflected": other["flipY"],
            "medianResidualKm": round(other["medianResidualKm"], 2),
            "fittedScaleKmPerUnit": round(other["scale"], 4),
        },
        "top": [
            {"id": pid, "residual_km": round(r, 2), "z": round(r / sigma, 1) if sigma else None,
             "type": typ, "identifications": nid}
            for r, pid, typ, nid in ranked[: args.top]
        ],
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    print(f"product                   : {summary['product']}")
    print(f"places fitted             : {summary['placesFitted']}")
    print(f"declared kmPerUnit(levant): {declared}")
    print(f"fitted   kmPerUnit(levant): {best['scale']:.4f}   rotation {best['rotationDeg']:+.3f} deg"
          f"   y-axis reflected: {best['flipY']}")
    print(f"median residual           : {best['medianResidualKm']:.2f} km")
    print(f"robust sigma (1.4826*MAD) : {sigma:.2f} km")
    print(f"alternative orientation   : median residual {other['medianResidualKm']:.2f} km "
          f"(rejected)")
    print()
    print(f"{'place':24s} {'res_km':>8s} {'z':>6s} {'type':10s} ids")
    for r, pid, typ, nid in ranked[: args.top]:
        print(f"{pid:24s} {r:8.2f} {r / sigma if sigma else 0:6.1f} {typ:10s} {nid}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
