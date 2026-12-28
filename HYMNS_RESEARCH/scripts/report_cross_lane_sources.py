#!/usr/bin/env python3
"""Сверка реестров источников между ветвями: одна страница — сколько ID.

Зачем. Три исследовательские полосы (CRIT-004, HYMH-004, PHOS-009/PHOS-VE) независимо
регистрировали одни и те же страницы и сканы. При слиянии в main это даёт либо удвоение
источников, либо (хуже) два разных ID для одного свидетеля, на которые ссылаются разные
тезисы, — и тогда «сколько у нас источников» перестаёт означать что-либо.

Что делает. Читает любое число файлов `source-registry-v1.json`, группирует записи по
нормализованному URL и печатает группы, где на одну страницу приходится больше одного ID.
Помечает, какие ID новые относительно первого файла (обычно это реестр main), и какие
ветви в группе участвуют. Ничего не пишет и не правит: это отчёт, а решение принимает
человек (и фиксируется в `data/source-aliases-v1.json`).

Использование:
    python3 SUNO_HYMNS/scripts/report_cross_lane_sources.py \
        main=path/to/source-registry-v1.json \
        crit=path/to/source-registry-v1.json \
        hymh004=path/to/source-registry-v1.json \
        phosve=path/to/source-registry-v1.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def load(path: Path) -> dict[str, dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return {s["id"]: s for s in payload.get("sources", [])}


def url_of(source: dict) -> str:
    return (source.get("url") or "").strip().rstrip("/").lower()


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    lanes: list[tuple[str, dict[str, dict]]] = []
    for arg in argv:
        if "=" not in arg:
            print(f"expected label=path, got {arg!r}", file=sys.stderr)
            return 2
        label, path = arg.split("=", 1)
        p = Path(path)
        if not p.exists():
            print(f"no such file: {p}", file=sys.stderr)
            return 2
        lanes.append((label, load(p)))

    base_label, base = lanes[0]
    by_url: dict[str, dict[str, list[str]]] = {}
    for label, sources in lanes:
        for sid, source in sources.items():
            u = url_of(source)
            if u:
                by_url.setdefault(u, {}).setdefault(label, []).append(sid)

    print(f"полос: {len(lanes)}; базовый реестр: {base_label} ({len(base)} источников)")
    for label, sources in lanes:
        new = len(set(sources) - set(base))
        print(f"  {label:<12} {len(sources):>4} источников, {new:>4} новых относительно {base_label}")
    union = set().union(*[set(s) for _, s in lanes])
    print(f"  union ID: {len(union)}")

    groups = []
    for u, per_lane in sorted(by_url.items()):
        ids = sorted({i for v in per_lane.values() for i in v})
        if len(ids) > 1:
            groups.append((u, ids, per_lane))
    print(f"\nстраниц с более чем одним ID: {len(groups)}\n")

    cross_lane = 0
    for u, ids, per_lane in groups:
        new_ids = [i for i in ids if i not in base]
        involved = [f"{label}({len(v)})" for label, v in per_lane.items() if v]
        flag = ""
        if len(per_lane) > 1 and new_ids:
            cross_lane += 1
            flag = "  <-- межполосный дубль"
        print(f"{u[:88]}{flag}")
        print(f"    ID: {', '.join(ids)}")
        print(f"    полосы: {', '.join(involved)}")
    print(f"\nмежполосных дублей (в группе >1 полосы и есть новый ID): {cross_lane}")
    print("Разрешение: объявить пару в data/source-aliases-v1.json (alias -> canonical), "
          "а не удалять запись: на неё уже могут ссылаться тезисы другой полосы.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
