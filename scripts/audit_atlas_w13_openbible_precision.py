#!/usr/bin/env python3
"""Read-only, pinned audit of W13's OpenBible-sourced region precision values.

The script deliberately checks one historical Product snapshot and one OpenBible
snapshot. It does not fetch, mutate, enrich, promote, or publish anything.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

PRODUCT_COMMIT = "c0200e456a509fc445cf3243c86ef641698e2123"
OPENBIBLE_COMMIT = "7eb18a5ee62f27b9b93bd6689ea272d76dd23b8f"
OPENBIBLE_MODERN_SHA256 = "da731f6e110bac4ea66a9f037a0a31cfb11c4f1efc1206aa9e109092b2c60087"

W13_ROUTE = "public/karty/avraam/atlas-w13/route-1d0708dfd4909c48.json"
W13_ENGINE = "public/karty/avraam/atlas-w13/66c6ad36a9d15d33-map-engine.js"
W13_INTEGRITY = "public/karty/avraam/atlas-w13/integrity.json"
AVRAAM_COMPONENT = "src/components/karty/avraam/AvraamMap.astro"
AVRAAM_PAGE = "src/pages/karty/avraam/index.astro"
EDITION_META = "docs/atlas/avraam-edition.json"
ENRICH_SCRIPT = "scripts/atlas-enrich-places.js"

EARTH_RADIUS_METERS = 6_371_008.8
EXPECTED_W13_READING_COUNT = 5
EXPECTED_REGION_SLUGS = {"urartu", "south-of-the-lisan", "north-of-the-dead-sea"}


class AuditError(RuntimeError):
    """Raised when the pinned input or a required invariant does not match."""


def git_head(root: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise AuditError(f"not a readable Git checkout: {root}") from exc
    return result.stdout.strip()


def require_clean_paths(root: Path, paths: list[str]) -> None:
    result = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain=v1", "--untracked-files=all", "--", *paths],
        check=True,
        capture_output=True,
        text=True,
    )
    if result.stdout.strip():
        raise AuditError(f"pinned input paths are dirty in {root}:\n{result.stdout}")


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AuditError(f"cannot parse JSON: {path}") from exc
    if not isinstance(value, dict):
        raise AuditError(f"expected a JSON object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    try:
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            value = json.loads(line)
            if not isinstance(value, dict):
                raise AuditError(f"expected an object at {path}:{line_number}")
            records.append(value)
    except (OSError, json.JSONDecodeError) as exc:
        raise AuditError(f"cannot parse JSONL: {path}") from exc
    return records


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def find_feature(geojson: dict[str, Any], feature_id: str, context: str) -> dict[str, Any]:
    features = geojson.get("features")
    require(isinstance(features, list), f"{context}: GeoJSON has no feature list")
    matches = [
        feature
        for feature in features
        if isinstance(feature, dict)
        and isinstance(feature.get("properties"), dict)
        and feature["properties"].get("id") == feature_id
    ]
    require(len(matches) == 1, f"{context}: expected one feature {feature_id!r}, got {len(matches)}")
    return matches[0]


def polygon_outer_vertices(geometry: dict[str, Any], context: str) -> list[tuple[float, float]]:
    geometry_type = geometry.get("type")
    coordinates = geometry.get("coordinates")
    if geometry_type == "Polygon":
        polygons = [coordinates]
    elif geometry_type == "MultiPolygon":
        polygons = coordinates
    else:
        raise AuditError(f"{context}: expected Polygon/MultiPolygon, got {geometry_type!r}")

    vertices: list[tuple[float, float]] = []
    for polygon in polygons:
        require(isinstance(polygon, list) and polygon, f"{context}: malformed polygon")
        outer_ring = polygon[0]
        require(isinstance(outer_ring, list) and outer_ring, f"{context}: missing outer ring")
        for coordinate in outer_ring:
            require(
                isinstance(coordinate, list)
                and len(coordinate) >= 2
                and isinstance(coordinate[0], (int, float))
                and isinstance(coordinate[1], (int, float)),
                f"{context}: malformed coordinate {coordinate!r}",
            )
            vertices.append((float(coordinate[0]), float(coordinate[1])))
    require(bool(vertices), f"{context}: no outer-ring vertices")
    return vertices


def haversine_meters(a: tuple[float, float], b: tuple[float, float]) -> float:
    lon1, lat1 = a
    lon2, lat2 = b
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = phi2 - phi1
    delta_lambda = math.radians(lon2 - lon1)
    h = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    return 2 * EARTH_RADIUS_METERS * math.asin(min(1.0, math.sqrt(h)))


def one_region_role(roles: dict[str, Any], context: str) -> tuple[str, dict[str, Any]]:
    matches = [(name, value) for name, value in roles.items() if name in {"geometry", "isobands"}]
    require(len(matches) == 1, f"{context}: expected one geometry/isobands role, got {len(matches)}")
    name, value = matches[0]
    require(isinstance(value, dict) and isinstance(value.get("id"), str), f"{context}: malformed {name} role")
    return name, value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product-root", type=Path, required=True, help="clean Product checkout at the pinned commit")
    parser.add_argument("--openbible-root", type=Path, required=True, help="clean OpenBible checkout at the pinned commit")
    args = parser.parse_args()
    product = args.product_root.resolve()
    openbible = args.openbible_root.resolve()

    require(git_head(product) == PRODUCT_COMMIT, f"Product HEAD must be {PRODUCT_COMMIT}")
    require(git_head(openbible) == OPENBIBLE_COMMIT, f"OpenBible HEAD must be {OPENBIBLE_COMMIT}")
    require_clean_paths(
        product,
        [
            W13_ROUTE,
            W13_ENGINE,
            W13_INTEGRITY,
            AVRAAM_COMPONENT,
            AVRAAM_PAGE,
            EDITION_META,
            ENRICH_SCRIPT,
            "data/atlas/places/ur.json",
            "data/atlas/places/sodom.json",
            "data/atlas/places/zoar.json",
        ],
    )
    require_clean_paths(openbible, ["readme.md", "schemas/modern.json", "data/modern.jsonl", "geometry"])

    modern_path = openbible / "data/modern.jsonl"
    require(sha256(modern_path) == OPENBIBLE_MODERN_SHA256, "OpenBible modern.jsonl SHA-256 does not match the pin")
    modern_records = read_jsonl(modern_path)
    modern_by_slug: dict[str, list[dict[str, Any]]] = {}
    for record in modern_records:
        slug = record.get("url_slug")
        if isinstance(slug, str):
            modern_by_slug.setdefault(slug, []).append(record)
    require(len(modern_records) == 1596, "unexpected OpenBible modern record count")

    route_path = product / W13_ROUTE
    engine_path = product / W13_ENGINE
    component_path = product / AVRAAM_COMPONENT
    page_path = product / AVRAAM_PAGE
    integrity = read_json(product / W13_INTEGRITY)
    route_asset_name = Path(W13_ROUTE).name
    engine_asset_name = Path(W13_ENGINE).name
    require(sha256(route_path) == integrity.get(route_asset_name), "W13 route asset fails integrity.json")
    require(sha256(engine_path) == integrity.get(engine_asset_name), "W13 map engine fails integrity.json")

    component = component_path.read_text(encoding="utf-8")
    page = page_path.read_text(encoding="utf-8")
    require(route_asset_name in component and "/karty/avraam/atlas-w13/" + route_asset_name in component,
            "AvraamMap.astro does not load the pinned W13 route")
    require(engine_asset_name in component and "/karty/avraam/atlas-w13/" + engine_asset_name in component,
            "AvraamMap.astro does not load the pinned W13 engine")
    require("AvraamMap" in page, "Avraam route page does not include AvraamMap")

    engine = engine_path.read_text(encoding="utf-8")
    require(re.search(r"q\.accuracyMeters\s*\?\s*'Погрешность до", engine) is not None,
            "W13 engine no longer renders the accuracyMeters upper-bound phrase")
    require("const km=q.accuracyMeters/1000" in engine, "W13 engine no longer converts accuracyMeters to kilometres")
    require("if(km)ellipse(km*" in engine, "W13 engine no longer draws an accuracyMeters ellipse")
    require("const radii=ends.map(({q})=>q.accuracyMeters/1000)" in engine,
            "W13 engine no longer uses accuracyMeters in its comparison-radius calculation")

    edition = read_json(product / EDITION_META)
    require(edition.get("selected") == "W13", "edition metadata does not select W13")

    enrich = (product / ENRICH_SCRIPT).read_text(encoding="utf-8")
    function_match = re.search(r"function precisionToMeters\(precision\)\s*\{(?P<body>.*?)\n\}", enrich, re.S)
    require(function_match is not None, "cannot locate atlas-enrich-places.js precisionToMeters")
    precision_function = function_match.group("body")
    require("precision.type" in precision_function and ".meters" not in precision_function,
            "precisionToMeters no longer has the inspected type-only input")
    region_fallback_match = re.search(r"\bregion\s*:\s*(\d+)\b", precision_function)
    require(region_fallback_match is not None, "cannot locate the region precision fallback")
    region_fallback_meters = int(region_fallback_match.group(1))

    route = read_json(route_path)
    readings: list[tuple[str, dict[str, Any]]] = []
    for place in route.get("places", []):
        place_id = place.get("id")
        for reading in place.get("readings", []):
            if isinstance(reading, dict) and "accuracyMeters" in reading:
                readings.append((place_id, reading))
    require(len(readings) == EXPECTED_W13_READING_COUNT, f"expected 5 W13 readings with accuracyMeters, got {len(readings)}")

    openbible_refs: dict[str, int] = Counter()
    region_extents_km: dict[str, float] = {}
    radius_values: Counter[int] = Counter()
    catalog_matches = 0
    for place_id, reading in readings:
        value = reading.get("accuracyMeters")
        require(isinstance(value, (int, float)) and not isinstance(value, bool), f"{place_id}: non-numeric accuracyMeters")
        radius_values[int(value)] += 1

        sources = reading.get("sources")
        require(isinstance(sources, list) and len(sources) == 1, f"{place_id}: expected one source ref")
        ref = sources[0].get("ref") if isinstance(sources[0], dict) else None
        match = re.search(r"OpenBible\.info geo: .*?→\s*([a-z0-9-]+)\s*$", ref or "")
        require(match is not None, f"{place_id}: not an OpenBible source ref: {ref!r}")
        slug = match.group(1)
        openbible_refs[slug] += 1
        source_rows = modern_by_slug.get(slug, [])
        require(len(source_rows) == 1, f"expected one OpenBible row for {slug}, got {len(source_rows)}")
        source = source_rows[0]
        precision = source.get("precision", {})
        require(precision.get("type") == "region", f"{slug}: expected precision.type=region")
        require(precision.get("description") == "point in region", f"{slug}: unexpected precision description")
        require("meters" not in precision, f"{slug}: source unexpectedly has precision.meters")
        require("radius_geometry_id" not in precision, f"{slug}: source unexpectedly has radius_geometry_id")

        roles = source.get("geojson_roles", {})
        require("precision_radius" not in roles, f"{slug}: source unexpectedly has a precision_radius role")
        require("representative_point" in roles, f"{slug}: source has no representative_point role")
        geometry_role, geometry_spec = one_region_role(roles, slug)
        geojson_file = source.get("geojson_file")
        require(isinstance(geojson_file, str) and Path(geojson_file).name == geojson_file,
                f"{slug}: malformed geojson_file")
        geojson = read_json(openbible / "geometry" / geojson_file)

        point_spec = roles["representative_point"]
        point_feature = find_feature(geojson, point_spec["id"], slug)
        point_coords = point_feature.get("geometry", {}).get("coordinates")
        lon, lat = (float(part) for part in source["lonlat"].split(","))
        require(
            isinstance(point_coords, list)
            and len(point_coords) >= 2
            and math.isclose(float(point_coords[0]), lon, abs_tol=1e-9)
            and math.isclose(float(point_coords[1]), lat, abs_tol=1e-9),
            f"{slug}: representative_point does not match source lonlat",
        )
        require(
            math.isclose(float(reading.get("lng")), lon, abs_tol=1e-9)
            and math.isclose(float(reading.get("lat")), lat, abs_tol=1e-9),
            f"{place_id}/{slug}: W13 reading is not the OpenBible representative point",
        )

        region_feature = find_feature(geojson, geometry_spec["id"], slug)
        vertices = polygon_outer_vertices(region_feature.get("geometry", {}), slug)
        max_vertex_distance = max(haversine_meters((lon, lat), vertex) for vertex in vertices)
        region_extents_km[slug] = max_vertex_distance / 1000

        card_path = product / "data" / "atlas" / "places" / f"{place_id}.json"
        card = read_json(card_path)
        matching_idents = [
            ident
            for ident in card.get("identifications", [])
            if ident.get("status") == reading.get("status")
            and ident.get("label") == reading.get("label")
            and ident.get("lat") == reading.get("lat")
            and ident.get("lng") == reading.get("lng")
            and ident.get("accuracyMeters") == value
            and ident.get("sources") == sources
        ]
        require(len(matching_idents) == 1, f"{place_id}/{slug}: W13 value does not uniquely match the current canonical card")
        catalog_matches += 1

        require(value == region_fallback_meters,
                f"{place_id}/{slug}: W13 value {value} differs from region fallback {region_fallback_meters}")

    require(set(openbible_refs) == EXPECTED_REGION_SLUGS, f"unexpected OpenBible slug set: {sorted(openbible_refs)}")
    require(all(count > 0 for count in openbible_refs.values()), "one expected OpenBible slug was not read")
    require(radius_values == Counter({25_000: EXPECTED_W13_READING_COUNT}),
            f"unexpected W13 accuracyMeters distribution: {dict(radius_values)}")
    require(catalog_matches == EXPECTED_W13_READING_COUNT, "not all W13 readings match canonical Product cards")

    print(f"Product HEAD: {PRODUCT_COMMIT}")
    print(f"OpenBible HEAD: {OPENBIBLE_COMMIT}")
    print(f"OpenBible modern.jsonl SHA-256: {OPENBIBLE_MODERN_SHA256}")
    print("W13 route/engine integrity.json: PASS")
    print("AvraamMap.astro loads the W13 route and engine; route page includes the component: PASS")
    print("W13 engine reads accuracyMeters for ‘Погрешность до’, ellipse drawing, and comparison radii: PASS")
    print(f"Edition metadata: selected={edition.get('selected')}; production={edition.get('production', 'not recorded')}")
    print(f"W13 readings with accuracyMeters: {len(readings)} across {len({place for place, _ in readings})} cards")
    print(f"Values: {dict(sorted(radius_values.items()))}; exact current-card matches: {catalog_matches}/{len(readings)}")
    print("OpenBible sources:")
    for slug in sorted(openbible_refs):
        source = modern_by_slug[slug][0]
        print(
            f"  {slug}: type={source['precision']['type']!r}; description={source['precision']['description']!r}; "
            "meters=ABSENT; radius_geometry_id=ABSENT; precision_radius=ABSENT; "
            f"region_role={one_region_role(source['geojson_roles'], slug)[0]!r}; "
            f"farthest outer-ring vertex from representative point={region_extents_km[slug]:.2f} km"
        )
    print(f"Product precisionToMeters fallback: region={region_fallback_meters} m")
    print("Interpretive boundary: source rows contain regional geometry, not a 25 km source radius; no live deployment checked.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AuditError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
