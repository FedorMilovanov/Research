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


    def test_rights_boundaries_cannot_be_rewritten_or_null(self):
        for value in ("All archive images may be republished.", None):
            with self.subTest(value=value):
                self.data["rightsBoundaries"]["duncan"] = value
                self.assertIn("original rights boundaries must remain unchanged", authority.validate(self.data, self.text))

    def test_invalid_calendar_date_is_rejected(self):
        self.data["records"][-1]["verifiedOn"] = "2026-99-99"
        self.assertTrue(any("verification date" in e for e in authority.validate(self.data, self.text)))

    def test_transport_cannot_upgrade_rights(self):
        self.data["records"][-1]["rightsEffect"] = "PUBLICATION_ELIGIBLE"
        self.assertTrue(any("transport-only rights effect" in e for e in authority.validate(self.data, self.text)))

    def test_document_urls_must_match_their_own_ids(self):
        a,b = [row["newUrl"] for row in self.data["records"][-2:]]
        mutated = self.text.replace(a,"SWAP_TEMP").replace(b,a).replace("SWAP_TEMP",b)
        self.assertTrue(any("matching authority document row" in e for e in authority.validate(self.data,mutated)))

    def test_malformed_document_row_fails_closed(self):
        rid = self.data["records"][-1]["id"]
        row = next(line for line in self.text.splitlines() if line.startswith(f"| {rid} |"))
        self.assertTrue(any("matching authority document row" in e for e in authority.validate(self.data,self.text.replace(row,f"| {rid} |"))))

    def test_duplicate_document_row_fails_closed(self):
        rid = self.data["records"][-1]["id"]
        row = next(line for line in self.text.splitlines() if line.startswith(f"| {rid} |"))
        self.assertTrue(any("matching authority document row" in e for e in authority.validate(self.data,self.text+"\n"+row)))


    def _append_new_version_pin(self, rights_effect):
        new_url = "https://example.org/source/2026-12-03"
        self.data["records"].append({
            "id": "URLR-017",
            "oldUrl": "https://example.org/legacy/source",
            "newUrl": new_url,
            "status": "REPLACE_WITH_VERSION_PIN",
            "sourceClass": "A1",
            "rightsEffect": rights_effect,
            "version": "2026-12-03",
            "verifiedOn": "2026-12-03",
            "note": "Synthetic regression fixture: a version pin must not grant rights."
        })
        self.data["counts"]["confirmedReplacements"] += 1
        self.data["counts"]["versionPins"] += 1
        self.text += chr(10) + (
            f"| URLR-017 | legacy source | [versioned source]({new_url}) | version pin |"
        )

    def test_new_version_pin_cannot_upgrade_rights(self):
        self._append_new_version_pin("PUBLICATION_ELIGIBLE")
        errors = authority.validate(self.data, self.text)
        self.assertIn("URLR-017: transport-only rights effect required", errors)

    def test_new_version_pin_with_none_remains_valid(self):
        self._append_new_version_pin("NONE")
        self.assertEqual([], authority.validate(self.data, self.text))


if __name__ == "__main__":
    unittest.main()
