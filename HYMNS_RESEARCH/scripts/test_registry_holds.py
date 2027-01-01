"""Regression tests for the two alias checks and the generated HOLD ledger."""
import contextlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

if __package__:
    from . import render_hold_ledger as ledger
    from .audit_registry_consistency import grouped_claim_sources, group_sources_by_url, missing_mirror_ids
    from .validate_project_registry import check_source_aliases
else:
    import render_hold_ledger as ledger
    from audit_registry_consistency import grouped_claim_sources, group_sources_by_url, missing_mirror_ids
    from validate_project_registry import check_source_aliases


class AliasTests(unittest.TestCase):
    def setUp(self):
        self.sources = [
            {"id": "A", "holds": ["PUBLICATION_HOLD", "RIGHTS_HOLD"], "url": "https://example.org/A"},
            {"id": "B", "holds": ["RIGHTS_HOLD"], "url": "https://example.org/A"},
            {"id": "C", "holds": ["RIGHTS_HOLD"], "url": "https://example.org/a"},
        ]
        self.pair = {"alias": "A", "canonical": "B", "holds_carried": ["PUBLICATION_HOLD"]}

    def check(self, *pairs):
        errors = []
        result = check_source_aliases({"aliases": list(pairs)}, self.sources, errors)
        return result, " ".join(errors)

    def test_url_groups_preserve_identifiers(self):
        rows = self.sources + [
            {"id": "D", "url": " https://example.org/A "},
            {"id": "E", "url": "https://example.org/A/"},
            {"id": "F", "url": "https://example.org/A?id=XY"},
            {"id": "G", "url": "https://example.org/A?id=xy"},
            {"id": "H", "url": None},
            {"id": "I", "url": " "},
        ]
        self.assertEqual(list(group_sources_by_url(rows).values()),
                         [["A", "B", "D"], ["C"], ["E"], ["F"], ["G"]])

    def test_mirror_prefix_is_not_a_reference(self):
        for prefix in ("SRC", "CLM"):
            short = prefix + "-PHOS-VE-COFFIN-1916"
            long = short + "-SCAN"
            self.assertEqual(missing_mirror_ids([short, long], f"## {long}"), [short])
            self.assertEqual(missing_mirror_ids([short, long], f"`{short}`, {long}."), [])

    def test_exact_difference(self):
        self.assertEqual(self.check(self.pair), ({"A": "B"}, ""))
        for holds in ([], ["RIGHTS_HOLD"], ["PUBLICATION_HOLD", "RIGHTS_HOLD"],
                      ["PUBLICATION_HOLD"] * 2, [None], None):
            with self.subTest(holds=holds):
                self.assertIn("holds_carried", self.check(dict(self.pair, holds_carried=holds))[1])

    def test_one_object_per_claim(self):
        claims = [
            {"id": "both", "sourceIds": ["A", "B", "C"]},
            {"id": "aliases", "sourceIds": ["A", "D"]},
            {"id": "other", "sourceIds": ["A", "C"]},
        ]
        aliases = {"A": "B", "D": "B"}
        self.assertEqual(list(grouped_claim_sources(claims, aliases)),
                         [("both", 3, 2), ("aliases", 2, 1)])

    def test_identity(self):
        self.assertIn("duplicate alias", self.check(self.pair, self.pair)[1])
        self.assertIn("chain", self.check(self.pair, dict(self.pair, alias="B", canonical="C"))[1])
        self.assertIn("own canonical", self.check(dict(self.pair, canonical="A"))[1])
        self.assertIn("not in the source registry", self.check(dict(self.pair, canonical="D"))[1])
        self.assertIn("non-empty URL", self.check(dict(self.pair, canonical="C"))[1])
        for url in (None, " ", "https://example.org/A#other", "https://example.org/A?item=1"):
            with self.subTest(url=url):
                self.sources[1]["url"] = url
                self.assertIn("non-empty URL", self.check(self.pair)[1])


class LedgerTests(unittest.TestCase):
    def test_publication_state_and_hold_are_separate(self):
        sources = [
            {"id": "SRC-STATE", "publicationState": "BLOCKED", "holds": []},
            {"id": "SRC-FLAG", "publicationState": "REFERENCE", "holds": ["PUBLICATION_HOLD"]},
            {"id": "SRC-BOTH", "publicationState": "BLOCKED", "holds": ["PUBLICATION_HOLD"]},
            {"id": "SRC-OTHER", "publicationState": "REFERENCE", "holds": []},
        ]
        with tempfile.TemporaryDirectory() as work, contextlib.redirect_stdout(io.StringIO()):
            root = Path(work)
            data = root / "data.json"
            out = root / "out.md"
            data.write_text(json.dumps({"sources": sources, "claims": []}), encoding="utf-8")
            with patch.multiple(ledger, ROOT=root, OUT=out, SRC_JSON=data, CLM_JSON=data):
                ledger.main()
                result = out.read_text(encoding="utf-8")
        self.assertIn("| `PUBLICATION_HOLD` | 2 | 0 |", result)
        flags = result.split("\n## `PUBLICATION_HOLD`", 1)[1].split("\n## ", 1)[0]
        states = result.split("\n## Статус публикации источников", 1)[1].split("\n## ", 1)[0]
        self.assertCountEqual(re.findall(r"`(SRC-[^`]+)`", flags), ["SRC-BOTH", "SRC-FLAG"])
        self.assertCountEqual(re.findall(r"`(SRC-[^`]+)`", states), ["SRC-BOTH", "SRC-STATE"])
        self.assertIn("`PUBLICATION_HOLD` — 1.", states)
        self.assertIn("ограничениями — 3.", states)

    def test_all_rows_and_unknown_hold(self):
        sources = json.loads(ledger.SRC_JSON.read_text(encoding="utf-8"))["sources"]
        claims = json.loads(ledger.CLM_JSON.read_text(encoding="utf-8"))["claims"]
        with tempfile.TemporaryDirectory() as work, contextlib.redirect_stdout(io.StringIO()):
            root = Path(work)
            data = root / "sources.json"
            out = root / "out.md"
            data.write_text(json.dumps({"sources": sources}), encoding="utf-8")
            with patch.multiple(ledger, ROOT=root, OUT=out, SRC_JSON=data):
                ledger.main()
                original = out.read_text(encoding="utf-8")
                for name, _ in ledger.HOLD_GLOSS:
                    section = original.split(f"\n## `{name}`", 1)[1].split("\n## ", 1)[0]
                    ids = [[r["id"] for r in rows if name in r.get("holds", [])]
                           for rows in (sources, claims)]
                    self.assertIn(f"| `{name}` | {len(ids[0])} | {len(ids[1])} |", original)
                    listed = re.findall(r"`((?:SRC|CLM)-[^`]+)`", section)
                    self.assertCountEqual(listed, ids[0] + ids[1], name)
                sources[0]["holds"] = ["UNRECOGNIZED_HOLD"]
                data.write_text(json.dumps({"sources": sources}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "UNRECOGNIZED_HOLD"):
                    ledger.main()
                self.assertEqual(out.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
