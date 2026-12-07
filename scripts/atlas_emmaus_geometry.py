#!/usr/bin/env python3
"""Reproducible great-circle geometry for the Emmaus candidate set.

Read-only. Prints a table and (with --json) machine-readable output.
The reference frame is the Herodian/Second-Temple precinct (Temple Mount),
because the ancient road distances are measured from the city, not from a
suburb; the caveat that a great-circle arc is not an ancient road length is
carried explicitly in the report.

Stadium length: 1 Hellenistic/Roman stadion is conventionally 185 m; the
Olympic/Ptolemaic value of 177.6 m is given as an alternate so the reader can
see how sensitive the fit is.
"""
from __future__ import annotations

import argparse
import json
from math import asin, cos, radians, sin, sqrt

EARTH_KM = 6371.0088
# Second-Temple precinct (Temple Mount), not a modern suburb.
REFERENCE = (31.7780, 35.2354)
STADIUM_M = 185.0
STADIUM_M_ALT = 177.6

CANDIDATES = {
    "emmaus-nicopolis": {"label": "Emmaus-Nicopolis (Imwas)", "lat": 31.8393, "lng": 34.989458},
    "qubeibeh": {"label": "El-Qubeibeh", "lat": 31.839933, "lng": 35.13685},
    "abu-ghosh": {"label": "Abu Ghosh", "lat": 31.80742, "lng": 35.107541},
    "qalunya": {"label": "Qalunya (Motza / Colonia)", "lat": 31.79289, "lng": 35.16419},
    "artas": {"label": "Artas", "lat": 31.689167, "lng": 35.186111},
    "khirbet-khamasa": {"label": "Khirbet Khamasa", "lat": 31.70639, "lng": 35.10816},
}

READING_TARGETS = {"sixty": 60, "one-hundred-sixty": 160}


def haversine_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lon1 = map(radians, a)
    lat2, lon2 = map(radians, b)
    h = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_KM * asin(sqrt(h))


def build() -> dict:
    rows = []
    for key, item in CANDIDATES.items():
        km = haversine_km(REFERENCE, (item["lat"], item["lng"]))
        rows.append(
            {
                "id": key,
                "label": item["label"],
                "lat": item["lat"],
                "lng": item["lng"],
                "km": round(km, 2),
                "stadia_185": round(km * 1000 / STADIUM_M, 1),
                "stadia_177_6": round(km * 1000 / STADIUM_M_ALT, 1),
            }
        )
    rows.sort(key=lambda r: r["km"])
    return {
        "reference": {"label": "Second-Temple precinct (Temple Mount)", "lat": REFERENCE[0], "lng": REFERENCE[1]},
        "stadiumMetres": {"primary": STADIUM_M, "alternate": STADIUM_M_ALT},
        "readingTargetsKm": {
            name: {"m185": round(count * STADIUM_M / 1000, 2), "m177_6": round(count * STADIUM_M_ALT / 1000, 2)}
            for name, count in READING_TARGETS.items()
        },
        "candidates": rows,
        "caveat": (
            "Great-circle arc is not ancient road length. For Emmaus-Nicopolis the Roman road figure "
            "is ~19 Roman miles from Jerusalem (about 28-30 km), so the arc understates the road; "
            "the 160-stadia fit for Nicopolis holds on the road, not on the straight line."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    data = build()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    print(f"reference: {data['reference']['label']} ({data['reference']['lat']}, {data['reference']['lng']})")
    print("stadion: 185 m primary, 177.6 m alternate")
    print()
    print(f"{'candidate':34s} {'km':>6s} {'stad@185':>9s} {'stad@177.6':>11s}")
    for row in data["candidates"]:
        print(f"{row['label']:34s} {row['km']:6.2f} {row['stadia_185']:9.1f} {row['stadia_177_6']:11.1f}")
    print()
    for name, value in data["readingTargetsKm"].items():
        print(f"reading target {name:18s} = {value['m185']:.2f} km (185 m) / {value['m177_6']:.2f} km (177.6 m)")
    print()
    print("caveat:", data["caveat"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
