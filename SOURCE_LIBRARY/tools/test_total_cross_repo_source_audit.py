"""Offline regression tests for exact checkout and documented historical locators."""
import hashlib
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from total_cross_repo_source_audit import snapshot_research, git_head, embedded_locator_contexts, markdown_targets, extract_local_targets, extract_external_urls

# The legacy refiner creates its output directory on import; isolate that side effect.
with tempfile.TemporaryDirectory() as output:
    with patch.dict(os.environ, {"AUDIT_OUT": output}):
        from refine_total_cross_repo_audit import documented_root_locators, refine_missing
        from classify_dead_source_urls import (
            documented_failed_route_reference, is_template_url, preserved_g3_artifact_reference
        )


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

    def test_exact_documented_root_target_can_be_scoped_to_another_repository(self):
        source = "docs/history/README.md"
        target = "docs/WORK_MODES.md"
        ledger = {"schemaVersion": 1, "authorityId": "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1",
                  "exceptions": [{"repo": "gb-is-my-strength", "file": source, "target": target,
                                  "reason": "Historical pre-split snapshot; authored from repository root"}]}
        raw = json.dumps(ledger).encode("utf-8")
        rows = [
            {"repo": "Research", "path": "data/relative-link-exceptions-v1.json",
             "sha256": hashlib.sha256(raw).hexdigest()},
            {"repo": "gb-is-my-strength", "path": source, "sha256": "source"},
            {"repo": "gb-is-my-strength", "path": target, "sha256": "root-target"},
        ]
        row = {"repo": "gb-is-my-strength", "source_path": source, "target": target,
               "resolved_candidate": "docs/history/docs/WORK_MODES.md"}
        result = refine_missing(row, documented_root_locators(rows, raw))
        self.assertEqual(result["classification"], "DOCUMENTED_HISTORICAL_ROOT_LOCATOR")
        self.assertEqual(result["historical_root_target"], target)

    def test_wrong_ledger_hash_fails_closed(self):
        rows, raw, _ = self.fixture()
        with self.assertRaisesRegex(ValueError, "does not match"):
            documented_root_locators(rows, raw + b" ")

    def test_encoded_traversal_not_accepted(self):
        rows, raw, row = self.fixture(target="%2e%2e/data/exists.json")
        self.assertFalse(documented_root_locators(rows, raw))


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

    def test_test_fixture_with_escaped_runtime_fence_is_not_live(self):
        text = (
            "import unittest\n"
            "class TestX(unittest.TestCase):\n"
            " def test_bad(self):\n"
            "  x = \"\\x60\\x60\\x60md\\n[bad](../no_such_file.md)\\n\\x60\\x60\\x60\\n\"\n"
        )
        path = self.file("scripts/test_x.py", text)
        self.assertEqual(embedded_locator_contexts(path, text, self.root)["../no_such_file.md"],
                         ("TEST_FIXTURE_NOT_LIVE_LOCATOR", "unittest literal"))

    def test_fathers_corpus_base(self):
        base = "ИСКУПЛЕНИЕ/fathers"
        self.file(base + "/00.md")
        self.file(base + "/source.md")
        data = {"schemaVersion": 1, "authorityId": "FATHERS-CORPUS-AUTHORITY-2026-10-07",
                "corpusPath": base, "stableEntrypoint": base + "/00.md",
                "falseFriendRegister": [{"tag": "FALSE_LOCATOR` (note [`source`](source.md))"}]}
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
            "[real](exists.md)\\n"
            "`[inline](missing-inline.md)`\\n"
            "``## См. [`X`](x.md)``\\n"
            "```md\\n[block](missing-block.md)\\n```\\n"
            "[`code label`](code-label.md)\\n"
        )
        self.assertEqual(markdown_targets(text), ["exists.md", "code-label.md"])

    def test_shell_variable_is_not_html_src_attribute(self):
        shell = Path("apply.sh")
        self.assertEqual(extract_local_targets(shell, 'SRC="$HERE/.github/workflows/secret-scan.yml"'), [])
        html_path = Path("page.html")
        self.assertEqual(extract_local_targets(html_path, '<img SRC="missing.png">'), ["missing.png"])

    def test_markdown_html_attributes_inside_code_are_not_live_targets(self):
        text = (
            "```html\n<link href=\"fenced.json\">\n```\n"
            "`<link href=\"inline.json\">`\n"
            "<link href=\"live.json\">\n"
        )
        self.assertEqual(extract_local_targets(Path("contract.md"), text), ["live.json"])

    def test_actual_relative_link_test_fixture_is_classified(self):
        text = (
            "import unittest\n"
            "class QuotedSyntaxTests(unittest.TestCase):\n"
            " def test_inline_code_is_not_a_locator(self):\n"
            "  self.fx.write('docs/page.md', 'В статьях `[…](…)` ноль, а `[x](gone.md)` — пример.\\n')\n"
            "class ExceptionTests(unittest.TestCase):\n"
            " def setUp(self):\n"
            "  self.fx.write('docs/page.md', '[a](gone.md)\\n[b](also-gone.md)\\n')\n"
        )
        path = self.file("scripts/test_audit_relative_links.py", text)
        contexts = embedded_locator_contexts(path, text, self.root)
        self.assertEqual(contexts["gone.md"], ("TEST_FIXTURE_NOT_LIVE_LOCATOR", "unittest literal"))
        self.assertEqual(contexts["also-gone.md"], ("TEST_FIXTURE_NOT_LIVE_LOCATOR", "unittest literal"))

    def test_generated_verified_readme_link_is_not_a_live_script_relative_link(self):
        text = 'VERIFIED_README = """See [`../DOC_MAP.md`](../DOC_MAP.md)."""\n'
        path = self.file("scripts/scaffold_project.py", text)
        contexts = embedded_locator_contexts(path, text, self.root)
        self.assertEqual(contexts["../DOC_MAP.md"],
                         ("GENERATED_TEMPLATE_RELATIVE_LINK", "VERIFIED_README generated project-root link"))
        row = {"repo": "AuditRepo", "source_path": "scripts/scaffold_project.py", "target": "../DOC_MAP.md",
               "resolved_candidate": "DOC_MAP.md", "locator_kind": contexts["../DOC_MAP.md"][0],
               "locator_context": contexts["../DOC_MAP.md"][1]}
        self.assertEqual(refine_missing(row, {})["classification"], "TEMPLATE_OR_PATTERN_FALSE_POSITIVE")

    def test_generated_verified_readme_link_is_classified_from_auditrepo_root(self):
        repo_root = self.root / "AuditRepo"
        source = repo_root / "scripts" / "scaffold_project.py"
        source.parent.mkdir(parents=True, exist_ok=True)
        text = 'VERIFIED_README = """See [`../DOC_MAP.md`](../DOC_MAP.md)."""\n'
        source.write_text(text, encoding="utf-8")
        contexts = embedded_locator_contexts(source, text, repo_root)
        self.assertEqual(
            contexts["../DOC_MAP.md"],
            ("GENERATED_TEMPLATE_RELATIVE_LINK", "VERIFIED_README generated project-root link"),
        )
        row = {
            "repo": "AuditRepo",
            "source_path": "scripts/scaffold_project.py",
            "target": "../DOC_MAP.md",
            "resolved_candidate": "DOC_MAP.md",
            "locator_kind": contexts["../DOC_MAP.md"][0],
            "locator_context": contexts["../DOC_MAP.md"][1],
        }
        self.assertEqual(refine_missing(row, {})["classification"], "TEMPLATE_OR_PATTERN_FALSE_POSITIVE")

        unrelated = repo_root / "scripts" / "unrelated.py"
        unrelated.write_text(text, encoding="utf-8")
        self.assertEqual(embedded_locator_contexts(unrelated, text, repo_root), {})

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


