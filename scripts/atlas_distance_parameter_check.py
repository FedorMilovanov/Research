#!/usr/bin/env python3
"""Проверка расстояний атласа на объявленность трёх параметров.

Правило (из эммаусской серии, см.
БИБЛЕЙСКИЙ АТЛАС/ATLAS_DISTANCE_PARAMETER_CHECK_2026-12-09.md):

    Любое расстояние должно нести три параметра —
    единицу, метрику (прямая / дорога) и начало отсчёта.
    Без всех трёх число не сопоставимо с другим числом,
    даже когда арифметика верна.

Скрипт не судит о локализациях и не меняет данные. Он отвечает на один
вопрос: сопоставимо ли предъявленное число с другим числом.

Запуск без аргументов — самопроверка на числах эммаусской серии.
"""

from __future__ import annotations

import json
import math
import sys

KM_PER_RAD = 6371.0088  # км, средний радиус Земли (гаверсинус)

# Античные единицы, м
UNIT_METRES = {
    "stadion_attic": 185.0,
    "stadion_olympic": 192.0,
    "stadion_chapter_8to1": 1478.5 / 8,  # выводится из вариантов Лк 24:13
    "roman_mile": 1478.5,
}

# Начала отсчёта «от Иерусалима», встречающиеся в досье §9.8
JERUSALEM_STARTS = {
    "jaffa_gate": (31.77667, 35.22750),
    "temple_mount": (31.776667, 35.234167),
    "beroea_temple": (31.77806, 35.23540),
}


def haversine_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lng1 = a
    lat2, lng2 = b
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lng2 - lng1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * KM_PER_RAD * math.asin(math.sqrt(h))


def declared_params(entry: dict) -> dict[str, bool]:
    """Какие из трёх параметров объявлены."""
    return {
        "unit": bool(entry.get("unit")),
        "metric": bool(entry.get("metric")),
        "start": bool(entry.get("start_ref")) or bool(entry.get("start_coords")),
    }


def check_entry(entry: dict) -> dict:
    """Проверить одну запись. Не бросает исключений на неполных данных."""
    missing = [k for k, ok in declared_params(entry).items() if not ok]
    out = {"id": entry.get("id"), "missing": missing}

    if missing:
        out["state"] = "NOT_COMPARABLE"
        out["note"] = "не объявлено: " + ", ".join(missing)
        return out

    metric = entry["metric"]
    if metric == "road":
        # Дорожных данных нет — честно отказываемся считать
        out["state"] = "ROAD_METRIC_UNSUPPORTED"
        out["note"] = "метрика объявлена как дорожная; данных о трассах нет"
        return out

    if metric != "straight":
        out["state"] = "UNKNOWN_METRIC"
        out["note"] = f"метрика {metric!r} не поддерживается"
        return out

    unit = entry["unit"]
    if unit not in UNIT_METRES:
        out["state"] = "UNKNOWN_UNIT"
        out["note"] = f"единица {unit!r} отсутствует в UNIT_METRES"
        return out

    dst = entry.get("distance")
    if dst is None:
        out["state"] = "NO_DISTANCE"
        return out

    km = haversine_km(tuple(entry["start_coords"]), tuple(entry["target_coords"]))
    declared_km = dst * UNIT_METRES[unit] / 1000.0
    deviation = km - declared_km
    out.update(
        state="OK",
        measured_km=round(km, 3),
        declared_km=round(declared_km, 3),
        deviation_km=round(deviation, 3),
        deviation_pct=round(deviation / declared_km * 100, 1) if declared_km else None,
    )
    return out


def start_point_sensitivity(entries: list[dict], unit: str) -> dict:
    """Разброс по выбору начала отсчёта для заданного набора целей.

    Возвращает True наличие неопределённости: если разброс по началам
    больше, чем различие между целями, порядок целей не определён.
    """
    unit_m = UNIT_METRES[unit]
    table = {}
    for name, target in entries:
        vals = {
            sname: haversine_km(coords, target) * 1000.0 / unit_m
            for sname, coords in JERUSALEM_STARTS.items()
        }
        table[name] = {
            "values": {k: round(v, 2) for k, v in vals.items()},
            "spread": round(max(vals.values()) - min(vals.values()), 2),
        }
    return table


