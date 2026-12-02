#!/usr/bin/env python3
"""Negative tests for the bounded G3 Actions custody/assessment partition."""
from __future__ import annotations

import copy
import hashlib
import json
import re
import unittest
from pathlib import Path

import validate_g3_durable_custody as validator


class ActionsAssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.text = validator.EXPIRY_COHORT_ASSESSMENT.read_text(encoding="utf-8")
        cls.receipt = json.loads(validator.PRESERVATION_RECEIPT.read_text(encoding="utf-8"))
        cls.receipt_ids = {
            row["githubActionsArtifactId"] for row in cls.receipt["artifacts"]
        }
        cls.manifest = json.loads(validator.MANIFEST.read_text(encoding="utf-8"))
        cls.source_manifest_raw = validator.PRESERVATION_SOURCE_MANIFEST.read_bytes()

    def validate(self, text: str) -> tuple[int, list[str]]:
        errors: list[str] = []
        count = validator.validate_actions_assessment_text(text, self.receipt_ids, errors)
        return count, errors

    def test_current_assessment_partitions_receipt_and_unpreserved_rows(self) -> None:
        count, errors = self.validate(self.text)
        self.assertEqual(errors, [])
        self.assertEqual(count, 30)
        self.assertEqual(len(self.receipt_ids), 8)

    def test_committed_preservation_receipt_passes(self) -> None:
        data = json.loads(validator.MANIFEST.read_text(encoding='utf-8'))
        errors = []
        count = validator.validate_actions_preservation(data, data['receipts'], errors)
        self.assertEqual(errors, [])
        self.assertEqual(count, 8)

    def test_missing_unpreserved_row_is_rejected(self) -> None:
        rows = [
            line for line in self.text.splitlines()
            if re.match(r"^\|\s*[^|]+\|\s*`\d+`\s*\|\s*`g3-", line)
        ]
        self.assertEqual(len(rows), 30)
        count, errors = self.validate(self.text.replace(rows[-1] + "\n", "", 1))
        self.assertEqual(count, 29)
        self.assertTrue(any("exactly 30 unique" in error for error in errors))
        self.assertTrue(any("exact 38-item" in error for error in errors))

    def test_receipt_id_cannot_be_reclassified_as_unpreserved(self) -> None:
        first_unpreserved = re.search(
            r"(^\|\s*[^|]+\|\s*`)(\d+)(`\s*\|\s*`g3-)", self.text, flags=re.M
        )
        self.assertIsNotNone(first_unpreserved)
        covered_id = min(self.receipt_ids)
        mutated = (
            self.text[: first_unpreserved.start(2)]
            + str(covered_id)
            + self.text[first_unpreserved.end(2) :]
        )
        _, errors = self.validate(mutated)
        self.assertTrue(any("marks receipt-covered IDs unpreserved" in error for error in errors))

    def test_foreign_unpreserved_id_with_same_count_is_rejected(self) -> None:
        mutated = self.text.replace("`14304194657`", "`99999999999`", 1)
        self.assertNotEqual(mutated, self.text)
        count, errors = self.validate(mutated)
        self.assertEqual(count, 30)
        self.assertTrue(any("ID/category membership" in error for error in errors))

    def test_cross_category_id_swap_with_same_counts_is_rejected(self) -> None:
        mutated = self.text.replace("`14304194657`", "`TEMP_ID`", 1)
        mutated = mutated.replace("`14304184814`", "`14304194657`", 1)
        mutated = mutated.replace("`TEMP_ID`", "`14304184814`", 1)
        self.assertNotEqual(mutated, self.text)
        count, errors = self.validate(mutated)
        self.assertEqual(count, 30)
        self.assertTrue(any("ID/category membership" in error for error in errors))

    def test_duplicate_covered_id_is_rejected(self) -> None:
        covered = str(min(self.receipt_ids))
        mutated = self.text.replace("IDs `" + covered, "IDs `" + covered + ", " + covered, 1)
        self.assertNotEqual(mutated, self.text)
        _, errors = self.validate(mutated)
        self.assertTrue(any("eight receipt-covered IDs exactly once" in error for error in errors))

    def test_mandatory_boundary_hold_cannot_disappear(self) -> None:
        boundary = self.text.index("## Boundary retained")
        mutated = self.text[:boundary] + self.text[boundary:].replace("`PUBLICATION_HOLD`, ", "", 1)
        _, errors = self.validate(mutated)
        self.assertIn("G3 Actions expiry assessment boundary lost PUBLICATION_HOLD", errors)

    def validate_preservation(
        self,
        *,
        data: dict | None = None,
        source_manifest_raw: bytes | None = None,
        receipt_raw: bytes | None = None,
    ) -> list[str]:
        current = copy.deepcopy(self.manifest) if data is None else data
        errors: list[str] = []
        validator.validate_actions_preservation(
            current,
            current["receipts"],
            errors,
            source_manifest_raw=source_manifest_raw,
            receipt_raw=receipt_raw,
        )
        return errors

    def test_receipt_metadata_mutations_are_rejected_by_exact_sha256(self) -> None:
        mutations = {
            "permission method": lambda row: row["directPermissionCheck"].update(method="invented method"),
            "zip method": lambda row: row["zipIntegrity"].update(method="invented method"),
            "verifier identity": lambda row: row.update(verifiedBy="unidentified"),
            "permission role": lambda row: row["directPermissionCheck"]["activePermission"].update(role="viewer"),
            "permission type": lambda row: row["directPermissionCheck"]["activePermission"].update(type="domain"),
            "source provider digest": lambda row: row.update(sourceArchiveSha256ProviderMetadata="0" * 64),
            "destination name": lambda row: row.update(destinationObjectName="unrelated.zip"),
            "destination parent": lambda row: row.update(destinationParentId="unrelated"),
        }
        for label, mutate in mutations.items():
            with self.subTest(field=label):
                receipt = copy.deepcopy(self.receipt)
                mutate(receipt["artifacts"][0])
                errors = self.validate_preservation(receipt_raw=validator.canonical_bytes(receipt))
                self.assertTrue(any("receiptSha256" in error or "custodyReceiptSha256" in error for error in errors), errors)

    def test_receipt_identity_mutations_are_rejected_by_exact_sha256(self) -> None:
        mutations = {
            "destination object ID": lambda row: row.update(destinationObjectId="foreign-object"),
            "destination provider": lambda row: row.update(destinationProvider="Dropbox"),
            "GitHub artifact identity": lambda row: row.update(githubActionsArtifactId=99999999999),
        }
        for label, mutate in mutations.items():
            with self.subTest(field=label):
                receipt = copy.deepcopy(self.receipt)
                mutate(receipt["artifacts"][0])
                errors = self.validate_preservation(receipt_raw=validator.canonical_bytes(receipt))
                self.assertTrue(any("receiptSha256" in error or "custodyReceiptSha256" in error for error in errors), errors)

    def test_coherent_fake_hashes_cannot_be_reauthorized_by_receipt_register(self) -> None:
        source = json.loads(self.source_manifest_raw.decode("utf-8"))
        artifact_id = source["artifacts"][0]["githubActionsArtifactId"]
        fake_sha = "0" * 64
        source["artifacts"][0]["sourceArchiveSha256"] = fake_sha
        source["artifacts"][0]["sourceArtifactApiDigest"] = f"sha256:{fake_sha}"
        source_raw = validator.canonical_bytes(source)
        source_digest = hashlib.sha256(source_raw).hexdigest()

        receipt = copy.deepcopy(self.receipt)
        receipt["sourceManifestSha256"] = source_digest
        receipt["sourceManifest"]["sha256"] = source_digest
        receipt["sourceManifest"]["bytes"] = len(source_raw)
        for row in receipt["artifacts"]:
            row["sourceManifestSha256"] = source_digest
            if row["githubActionsArtifactId"] == artifact_id:
                row["sourceArchiveSha256ProviderMetadata"] = fake_sha
                row["sourceArtifactApiDigest"] = f"sha256:{fake_sha}"
                row["destinationSha256Readback"] = fake_sha
                row["destinationSha256DriveMetadata"] = fake_sha
                row["sourceProviderDigestEqualsDestinationReadback"] = True
                row["driveMetadataSha256EqualsDestinationReadback"] = True
        receipt_raw = validator.canonical_bytes(receipt)
        receipt_digest = hashlib.sha256(receipt_raw).hexdigest()

        data = copy.deepcopy(self.manifest)
        receipt_set = next(
            row for row in data["supplementalCustodyReceiptSets"]
            if row["id"] == receipt["receiptId"]
        )
        receipt_set["sourceManifestSha256"] = source_digest
        receipt_set["receiptSha256"] = receipt_digest
        register = next(
            row for row in data["receipts"]
            if row["id"] == f"G3-ACTIONS-ARTIFACT-{artifact_id}"
        )
        register["sha256"] = fake_sha

        errors = self.validate_preservation(
            data=data,
            source_manifest_raw=source_raw,
            receipt_raw=receipt_raw,
        )
        self.assertTrue(any("HCR-2026-11-18-36 sourceManifestSha256" in error for error in errors), errors)
        self.assertTrue(any("HCR-2026-11-18-36 custodyReceiptSha256" in error for error in errors), errors)

    def test_receipt_json_formatting_mutation_is_rejected(self) -> None:
        formatted = json.dumps(self.receipt, ensure_ascii=False, indent=4).encode("utf-8") + b"\n"
        self.assertNotEqual(formatted, validator.PRESERVATION_RECEIPT.read_bytes())
        errors = self.validate_preservation(receipt_raw=formatted)
        self.assertTrue(any("canonical JSON form" in error for error in errors), errors)
        self.assertTrue(any("receiptSha256" in error or "custodyReceiptSha256" in error for error in errors), errors)

    def hcr36(self) -> dict:
        registry = json.loads(
            (validator.REPO / "data" / "hold-closure-registry-v1.json").read_text(encoding="utf-8")
        )
        return next(
            row for row in registry["closures"] if row["id"] == "HCR-2026-11-18-36"
        )

    def test_hcr36_records_exact_rejected_source_blobs(self) -> None:
        obj = self.hcr36()["objects"][0]
        self.assertEqual(
            {
                key: obj[key]
                for key in (
                    "sourcePrScriptBlob",
                    "sourcePrDataBlob",
                    "sourcePrProseBlob",
                )
            },
            {
                "sourcePrScriptBlob": "1f79acbd6ea547238123b1cb2de0ff514d07fc51",
                "sourcePrDataBlob": "fcf7955e38d977d7eeb2b5bfe3d424d08ca4d96e",
                "sourcePrProseBlob": "60c79c07ede7c2e90a6603d705b6ac71e30b977a",
            },
        )
        self.assertEqual(obj["sourcePathsImported"], 0)

    def test_hcr36_counts_and_digest_are_derived_from_canonical_evidence(self) -> None:
        closure = self.hcr36()
        obj = closure["objects"][0]
        source_digest = hashlib.sha256(validator.PRESERVATION_SOURCE_MANIFEST.read_bytes()).hexdigest()
        unpreserved_count, errors = self.validate(self.text)

        self.assertEqual(errors, [])
        self.assertEqual(obj["sourcePathsImported"], 0)
        self.assertEqual(obj["boundedCohortArtifacts"], len(self.receipt_ids) + unpreserved_count)
        self.assertEqual(obj["durablyPreservedOriginalZips"], len(self.receipt_ids))
        self.assertEqual(obj["explicitlyUnpreservedArtifacts"], unpreserved_count)
        self.assertEqual(
            obj["preservedDestinationBytes"],
            sum(row["destinationBytes"] for row in self.receipt["artifacts"]),
        )
        self.assertEqual(obj["sourceManifestSha256"], source_digest)
        receipt_digest = hashlib.sha256(validator.PRESERVATION_RECEIPT.read_bytes()).hexdigest()
        self.assertEqual(obj["custodyReceiptSha256"], receipt_digest)
        self.assertEqual(
            set(closure["residualHolds"]),
            {"ARCHIVE_HOLD", "EVIDENCE_HOLD", "RIGHTS_HOLD", "PUBLICATION_HOLD"},
        )


if __name__ == "__main__":
    unittest.main()
