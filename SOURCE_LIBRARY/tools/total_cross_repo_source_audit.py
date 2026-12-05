#!/usr/bin/env python3
"""Deterministic cross-repository source/archive audit.

The program scans the exact committed Research checkout and fresh shallow clones of the other three project repositories,
creates machine-readable queues, and never modifies tracked source files. URL
parsing is fail-closed: malformed text is classified, not allowed to crash or be
silently rewritten by a workflow step.
"""
from __future__ import annotations

import ast
import csv
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlparse

import requests

OWNER = "FedorMilovanov"
REPOS = ("TheLegendaryPoet", "gb-is-my-strength", "Research", "AuditRepo")
TEXT_EXTS = {
    ".md", ".mdx", ".txt", ".html", ".htm", ".xml", ".json", ".jsonl",
    ".yaml", ".yml", ".toml", ".ini", ".cfg", ".csv", ".tsv", ".js",
    ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".css", ".scss", ".astro",
    ".py", ".sh", ".ps1", ".cmd", ".bat", ".sql", ".graphql", ".svg",
}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff", ".bmp", ".avif", ".svg"}
DOC_EXTS = {".pdf", ".doc", ".docx", ".odt", ".epub", ".djvu", ".mobi"}
ARCHIVE_EXTS = {".zip", ".7z", ".rar", ".tar", ".gz", ".bz2", ".xz"}
SKIP_DIRS = {".git", "node_modules", ".next", ".astro", ".cache", ".venv", "venv", "dist", "build", "coverage"}
URL_START_RE = re.compile(r"https?://", re.I)
MARKDOWN_LINK_START_RE = re.compile(r"!?\[[^\]]*\]\(", re.I)
ATTR_RE = re.compile(r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
MARKUP_EXTS = {".md", ".mdx", ".html", ".htm", ".astro", ".jsx", ".tsx", ".vue", ".svelte", ".svg"}
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SOURCE_WORDS = re.compile(
    r"source|reference|bibliograph|provenance|rights|license|licence|research|archive|"
    r"manuscript|audit|источник|литератур|библиограф|прав[ао]|лиценз|архив|рукопис",
    re.I,
)
SOURCE_MARKER_RE = re.compile(r"источник|sources?|bibliograph|references?|примечан|сноск|литератур", re.I)
EDITORIAL_RE = re.compile(r"(^|/)(articles?|biografii|hard-texts|content|poets?|research|baptisty-rossii)(/|$)", re.I)
USER_AGENT = "TheLegendaryPoet-SourceAudit/2.0 (+https://github.com/FedorMilovanov/Research)"


@dataclass(frozen=True)
class Thresholds:
    max_new_dead: int
    max_new_missing_local: int
    max_new_publication_provenance: int


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def git_head(root: Path) -> str:
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()


def snapshot_research(source: Path, destination: Path) -> str:
    """Audit the executing commit, not a possibly unrelated remote main."""
    head = git_head(source)
    run(["git", "init", "--quiet", str(destination)])
    run(["git", "fetch", "--no-tags", "--depth", "1", str(source), head], destination)
    run(["git", "checkout", "--detach", "FETCH_HEAD"], destination)
    if git_head(destination) != head:
        raise RuntimeError("Research audit snapshot HEAD mismatch")
    return head


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_read(path: Path, max_bytes: int = 4_000_000) -> str | None:
    try:
        if path.stat().st_size > max_bytes:
            return None
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def normalize_url(raw: str) -> str:
    return html.unescape(raw).rstrip(".,;:!?\"'»”")


def extract_external_urls(text: str) -> list[str]:
    """Extract full URLs from Markdown destinations and ordinary text.

    Markdown destinations need balanced-parenthesis parsing: valid slugs may
    contain apostrophes and parentheses (for example Wikimedia/Folger titles).
    The generic scanner then handles bare URLs, HTML attributes and quoted
    examples without double-counting Markdown destinations.
    """
    masked = list(text)
    urls: list[str] = []

    for match in MARKDOWN_LINK_START_RE.finditer(text):
        start = match.end()
        if start < len(text) and text[start] == "<":
            end = text.find(">", start + 1)
            if end < 0:
                raw, dest_end = "", start
            else:
                raw, dest_end = text[start + 1:end], end + 1
        else:
            index = start
            depth = 0
            while index < len(text):
                char = text[index]
                if char.isspace() or char in '<>"{}[]' or char == chr(96):
                    break
                if char == "(":
                    depth += 1
                elif char == ")":
                    if depth == 0:
                        break
                    depth -= 1
                index += 1
            raw, dest_end = text[start:index], index

        if (raw.startswith(("http://", "https://"))
                and not (dest_end < len(text) and text[dest_end] in "{<")):
            urls.append(normalize_url(raw))
        for index in range(start, dest_end):
            masked[index] = " "

    remaining = "".join(masked)
    for match in URL_START_RE.finditer(remaining):
        start = match.start()
        index = start
        depth = 0
        while index < len(remaining):
            char = remaining[index]
            if char.isspace() or char in '<>"{}[]' or char == chr(96):
                break
            if char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    break
                depth -= 1
            index += 1
        # A URL cut immediately before a dynamic f-string/angle-bracket
        # placeholder is a template, not a live service endpoint.
        if index < len(remaining) and remaining[index] in "{<":
            continue
        raw = normalize_url(remaining[start:index])
        if raw:
            urls.append(raw)

    return list(dict.fromkeys(url for url in urls if url))


def parse_domain(url: str) -> tuple[str, str]:
    try:
        parsed = urlparse(url)
    except ValueError as exc:
        return "[invalid-url-text]", f"ValueError: {exc}"
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return "[invalid-url-text]", "missing scheme or host"
    return parsed.netloc.lower().removeprefix("www."), ""


def should_skip(path: Path, root: Path) -> bool:
    return any(part in SKIP_DIRS for part in path.relative_to(root).parts)


def local_target_exists(source: Path, target: str, repo_root: Path) -> tuple[bool, str]:
    target = html.unescape(target.strip())
    if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "#", "//")):
        return True, "external-or-anchor"
    target = unquote(target.split("#", 1)[0].split("?", 1)[0])
    if not target:
        return True, "anchor"
    candidate = repo_root / target.lstrip("/") if target.startswith("/") else source.parent / target
    candidate = candidate.resolve()
    root_resolved = repo_root.resolve()
    if candidate != root_resolved and root_resolved not in candidate.parents:
        return True, "outside-repo"
    fallbacks = [
        candidate,
        candidate.with_suffix(".html") if not candidate.suffix else candidate,
        candidate / "index.html",
        repo_root / "public" / target.lstrip("/"),
        repo_root / "src" / target.lstrip("/"),
    ]
    for item in fallbacks:
        if item.exists():
            return True, item.relative_to(repo_root).as_posix()
    return False, candidate.relative_to(repo_root).as_posix()