class ExternalUrlExtractionTests(unittest.TestCase):
    def test_markdown_destinations_preserve_apostrophes_and_balanced_parentheses(self):
        spurgeon = "https://commons.wikimedia.org/wiki/File:Spurgeon's_Sermons_-_Vol._7_-_Metropolitan_Tabernacle_Pulpit_(IA_SpurgeonMetropolitanPt07).pdf"
        folger = "https://folgerpedia.folger.edu/Historicizing_Shakespeare's_Language:_Social_Discourse_and_Cultural_Production_(seminar)"
        text = f"[Spurgeon]({spurgeon}) and [Folger]({folger})"
        self.assertEqual(extract_external_urls(text), [spurgeon, folger])

    def test_bare_url_preserves_apostrophe_and_balanced_parentheses(self):
        url = "https://example.org/a_(b)/O'Reilly?edition=2"
        self.assertEqual(extract_external_urls(f"See ({url})."), [url])

    def test_single_quoted_html_attribute_drops_only_the_closing_quote(self):
        url = "https://example.org/a's-path"
        self.assertEqual(extract_external_urls(f"<a href='{url}'>source</a>"), [url])

    def test_relative_markdown_links_are_not_external_urls(self):
        self.assertEqual(extract_external_urls("[local](../DOC_MAP.md)"), [])




class URLTemplateAndCustodyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()

    def test_dynamic_api_templates_are_not_truncated_to_live_endpoints(self):
        text = (
            'api = f"https://api.github.com/repos/{owner}/{repo}"\n'
            '`https://api.github.com/repos/<owner>/<repo>/contents/<path>`\n'
            '[template](https://api.github.com/repos/{owner}/{repo})\n'
            '[real](https://api.github.com/repos/FedorMilovanov/Research)\n'
        )
        self.assertEqual(
            extract_external_urls(text),
            ["https://api.github.com/repos/FedorMilovanov/Research"],
        )

    def test_generic_github_owner_project_example_is_a_template(self):
        self.assertTrue(is_template_url("https://github.com/ВЛАДЕЛЕЦ/проект.git"))
        self.assertTrue(is_template_url("https://github.com/OWNER/REPO.git"))
        self.assertFalse(is_template_url("https://github.com/FedorMilovanov/Research"))

    def write_custody_fixture(self):
        ids = list(range(14304199942, 14304200000))
        ids = ids[:8]
        manifest_items = []
        receipt_items = []
        total_bytes = 0
        for artifact_id in ids:
            digest = hashlib.sha256(f"artifact-{artifact_id}".encode()).hexdigest()
            size = 1000 + (artifact_id % 100)
            total_bytes += size
            manifest_items.append({
                "githubActionsArtifactId": artifact_id,
                "sourceRepository": "FedorMilovanov/Research",
                "sourceArtifactApiLocator": (
                    f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{artifact_id}"
                ),
                "sourceArchiveDownloadLocator": (
                    f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{artifact_id}/zip"
                ),
                "sourceArtifactExpiredAtMetadataRevalidation": False,
                "sourceArchiveBytes": size,
                "sourceArchiveSha256": digest,
                "sourceArtifactApiDigest": f"sha256:{digest}",
            })
            receipt_items.append({
                "githubActionsArtifactId": artifact_id,
                "sourceRepository": "FedorMilovanov/Research",
                "sourceArtifactApiDigest": f"sha256:{digest}",
                "sourceArchiveSha256ProviderMetadata": digest,
                "destinationProvider": "Google Drive",
                "destinationBytes": size,
                "destinationSha256DriveMetadata": digest,
                "destinationSha256Readback": digest,
                "sourceProviderDigestEqualsDestinationReadback": True,
                "driveMetadataSha256EqualsDestinationReadback": True,
                "directPermissionCheck": {
                    "method": "Google Drive list_permissions",
                    "activePermission": {
                        "emailAddress": "owner@example.test",
                        "role": "owner",
                        "type": "user",
                    },
                    "activePermissionCount": 1,
                    "publicOrDomainPermissionObserved": False,
                },
                "zipIntegrity": {
                    "passed": True,
                    "extractedToFilesystem": False,
                    "repacked": False,
                },
            })
        manifest_bytes = json.dumps(
            {"repository": "FedorMilovanov/Research", "artifacts": manifest_items},
            separators=(",", ":"),
        ).encode()
        manifest_sha = hashlib.sha256(manifest_bytes).hexdigest()
        receipt = {
            "status": "ACQUIRED_DURABLE_8_OF_8_PRIVATE_DRIVE_READBACK_VERIFIED",
            "custodyState": "ACQUIRED_DURABLE",
            "sourceManifestSha256": manifest_sha,
            "sourceManifest": {
                "repositoryPath": "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json",
                "sha256": manifest_sha,
                "driveRawReadbackVerified": True,
            },
            "destination": {
                "provider": "Google Drive",
                "custodyOwner": {
                    "emailAddress": "owner@example.test",
                    "githubLoginAuthorityObserved": "FedorMilovanov",
                },
            },
            "artifacts": receipt_items,
            "publicationAndLegalBoundary": {
                "publicationState": "BLOCKED",
                "rightsState": "PRIVATE_STUDY_ONLY",
                "holds": ["PUBLICATION_HOLD", "RIGHTS_HOLD", "EVIDENCE_HOLD"],
                "statement": "This receipt does not obtain publication authorization or rights clearance.",
            },
        }
        receipt_bytes = json.dumps(receipt, separators=(",", ":")).encode()
        durable = {
            "status": "RESEARCH_ONLY_PUBLICATION_HOLD",
            "supplementalCustodyReceiptSets": [{
                "id": "G3-ACTIONS-PRESERVATION-CUSTODY-RECEIPT-2026-11-21",
                "status": receipt["status"],
                "artifactCount": 8,
                "totalDestinationBytes": total_bytes,
                "sourceManifestRepositoryPath": "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json",
                "receiptRepositoryPath": "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json",
                "sourceManifestSha256": manifest_sha,
                "receiptSha256": hashlib.sha256(receipt_bytes).hexdigest(),
            }],
        }
        files = {
            "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json": manifest_bytes,
            "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json": receipt_bytes,
            "G3_HISTORY/DURABLE_CUSTODY_MANIFEST.json": json.dumps(durable, separators=(",", ":")).encode(),
        }
        for relative, raw in files.items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        return ids

    def test_expired_g3_artifact_url_requires_full_pinned_custody_chain(self):
        ids = self.write_custody_fixture()
        url = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[0]}"
        source_path = "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        self.assertTrue(preserved_g3_artifact_reference(url, source_path, self.root))

        receipt_path = self.root / "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json"
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt["artifacts"][0]["destinationSha256Readback"] = "0" * 64
        receipt_path.write_text(json.dumps(receipt, separators=(",", ":")), encoding="utf-8")
        self.assertFalse(preserved_g3_artifact_reference(url, source_path, self.root))

    def test_g3_receipt_source_manifest_path_is_exact(self):
        ids = self.write_custody_fixture()
        url = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[0]}"
        source_path = "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        receipt_path = self.root / "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json"
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt["sourceManifest"]["repositoryPath"] = "G3_HISTORY/other-manifest.json"
        receipt_bytes = json.dumps(receipt, separators=(",", ":")).encode()
        receipt_path.write_bytes(receipt_bytes)
        durable_path = self.root / "G3_HISTORY/DURABLE_CUSTODY_MANIFEST.json"
        durable = json.loads(durable_path.read_text(encoding="utf-8"))
        durable["supplementalCustodyReceiptSets"][0]["receiptSha256"] = hashlib.sha256(receipt_bytes).hexdigest()
        durable_path.write_text(json.dumps(durable, separators=(",", ":")), encoding="utf-8")
        self.assertFalse(preserved_g3_artifact_reference(url, source_path, self.root))

    def test_g3_source_repository_binding_is_exact(self):
        ids = self.write_custody_fixture()
        url = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[0]}"
        source_path = "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        manifest_path = self.root / "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        receipt_path = self.root / "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json"
        durable_path = self.root / "G3_HISTORY/DURABLE_CUSTODY_MANIFEST.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["repository"] = "FedorMilovanov/Other"
        manifest_bytes = json.dumps(manifest, separators=(",", ":")).encode()
        manifest_path.write_bytes(manifest_bytes)
        manifest_sha = hashlib.sha256(manifest_bytes).hexdigest()
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt["sourceManifestSha256"] = manifest_sha
        receipt["sourceManifest"]["sha256"] = manifest_sha
        receipt_bytes = json.dumps(receipt, separators=(",", ":")).encode()
        receipt_path.write_bytes(receipt_bytes)
        durable = json.loads(durable_path.read_text(encoding="utf-8"))
        supplemental = durable["supplementalCustodyReceiptSets"][0]
        supplemental["sourceManifestSha256"] = manifest_sha
        supplemental["receiptSha256"] = hashlib.sha256(receipt_bytes).hexdigest()
        durable_path.write_text(json.dumps(durable, separators=(",", ":")), encoding="utf-8")
        self.assertFalse(preserved_g3_artifact_reference(url, source_path, self.root))

    def test_g3_publication_and_rights_holds_are_mandatory(self):
        ids = self.write_custody_fixture()
        url = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[0]}"
        source_path = "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        receipt_path = self.root / "G3_HISTORY/G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json"
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt["publicationAndLegalBoundary"]["holds"].remove("PUBLICATION_HOLD")
        receipt_bytes = json.dumps(receipt, separators=(",", ":")).encode()
        receipt_path.write_bytes(receipt_bytes)
        durable_path = self.root / "G3_HISTORY/DURABLE_CUSTODY_MANIFEST.json"
        durable = json.loads(durable_path.read_text(encoding="utf-8"))
        durable["supplementalCustodyReceiptSets"][0]["receiptSha256"] = hashlib.sha256(receipt_bytes).hexdigest()
        durable_path.write_text(json.dumps(durable, separators=(",", ":")), encoding="utf-8")
        self.assertFalse(preserved_g3_artifact_reference(url, source_path, self.root))

    def test_documented_failed_archive_route_is_historical_probe_not_source(self):
        url = (
            "https://dn720002.ca.archive.org/0/items/sim_great-britain-public-record-1625-1649-"
            "domestic-series_1628-1629/sim_great-britain-public-record-1625-1649-domestic-series_"
            "1628-1629_0338.jp2"
        )
        source_path = (
            "БИОГРАФИИ/Стивен Чарнок/supplemental-audits/"
            "BLOCK1_ENGLAND_IRELAND_1628_1680_CONTEXT_LEDGER_2026-10-28.md"
        )
        ledger = self.root / source_path
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(
            f"F-2026-10-29-283 — candidate route {url} — HTTP 500; not an image response.\n",
            encoding="utf-8",
        )
        self.assertTrue(documented_failed_route_reference(url, source_path, self.root))
        self.assertFalse(documented_failed_route_reference(url, "docs/other.md", self.root))

        ledger.write_text(
            f"F-2026-10-29-283 — candidate route {url} — SUCCESS; image returned.\n",
            encoding="utf-8",
        )
        self.assertFalse(documented_failed_route_reference(url, source_path, self.root))

    def test_artifact_outside_receipt_or_wrong_source_path_stays_actionable(self):
        ids = self.write_custody_fixture()
        source_path = "G3_HISTORY/G3_ACTIONS_PRESERVATION_SOURCE_MANIFEST_2026-11-21.json"
        outside = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[-1] + 1}"
        self.assertFalse(preserved_g3_artifact_reference(outside, source_path, self.root))
        inside = f"https://api.github.com/repos/FedorMilovanov/Research/actions/artifacts/{ids[0]}"
        self.assertFalse(preserved_g3_artifact_reference(inside, "G3_HISTORY/other.json", self.root))



class WorkflowReplacementAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.text = (Path(__file__).resolve().parents[2] /
                     ".github/workflows/total-cross-repo-source-audit.yml").read_text(encoding="utf-8")
        self.paths = ("data/source-url-replacements-2026-08-02.json",
                      "SOURCE_LIBRARY/CURRENT_SOURCE_URL_AUTHORITY_2026-08-02.md",
                      "scripts/validate_source_url_replacements.py")

    def test_replacement_authority_triggers_both_events(self):
        pr = self.text.split("  pull_request:\n", 1)[1].split("  push:\n", 1)[0]
        push = self.text.split("  push:\n", 1)[1].split("  schedule:\n", 1)[0]
        for path in self.paths:
            for event in (pr, push):
                self.assertEqual(event.count("      - '" + path + "'"), 1, path)

    def test_replacement_validation_precedes_classification(self):
        self.assertLess(self.text.index("run: python -B scripts/validate_source_url_replacements.py"),
                        self.text.index("run: python SOURCE_LIBRARY/tools/classify_dead_source_urls.py"))

    def test_replacement_inputs_in_reproducibility_package(self):
        for path in self.paths:
            copy = "cp " + path + " total-audit-output/"
            self.assertLess(self.text.index(copy), self.text.index("PACKAGE_MANIFEST.json"))



if __name__ == "__main__":
    unittest.main()
