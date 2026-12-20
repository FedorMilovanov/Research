#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
atlas_geo_placement_check.py — согласованность geo ↔ placements.levant в карточках Атласа.

Щель: scripts/atlas-data-check.js проверяет только диапазон geo.lat/lng
(§9.7, п. 8 досье Эммауса); расхождение geo ↔ placements не ловится —
именно так в Product уцелел дефект «точка (600,793) против geo = Калуния».

Метод проекции — сетка EMM-NOMOS (#666, признана COLLATOR в C.7 #677):
    x = 623 + (lng - 35.22) * 100
    y = 800 - (lat - 31.78) * 120
Масштаб: 1 ед. X ≈ 0.945 км, 1 ед. Y ≈ 0.921 км (широта ~31.8).

Использование:
    python3 scripts/atlas_geo_placement_check.py                # самопроверка
    python3 scripts/atlas_geo_placement_check.py <dir places>   # корпус
    python3 scripts/atlas_geo_placement_check.py <dir> 1.0      # допуск, ед.

Коды выхода: 0 — расхождений нет (или самопроверка PASS); 1 — есть расхождения;
2 — ошибка входа. Требования: только стандартная библиотека.
"""

import json
import math
import os
import sys

# --- сетка (EMM-NOMOS #666) ---
X0, LNG_K = 623.0, 100.0
Y0, LAT_K = 800.0, 120.0
KM_PER_UX = 0.945
KM_PER_UY = 0.921
DEFAULT_TOL = 1.0  # ед. карты; округление карточек даёт ~0.1–0.2


def project(lat, lng):
    """geo -> проекция (x, y) в сетке levant."""
    return X0 + (lng - 35.22) * LNG_K, Y0 - (lat - 31.78) * LAT_K


def check_dir(places_dir, tol=DEFAULT_TOL):
    """Сканирует *.json (кроме _index.json) в places_dir. Возвращает (ok, flagged, info)."""
    if not os.path.isdir(places_dir):
        raise FileNotFoundError(places_dir)
    ok, flagged, info = [], [], {"total": 0, "no_geo": 0, "no_placement": 0,
                                 "no_placement_total": 0, "no_pl_and_no_geo": 0,
                                 "other_families": {}, "unlocated": 0}
    for name in sorted(os.listdir(places_dir)):
        if not name.endswith(".json") or name == "_index.json":
            continue
        path = os.path.join(places_dir, name)
        with open(path, encoding="utf-8") as fh:
            card = json.load(fh)
        info["total"] += 1
        geo = card.get("geo") or {}
        placements = card.get("placements") or {}
        for fam in placements:
            if fam != "levant":
                info["other_families"][fam] = info["other_families"].get(fam, 0) + 1
        pl = placements.get("levant")
        has_pl = bool(pl and pl.get("x") is not None and pl.get("y") is not None)
        # Поправка COLLATOR (#677, коммит d349b36): «без placements.levant» —
        # это ВСЕ карточки без точки levant, включая карточки без geo;
        # прежний счётчик no_placement считал только карточки с geo.
        if not has_pl:
            info["no_placement_total"] += 1
        if not geo or geo.get("lat") is None or geo.get("lng") is None:
            info["no_geo"] += 1
            if not has_pl:
                info["no_pl_and_no_geo"] += 1
            continue
        if not has_pl:
            info["no_placement"] += 1
            continue
        px, py = project(geo["lat"], geo["lng"])
        dx, dy = px - pl["x"], py - pl["y"]
        dev = max(abs(dx), abs(dy))
        km = math.hypot(dx * KM_PER_UX, dy * KM_PER_UY)
        row = dict(file=name, id=card.get("id"), lat=geo["lat"], lng=geo["lng"],
                   x=pl["x"], y=pl["y"], px=round(px, 2), py=round(py, 2),
                   dx=round(dx, 2), dy=round(dy, 2), km=round(km, 2))
        (flagged if dev > tol else ok).append(row)
    flagged.sort(key=lambda r: -max(abs(r["dx"]), abs(r["dy"])))
    return ok, flagged, info


def selftest():
    """Проверки: точное попадание, округление Эммауса, исторический дефект."""
    fails = 0

    # 1) точный синтетический случай
    lat, lng = 31.78, 35.22
    x, y = project(lat, lng)
    if abs(x - 623) > 1e-9 or abs(y - 800) > 1e-9:
        print("FAIL: центр сетки не в (623,800)"); fails += 1

    # 2) текущий Эммаус: geo = Никополь -> (599.95, 792.88) против (600,793)
    x, y = project(31.8393, 34.989458)
    dev = max(abs(x - 600), abs(y - 793))
    if dev > DEFAULT_TOL:
        print(f"FAIL: текущий emmaus должен проходить, а отклонение {dev:.2f}"); fails += 1

    # 3) исторический дефект: geo = Калуния против точки (600,793)
    x, y = project(31.79289, 35.16419)
    dev = max(abs(x - 600), abs(y - 793))
    if dev <= DEFAULT_TOL:
        print(f"FAIL: исторический дефект должен ловиться, а отклонение {dev:.2f}"); fails += 1

    # 4) инвариант проекции: обратный ход
    x, y = project(31.77667, 35.22750)
    lng = (x - X0) / LNG_K + 35.22
    lat = (Y0 - y) / LAT_K + 31.78
    if abs(lng - 35.22750) > 1e-9 or abs(lat - 31.77667) > 1e-9:
        print("FAIL: обратный ход проекции"); fails += 1

    print("self-test:", "PASS" if fails == 0 else f"FAIL ({fails})")
    return 0 if fails == 0 else 1


def main(argv):
    if len(argv) <= 1:
        return selftest()
    places_dir = argv[1]
    tol = float(argv[2]) if len(argv) > 2 else DEFAULT_TOL
    try:
        ok, flagged, info = check_dir(places_dir, tol)
    except FileNotFoundError as exc:
        print(f"нет каталога: {exc}", file=sys.stderr)
        return 2
    print(f"карточек: {info['total']}; с geo+placements.levant: {len(ok) + len(flagged)}; "
          f"без geo: {info['no_geo']}; без placements.levant: {info['no_placement_total']} "
          f"(с geo: {info['no_placement']}; без обоих полей: {info['no_pl_and_no_geo']})")
    if info["other_families"]:
        print("другие семейства placements:", info["other_families"])
    print(f"допуск: {tol} ед. (≈{tol * KM_PER_UX:.2f} км по X)\n")
    if not flagged:
        print("расхождений нет")
        return 0
    print(f"РАСХОЖДЕНИЯ ({len(flagged)}):")
    print(f"{'файл':32s} {'id':18s} {'geo->проекция':24s} {'placements':12s} {'dx':>7s} {'dy':>7s} {'км':>6s}")
    for r in flagged:
        print(f"{r['file'][:32]:32s} {str(r['id'])[:18]:18s} "
              f"({r['px']},{r['py']})".ljust(24) + f" ({r['x']},{r['y']})".ljust(12) +
              f"{r['dx']:>7.2f} {r['dy']:>7.2f} {r['km']:>6.2f}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