def strip_inline_code(line: str) -> str:
    """Blank matching inline-code spans, including double-backtick spans."""
    chars = list(line)
    i = 0
    while i < len(line):
        if line[i] != "`":
            i += 1
            continue
        end = i
        while end < len(line) and line[end] == "`":
            end += 1
        width = end - i
        close = end
        closing_end = None
        while close < len(line):
            if line[close] != "`":
                close += 1
                continue
            run_end = close
            while run_end < len(line) and line[run_end] == "`":
                run_end += 1
            if run_end - close == width:
                closing_end = run_end
                break
            close = run_end
        if closing_end is None:
            i = end
            continue
        # A code span inside a Markdown link label is still part of the link
        # syntax. Remove its delimiters but preserve its visible label text.
        prefix = line[:i]
        inside_link_label = prefix.rfind("[") > prefix.rfind("]") and line.find("](", closing_end) >= 0
        if inside_link_label:
            for position in range(i, end):
                chars[position] = " "
            for position in range(close, closing_end):
                chars[position] = " "
        else:
            for position in range(i, closing_end):
                chars[position] = " "
        i = closing_end
    return "".join(chars)


def strip_markdown_code(text: str) -> str:
    """Remove fenced and inline code before interpreting Markdown locators."""
    output = []
    fence = None
    for line in text.splitlines():
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        closing = re.match(r"^ {0,3}(\`{3,}|~{3,})\s*$", line)
        if fence is None and opening:
            fence = (opening.group(1)[0], len(opening.group(1)))
            output.append("")
            continue
        if fence is not None:
            if closing and closing.group(1)[0] == fence[0] and len(closing.group(1)) >= fence[1]:
                fence = None
            output.append("")
            continue
        output.append(strip_inline_code(line))
    return "\n".join(output)


