#!/usr/bin/env python3
"""Reproducible, read-only reconciliation of the Emmaus (Luke 24:13) case.

Candidate packet: EMM-NOMOS, branch arena/fbbbb576-research.
Emits data/atlas-emmaus-hermeneia-2026-12-07.json.

Design rules (AGENT_RULES.md §2 fail-closed):
  * read-only: никогда не пишет в рабочее дерево Product и не меняет Research;
  * pure stdlib, no network: считает только по явно переданным путям;
  * каждое число воспроизводимо: R и длина стадия заданы константами;
  * если Product-каталог не передан, Product-раздел помечается NOT_CHECKED,
    а не заполняется догадками.

Usage:
    python3 scripts/atlas_emmaus_hermeneia.py --product /path/to/gb-is-my-strength \
        --out data/atlas-emmaus-hermeneia-2026-12-07.json
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import math
import os
import statistics
import sys

# --- константы (менять нельзя без нового пакета) -----------------------------
EARTH_R_KM = 6371.0088          # IUGG средний радиус
STADION_M = 185.0               # олимпийский стадий; 1 стадий = 185 м
JERUSALEM_PLACE_ID = "jerusalem"
TARGET_PLACE_ID = "emmaus"

# Якоря, прочитанные в этом пакете (см. CANDIDATE-EVIDENCE-emmaus-hermeneia-2026-12-07.md §2)
VERIFIED_OBJECTS = {
    "prod_emmaus_place": "data/atlas/places/emmaus.json",
    "prod_jerusalem_place": "data/atlas/places/jerusalem.json",
    "prod_places_draft": "data/atlas/places-draft.json",
    "prod_coordinate_spaces": "data/atlas/coordinate-spaces.json",
}


def hav_km(a: dict, b: dict) -> float:
    """Great-circle distance in km between two {lat,lng} dicts."""
    la1, lo1 = math.radians(a["lat"]), math.radians(a["lng"])
    la2, lo2 = math.radians(b["lat"]), math.radians(b["lng"])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * EARTH_R_KM * math.asin(math.sqrt(h))


def to_stadia(km: float) -> float:
    return km * 1000.0 / STADION_M


def solve_ls(A: list[list[float]], b: list[float]) -> list[float]:
    """Tiny normal-equations least squares (no numpy dependency)."""
    n, m = len(A), len(A[0])
    ata = [[sum(A[k][i] * A[k][j] for k in range(n)) for j in range(m)] for i in range(m)]
    atb = [sum(A[k][i] * b[k] for k in range(n)) for i in range(m)]
    M = [row[:] + [atb[i]] for i, row in enumerate(ata)]
    for c in range(m):
        piv = max(range(c, m), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        if M[c][c] == 0:
            raise ValueError("singular system")
        for r in range(m):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, m + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][m] / M[i][i] for i in range(m)]


def fit_projection(points: list[dict]) -> dict:
    """Bilinear fit x,y <- (lng, lat, lng*lat, 1) over reference places.

    Проекция `levant` объявлена как `legacy-artistic`
    (coordinate-spaces.json -> projection.type), поэтому строгого
    обратного преобразования нет. Билинейная модель — рабочая аппроксимация;
    её качество измеряется и возвращается вместе с коэффициентами.
    """
    A = [[p["lng"], p["lat"], p["lng"] * p["lat"], 1.0] for p in points]
    cx = solve_ls(A, [p["x"] for p in points])
    cy = solve_ls(A, [p["y"] for p in points])
    resid = sorted(
        math.hypot(sum(c * v for c, v in zip(cx, row)) - p["x"],
                   sum(c * v for c, v in zip(cy, row)) - p["y"])
        for row, p in zip(A, points)
    )
    return {
        "model": "x,y = a*lng + b*lat + c*lng*lat + d",
        "coeffs_x": cx,
        "coeffs_y": cy,
        "n_reference_places": len(points),
        "residual_units": {
            "median": round(statistics.median(resid), 3),
            "p90": round(resid[int(0.9 * (len(resid) - 1))], 3),
            "max": round(resid[-1], 3),
        },
    }


def predict(proj: dict, lat: float, lng: float) -> dict:
    row = [lng, lat, lng * lat, 1.0]
    return {
        "x": round(sum(c * v for c, v in zip(proj["coeffs_x"], row)), 1),
        "y": round(sum(c * v for c, v in zip(proj["coeffs_y"], row)), 1),
    }


def sha256_of(path: str) -> str | None:
    if not os.path.exists(path):
        return None
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_places(product: str) -> dict[str, dict]:
    """places/*.json — пофайловый реестр (исключая _index.json)."""
    out: dict[str, dict] = {}
    for f in sorted(glob.glob(os.path.join(product, "data/atlas/places/*.json"))):
        if os.path.basename(f).startswith("_"):
            continue
        d = json.load(open(f, encoding="utf-8"))
        if "id" in d:
            out[d["id"]] = d
    return out


def load_draft(product: str) -> dict[str, dict]:
    p = os.path.join(product, "data/atlas/places-draft.json")
    if not os.path.exists(p):
        return {}
    doc = json.load(open(p, encoding="utf-8"))
    items = doc.get("places", [])
    if isinstance(items, dict):
        items = list(items.values())
    return {p_["id"]: p_ for p_ in items if isinstance(p_, dict) and "id" in p_}


def geo_of(rec: dict) -> dict | None:
    g = rec.get("geo") or {}
    if g.get("lat") and g.get("lng"):
        return g
    return None


def levant_of(rec: dict) -> dict | None:
    return (rec.get("placements") or {}).get("levant")


def audit_product(product: str) -> dict:
    places = load_places(product)
    draft = load_draft(product)
    cs_path = os.path.join(product, "data/atlas/coordinate-spaces.json")
    cs = json.load(open(cs_path, encoding="utf-8")) if os.path.exists(cs_path) else {}
    kmpu = ((cs.get("spaces") or {}).get("levant") or {}).get("kmPerUnit")

    target = places.get(TARGET_PLACE_ID) or {}
    jlm = places.get(JERUSALEM_PLACE_ID) or {}
    j_geo, j_place = geo_of(jlm), levant_of(jlm)
    if not (j_geo and j_place):
        return {"status": "NOT_CHECKED", "reason": "jerusalem geo/placement missing"}

    # 1. real distances of every identification in the target record
    cands = []
    for ident in target.get("identifications", []):
        if not (ident.get("lat") and ident.get("lng")):
            continue
        km = hav_km(j_geo, ident)
        cands.append({
            "label": ident.get("label"),
            "status": ident.get("status"),
            "lat": ident.get("lat"),
            "lng": ident.get("lng"),
            "km_great_circle": round(km, 2),
            "stadia": round(to_stadia(km), 1),
            "delta_from_60_stadia_pct": round((to_stadia(km) - 60) / 60 * 100, 1),
        })
    # Moza as a comparison point even if absent from identifications
    cands.append({
        "label": "Moza (Pleiades 687979, comparison only)",
        "status": "not_in_product",
        "lat": 31.79224, "lng": 35.167596,
        "km_great_circle": round(hav_km(j_geo, {"lat": 31.79224, "lng": 35.167596}), 2),
        "stadia": round(to_stadia(hav_km(j_geo, {"lat": 31.79224, "lng": 35.167596})), 1),
        "delta_from_60_stadia_pct": round(
            (to_stadia(hav_km(j_geo, {"lat": 31.79224, "lng": 35.167596})) - 60) / 60 * 100, 1),
    })

    # 2. reference set for the projection fit
    ref = []
    for pid, rec in places.items():
        g, pl = geo_of(rec), levant_of(rec)
        if g and pl:
            ref.append({"id": pid, "lat": g["lat"], "lng": g["lng"],
                        "x": pl["x"], "y": pl["y"]})
    # держим только Левант-ядро, чтобы Месопотамия/Египет не искажали билинейную модель
    core = [p for p in ref if 29 < p["lat"] < 35 and 33 < p["lng"] < 38]
    proj = fit_projection(core)

    drawn = levant_of(target)
    reconstruction = {
        "drawn_placement": drawn,
        "fit": proj,
        "placement_implied_by_each_candidate": {},
    }
    for c in cands:
        reconstruction["placement_implied_by_each_candidate"][c["label"]] = predict(
            proj, c["lat"], c["lng"])

    target_geo = geo_of(target)
    if target_geo and drawn:
        reconstruction["placement_implied_by_record_geo"] = predict(
            proj, target_geo["lat"], target_geo["lng"])
        reconstruction["distance_km_from_record_geo"] = round(
            hav_km(j_geo, target_geo), 2)
        reconstruction["drawn_units_from_jerusalem"] = round(
            math.hypot(drawn["x"] - j_place["x"], drawn["y"] - j_place["y"]), 2)

    # 3. which candidate does the drawn point actually sit on?
    best, best_err = None, None
    for label, pr in reconstruction["placement_implied_by_each_candidate"].items():
        err = math.hypot(pr["x"] - drawn["x"], pr["y"] - drawn["y"])
        if best_err is None or err < best_err:
            best, best_err = label, err
    reconstruction["drawn_point_best_match"] = {"label": best, "residual_units": round(best_err, 1)}

    # 4. kmPerUnit sanity: is 0.92 wrong, or is it a measuring-tool constant?
    pairs = []
    for i in range(len(ref)):
        for j in range(i + 1, len(ref)):
            du = math.hypot(ref[i]["x"] - ref[j]["x"], ref[i]["y"] - ref[j]["y"])
            km = hav_km(ref[i], ref[j])
            if du > 50 and km < 900:
                pairs.append(km / du)
    kmpu_check = {
        "declared_kmPerUnit": kmpu,
        "median_km_per_unit_all_pairs": round(statistics.median(pairs), 4) if pairs else None,
        "n_pairs": len(pairs),
        "verdict": None,
    }
    if pairs and kmpu:
        ratio = statistics.median(pairs) / kmpu
        kmpu_check["verdict"] = (
            "declared constant consistent with global isotropy (within 2%)"
            if abs(ratio - 1) < 0.02 else
            f"declared constant off by {100 * (ratio - 1):+.1f}% vs global median")

    # 5. registry divergence between places/*.json and places-draft.json
    div = []
    for pid in sorted(set(places) & set(draft)):
        a, b = levant_of(places[pid]), levant_of(draft[pid])
        if a and b and (a["x"], a["y"]) != (b["x"], b["y"]):
            du = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
            div.append({
                "id": pid,
                "places_json": [a["x"], a["y"]],
                "places_draft": [b["x"], b["y"]],
                "units_apart": round(du, 1),
                "km_apart_at_declared_kmPerUnit": round(du * (kmpu or 0), 2) if kmpu else None,
            })
    # представим ли draft-плейсмент хоть одним identification?
    draft_target = draft.get(TARGET_PLACE_ID) or {}
    dp = levant_of(draft_target)
    representable = None
    if dp:
        scored = []
        for label, pr in reconstruction["placement_implied_by_each_candidate"].items():
            scored.append((math.hypot(pr["x"] - dp["x"], pr["y"] - dp["y"]), label))
        scored.sort()
        representable = {
            "draft_placement": [dp["x"], dp["y"]],
            "closest_candidate": scored[0][1],
            "closest_residual_units": round(scored[0][0], 1),
        }

    return {
        "status": "CHECKED",
        "product_anchor_reported_by_caller": True,
        "place_record_status_counts": {},
        "jerusalem": {"geo": j_geo, "levant": j_place},
        "candidates_real_distance": cands,
        "distance_at_declared_kmPerUnit": {
            "units": reconstruction.get("drawn_units_from_jerusalem"),
            "km": round(reconstruction["drawn_units_from_jerusalem"] * kmpu, 2)
            if kmpu and reconstruction.get("drawn_units_from_jerusalem") else None,
        },
        "projection_reconstruction": reconstruction,
        "kmPerUnit_audit": kmpu_check,
        "registry_divergence": {
            "n_common_ids": len(set(places) & set(draft)),
            "n_levan_placement_mismatches": len(div),
            "full_list": div,
            "emmaus_draft_representable_by_identification": representable,
        },
        "sha256_of_read_objects": {
            k: sha256_of(os.path.join(product, v)) for k, v in VERIFIED_OBJECTS.items()
        },
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="path to a read-only gb-is-my-strength checkout")
    ap.add_argument("--out", default="data/atlas-emmaus-hermeneia-2026-12-07.json")
    args = ap.parse_args(argv)

    doc: dict = {
        "schemaVersion": 1,
        "authorityId": "ATLAS-EMMAUS-HERMENEIA-EVIDENCE-2026-12-07",
        "status": "CANDIDATE_EVIDENCE_PACKET_NOT_AUTHORITY",
        "$comment": (
            "Машинный спутник кандидатского пакета EMM-NOMOS. НЕ является canonical SSOT, "
            "не заменяет GEO-DOSSIER-emmaus.md и data/atlas-pihahiroth-authority-*.json. "
            "Все величины воспроизводимы этим скриптом; Product не изменяется."
        ),
        "constants": {"earth_radius_km": EARTH_R_KM, "stadion_m": STADION_M},
        "evidenceClass": "A1 (первичные тексты) / B1 (газетир) — см. пакет §2",
        "holds_in_force": ["EVIDENCE_HOLD", "LOCATOR_HOLD", "ARCHIVE_HOLD",
                           "RIGHTS_HOLD", "PUBLICATION_HOLD"],
    }
    doc["product_audit"] = (
        audit_product(args.product) if args.product else
        {"status": "NOT_CHECKED", "reason": "--product не передан; Product-раздел не заполнялся"}
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    st = doc["product_audit"]["status"]
    print(f"atlas_emmaus_hermeneia: product_audit={st} -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
