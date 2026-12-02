"""Offline regression tests for exact checkout and documented historical locators."""
import hashlib
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from total_cross_repo_source_audit import snapshot_research, git_head, embedded_locator_contexts, markdown_targets, extract_local_targets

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


    def test_external_checkout_classification_requires_audited_source_context(self):
        source = "БИОГРАФИИ/Джон Гилл/01_SERIES_GAPS_AND_PRIMARY_SOURCES.md"
        target = "../AUDIT_gb-main_e044908e_2026-07-05.md"
        entry = {"file": source, "target": target, "kind": "DOCUMENTED_EXTERNAL_CHECKOUT",
                 "reason": "HISTORICAL: parallel audit checkout not migrated"}
        raw = json.dumps({"schemaVersion": 1, "authorityId": "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1",
                          "exceptions": [entry]}, ensure_ascii=False).encode("utf-8")
        inventory = [
            {"repo": "Research", "path": "data/relative-link-exceptions-v1.json",
             "sha256": hashlib.sha256(raw).hexdigest()},
            {"repo": "Research", "path": source, "sha256": "source-sha"},
        ]
        documented = documented_root_locators(inventory, raw)
        row = {"repo": "Research", "source_path": source, "target": target,
               "resolved_candidate": "БИОГРАФИИ/AUDIT_gb-main_e044908e_2026-07-05.md",
               "locator_kind": "DOCUMENTED_EXTERNAL_CHECKOUT", "locator_context": "§7 HISTORICAL"}
        self.assertEqual(refine_missing(row, documented)["classification"],
                         "DOCUMENTED_EXTERNAL_HISTORICAL_REFERENCE")
        row["locator_context"] = ""
        self.assertEqual(refine_missing(row, documented)["classification"],
                         "LIKELY_MISSING_FILE_REFERENCE")

class EmbeddedLocatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()

    def file(self, path, text=""):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def sync(self, target="../source.md", extra=None, exists=True):
        self.file("ИСКУПЛЕНИЕ/drafts/owner.md")
        if exists:
            self.file("ИСКУПЛЕНИЕ/source.md")
        data = {"schemaVersion": 1, "repairs": [
            {"file": "ИСКУПЛЕНИЕ/drafts/owner.md", "required": "[witness](" + target + ")"}]}
        if extra is not None:
            data["unknown"] = extra
        text = json.dumps(data, ensure_ascii=False)
        return self.file("ИСКУПЛЕНИЕ/evidence/synchronization_2026-11-02.json", text), text

    def test_declared_manuscript_base(self):
        path, text = self.sync()
        self.assertEqual(embedded_locator_contexts(path, text, self.root)["../source.md"],
                         ("SCHEMA_CONTEXT_RESOLVES", "ИСКУПЛЕНИЕ/source.md"))

    def test_absent_target_and_unknown_context_stay_actionable(self):
        path, text = self.sync(exists=False)
        self.assertEqual(embedded_locator_contexts(path, text, self.root), {})
        path, text = self.sync(extra="[unknown](../source.md)")
        self.assertEqual(embedded_locator_contexts(path, text, self.root), {})

    def test_outside_root_does_not_resolve(self):
        path, text = self.sync(target="../../../../outside.md")
        self.assertEqual(embedded_locator_contexts(path, text, self.root), {})

    def test_test_fixture_and_mixed_production_literal(self):
        text = "import unittest\nclass TestX(unittest.TestCase):\n def test_bad(self):\n  x = '[bad](../absent.md)'\n"
        path = self.file("scripts/test_x.py", text)
        self.assertEqual(embedded_locator_contexts(path, text, self.root)["../absent.md"],
                         ("TEST_FIXTURE_NOT_LIVE_LOCATOR", "unittest literal"))
        self.assertEqual(embedded_locator_contexts(path, text + "value = '[other](../absent.md)'\n", self.root), {})

    def test_fathers_corpus_base(self):
        base = "ИСКУПЛЕНИЕ/fathers"
        self.file(base + "/00.md")
        self.file(base + "/source.md")
        data = {"schemaVersion": 1, "authorityId": "FATHERS-CORPUS-AUTHORITY-2026-10-07",
                "corpusPath": base, "stableEntrypoint": base + "/00.md",
                "falseFriendRegister": [{"tag": "[source](source.md)"}]}
        text = json.dumps(data, ensure_ascii=False)
        path = self.file(base + "/data/fathers-corpus-v1.json", text)
        self.assertEqual(embedded_locator_contexts(path, text, self.root)["source.md"],
                         ("SCHEMA_CONTEXT_RESOLVES", base + "/source.md"))

    def test_refiner_preserves_unresolved_diagnostic(self):
        row = {"repo": "Research", "source_path": "scripts/test_x.py", "target": "../absent.md",
               "resolved_candidate": "absent.md", "locator_kind": "TEST_FIXTURE_NOT_LIVE_LOCATOR",
               "locator_context": "unittest literal"}
        self.assertEqual(refine_missing(row, {})["classification"], "TEST_FIXTURE_NOT_LIVE_LOCATOR")
        row["locator_context"] = ""
        self.assertEqual(refine_missing(row, {})["classification"], "LIKELY_MISSING_FILE_REFERENCE")


    def test_double_backtick_and_fenced_code_are_not_live_links(self):
        text = (
            "[real](exists.md)\n"
            "`[inline](missing-inline.md)`\n"
            "``## См. [`X`](x.md)``\n"
            "```md\n[block](missing-block.md)\n```\n"
            "[after](after.md)\n"
        )
        self.assertEqual(markdown_targets(text), ["exists.md", "after.md"])

    def test_shell_variable_is_not_html_src_attribute(self):
        shell = Path("apply.sh")
        self.assertEqual(extract_local_targets(shell, 'SRC="$HERE/.github/workflows/secret-scan.yml"'), [])
        html_path = Path("page.html")
        self.assertEqual(extract_local_targets(html_path, '<img SRC="missing.png">'), ["missing.png"])

    def test_state_stamp_markdown_resolves_from_stamped_file(self):
        owner = "ИСКУПЛЕНИЕ/fathers/06_METAPHOR_AND_MODEL_MAP.md"
        target = "ИСКУПЛЕНИЕ/fathers/10_ORIGINAL_LANGUAGE_VERIFICATION.md"
        self.file(owner)
        self.file(target)
        data = {"schemaVersion": "state-stamps/1", "authorityId": "STATE-STAMPS-2026-11-18",
                "root": ".", "findings": [{"file": owner, "text": "See [10_](10_ORIGINAL_LANGUAGE_VERIFICATION.md)."}]}
        text = json.dumps(data, ensure_ascii=False)
        path = self.file("data/state-stamps-2026-11-18.json", text)
        self.assertEqual(embedded_locator_contexts(path, text, self.root)["10_ORIGINAL_LANGUAGE_VERIFICATION.md"],
                         ("SCHEMA_CONTEXT_RESOLVES", target))

    def test_state_stamp_unknown_authority_and_missing_owner_fail_closed(self):
        data = {"schemaVersion": "state-stamps/1", "authorityId": "OTHER",
                "root": ".", "findings": [{"file": "missing.md", "text": "[x](target.md)"}]}
        text = json.dumps(data)
        path = self.file("data/state-stamps-2026-11-18.json", text)
        self.assertEqual(embedded_locator_contexts(path, text, self.root), {})

    def test_documented_external_checkout_requires_exact_ledger_and_source_marker(self):
        source = "БИОГРАФИИ/Джон Гилл/01_SERIES_GAPS_AND_PRIMARY_SOURCES.md"
        targets = [
            "../AUDIT_gb-main_e044908e_2026-07-05.md",
            "./AUDIT_gb-main_14a49be8_2026-07-06_cycle2.md",
            "./AUDIT_gb-main_14a49be8_2026-07-06_cycle3.md",
            "../verified/MASTER_BUG_MATRIX.md",
        ]
        section = (
            "## 7. Перекрёстные ссылки\n"
            + "\n".join(f"[archive]({target})" for target in targets)
            + "\n- `HISTORICAL` — **пять ссылок выше ведут на объекты, которых нет в этом репозитории.** "
              "`AUDIT_gb-main_*` и `verified/MASTER_BUG_MATRIX.md` принадлежали параллельному "
              "аудиторскому checkout; они не были перемещены вместе с отделом.\n"
        )
        self.file(source, section)
        entries = [{"file": source, "target": target, "kind": "DOCUMENTED_EXTERNAL_CHECKOUT",
                    "reason": "HISTORICAL: parallel audit checkout not migrated"} for target in targets]
        ledger = {"schemaVersion": 1, "authorityId": "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1",
                  "exceptions": entries}
        self.file("data/relative-link-exceptions-v1.json", json.dumps(ledger, ensure_ascii=False))
        contexts = embedded_locator_contexts(self.root / source, section, self.root)
        self.assertEqual(set(contexts), set(targets))
        self.assertTrue(all(value[0] == "DOCUMENTED_EXTERNAL_CHECKOUT" for value in contexts.values()))

    def test_external_checkout_reference_without_marker_stays_actionable(self):
        source = "БИОГРАФИИ/Джон Гилл/01_SERIES_GAPS_AND_PRIMARY_SOURCES.md"
        target = "../AUDIT_gb-main_e044908e_2026-07-05.md"
        section = f"## 7. Перекрёстные ссылки\n[archive]({target})\n"
        self.file(source, section)
        ledger = {"schemaVersion": 1, "authorityId": "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1",
                  "exceptions": [{"file": source, "target": target, "kind": "DOCUMENTED_EXTERNAL_CHECKOUT",
                                  "reason": "HISTORICAL"}]}
        self.file("data/relative-link-exceptions-v1.json", json.dumps(ledger))
        self.assertEqual(embedded_locator_contexts(self.root / source, section, self.root), {})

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
