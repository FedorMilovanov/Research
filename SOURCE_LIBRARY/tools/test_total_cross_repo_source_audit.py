"""Offline regression tests for exact checkout and documented historical locators."""
import hashlib
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from total_cross_repo_source_audit import snapshot_research, git_head

# The legacy refiner creates its output directory on import; isolate that side effect.
with tempfile.TemporaryDirectory() as output:
    with patch.dict(os.environ, {"AUDIT_OUT": output}):
        from refine_total_cross_repo_audit import documented_root_locators, refine_missing


class HistoricalLocatorTests(unittest.TestCase):
    def fixture(self, target="data/exists.json", repo="Research", include=True):
        source = "history/README.md"
        ledger = {"schemaVersion": 1, "authorityId": "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1",
                  "exceptions": [{"file": source, "target": target, "reason": "Historical root copy"}]}
        raw = json.dumps(ledger).encode("utf-8")
        rows = [{"repo": "Research", "path": "data/relative-link-exceptions-v1.json",
                 "sha256": hashlib.sha256(raw).hexdigest()},
                {"repo": "Research", "path": source, "sha256": "source"}]
        if include:
            rows.append({"repo": "Research", "path": "data/exists.json", "sha256": "target"})
        row = {"repo": repo, "source_path": source, "target": target,
               "resolved_candidate": "history/" + target}
        return rows, raw, row

    def test_exact_documented_root_target(self):
        rows, raw, row = self.fixture()
        result = refine_missing(row, documented_root_locators(rows, raw))
        self.assertEqual(result["classification"], "DOCUMENTED_HISTORICAL_ROOT_LOCATOR")
        self.assertEqual(result["historical_root_target"], "data/exists.json")
        self.assertEqual(result["resolved_candidate"], "history/data/exists.json")

    def test_undeclared_target_stays_actionable(self):
        rows, raw, row = self.fixture()
        row["target"] = "data/other.json"
        self.assertEqual(refine_missing(row, documented_root_locators(rows, raw))["classification"],
                         "LIKELY_MISSING_FILE_REFERENCE")

    def test_missing_root_target_stays_actionable(self):
        rows, raw, row = self.fixture(include=False)
        self.assertEqual(refine_missing(row, documented_root_locators(rows, raw))["classification"],
                         "LIKELY_MISSING_FILE_REFERENCE")

    def test_other_repository_not_exempted(self):
        rows, raw, row = self.fixture(repo="AuditRepo")
        self.assertEqual(refine_missing(row, documented_root_locators(rows, raw))["classification"],
                         "LIKELY_MISSING_FILE_REFERENCE")

    def test_wrong_ledger_hash_fails_closed(self):
        rows, raw, _ = self.fixture()
        with self.assertRaisesRegex(ValueError, "does not match"):
            documented_root_locators(rows, raw + b" ")

    def test_encoded_traversal_not_accepted(self):
        rows, raw, row = self.fixture(target="%2e%2e/data/exists.json")
        self.assertFalse(documented_root_locators(rows, raw))


class SnapshotTests(unittest.TestCase):
    def test_exact_detached_head_and_no_dirty_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, shallow, destination = root / "source", root / "shallow", root / "snapshot"
            subprocess.run(["git", "init", "-q", str(source)], check=True)
            file = source / "marker.txt"
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                                *args], cwd=source, check=True, stdout=subprocess.DEVNULL)
            file.write_text("first", encoding="utf-8")
            git("add", "marker.txt")
            git("commit", "-m", "first")
            file.write_text("second", encoding="utf-8")
            git("add", "marker.txt")
            git("commit", "-m", "second")
            subprocess.run(["git", "clone", "--depth", "1", source.as_uri(), str(shallow)], check=True,
                           stdout=subprocess.DEVNULL)
            subprocess.run(["git", "checkout", "--detach", "HEAD"], cwd=shallow, check=True,
                           stdout=subprocess.DEVNULL)
            head = git_head(shallow)
            (shallow / "marker.txt").write_text("dirty", encoding="utf-8")
            self.assertEqual(snapshot_research(shallow, destination), head)
            self.assertEqual(git_head(destination), head)
            self.assertEqual((destination / "marker.txt").read_text(encoding="utf-8"), "second")
            self.assertEqual((shallow / "marker.txt").read_text(encoding="utf-8"), "dirty")


if __name__ == "__main__":
    unittest.main()
