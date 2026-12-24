#!/usr/bin/env python3
"""Serve the current Justin Apology 67 L2 article as a local preview.

The page is rendered from JUSTIN-APOL-67_L2_ARTICLE.md on every request. It
never reads the old L1 copy or sends anything to Telegram. The copy button
fetches Markdown from the same origin and falls back if the preview frame's
permissions policy blocks the Clipboard API.
"""

from __future__ import annotations

import argparse
import html
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "SUNO_HYMNS" / "SUNO" / "JUSTIN-APOL-67_L2_ARTICLE.md"


PAGE = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>Иустин · Первая апология, глава 67 · L2 preview</title>
<style>
  :root {
    color-scheme: light;
    --paper: #f5f2ec;
    --surface: #fffefa;
    --ink: #26241f;
    --muted: #716d64;
    --line: #ded8cc;
    --accent: #785437;
    --quote: #f3efe7;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font: 16px/1.7 Georgia, "Iowan Old Style", "Palatino Linotype", serif;
  }
  .shell { max-width: 900px; margin: 0 auto; padding: 28px 20px 64px; }
  .topline {
    color: var(--accent); font: 700 12px/1.3 system-ui, sans-serif;
    letter-spacing: .12em; text-transform: uppercase;
  }
  header { margin: 0 0 22px; }
  header h1 { margin: 8px 0 4px; font: 700 26px/1.25 system-ui, sans-serif; }
  header p { color: var(--muted); margin: 0; font: 14px/1.5 system-ui, sans-serif; }
  .toolbar {
    display: flex; align-items: center; flex-wrap: wrap; gap: 10px;
    padding: 12px; margin: 18px 0 22px;
    border: 1px solid var(--line); border-radius: 10px; background: var(--surface);
    font: 14px/1.4 system-ui, sans-serif;
  }
  button, .download {
    appearance: none; border: 1px solid var(--accent); border-radius: 7px;
    padding: 9px 13px; background: var(--accent); color: white;
    font: 600 14px/1.2 system-ui, sans-serif; text-decoration: none; cursor: pointer;
  }
  .download, button.secondary { background: transparent; color: var(--accent); }
  button:focus-visible, .download:focus-visible { outline: 3px solid #d8b987; outline-offset: 2px; }
  #copy-status { color: var(--muted); }
  .manual-copy {
    margin: -12px 0 22px; padding: 12px;
    border: 1px solid var(--line); border-radius: 8px; background: var(--surface);
    font: 14px/1.45 system-ui, sans-serif;
  }
  .manual-copy[hidden] { display: none; }
  .manual-copy textarea {
    display: block; width: 100%; min-height: 220px; margin-top: 8px; padding: 10px;
    border: 1px solid var(--line); border-radius: 6px; color: var(--ink); background: white;
    font: 13px/1.5 ui-monospace, SFMono-Regular, Consolas, monospace;
  }
  .draft-note {
    margin: 0 0 24px; padding: 12px 15px; border-left: 3px solid #a36632;
    border-radius: 0 7px 7px 0; background: #fff8e9;
    color: #57432b; font: 14px/1.55 system-ui, sans-serif;
  }
  article {
    padding: clamp(20px, 5vw, 48px);
    border: 1px solid var(--line); border-radius: 12px; background: var(--surface);
    box-shadow: 0 10px 34px #352a1710;
  }
  article h1 { margin: 0 0 1.15em; font: 750 clamp(23px, 3.8vw, 32px)/1.2 system-ui, sans-serif; letter-spacing: .01em; }
  article h2 { margin: 1.8em 0 .65em; padding-bottom: .3em; border-bottom: 1px solid var(--line); font: 700 20px/1.3 system-ui, sans-serif; }
  article p { margin: 0 0 1em; }
  blockquote {
    margin: 1.2em 0 1.35em; padding: 12px 18px;
    border-left: 3px solid var(--accent); border-radius: 0 7px 7px 0;
    background: var(--quote);
  }
  blockquote p { margin: 0 0 .45em; }
  blockquote p:last-child { margin-bottom: 0; }
  blockquote .attribution { color: var(--muted); font: 14px/1.45 system-ui, sans-serif; }
  a { color: #624322; text-underline-offset: 3px; }
  footer { margin: 20px 2px 0; color: var(--muted); font: 12px/1.5 system-ui, sans-serif; }
  @media (max-width: 560px) {
    .shell { padding: 20px 12px 40px; }
    header h1 { font-size: 22px; }
    .toolbar { align-items: stretch; }
    button, .download { text-align: center; }
  }
</style>
</head>
<body>
<div class="shell">
  <header>
    <div class="topline">L2 · Telegram «Статья»</div>
    <h1>Иустин · Первая апология, глава 67</h1>
    <p>Предпросмотр Markdown-черновика · Ctrl+A выделяет только статью</p>
  </header>
  <div class="toolbar">
    <button id="select-article" class="secondary" type="button">Выделить статью</button>
    <button id="copy-markdown" type="button">Скопировать Markdown</button>
    <a class="download" href="/article.md" download="JUSTIN-APOL-67_L2_ARTICLE.md">Скачать .md</a>
    <span id="copy-status" role="status" aria-live="polite">Ctrl+A выделяет статью; кнопка копирует исходную разметку.</span>
  </div>
  <div id="manual-copy" class="manual-copy" hidden>
    <label for="manual-copy-text">Автокопирование заблокировано. Выделите текст и скопируйте его вручную:</label>
    <textarea id="manual-copy-text" readonly rows="10"></textarea>
  </div>
  <p class="draft-note"><strong>Черновик, не публикация.</strong> Эта страница показывает L2-статью из файла проекта. Старый L1 HTML не используется; действий с Telegram-каналом нет.</p>
  <article>
__ARTICLE__
  </article>
  <footer>Локальный предпросмотр · источник: SUNO_HYMNS/SUNO/JUSTIN-APOL-67_L2_ARTICLE.md</footer>
</div>
<script>
(() => {
  const button = document.getElementById('copy-markdown');
  const selectArticleButton = document.getElementById('select-article');
  const article = document.querySelector('article');
  const status = document.getElementById('copy-status');
  const manualCopy = document.getElementById('manual-copy');
  const manualCopyText = document.getElementById('manual-copy-text');

  function selectArticle() {
    const selection = window.getSelection();
    if (!selection || !article) return;
    const range = document.createRange();
    range.selectNodeContents(article);
    selection.removeAllRanges();
    selection.addRange(range);
    status.textContent = 'Выделена только статья. Нажмите Ctrl+C / ⌘C, чтобы скопировать.';
  }

  selectArticleButton.addEventListener('click', selectArticle);
  document.addEventListener('keydown', event => {
    if (!(event.ctrlKey || event.metaKey) || event.altKey || event.shiftKey || event.key.toLowerCase() !== 'a') return;
    const target = event.target;
    const tagName = target && target.tagName;
    if (target && target.isContentEditable) return;
    if (tagName && ['INPUT', 'TEXTAREA', 'SELECT'].includes(tagName)) return;
    event.preventDefault();
    selectArticle();
  });

  function copyWithLegacyCommand(markdown) {
    const field = document.createElement('textarea');
    field.value = markdown;
    field.setAttribute('readonly', '');
    field.setAttribute('aria-hidden', 'true');
    field.style.position = 'fixed';
    field.style.left = '-9999px';
    field.style.top = '0';
    field.style.opacity = '0';
    try {
      document.body.appendChild(field);
      field.focus();
      field.select();
      field.setSelectionRange(0, field.value.length);
      return document.execCommand('copy');
    } catch (_) {
      return false;
    } finally {
      field.remove();
    }
  }

  async function copyToClipboard(markdown) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(markdown);
        return true;
      }
    } catch (_) {
      // Permissions Policy can reject writeText even when the API exists.
    }
    return copyWithLegacyCommand(markdown);
  }

  button.addEventListener('click', async () => {
    button.disabled = true;
    status.textContent = 'Копирую…';
    try {
      const response = await fetch('/article.md', { cache: 'no-store' });
      if (!response.ok) throw new Error('Не удалось загрузить Markdown');
      const markdown = await response.text();
      const copied = await copyToClipboard(markdown);
      if (!copied) {
        manualCopyText.value = markdown;
        manualCopy.hidden = false;
        manualCopyText.focus();
        manualCopyText.select();
        manualCopyText.setSelectionRange(0, markdown.length);
        status.textContent = 'Браузер заблокировал автокопирование. Markdown выделен ниже — скопируйте его вручную или скачайте .md.';
        return;
      }
      manualCopy.hidden = true;
      manualCopyText.value = '';
      status.textContent = 'Markdown скопирован. Публикация не выполнялась.';
    } catch (error) {
      status.textContent = error.message || 'Не удалось скопировать; используйте «Скачать .md».';
    } finally {
      button.disabled = false;
    }
  });
})();
</script>
</body>
</html>
"""


def render_inline(source: str) -> str:
    """Render the tiny inline subset used by the article, escaping first."""
    escaped = html.escape(source, quote=False)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", escaped)

    def linkify(match: re.Match[str]) -> str:
        url = match.group(0)
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "gospod-bog.ru":
            return url
        attr = html.escape(url, quote=True)
        return f'<a href="{attr}" rel="noopener noreferrer">{url}</a>'

    return re.sub(r"https://[^\s<]+", linkify, escaped)


def render_markdown(markdown: str) -> str:
    lines = markdown.splitlines()
    output: list[str] = []
    index = 0

    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            continue

        if line.startswith("# "):
            output.append(f"<h1>{render_inline(line[2:].strip())}</h1>")
            index += 1
            continue

        if line.startswith("## "):
            output.append(f"<h2>{render_inline(line[3:].strip())}</h2>")
            index += 1
            continue

        if line.startswith(">"):
            quoted: list[str] = []
            while index < len(lines) and lines[index].startswith(">"):
                quoted.append(lines[index][1:].lstrip())
                index += 1
            parts = []
            for quote_line in quoted:
                if quote_line.startswith("— "):
                    parts.append(f'<p class="attribution">{render_inline(quote_line)}</p>')
                else:
                    parts.append(f"<p>{render_inline(quote_line)}</p>")
            output.append("<blockquote>" + "".join(parts) + "</blockquote>")
            continue

        paragraph: list[str] = []
        while index < len(lines):
            candidate = lines[index]
            if not candidate.strip() or candidate.startswith(("# ", "## ", ">")):
                break
            paragraph.append(candidate.strip())
            index += 1
        output.append(f"<p>{render_inline(' '.join(paragraph))}</p>")

    return "\n".join(output)


class PreviewHandler(BaseHTTPRequestHandler):
    server_version = "JustinL2Preview/1.0"

    def log_message(self, format: str, *args: object) -> None:
        print(f"[L2 preview] {self.address_string()} - {format % args}", flush=True)

    def _send(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_HEAD(self) -> None:
        self.do_GET()

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/favicon.ico":
            self._send(204, "image/x-icon", b"")
            return
        if path == "/healthz":
            self._send(200, "text/plain; charset=utf-8", b"ok\n")
            return

        try:
            markdown = ARTICLE.read_text(encoding="utf-8")
        except OSError as error:
            self._send(500, "text/plain; charset=utf-8", f"Cannot read article: {error}\n".encode())
            return

        if path == "/article.md":
            self._send(200, "text/markdown; charset=utf-8", markdown.encode("utf-8"))
            return
        if path != "/":
            self._send(404, "text/plain; charset=utf-8", b"Not found\n")
            return

        page = PAGE.replace("__ARTICLE__", render_markdown(markdown))
        self._send(200, "text/html; charset=utf-8", page.encode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    if not ARTICLE.is_file():
        raise SystemExit(f"L2 article not found: {ARTICLE}")

    server = ThreadingHTTPServer((args.host, args.port), PreviewHandler)
    server.daemon_threads = True
    print(f"Serving L2 article preview from {ARTICLE} on {args.host}:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping L2 preview", flush=True)
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
