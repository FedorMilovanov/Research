#!/usr/bin/env python3
"""Собрать RESEARCH/OPEN_HOLDS.md — сводку незакрытых HOLD-ов реестров.

Читает source-registry и claim-ledger, пишет Markdown-зеркало. Реестры не меняет.
Запуск:  python3 scripts/render_hold_ledger.py

Зеркало нужно затем, чтобы расхождение между тем, что заявлено в досье, и тем, что
действительно не проверено, было видно в один взгляд: HOLD, о котором забыли, — это
дыра, замаскированная под вывод.
"""

import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC_JSON = ROOT / "data" / "source-registry-v1.json"
CLM_JSON = ROOT / "data" / "claim-ledger-v1.json"
OUT = ROOT / "RESEARCH" / "OPEN_HOLDS.md"

HOLD_GLOSS = [
    ("ARCHIVE_HOLD",
     "источник существует, но содержание недоступно: пейволл, закрытый архив, недоступная "
     "книга, файл, который не удалось открыть"),
    ("LOCATOR_HOLD",
     "цитата есть, а точного локатора нет или он не сверен с печатным изданием: нет страницы, "
     "столбца, номера строки"),
    ("EVIDENCE_HOLD",
     "свидетельству не хватает силы: источник не приобретён, содержание известно по "
     "вторичному пересказу, утверждение держится на одном косвенном свидетельстве"),
    ("RIGHTS_HOLD",
     "права на воспроизведение не выяснены: цитировать минимально необходимым объёмом, "
     "целиком текст не перепечатывать"),
    ("PUBLICATION_HOLD",
     "публикация приостановлена до отдельного решения по записи"),
]

ACTIONABLE = ("ARCHIVE_HOLD", "LOCATOR_HOLD", "EVIDENCE_HOLD")


def append_ids(out, label, rows):
    """Показать все ID компактно, чтобы можно было сверить их с реестром."""
    ids = sorted(row["id"] for row in rows)
    if ids:
        out.extend([f"**{label} ({len(ids)})**", ""])
        for start in range(0, len(ids), 5):
            out.append("- " + ", ".join(f"`{value}`" for value in ids[start:start + 5]))
        out.append("")


