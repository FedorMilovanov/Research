#!/usr/bin/env python3
"""Проверка трёх текстовых слоёв пилота v2 в 15_invocavit_1522_scenario_v2_edit_plan.md.

Читает файл, вынимает блоки display_text / source_text / tts_text и проверяет
правила решения владельца для слоя синтеза. Ничего не пишет и не меняет.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE / "15_invocavit_1522_scenario_v2_edit_plan.md"

BLOCK_RE = re.compile(
    r"\*\*(display_text|source_text|tts_text)\*\*\s*\n```text\n(.*?)\n```",
    re.S,
)
HEADING_RE = re.compile(r"^### (9\.\d+\. Блок [A-Z0-9]+[^\n]*)", re.M)
COMBINING = "\u0301"
VOWELS = "аеёиоуыэюя"
FORBIDDEN_PAIRS = ("…", "—!", "!—", "?—", "—?", "?!", "!?", "…—", "—…")


def current_block(text: str, pos: int) -> str:
    last = "без заголовка"
    for m in HEADING_RE.finditer(text):
        if m.start() < pos:
            last = m.group(1).split()[2]
    return last


def check(text: str) -> list[str]:
    problems: list[str] = []
    seen: set[tuple[str, str]] = set()
    lengths: dict[tuple[str, str], int] = {}

    for m in BLOCK_RE.finditer(text):
        layer, body = m.group(1), m.group(2)
        block = current_block(text, m.start())
        key = (block, layer)
        if key in seen:
            problems.append(f"{block}/{layer}: блок объявлен дважды")
        seen.add(key)
        lengths[key] = len(body)

        if not body.strip():
            problems.append(f"{block}/{layer}: пустой блок")
        if len(body) > 1500:
            problems.append(f"{block}/{layer}: {len(body)} знаков > 1500")
        if layer == "tts_text":
            if re.search(r"[0-9]", body):
                problems.append(f"{block}/{layer}: сырые цифры")
            if re.search(r"[A-Za-z]", body):
                problems.append(f"{block}/{layer}: латиница")
            if "+" in body:
                problems.append(f"{block}/{layer}: знак + (запрещённый оверрайд)")
            for pair in FORBIDDEN_PAIRS:
                if pair in body:
                    problems.append(f"{block}/{layer}: «коктейль» {pair!r}")
            if ";" in body:
                problems.append(f"{block}/{layer}: точка с запятой")
            if "  " in body:
                problems.append(f"{block}/{layer}: двойной пробел")
            if re.search(r"[а-яё][A-Za-z]|[A-Za-z][а-яё]", body):
                problems.append(f"{block}/{layer}: смесь кириллицы и латиницы в слове")

        for i, ch in enumerate(body):
            if ch != COMBINING:
                continue
            if i == 0 or body[i - 1].lower() not in VOWELS:
                problems.append(
                    f"{block}/{layer}: метка U+0301 не на гласной "
                    f"({body[max(0, i - 12):i + 3]!r})"
                )
        if "бро" + COMBINING + "ня" in body:
            problems.append(f"{block}/{layer}: запрещённая метка «бро́ня» (другое слово)")
    if not seen:
        problems.append("в файле не найдено ни одного блока трёх слоёв")
    return problems, lengths


def main() -> int:
    text = PLAN.read_text(encoding="utf-8")
    problems, lengths = check(text)
    tts = {k: v for k, v in lengths.items() if k[1] == "tts_text"}
    print(f"Файл: {PLAN.name}")
    print(f"Блоков tts_text: {len(tts)}; максимум знаков: {max(tts.values()) if tts else 0}")
    if problems:
        print("ПРОБЛЕМЫ:")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: все блоки проходят правила слоя синтеза")
    return 0


if __name__ == "__main__":
    sys.exit(main())