def _self_test() -> int:
    failures = 0
    print("=== 1. Неполная запись не сопоставима ===")
    r = check_entry({"id": "no_params", "distance": 60})
    assert r["state"] == "NOT_COMPARABLE", r
    print(f"  state={r['state']}  missing={r['missing']}")

    print("\n=== 2. Дорожная метрика — отказ ===")
    r = check_entry({
        "id": "road_only", "metric": "road", "unit": "stadion_attic",
        "start_coords": [31.7767, 35.2342], "target_coords": [31.8393, 34.9895],
        "distance": 160,
    })
    assert r["state"] == "ROAD_METRIC_UNSUPPORTED", r
    print(f"  state={r['state']}")

    print("\n=== 3. Полная запись считается ===")
    r = check_entry({
        "id": "nicopolis_160", "metric": "straight", "unit": "stadion_chapter_8to1",
        "start_coords": [31.7767, 35.2342], "target_coords": [31.8393, 34.9895],
        "distance": 160,
    })
    assert r["state"] == "OK", r
    print(f"  измерено {r['measured_km']} км, объявлено {r['declared_km']} км, "
          f"отклонение {r['deviation_km']} км ({r['deviation_pct']}%)")
    assert 130.0 < r["measured_km"] / (UNIT_METRES['stadion_chapter_8to1'] / 1000) < 131.5

    print("\n=== 4. Чувствительность к началу отсчёта ===")
    table = start_point_sensitivity(
        [("Artas", (31.689167, 35.186111)), ("el-Qubeibeh", (31.839933, 35.13685))],
        "stadion_chapter_8to1",
    )
    for name, d in table.items():
        print(f"  {name:14s} {d['values']}  разброс {d['spread']} ст.")

    art = table["Artas"]["values"]
    qub = table["el-Qubeibeh"]["values"]
    closer_flips = set()
    for s in JERUSALEM_STARTS:
        a = abs(art[s] - 60)
        q = abs(qub[s] - 60)
        closer_flips.add("artas" if a < q else "qubeibeh")
    print(f"  кто ближе к 60 по началам: {sorted(closer_flips)}")
    assert len(closer_flips) > 1, "ожидался переворот порядка от выбора начала"
    print("  -> порядок целей НЕ определён выбором начала: INDETERMINATE_START_POINT")

    worst_spread = max(table["Artas"]["spread"], table["el-Qubeibeh"]["spread"])
    # Сравнивать надо не сами расстояния (они различаются на 4.5 стадия),
    # а РАЗЛИЧИЕ ОТКЛОНЕНИЙ от цели 60 — именно оно решает, кто «ближе».
    d_artas = abs(art["temple_mount"] - 60)
    d_qubeibeh = abs(qub["temple_mount"] - 60)
    gap = abs(d_artas - d_qubeibeh)
    print(f"  |Δ от 60|: Артас {d_artas:.2f}, Кубейбе {d_qubeibeh:.2f}, "
          f"различие {gap:.2f} ст.")
    print(f"  разброс по началам {worst_spread} ст. > различие {gap:.2f} ст.")
    assert worst_spread > gap, (worst_spread, gap)

    print("\nВсе проверки пройдены." if failures == 0 else "\nЕсть падения.")
    return 0 if failures == 0 else 1


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        path = argv[1]
        with open(path, encoding="utf-8") as fh:
            payload = json.load(fh)
        rows = [check_entry(e) for e in payload.get("distances", [])]
        not_ok = [r for r in rows if r["state"] != "OK"]
        print(json.dumps({"checked": len(rows), "ok": len(rows) - len(not_ok),
                          "not_ok": not_ok}, ensure_ascii=False, indent=2))
        return 0 if not not_ok else 1
    return _self_test()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