def main():
    sources = json.loads(SRC_JSON.read_text(encoding="utf-8"))["sources"]
    claims = json.loads(CLM_JSON.read_text(encoding="utf-8"))["claims"]
    today = datetime.date.today().isoformat()

    src_counts = {k: 0 for k, _ in HOLD_GLOSS}
    clm_counts = {k: 0 for k, _ in HOLD_GLOSS}
    for rows, counts in ((sources, src_counts), (claims, clm_counts)):
        for row in rows:
            for hold in set(row.get("holds", [])):
                if hold not in counts:
                    raise ValueError(f"{row['id']} — неизвестное ограничение {hold!r}")
                counts[hold] += 1

    out = []
    out.append("# OPEN_HOLDS — открытые HOLD-ы реестров HYMNS_RESEARCH")
    out.append("")
    out.append(f"Файл собран скриптом `scripts/render_hold_ledger.py` из `data/source-registry-v1.json` "
               f"и `data/claim-ledger-v1.json`; сборка от {today}. **Вручную не править** — при изменении "
               f"реестров пересобрать: `python3 scripts/render_hold_ledger.py`.")
    out.append("")
    out.append("Смысл сводки: HOLD — это обещание, которое ещё не исполнено. Список ниже — перечень "
               "того, что в текстах рубрики **нельзя** выдавать за проверенное.")
    out.append("")
    out.append("## Что означает каждый вид")
    out.append("")
    for name, gloss in HOLD_GLOSS:
        out.append(f"- `{name}` — {gloss}.")
    out.append("")
    out.append("## Сводка")
    out.append("")
    out.append("| Вид | У источников | У тезисов |")
    out.append("|---|---|---|")
    for name, _ in HOLD_GLOSS:
        out.append(f"| `{name}` | {src_counts.get(name, 0)} | {clm_counts.get(name, 0)} |")
    out.append("")
    out.append("В каждой строке учитываются ID с явной отметкой в `holds`. "
               "Псевдонимы остаются отдельными записями. У одного ID может быть несколько ограничений. "
               "Отсутствие отметки само по себе не даёт разрешения на публикацию.")
    out.append("")

    for name in ACTIONABLE:
        ss = [s for s in sources if name in s.get("holds", [])]
        cc = [c for c in claims if name in c.get("holds", [])]
        out.append(f"## `{name}`")
        out.append("")
        if ss:
            out.append("**Источники**")
            out.append("")
            for s in sorted(ss, key=lambda x: x["id"]):
                out.append(f"- `{s['id']}` — {s['title']}  ")
                out.append(f"  доступ: `{s['accessState']}`, локатор: `{s['locatorState']}`, "
                           f"права: `{s['rightsState']}`")
            out.append("")
        if cc:
            out.append("**Тезисы**")
            out.append("")
            for c in sorted(cc, key=lambda x: x["id"]):
                out.append(f"- `{c['id']}` — {c['topic']}  ")
                out.append(f"  статус: `{c['claimStatus']}`")
            out.append("")

    out.extend(["## `PUBLICATION_HOLD`", ""])
    append_ids(out, "Источники", [s for s in sources if "PUBLICATION_HOLD" in s.get("holds", [])])
    append_ids(out, "Тезисы", [c for c in claims if "PUBLICATION_HOLD" in c.get("holds", [])])

    # publicationState and holds are independent axes in the root evidence policy.
    # An ID can occur on both axes. Preserve the explicit HOLD counts above.
    by_state = [s for s in sources if s.get("publicationState") == "BLOCKED"]
    by_flag = {s["id"] for s in sources if "PUBLICATION_HOLD" in s.get("holds", [])}
    overlap = {s["id"] for s in by_state} & by_flag
    out.extend(["## Статус публикации источников", ""])
    out.append(f"Число записей со статусом `BLOCKED` составляет {len(by_state)}. Из них также имеют "
               f"`PUBLICATION_HOLD` — {len(overlap)}. Всего записей с одним или обоими ограничениями — "
               f"{len(by_state) + len(by_flag) - len(overlap)}. "
               "Сводка выше считает только явные отметки в `holds`. "
               "Здесь перечислены ID со статусом `BLOCKED` независимо от этих отметок.")
    out.append("")
    append_ids(out, "Источники со статусом `BLOCKED`", by_state)

    rights = [s for s in sources if "RIGHTS_HOLD" in s.get("holds", [])]
    blocked = [s for s in rights if s.get("rightsState") == "PERMISSION_REQUIRED"
               and s.get("accessState") != "FULL_OBJECT_VERIFIED"]
    unknown = [s for s in rights if s.get("rightsState") == "RIGHTS_UNKNOWN"
               and s.get("accessState") != "FULL_OBJECT_VERIFIED"]
    shown = {s["id"] for s in blocked + unknown}
    out.append("## `RIGHTS_HOLD`: где права требуют отдельного решения")
    out.append("")
    if blocked:
        out.append(f"**Требуется разрешение, нет полной проверки источника ({len(blocked)})**")
        out.append("")
        for s in sorted(blocked, key=lambda x: x["id"]):
            out.append(f"- `{s['id']}` — {s['title']}  ")
            out.append(f"  доступ: `{s['accessState']}`, права: `{s['rightsState']}`")
        out.append("")
    append_ids(out, "Права не выяснены, нет полной проверки источника", unknown)
    append_ids(out, "Другие источники с ограничением прав", [s for s in rights if s["id"] not in shown])
    append_ids(out, "Тезисы", [c for c in claims if "RIGHTS_HOLD" in c.get("holds", [])])

    out.append("## Порядок закрытия")
    out.append("")
    out.append("1. HOLD снимается только после того, как сделано дело: источник прочитан, "
               "локатор сверен, права выяснены. Формулировки «проверено» без этого не пишутся.")
    out.append("2. При снятии HOLD правится и реестр, и зеркала; затем этот файл пересобирается.")
    out.append("3. Если дыру закрыть нельзя (архив недоступен), она остаётся в списке и "
               "прямо оговаривается в тексте рубрики.")
    out.append("")

    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"собрано: {OUT.relative_to(ROOT)}; "
          f"ARCHIVE={src_counts['ARCHIVE_HOLD']}/{clm_counts['ARCHIVE_HOLD']} "
          f"LOCATOR={src_counts['LOCATOR_HOLD']}/{clm_counts['LOCATOR_HOLD']} "
          f"EVIDENCE={src_counts['EVIDENCE_HOLD']}/{clm_counts['EVIDENCE_HOLD']} "
          f"RIGHTS={src_counts['RIGHTS_HOLD']}/{clm_counts['RIGHTS_HOLD']} "
          f"PUBLICATION={src_counts['PUBLICATION_HOLD']}/{clm_counts['PUBLICATION_HOLD']}")


if __name__ == "__main__":
    main()