def raw_markdown_targets(text: str) -> list[str]:
    return [parts[0] for m in MD_LINK_RE.finditer(text)
            if (parts := m.group(1).strip().split())]


def markdown_targets(text: str) -> list[str]:
    return raw_markdown_targets(strip_markdown_code(text))


def extract_local_targets(source: Path, text: str) -> list[str]:
    suffix = source.suffix.lower()
    links = markdown_targets(text)
    if suffix in MARKUP_EXTS:
        attribute_text = strip_markdown_code(text) if suffix in {".md", ".mdx"} else text
        links.extend(m.group(1).strip() for m in ATTR_RE.finditer(attribute_text))
    return list(dict.fromkeys(links))


def committed_file(root: Path, relative: str) -> Path | None:
    if (not relative or relative.startswith(("/", "\\")) or "\\" in relative
            or ":" in relative or ".." in relative.split("/")):
        return None
    candidate = (root / relative).resolve()
    if not candidate.is_relative_to(root.resolve()) or not candidate.is_file():
        return None
    return candidate


def embedded_locator_contexts(source: Path, text: str, root: Path) -> dict[str, tuple[str, str]]:
    """Distinguish literal test fixtures, generated templates and schema-declared Markdown bases.

    A target is classified only if every raw occurrence is accounted for in
    the typed context. Unknown schemas, mixed contexts, and missing real
    targets remain in the original missing-link queue.
    """
    is_test = source.suffix == ".py" and source.name.startswith("test_")
    relative = source.relative_to(root).as_posix()
    generated_template = source.suffix == ".py" and relative == "scripts/scaffold_project.py"
    sync = relative == "ИСКУПЛЕНИЕ/evidence/synchronization_2026-11-02.json"
    fathers_registry = relative == "ИСКУПЛЕНИЕ/fathers/data/fathers-corpus-v1.json"
    state_stamps_registry = relative == "data/state-stamps-2026-11-18.json"
    gill_historical_doc = relative == "БИОГРАФИИ/Джон Гилл/01_SERIES_GAPS_AND_PRIMARY_SOURCES.md"
    if not (is_test or generated_template or sync or fathers_registry or state_stamps_registry or gill_historical_doc):
        return {}
    raw_counts = Counter(raw_markdown_targets(text) if (is_test or generated_template) else markdown_targets(text))
    if not raw_counts:
        return {}
    suffix = source.suffix.lower()
    attribute_text = strip_markdown_code(text) if suffix in {".md", ".mdx"} else text
    attr_targets = ({m.group(1).strip() for m in ATTR_RE.finditer(attribute_text)}
                    if suffix in MARKUP_EXTS else set())
    found: dict[str, list[tuple[str, str] | None]] = defaultdict(list)

    def record_targets(targets: list[str], kind: str | None = None, origin: Path | None = None) -> None:
        for target in targets:
            if kind == "TEST_FIXTURE_NOT_LIVE_LOCATOR":
                found[target].append((kind, "unittest literal"))
            elif kind == "SCHEMA_CONTEXT_RESOLVES" and origin is not None:
                decoded = unquote(html.unescape(target).split("#", 1)[0].split("?", 1)[0])
                # Only actual in-repository files count, not route fallbacks.
                candidate = (origin / decoded).resolve()
                if (decoded and not decoded.startswith(("/", "\\")) and "\\" not in decoded
                        and ":" not in decoded and candidate.is_relative_to(root.resolve())
                        and candidate.is_file()):
                    found[target].append((kind, candidate.relative_to(root.resolve()).as_posix()))
                else:
                    found[target].append(None)
            else:
                found[target].append(None)

    def record(value: str, kind: str | None = None, origin: Path | None = None) -> None:
        record_targets(markdown_targets(value), kind, origin)

    def record_raw(value: str, kind: str | None = None, origin: Path | None = None) -> None:
        record_targets(raw_markdown_targets(value), kind, origin)

    if is_test:
        try:
            syntax = ast.parse(text)
        except SyntaxError:
            return {}
        fixture_nodes = set()
        for cls in ast.walk(syntax):
            if not isinstance(cls, ast.ClassDef):
                continue
            if not any(isinstance(base, ast.Attribute) and isinstance(base.value, ast.Name)
                       and base.value.id == "unittest" and base.attr == "TestCase" for base in cls.bases):
                continue
            for method in cls.body:
                if isinstance(method, ast.FunctionDef) and (method.name.startswith("test_") or method.name == "setUp"):
                    fixture_nodes.update(id(node) for node in ast.walk(method))
        for node in ast.walk(syntax):
            if not isinstance(node, ast.Constant) or not isinstance(node.value, str):
                continue
            if id(node) in fixture_nodes:
                # The AST value decodes escaped delimiters (e.g. \\x60) used
                # by tests to construct Markdown code fences at runtime.
                for target in raw_markdown_targets(node.value):
                    found[target].append(("TEST_FIXTURE_NOT_LIVE_LOCATOR", "unittest literal"))
            else:
                record(node.value, None)

    elif generated_template:
        try:
            syntax = ast.parse(text)
        except SyntaxError:
            return {}
        for node in ast.walk(syntax):
            if not isinstance(node, ast.Assign):
                continue
            template_names = {
                target.id for target in node.targets
                if isinstance(target, ast.Name) and target.id in {"DOC_MAP_TEMPLATE", "VERIFIED_README"}
            }
            if not template_names:
                continue
            template_name = sorted(template_names)[0]
            for value in ast.walk(node.value):
                if isinstance(value, ast.Constant) and isinstance(value.value, str):
                    for target in raw_markdown_targets(value.value):
                        found[target].append(("GENERATED_TEMPLATE_RELATIVE_LINK",
                                              f"{template_name} generated project-root link"))

    elif source.suffix == ".json":
        try:
            data = json.loads(text)
        except ValueError:
            return {}
        expected_schema = "state-stamps/1" if state_stamps_registry else 1
        if not isinstance(data, dict) or data.get("schemaVersion") != expected_schema:
            return {}
        state_stamps = (state_stamps_registry
                        and data.get("authorityId") == "STATE-STAMPS-2026-11-18"
                        and data.get("root") == ".")
        fathers = (fathers_registry
                   and data.get("authorityId") == "FATHERS-CORPUS-AUTHORITY-2026-10-07"
                   and data.get("corpusPath") == "ИСКУПЛЕНИЕ/fathers")
        entry = committed_file(root, str(data.get("stableEntrypoint", ""))) if fathers else None
        corpus = root / data["corpusPath"] if fathers else None
        if entry is None or corpus is None or entry.parent != corpus.resolve():
            corpus = None

        def walk(value, keys=(), parent=None):
            if isinstance(value, dict):
                for key, child in value.items():
                    walk(child, (*keys, key), value)
            elif isinstance(value, list):
                for i, child in enumerate(value):
                    walk(child, (*keys, i), parent)
            elif isinstance(value, str):
                origin = None
                raw_schema_locator = (fathers and len(keys) == 3
                                      and keys[0] == "falseFriendRegister" and keys[2] == "tag")
                if sync and len(keys) == 3 and keys[0] == "repairs" and keys[2] in {"required", "removed"}:
                    owner = committed_file(root, str((parent or {}).get("file", "")))
                    if owner is not None:
                        origin = owner.parent
                elif corpus is not None and keys and (
                    (len(keys) == 3 and (keys[0], keys[2]) in {
                        ("falseFriendRegister", "tag"), ("silences", "result")})
                    or (len(keys) == 4 and keys[:2] == ("claimRegister20261026", "строки")
                        and keys[3] == "срез")):
                    origin = corpus
                if raw_schema_locator and origin is not None:
                    # This machine tag has a known legacy stray backtick before
                    # its inline-code link label. Its declared target is still
                    # resolved only against the pinned fathers corpus root.
                    record_raw(value, "SCHEMA_CONTEXT_RESOLVES", origin)
                else:
                    record(value, "SCHEMA_CONTEXT_RESOLVES" if origin is not None else None, origin)

        if not state_stamps:
            walk(data)
        if state_stamps and isinstance(data.get("findings"), list):
            for finding in data["findings"]:
                if not isinstance(finding, dict) or not isinstance(finding.get("text"), str):
                    continue
                owner = committed_file(root, str(finding.get("file", "")))
                if owner is not None:
                    record(finding["text"], "SCHEMA_CONTEXT_RESOLVES", owner.parent)

    elif gill_historical_doc:
        try:
            ledger = json.loads((root / "data/relative-link-exceptions-v1.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            ledger = {}
        expected = {
            "../AUDIT_gb-main_e044908e_2026-07-05.md",
            "./AUDIT_gb-main_14a49be8_2026-07-06_cycle2.md",
            "./AUDIT_gb-main_14a49be8_2026-07-06_cycle3.md",
            "../verified/MASTER_BUG_MATRIX.md",
        }
        entries = [entry for entry in ledger.get("exceptions", [])
                   if entry.get("file") == relative and entry.get("kind") == "DOCUMENTED_EXTERNAL_CHECKOUT"]
        section = re.search(r"(?ms)^## 7\. Перекрёстные ссылки\s*\n(.*?)(?=^## |\Z)", text)
        if (ledger.get("schemaVersion") == 1
                and ledger.get("authorityId") == "RESEARCH-RELATIVE-LINK-EXCEPTIONS-V1"
                and len(entries) == 4 and {entry.get("target") for entry in entries} == expected
                and all("HISTORICAL" in entry.get("reason", "") for entry in entries)
                and section is not None
                and "**пять ссылок выше ведут на объекты, которых нет в этом репозитории.**" in section.group(1)
                and "`HISTORICAL`" in section.group(1)
                and "`AUDIT_gb-main_*`" in section.group(1)
                and "`verified/MASTER_BUG_MATRIX.md`" in section.group(1)
                and "не были перемещены вместе с отделом" in section.group(1)):
            section_counts = Counter(markdown_targets(section.group(1)))
            for target in expected:
                if raw_counts[target] == 1 and section_counts[target] == 1:
                    found[target].append(("DOCUMENTED_EXTERNAL_CHECKOUT",
                                          "§7 HISTORICAL; parallel audit checkout not migrated"))

    result = {}
    for target, entries in found.items():
        if target in attr_targets or raw_counts[target] != len(entries) or not entries or None in entries:
            continue
        kinds = {item[0] for item in entries}
        if len(kinds) == 1:
            result[target] = (next(iter(kinds)), " | ".join(sorted({item[1] for item in entries})))
    return result


def provenance_nearby(path: Path, repo_root: Path) -> bool:
    names = {
        "readme.md", "sources.md", "source.md", "rights.md", "license", "license.md",
        "provenance.md", "metadata.json", "manifest.json", "credits.md", "attribution.md",
        "источники.md", "права.md",
    }
    for parent in (path.parent, *list(path.parents)[:3]):
        if parent == repo_root.parent:
            break
        try:
            for child in parent.iterdir():
                if not child.is_file():
                    continue
                low = child.name.lower()
                if low in names or SOURCE_WORDS.search(low):
                    return True
                if child.stem.lower() == path.stem.lower() and child.suffix.lower() in {".md", ".txt", ".json", ".yaml", ".yml", ".csv"}:
                    return True
        except OSError:
            continue
        if parent == repo_root:
            break
    return False


def audit_url(session: requests.Session, url: str) -> dict[str, str | int | float]:
    domain, parse_error = parse_domain(url)
    if parse_error:
        return {
            "url": url, "status": "MALFORMED", "code": 0, "final_url": "",
            "content_type": "", "seconds": 0.0, "error": parse_error,
        }
    started = time.monotonic()
    try:
        response = session.get(url, timeout=(6, 14), allow_redirects=True, stream=True)
        code = int(response.status_code)
        final_url = response.url
        content_type = response.headers.get("content-type", "")[:160]
        response.close()
        if 200 <= code < 400:
            status = "OK"
        elif code in {401, 403, 429, 451}:
            status = "RESTRICTED"
        elif code in {404, 410}:
            status = "DEAD"
        elif 500 <= code < 600:
            status = "SERVER_ERROR"
        else:
            status = "HTTP_ERROR"
        return {
            "url": url, "status": status, "code": code, "final_url": final_url,
            "content_type": content_type, "seconds": round(time.monotonic() - started, 3), "error": "",
        }
    except requests.RequestException as exc:
        return {
            "url": url, "status": "REQUEST_ERROR", "code": 0, "final_url": "",
            "content_type": "", "seconds": round(time.monotonic() - started, 3),
            "error": f"{type(exc).__name__}: {exc}"[:300],
        }


def load_baseline(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def main() -> int:
    work = Path(os.environ.get("AUDIT_WORK", "_total_audit_work")).resolve()
    out = Path(os.environ.get("AUDIT_OUT", "total-audit-output")).resolve()
    baseline_path = Path(os.environ.get("AUDIT_BASELINE", "SOURCE_LIBRARY/audit-baseline.json"))
    thresholds = Thresholds(
        max_new_dead=int(os.environ.get("MAX_NEW_DEAD", "0")),
        max_new_missing_local=int(os.environ.get("MAX_NEW_MISSING_LOCAL", "0")),
        max_new_publication_provenance=int(os.environ.get("MAX_NEW_PUBLICATION_PROVENANCE", "0")),
    )
    shutil.rmtree(work, ignore_errors=True)
    shutil.rmtree(out, ignore_errors=True)
    work.mkdir(parents=True)
    out.mkdir(parents=True)

    repo_commits = {}
    for repo in REPOS:
        destination = work / repo
        if repo == "Research":
            repo_commits[repo] = snapshot_research(Path(__file__).resolve().parents[2], destination)
        else:
            run(["git", "clone", "--depth", "1", f"https://github.com/{OWNER}/{repo}.git", str(destination)])
            repo_commits[repo] = git_head(destination)
    (out / "repo_commits.json").write_text(json.dumps(repo_commits, indent=2) + "\n", encoding="utf-8")
    # Carry the canonical exception ledger from the exact scanned snapshot.
    # Refiner checks its byte identity against inventory.csv before using it.
    shutil.copyfile(work / "Research/data/relative-link-exceptions-v1.json",
                    out / "relative-link-exceptions-v1.json")

    inventory: list[dict] = []
    url_occurrences: list[dict] = []
    malformed_urls: list[dict] = []
    missing_local: list[dict] = []
    assets_without_provenance: list[dict] = []
    source_related: list[dict] = []
    content_without_sources: list[dict] = []
    hashes: dict[str, list[dict]] = defaultdict(list)
    repo_stats: dict[str, dict] = {}
    domain_counter: Counter[str] = Counter()

    for repo in REPOS:
        root = work / repo
        stats = Counter()
        for path in root.rglob("*"):
            if not path.is_file() or should_skip(path, root):
                continue
            rel = path.relative_to(root).as_posix()
            size = path.stat().st_size
            suffix = path.suffix.lower()
            if suffix in IMAGE_EXTS:
                kind = "image"
            elif suffix in DOC_EXTS:
                kind = "document"
            elif suffix in ARCHIVE_EXTS:
                kind = "archive"
            elif suffix in TEXT_EXTS or path.name.lower() in {"license", "readme", "cname"}:
                kind = "text"
            else:
                kind = "other"
            digest = ""
            if size <= 250_000_000:
                try:
                    digest = sha256_file(path)
                except OSError:
                    digest = ""
            if digest and size >= 512:
                hashes[digest].append({"repo": repo, "path": rel, "size": size})
            inventory.append({"repo": repo, "path": rel, "size_bytes": size, "extension": suffix, "kind": kind, "sha256": digest})
            stats["files"] += 1
            stats["size_bytes"] += size
            stats[f"kind:{kind}"] += 1

            if SOURCE_WORDS.search(rel):
                source_related.append({"repo": repo, "path": rel, "size_bytes": size, "reason": "path-keyword"})
            if kind in {"image", "document", "archive"} and not provenance_nearby(path, root):
                assets_without_provenance.append({
                    "repo": repo, "path": rel, "size_bytes": size, "kind": kind,
                    "reason": "no nearby README/source/rights/license/provenance sidecar detected",
                })

            text = safe_read(path) if kind == "text" else None
            if text is None:
                continue
            stats["text_files"] += 1
            urls_here: list[str] = []
            for raw in extract_external_urls(text):
                url = normalize_url(raw)
                domain, parse_error = parse_domain(url)
                if parse_error:
                    malformed_urls.append({"repo": repo, "path": rel, "url": url, "error": parse_error})
                    continue
                urls_here.append(url)
                domain_counter[domain] += 1
                url_occurrences.append({"repo": repo, "path": rel, "url": url, "domain": domain})
            stats["url_occurrences"] += len(urls_here)

            links = extract_local_targets(path, text)
            contexts = embedded_locator_contexts(path, text, root)
            for target in dict.fromkeys(links):
                exists, resolved = local_target_exists(path, target, root)
                if not exists:
                    kind, context = contexts.get(target, ("", ""))
                    missing_local.append({"repo": repo, "source_path": rel, "target": target,
                                          "resolved_candidate": resolved, "locator_kind": kind,
                                          "locator_context": context})

            if EDITORIAL_RE.search(rel) and suffix in {".md", ".mdx", ".html", ".astro"}:
                if not urls_here and not SOURCE_MARKER_RE.search(text):
                    content_without_sources.append({
                        "repo": repo, "path": rel, "size_bytes": size,
                        "reason": "editorial content has no URL and no source/bibliography marker",
                    })
        repo_stats[repo] = dict(stats)

    duplicate_rows: list[dict] = []
    duplicate_groups = 0
    duplicate_bytes = 0
    for digest, items in hashes.items():
        if len(items) < 2:
            continue
        duplicate_groups += 1
        duplicate_bytes += items[0]["size"] * (len(items) - 1)
        for index, item in enumerate(items, 1):
            duplicate_rows.append({"sha256": digest, "group_size": len(items), "item_index": index, **item})

    unique_urls = sorted({row["url"] for row in url_occurrences})
    audit_cap = int(os.environ.get("URL_AUDIT_CAP", "1200"))
    urls_to_test = unique_urls[:audit_cap]
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept": "text/html,application/json,application/pdf,*/*;q=0.8"})
    url_results: list[dict] = []
    workers = int(os.environ.get("URL_AUDIT_WORKERS", "24"))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(audit_url, session, url): url for url in urls_to_test}
        for index, future in enumerate(as_completed(futures), 1):
            url_results.append(future.result())
            if index % 50 == 0:
                print(f"audited {index}/{len(urls_to_test)} URLs", flush=True)
    for url in unique_urls[audit_cap:]:
        url_results.append({
            "url": url, "status": "NOT_TESTED_CAP", "code": 0, "final_url": "",
            "content_type": "", "seconds": 0.0, "error": "beyond audit cap",
        })
    url_results.sort(key=lambda row: str(row["url"]))

    write_csv(out / "inventory.csv", ["repo", "path", "size_bytes", "extension", "kind", "sha256"], inventory)
    write_csv(out / "url_occurrences.csv", ["repo", "path", "url", "domain"], url_occurrences)
    write_csv(out / "malformed_url_occurrences.csv", ["repo", "path", "url", "error"], malformed_urls)
    write_csv(out / "url_audit.csv", ["url", "status", "code", "final_url", "content_type", "seconds", "error"], url_results)
    write_csv(out / "missing_local_links.csv", ["repo", "source_path", "target", "resolved_candidate",
                                                  "locator_kind", "locator_context"], missing_local)
    write_csv(out / "duplicate_files.csv", ["sha256", "group_size", "item_index", "repo", "path", "size"], duplicate_rows)
    write_csv(out / "assets_without_provenance.csv", ["repo", "path", "size_bytes", "kind", "reason"], assets_without_provenance)
    write_csv(out / "source_related_files.csv", ["repo", "path", "size_bytes", "reason"], source_related)
    write_csv(out / "editorial_content_without_sources.csv", ["repo", "path", "size_bytes", "reason"], content_without_sources)
    (out / "all_unique_urls.txt").write_text("\n".join(unique_urls) + "\n", encoding="utf-8")
    (out / "repo_stats.json").write_text(json.dumps(repo_stats, ensure_ascii=False, indent=2), encoding="utf-8")

    status_counts = Counter(str(row["status"]) for row in url_results)
    publication_provenance = [
        row for row in assets_without_provenance
        if row["repo"] in {"TheLegendaryPoet", "gb-is-my-strength"} and str(row["path"]).startswith("public/")
    ]
    summary = {
        "repositories": len(REPOS),
        "files": len(inventory),
        "unique_urls": len(unique_urls),
        "url_status": dict(status_counts),
        "malformed_urls": len(malformed_urls),
        "missing_local": len(missing_local),
        "duplicate_groups": duplicate_groups,
        "duplicate_bytes": duplicate_bytes,
        "assets_without_provenance": len(assets_without_provenance),
        "publication_assets_without_provenance": len(publication_provenance),
        "editorial_content_without_sources": len(content_without_sources),
    }
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# Total cross-repository source/archive audit",
        "",
        "Generated from the exact committed Research checkout and fresh shallow clones of the other repositories; see repo_commits.json. The validator did not rewrite its own source.",
        "",
        "## Executive summary",
        "",
        *(f"- {key}: **{value}**" for key, value in summary.items() if key != "url_status"),
        f"- URL status: `{summary['url_status']}`",
        "",
        "## Required review queues",
        "",
        "1. `url_audit.csv`: confirm DEAD and persistent server/network failures.",
        "2. `missing_local_links.csv`: distinguish broken paths from generated routes.",
        "3. `assets_without_provenance.csv`: resolve custody, license and publication rights.",
        "4. `editorial_content_without_sources.csv`: add source apparatus where the heuristic is correct.",
        "5. `malformed_url_occurrences.csv`: repair source text rather than patching the auditor at runtime.",
    ]
    (out / "TOTAL_CROSS_REPO_SOURCE_AUDIT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    baseline = load_baseline(baseline_path)
    baseline_dead = int(baseline.get("dead_urls", 0))
    baseline_missing = int(baseline.get("missing_local_links", 0))
    baseline_provenance = int(baseline.get("publication_assets_without_provenance", 0))
    failures: list[str] = []
    current_dead = int(status_counts.get("DEAD", 0))
    if current_dead - baseline_dead > thresholds.max_new_dead:
        failures.append(f"new DEAD URLs: {current_dead - baseline_dead} > {thresholds.max_new_dead}")
    if len(missing_local) - baseline_missing > thresholds.max_new_missing_local:
        failures.append(f"new missing local links: {len(missing_local) - baseline_missing} > {thresholds.max_new_missing_local}")
    if len(publication_provenance) - baseline_provenance > thresholds.max_new_publication_provenance:
        failures.append(
            "new publication assets without provenance: "
            f"{len(publication_provenance) - baseline_provenance} > {thresholds.max_new_publication_provenance}"
        )

    print("AUDIT_COMPLETE", json.dumps(summary, ensure_ascii=False), flush=True)
    if failures:
        for failure in failures:
            print(f"GATE_FAILURE: {failure}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
