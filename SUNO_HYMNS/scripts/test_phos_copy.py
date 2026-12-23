"""Regression probes for PHOS publication-copy gates; never alter the source tree."""
from __future__ import annotations

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

from check_copy_lengths import (
    PHOS_COUNT_SITES, SUNO, check_phos_lengths, description,
    phos_counts, pinned, rewrite_phos_counts,
)
from check_youtube_markup import check


class PhosCopyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in PHOS_COUNT_SITES:
            shutil.copyfile(SUNO / name, self.root / name)

    def read(self, name):
        return (self.root / name).read_text(encoding="utf-8")

    def change(self, name, old, new, count=1):
        content = self.read(name)
        self.assertIn(old, content)
        (self.root / name).write_text(content.replace(old, new, count), encoding="utf-8")

    def problems(self):
        problems = []
        with contextlib.redirect_stdout(io.StringIO()):
            check_phos_lengths(problems, self.root)
        return problems

    def snapshot(self):
        return {p.name: p.read_bytes() for p in self.root.iterdir()}

    def sync(self):
        counts = phos_counts(self.root)
        for name in PHOS_COUNT_SITES:
            path = self.root / name
            path.write_text(rewrite_phos_counts(name, self.read(name), counts), encoding="utf-8")

    def test_baseline_and_read_only(self):
        before = self.snapshot()
        self.assertEqual(self.problems(), [])
        self.assertEqual(before, self.snapshot())
        self.assertTrue(all(not check(t) for t in (description("PHOS-001", self.root), *pinned("PHOS-001", self.root))))

    def test_dutch_legacy_instruction_block(self):
        src = (SUNO / "DUTCH-005_YOUTUBE.md").read_text(encoding="utf-8")
        legacy_body = src.split("## 2.", 1)[1].split(chr(96)*3 + "text\n", 1)[1].split("\n" + chr(96)*3, 1)[0]
        self.assertEqual(description("DUTCH-005"), legacy_body)
        self.assertTrue(all(not check(t) for t in (legacy_body, *pinned("DUTCH-005"))))

    def test_extra_description_block(self):
        name = "PHOS-001_YOUTUBE.md"
        self.change(name, "## 3.", chr(96)*3 + "text\nextra\n" + chr(96)*3 + "\n\n## 3.")
        self.assertTrue(any("exactly one" in p for p in self.problems()))

    def test_stale_description_count(self):
        name = "PHOS-001_YOUTUBE.md"
        n = phos_counts(self.root)[0]
        self.change(name, f"{n} знаков,", f"{n+1} знаков,")
        self.assertTrue(any("stale" in p for p in self.problems()))

    def test_stale_ledger_count(self):
        n = phos_counts(self.root)[0]
        self.change("STATUS_LEDGER.md", f"({n} chars)", f"({n+1} chars)")
        self.assertTrue(any("STATUS_LEDGER.md" in p for p in self.problems()))

    def test_missing_count(self):
        n = phos_counts(self.root)[0]
        self.change("PHOS-001_YOUTUBE.md", f"- [x] {n} ", "- [x] ")
        self.assertTrue(any("exactly one" in p for p in self.problems()))

    def test_duplicate_count(self):
        name = "PHOS-001_YOUTUBE.md"
        line = next(x for x in self.read(name).splitlines() if x.startswith("- [x] ") and "внутри диапазона" in x)
        self.change(name, line, line + "\n" + line)
        self.assertTrue(any("found 2" in p for p in self.problems()))

    def test_missing_description(self):
        self.change("PHOS-001_YOUTUBE.md", "## 2.", "## 7.")
        self.assertTrue(any("section 2" in p for p in self.problems()))

    def test_extra_pin(self):
        name = "PHOS-001_PINNED.md"
        with (self.root / name).open("a", encoding="utf-8") as f:
            f.write("\n" + chr(96)*3 + "text\nextra\n" + chr(96)*3 + "\n")
        self.assertTrue(any("exactly two" in p for p in self.problems()))

    def test_range_even_after_sync(self):
        name = "PHOS-001_YOUTUBE.md"
        body = description("PHOS-001", self.root)
        self.change(name, body, body + "x" * 4601)
        self.sync()
        self.assertTrue(any("outside" in p for p in self.problems()))

    def test_pin_limit_even_after_sync(self):
        name = "PHOS-001_PINNED.md"
        body = pinned("PHOS-001", self.root)[0]
        self.change(name, body, body + "x" * 1601)
        self.sync()
        self.assertTrue(any("over 1600" in p for p in self.problems()))

    def test_sync_repairs_only_counts(self):
        name = "PHOS-001_YOUTUBE.md"
        body = description("PHOS-001", self.root)
        self.change(name, body, body + "x")
        actual_body = description("PHOS-001", self.root)
        self.assertTrue(self.problems())
        self.sync()
        self.assertEqual(self.problems(), [])
        self.assertEqual(description("PHOS-001", self.root), actual_body)
        before = self.snapshot()
        self.sync()
        self.assertEqual(before, self.snapshot())

    def test_markup_failure(self):
        body = description("PHOS-001", self.root)
        self.assertTrue(check(body + "\n*broken*, punctuation"))


if __name__ == "__main__":
    unittest.main()
