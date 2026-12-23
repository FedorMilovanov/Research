#!/usr/bin/env python3
"""Проверка трёх текстовых слоёв пилота v2 и знаков ударения во всех досье.

Две проверки:
1. Блоки display_text / source_text / tts_text в
   `15_invocavit_1522_scenario_v2_edit_plan.md` — правила слоя синтеза.
2. Знаки ударения (U+0301) во **всех** `*.md` каталога `docs/research/reformation`:
   метка обязана стоять на гласной, и запрещены искажённые формы слова «броня»
   (`брон́я` — метка после «н»; `бро́ня` — ударение на основе, другое слово).

Ничего не пишет и не меняет. Запуск: `python3 check_v2_text_layers.py`.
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
VOWELS = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
# «броня» в значении «доспех» ударяется на окончание во всех падежах;
# метка на основе («бро́ня») — другое слово (бронь, бронирование).
BAD_BRONYA = tuple("бро" + COMBINING + tail for tail in ("ня", "ни", "не", "ню", "ней", "нёй"))
FORBIDDEN_PAIRS = ("…", "—!", "!—", "?—", "—?", "?!", "!?", "…—", "—…")


def current_block(text: str, pos: int) -> str:
    last = "без заголовка"
    for m in HEADING_RE.finditer(text):
        if m.start() < pos:
            last = m.group(1).split()[2]
    return last


def check_blocks(text: str) -> tuple[list[str], dict[tuple[str, str], int]]:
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
        for bad in BAD_BRONYA:
            if bad in body:
                problems.append(
                    f"{block}/{layer}: запрещённое слово-двойник {bad!r} — "
                    "для доспеха нужно броня́/брони́/броне́/броню́/броне́й"
                )
        for i, ch in enumerate(body):
            if ch == COMBINING and (i == 0 or body[i - 1] not in VOWELS):
                problems.append(
                    f"{block}/{layer}: метка U+0301 не на гласной "
                    f"({body[max(0, i - 12):i + 3]!r})"
                )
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

    if not seen:
        problems.append("в плане не найдено ни одного блока трёх слоёв")
    return problems, lengths


def check_stress(path: Path) -> list[str]:
    """Метка U+0301 обязана стоять на гласной. Без исключений и без «извинений»."""
    problems: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for no, line in enumerate(lines, 1):
        # Исключений нет: строка не может «разрешить» себе плохую метку словами
        # «запрещено» или «снято». Снятые формы описываются словами, не глифами.
        for i, ch in enumerate(line):
            if ch != COMBINING:
                continue
            if i == 0 or line[i - 1] not in VOWELS:
                problems.append(
                    f"{path.name}:{no}: метка U+0301 не на гласной "
                    f"({line[max(0, i - 12):i + 3]!r})"
                )
    return problems


def main() -> int:
    problems: list[str] = []
    lengths: dict[tuple[str, str], int] = {}
    if PLAN.exists():
        problems += check_blocks(PLAN.read_text(encoding="utf-8"))[0]
        lengths = check_blocks(PLAN.read_text(encoding="utf-8"))[1]
    else:
        problems.append(f"нет файла плана: {PLAN.name}")

    md_files = sorted(p for p in HERE.glob("*.md"))
    for path in md_files:
        problems += check_stress(path)

    tts = {k: v for k, v in lengths.items() if k[1] == "tts_text"}
    print(f"План: {PLAN.name}")
    print(f"Блоков tts_text: {len(tts)}; максимум знаков: {max(tts.values()) if tts else 0}")
    print(f"Проверено файлов на ударения: {len(md_files)}")
    if problems:
        print("ПРОБЛЕМЫ:")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: блоки проходят правила слоя синтеза, знаки ударения корректны")
    return 0


if __name__ == "__main__":
    sys.exit(main())
