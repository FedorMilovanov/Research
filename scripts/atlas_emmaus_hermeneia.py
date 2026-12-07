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
# Объявленная сетка проекции levant — Product commit a885934f (сообщение коммита):
#   x = 623 + (lon - 35.22)*100 ;  y = 800 - (lat - 31.78)*120
# Это калибровка ОТРИСОВКИ, а не карта: см. пакет §5.1a.
GRID = {"x0": 623.0, "lon0": 35.22, "kx": 100.0,
        "y0": 800.0, "lat0": 31.78, "ky": 120.0}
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


def grid_forward(lat: float, lng: float) -> dict:
    """levaнт-сетка Product: градусы -> единицы отрисовки."""
    return {"x": GRID["x0"] + (lng - GRID["lon0"]) * GRID["kx"],
            "y": GRID["y0"] - (lat - GRID["lat0"]) * GRID["ky"]}


def grid_inverse(x: float, y: float) -> dict:
    """Обратное преобразование, отсутствующее в корпусе Product."""
    return {"lat": GRID["lat0"] + (GRID["y0"] - y) / GRID["ky"],
            "lng": GRID["lon0"] + (x - GRID["x0"]) / GRID["kx"]}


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

    # 6. объявленная сетка: проверка на всех местах + обратное преобразование
    grid_err = []
    for p_ in ref:
        g = grid_forward(p_["lat"], p_["lng"])
        grid_err.append(math.hypot(g["x"] - p_["x"], g["y"] - p_["y"]))
    grid_err.sort()
    grid_audit = {
        "declared_grid": GRID,
        "declared_in": "Product commit a885934f (commit message), verified against all places",
        "n_places_tested": len(grid_err),
        "residual_units": {
            "median": round(statistics.median(grid_err), 2),
            "p90": round(grid_err[int(0.9 * (len(grid_err) - 1))], 2),
            "max": round(grid_err[-1], 2),
        },
        "within_3_units": f"{sum(1 for e in grid_err if e <= 3)}/{len(grid_err)}",
        "inverse_of_placements": {},
    }
    if drawn:
        grid_audit["inverse_of_placements"]["places_json"] = {
            "placement": [drawn["x"], drawn["y"]],
            "decoded": {k: round(v, 5) for k, v in grid_inverse(drawn["x"], drawn["y"]).items()},
        }
    dplace = levant_of(draft.get(TARGET_PLACE_ID) or {})
    if dplace:
        grid_audit["inverse_of_placements"]["places_draft"] = {
            "placement": [dplace["x"], dplace["y"]],
            "decoded": {k: round(v, 5) for k, v in grid_inverse(dplace["x"], dplace["y"]).items()},
        }
    # ближайший identification к каждой из двух точек
    for key, pl in (("places_json", drawn), ("places_draft", dplace)):
        if not pl:
            continue
        scored = sorted(
            (math.hypot(grid_forward(c["lat"], c["lng"])["x"] - pl["x"],
                        grid_forward(c["lat"], c["lng"])["y"] - pl["y"]), c["label"])
            for c in cands if c["status"] != "not_in_product")
        grid_audit["inverse_of_placements"][key]["nearest_identification"] = {
            "label": scored[0][1], "residual_units": round(scored[0][0], 2)}

    # 7. какая метрика точнее: изотропный 0.92 или объявленная сетка
    metric_cmp = {}
    if kmpu:
        lev = [p_ for p_ in ref if p_["id"] != TARGET_PLACE_ID]
        jr = next(({"lat": p_["lat"], "lng": p_["lng"], "x": p_["x"], "y": p_["y"]}
                   for p_ in ref if p_["id"] == JERUSALEM_PLACE_ID), None)
        if jr:
            for label, fn in (
                ("isotropic_kmPerUnit", lambda dx, dy: math.hypot(dx, dy) * kmpu),
                ("declared_grid_anisotropic",
                 lambda dx, dy: math.hypot(dx * 111.32 / GRID["kx"], dy * 110.57 / GRID["ky"])),
            ):
                errs = []
                for p_ in lev:
                    real = hav_km(jr, p_)
                    if real <= 3:
                        continue
                    drawn_km = fn(p_["x"] - jr["x"], p_["y"] - jr["y"])
                    errs.append(abs(drawn_km - real) / real * 100)
                if errs:
                    errs.sort()
                    metric_cmp[label] = {
                        "median_relative_error_pct": round(statistics.median(errs), 1),
                        "p90_pct": round(errs[int(0.9 * (len(errs) - 1))], 1),
                        "n": len(errs),
                    }
    return {
        "status": "CHECKED",
        "declared_grid_audit": grid_audit,
        "metric_comparison": metric_cmp,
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


def audit_grid_outliers(product: str) -> dict:
    """Систематический аудит: изолированные выбросы vs локальная деформация базы.

    Логика (см. пакет §2): место — дефект данных только если
    (а) остаток к объявленной сетке > 10 ед., (б) соседи в радиусе 120 км точны
    (медиана остатка <= 6 ед.), (в) доля соседей со смещением в ту же сторону < 50 %.
    Всё остальное — деформация художественной базы и дефектом НЕ объявляется.
    """
    places = load_places(product)
    rows = []
    for pid, rec in places.items():
        g, pl = geo_of(rec), levant_of(rec)
        if not (g and pl):
            continue
        pr = grid_forward(g["lat"], g["lng"])
        rows.append({"id": pid, "lat": g["lat"], "lng": g["lng"],
                     "x": pl["x"], "y": pl["y"],
                     "residual": math.hypot(pr["x"] - pl["x"], pr["y"] - pl["y"]),
                     "dx": pr["x"] - pl["x"], "dy": pr["y"] - pl["y"]})
    res = sorted(r["residual"] for r in rows)
    n = len(res)
    summary = {
        "n_places": n,
        "residual_units": {
            "median": round(statistics.median(res), 2),
            "p75": round(res[int(0.75 * (n - 1))], 2),
            "p90": round(res[int(0.90 * (n - 1))], 2),
            "p95": round(res[int(0.95 * (n - 1))], 2),
            "max": round(res[-1], 2),
        },
        "within_10_units": f"{sum(1 for e in res if e <= 10)}/{n}",
    }
    outliers, warps = [], []
    for r in sorted(rows, key=lambda z: -z["residual"]):
        if r["residual"] <= 10:
            continue
        nb = [o for o in rows if o["id"] != r["id"] and hav_km(r, o) < 120]
        if not nb:
            continue
        nres = statistics.median(o["residual"] for o in nb)
        same = sum(1 for o in nb
                   if (o["dx"] * r["dx"] + o["dy"] * r["dy"]) > 0
                   and math.hypot(o["dx"], o["dy"]) > 1)
        frac = same / len(nb)
        rec = {"id": r["id"], "residual_units": round(r["residual"], 1),
               "shift_units": [round(r["dx"]), round(r["dy"])],
               "n_neighbours_120km": len(nb),
               "neighbour_residual_median": round(nres, 1),
               "neighbour_same_direction_fraction": round(frac, 2)}
        if nres <= 6 and frac < 0.5:
            outliers.append(rec)
        elif nres > 6:
            warps.append(rec)

    # деталь по каждому изолированному выбросу
    for o in outliers:
        rec = places[o["id"]]
        pl = levant_of(rec)
        dec = grid_inverse(pl["x"], pl["y"])
        g = geo_of(rec)
        o["decoded_placement"] = {k: round(v, 5) for k, v in dec.items()}
        o["record_geo"] = g
        o["real_error_km_vs_record_geo"] = round(
            hav_km({"lat": g["lat"], "lng": g["lng"]}, dec), 1) if g else None
        near = []
        for i in rec.get("identifications", []):
            if i.get("lat"):
                gp = grid_forward(i["lat"], i["lng"])
                near.append((math.hypot(gp["x"] - pl["x"], gp["y"] - pl["y"]),
                             i.get("label"), i.get("status")))
        near.sort()
        o["placement_nearest_identifications"] = [
            {"residual_units": round(e, 1), "label": l, "status": st} for e, l, st in near[:3]]

    # какое место "сидит" не на identifications[0]
    off_index0 = []
    for pid, rec in places.items():
        pl = levant_of(rec)
        ids = [i for i in rec.get("identifications", []) if i.get("lat")]
        if not pl or not ids:
            continue
        scored = sorted(
            (math.hypot(grid_forward(i["lat"], i["lng"])["x"] - pl["x"],
                        grid_forward(i["lat"], i["lng"])["y"] - pl["y"]),
             i.get("label") or "", i)
            for i in ids)

        def err_of(i):
            gp = grid_forward(i["lat"], i["lng"])
            return math.hypot(gp["x"] - pl["x"], gp["y"] - pl["y"])
        top = ids[0]
        if scored[0][2] is not top and scored[0][0] <= 3 and err_of(top) > 3:
            off_index0.append({
                "id": pid,
                "placement": [pl["x"], pl["y"]],
                "sits_on": {"label": scored[0][2].get("label"),
                            "status": scored[0][2].get("status"),
                            "residual_units": round(scored[0][0], 2)},
                "identifications_0": {"label": top.get("label"),
                                      "status": top.get("status"),
                                      "residual_units": round(err_of(top), 2)},
            })
    n_checked = sum(1 for rec in places.values()
                    if levant_of(rec) and any(i.get("lat") for i in rec.get("identifications", [])))
    return {
        "method": ("дефект данных = остаток>10 ед. AND соседи точны (med<=6) AND "
                   "доля однонаправленных соседей <50%; иначе — деформация базы"),
        "summary": summary,
        "isolated_data_defects": outliers,
        "base_map_warps_not_defects": warps,
        "placement_off_index0": {
            "n_places_checked": n_checked,
            "n_off_index0": len(off_index0),
            "cases": off_index0,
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
    doc["grid_outlier_audit"] = (
        audit_grid_outliers(args.product) if args.product else
        {"status": "NOT_CHECKED", "reason": "--product не передан"}
    )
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
