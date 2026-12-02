"""Offline regression tests for the existing source URL authority."""
import json
import unittest

import validate_source_url_replacements as authority


class ReplacementTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(authority.REG.read_text(encoding="utf-8"))
        self.text = authority.DOC.read_text(encoding="utf-8")

    def test_committed_authority(self):
        self.assertEqual(authority.validate(self.data, self.text), [])

    def test_original_decision_cannot_disappear(self):
        self.data["records"].pop(0)
        self.data["counts"]["confirmedReplacements"] -= 1
        self.assertIn("original eight decision IDs must be preserved", authority.validate(self.data, self.text))

    def test_original_decision_cannot_be_rewritten(self):
        self.data["records"][0]["newUrl"] = "https://example.invalid/replacement"
        self.assertIn("original eight decision records must remain unchanged",
                      authority.validate(self.data, self.text))

    def test_duplicate_original_url(self):
        self.data["records"][-1]["oldUrl"] = self.data["records"][0]["oldUrl"]
        self.assertIn("duplicate old URLs", authority.validate(self.data, self.text))

    def test_counts_are_derived(self):
        self.data["counts"]["confirmedReplacements"] += 1
        self.assertIn("count drift", authority.validate(self.data, self.text))

    def test_new_replacement_requires_date_and_document_target(self):
        row = self.data["records"][-1]
        del row["verifiedOn"]
        errors = authority.validate(self.data, self.text.replace(row["newUrl"], ""))
        self.assertTrue(any("verification date" in error for error in errors))
        self.assertTrue(any("target missing" in error for error in errors))

    def test_duncan_rights_hold_is_enforced(self):
        row = next(r for r in self.data["records"] if r["id"] == "URLR-004")
        row["rightsEffect"] = "NONE"
        self.assertTrue(any("item rights hold missing" in e for e in authority.validate(self.data, self.text)))

    def test_version_history_cannot_be_a_replacement(self):
        row = next(r for r in self.data["records"] if r["id"] == "URLR-008")
        row["oldUrl"] = "https://example.invalid/old"
        self.assertTrue(any("must not replace" in e for e in authority.validate(self.data, self.text)))


if __name__ == "__main__":
    unittest.main()
