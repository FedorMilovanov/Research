#!/usr/bin/env python3
"""Тесты предохранителя `check_v2_text_layers.py` (read-only, без сети).

Проверки:
* текущие досье каталога проходят правила (положительный прогон);
* правила действительно ловят поломки (негативные прогоны): метка не на гласной,
  слово-двойник «бро́ня» в текстовом блоке, цифры и латиница в `tts_text`;
* «извинения» строкой не существует: слова «запрещено», «снято», «неверно»
  в той же строке не отменяют ошибку;
* скрипт запускается как контракт из `unittest`, а не только вручную.
"""
from __future__ import annotations

import unittest
from pathlib import Path

import check_v2_text_layers as layers

HERE = Path(__file__).resolve().parent
COMBINING = "\u0301"


class StressMarkerTests(unittest.TestCase):
    def test_current_dossiers_have_no_misplaced_markers(self) -> None:
        problems: list[str] = []
        for path in sorted(HERE.glob("*.md")):
            problems += layers.check_stress(path)
        self.assertEqual(problems, [], problems)

    def test_marker_after_consonant_is_rejected(self) -> None:
        tmp = HERE / "_stress_probe.md"
        try:
            tmp.write_text("брон" + COMBINING + "я\n", encoding="utf-8")
            problems = layers.check_stress(tmp)
        finally:
            tmp.unlink()
        self.assertTrue(any("не на гласной" in problem for problem in problems), problems)

    def test_marker_on_vowel_passes(self) -> None:
        tmp = HERE / "_stress_probe.md"
        try:
            tmp.write_text("броня" + COMBINING + ", брони" + COMBINING + "\n", encoding="utf-8")
            problems = layers.check_stress(tmp)
        finally:
            tmp.unlink()
        self.assertEqual(problems, [])

    def test_excuse_words_do_not_disable_the_check(self) -> None:
        """Главный урок B8: «(запрещено)» в строке не должно ничего разрешать."""
        tmp = HERE / "_stress_probe.md"
        try:
            tmp.write_text(
                "форма брон" + COMBINING + "я запрещена, это неверно и снято (другое слово)\n",
                encoding="utf-8",
            )
            problems = layers.check_stress(tmp)
        finally:
            tmp.unlink()
        self.assertTrue(problems, "строка с «извинением» прошла проверку — предохранитель обходится")


class BlockTests(unittest.TestCase):
    def test_current_plan_blocks_pass(self) -> None:
        text = layers.PLAN.read_text(encoding="utf-8")
        problems, lengths = layers.check_blocks(text)
        self.assertEqual(problems, [], problems)
        tts = {key: value for key, value in lengths.items() if key[1] == "tts_text"}
        self.assertEqual(len(tts), 4)
        self.assertLessEqual(max(tts.values()), 1500)

    def _plan_with(self, body: str, layer: str = "tts_text") -> str:
        return (
            "### 9.9. Блок X1 — контрольный\n\n"
            f"**{layer}**\n```text\n{body}\n```\n"
        )

    def test_word_sense_doublet_inside_block_is_rejected(self) -> None:
        problems, _ = layers.check_blocks(self._plan_with("надел бро" + COMBINING + "ня и вышел"))
        self.assertTrue(any("слово-двойник" in problem for problem in problems), problems)

    def test_correct_armour_word_passes_inside_block(self) -> None:
        problems, _ = layers.check_blocks(self._plan_with("надел броня" + COMBINING + " и вышел"))
        self.assertEqual(problems, [], problems)

    def test_digits_and_latin_inside_tts_block_are_rejected(self) -> None:
        problems, _ = layers.check_blocks(self._plan_with("шесть 1523 мартa Teüffel"))
        joined = " ".join(problems)
        self.assertIn("сырые цифры", joined)
        self.assertIn("латиница", joined)

    def test_misplaced_marker_inside_block_is_rejected(self) -> None:
        problems, _ = layers.check_blocks(self._plan_with("стол" + COMBINING + " и стул"))
        self.assertTrue(any("не на гласной" in problem for problem in problems), problems)


if __name__ == "__main__":
    unittest.main()
