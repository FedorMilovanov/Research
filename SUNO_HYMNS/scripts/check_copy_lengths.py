#!/usr/bin/env python3
"""Fail when a document quotes a length that no longer matches the block.

This guards a real defect: the YouTube description was described as 4182
characters in four places, as 4190 in a fifth, and measured 4461 by the end of
that pass; the two pinned comments were quoted at 1503 and 1579 and were 1467
and 1590; the Telegram post was quoted at 1479 and carried 1477. Every one of
those numbers was true on the day it was typed.

A first version of this script only asked whether the number appeared *somewhere*
in the document, which passed while half the mentions were stale. It now reads
the number out of each specific sentence and compares it with the recomputed
value:

- description: the sentence "<N> знак/знака/знаков, до лимита 5000" and the checklist line
  "- [x] <N> знаков;" of DUTCH-005_YOUTUBE.md;
- pinned comments: "Закреп 1 … <N> знаков" and "Закреп 2 … <N> знаков" in § 3 of
  the same file, against the two fenced blocks of DUTCH-005_PINNED.md;
- every document that describes the present state of the copy must quote the current
  description length; the review log is exempt because it records the past;
- Telegram: "Длина: **<N>** видимых знаков" in DUTCH-005_TELEGRAM.md, against the
  post text with emphasis markers and Markdown blockquote prefixes stripped;
- Telegram pages: the copy-ready HTML page built by ``render_telegram_html.py``
  carries its own copy of the words; its embedded text is measured against the
  same sentences in the .md, so a rebuilt page cannot drift from the file;
- the description's own range: the channel's rule sheet allows 3500-4600
  characters, not merely the platform's 5000. That upper bound was broken for a
  whole pass (4881) while this gate said nothing, because it only knew the
  platform limit.

Read-only. Usage:
    python3 SUNO_HYMNS/scripts/check_copy_lengths.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUNO = ROOT / "SUNO_HYMNS" / "SUNO"

YT_LIMIT = 5000
TG_LIMIT = 4096

# projects/lord-god-strength/RULES.md § 4: «Объём 3500–4600 знаков (лимит площадки 5000)».
# The platform limit is not the channel's limit; a description can be legal and wrong.
DESC_MIN = 3500
DESC_MAX = 4600


def description(work: str = "DUTCH-005", suno: Path | None = None) -> str:
    directory = SUNO if suno is None else suno
    src = (directory / f"{work}_YOUTUBE.md").read_text(encoding="utf-8")
    sections = re.findall(r"(?ms)^## 2\.[^\n]*\n(.*?)(?=^## [^\n]+\n|\Z)", src)
    if len(sections) != 1:
        raise ValueError(f"{work}_YOUTUBE.md: expected exactly one section 2")
    bodies = re.findall(r"\x60{3}text\n(.*?)\n\x60{3}", sections[0], re.S)
    if not bodies or len(bodies[0]) <= 1000:
        raise ValueError(f"{work}_YOUTUBE.md: missing or implausibly short description block")
    if work == "DUTCH-005":
        # The legacy card also has a short, fenced markup example after the
        # actual description. Keep the old first-block contract, but reject
        # a second plausible description rather than silently selecting it.
        if any(len(block) > 1000 for block in bodies[1:]):
            raise ValueError(f"{work}_YOUTUBE.md: ambiguous description blocks")
    elif len(bodies) != 1:
        raise ValueError(f"{work}_YOUTUBE.md: expected exactly one description block")
    return bodies[0]


def pinned(work: str = "DUTCH-005", suno: Path | None = None) -> list[str]:
    directory = SUNO if suno is None else suno
    src = (directory / f"{work}_PINNED.md").read_text(encoding="utf-8")
    return re.findall(r"```text\n(.*?)\n```", src, re.S)


def telegram_visible() -> str:
    src = (SUNO / "DUTCH-005_TELEGRAM.md").read_text(encoding="utf-8")
    start = src.index("**«Хвала Славе»**", src.index("## 1."))
    end = src.index("\n", src.index("#ХристианскийГимн", start))
    return re.sub(r"\*", "", src[start:end])


def telegram_markup_visible(text: str) -> str:
    """Strip Telegram emphasis and Markdown blockquote syntax for length checks."""
    without_emphasis = text.replace("*", "")
    return re.sub(r"(?m)^> ?", "", without_emphasis)


def extra_telegram_posts() -> list[tuple[str, int, int | None]]:
    """Every other Telegram post file: (label, visible length, stated length).

    DUTCH-005_TELEGRAM.md is excluded because it has its own extraction rule
    above. Any new Telegram file drops in here with no change to this script,
    which is the point: a hand-typed length is a length waiting to go stale.
    """
    out: list[tuple[str, int, int | None]] = []
    # The published DUTCH-005 filename is upper-case, while some copy-ready
    # page names follow a lower-case slug. Match the platform token without
    # making case a hidden condition for the gate.
    for path in sorted(
        (
            item
            for item in SUNO.iterdir()
            if item.is_file()
            and item.suffix.lower() == ".md"
            and "TELEGRAM" in item.name.upper()
        ),
        key=lambda item: item.name.casefold(),
    ):
        if path.name == "DUTCH-005_TELEGRAM.md":
            continue
        src = path.read_text(encoding="utf-8")
        for index, block in enumerate(re.findall(r"```text\n(.*?)\n```", src, re.S), 1):
            label = f"{path.name} — сообщение {index}"
            # the number is bolded, so the closing ** has to be allowed between
            # the digits and the word that follows
            stated = re.search(rf"Сообщение {index}[^\n]*?(\d+)\*{{0,2}} знаков", src)
            out.append(
                (label, len(telegram_markup_visible(block)), int(stated.group(1)) if stated else None)
            )
    return out


def telegram_html_pages() -> list[tuple[str, int, int | None]]:
    """The copy-ready pages: (label, visible length, stated length).

    `render_telegram_html.py` writes a page that carries the post three more
    times over — as HTML, as clean text and as Telegram markup. The page is what
    the owner copies from, so if it drifted from the .md he would paste a post
    that no longer matches the file. This reads the words back out of the page
    and holds them to the same number.
    """
    out: list[tuple[str, int, int | None]] = []
    for page in sorted(
        (
            item
            for item in SUNO.iterdir()
            if item.is_file()
            and item.suffix.lower() == ".html"
            and "TELEGRAM" in item.name.upper()
        ),
        key=lambda item: item.name.casefold(),
    ):
        src = page.read_text(encoding="utf-8")
        block = re.search(
            r'<script type="application/json" id="post-data">(.*?)</script>', src, re.S
        )
        if block is None:
            out.append((f"{page.name}: no post-data block", 0, None))
            continue
        data = json.loads(block.group(1))
        md = SUNO / (page.stem + ".md")
        md_src = md.read_text(encoding="utf-8") if md.exists() else ""
        for index, message in enumerate(data.get("messages", []), 1):
            label = f"{page.name} — сообщение {index}"
            stated = re.search(rf"Сообщение {index}[^\n]*?(\d+)\*{{0,2}} знаков", md_src)
            out.append(
                (label, len(message["plain"]), int(stated.group(1)) if stated else None)
            )
    return out


def claimed(patterns: list[str], text: str, label: str, problems: list[str]) -> list[int]:
    found: list[int] = []
    for pattern in patterns:
        match = re.search(pattern, text)
        if match is None:
            problems.append(f"{label}: the document no longer states its length ({pattern})")
        else:
            found.append(int(match.group(1)))
    return found


DESCRIPTION_QUOTERS = [
    "SUNO_HYMNS/README.md",
    "SUNO_HYMNS/HANDOFF_FOR_NEXT_AGENT.md",
    "SUNO_HYMNS/SUNO/DUTCH-005_YOUTUBE.md",
    "SUNO_HYMNS/SUNO/STATUS_LEDGER.md",
    "SUNO_HYMNS/SUNO/NEXT_STEPS.md",
]


def check_quoted_description_lengths(actual: int, problems: list[str]) -> None:
    """Every document that quotes the description length must quote the current one.

    The documents listed above describe the *present* state; the review log does not,
    because it records what the numbers used to be. A number in those files next to
    the word 'description' therefore has to equal what the block measures now.
    """
    pattern = re.compile(r"(\d{3,5})[- ]?(?:character|знач\w*)", re.IGNORECASE)
    for name in DESCRIPTION_QUOTERS:
        path = ROOT / name
        if not path.exists():
            problems.append(f"{name}: listed as a description-length quoter but missing")
            continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "description" not in line.lower() and "описан" not in line.lower():
                continue
            for number in pattern.findall(line):
                if int(number) != actual and int(number) > 1000:
                    problems.append(
                        f"{name}:{line_no}: quotes {number} characters for the description, it is {actual}"
                    )


# PHOS-001's live count sites. Exact, scoped patterns: missing/duplicate sites
# are errors, never silently skipped or replaced with another work's counts.
# Each pattern captures just the number(s), not the prose or historical reports.
PHOS_COUNT_SITES = {
    "PHOS-001_YOUTUBE.md": (
        (r"(?m)^(\d+) знак\w*, \d+ жирных", (0,)),
        (r"(?m)^- \[x\] (\d+) знак\w* внутри диапазона", (0,)),
        (r"\*\*Закреп 1\*\* — (\d+) знак\w*", (1,)),
        (r"\*\*Закреп 2\*\* — (\d+) знак\w*", (2,)),
    ),
    "PHOS-001_PINNED.md": (
        (r"(?m)^## Закреп 1[^\n]*\n\n(\d+) знак\w*", (1,)),
        (r"(?m)^## Закреп 2[^\n]*\n\n(\d+) знак\w*", (2,)),
    ),
    "STATUS_LEDGER.md": (
        (r"Correction candidates: \x60PHOS-001_YOUTUBE\.md\x60 \((\d+) chars\) and \x60PHOS-001_PINNED\.md\x60 \((\d+)/(\d+) chars\)", (0, 1, 2)),
    ),
    "NEXT_STEPS.md": (
        (r"(?m)^\| P7 \|[^\n]*?кандидат описания (\d+) знак\w*, двух закрепов (\d+)/(\d+);", (0, 1, 2)),
    ),
}
PHOS_PIN_MAX = 1600


def phos_counts(suno: Path | None = None) -> tuple[int, int, int]:
    directory = SUNO if suno is None else suno
    body = description("PHOS-001", directory)
    pins = pinned("PHOS-001", directory)
    if len(pins) != 2 or any(not p.strip() for p in pins):
        raise ValueError("PHOS-001_PINNED.md: expected exactly two nonempty comments")
    return (len(body), len(pins[0]), len(pins[1]))


def rewrite_phos_counts(name: str, text: str, counts: tuple[int, int, int]) -> str:
    """Replace only the named PHOS count sites; never modify fenced copy."""
    for pattern, indices in PHOS_COUNT_SITES[name]:
        matches = list(re.finditer(pattern, text))
        if len(matches) != 1:
            raise ValueError(f"{name}: expected exactly one PHOS count site {pattern!r}, found {len(matches)}")
        match = matches[0]
        if len(match.groups()) != len(indices):
            raise ValueError(f"{name}: invalid count site {pattern!r}")
        for group, index in reversed(list(enumerate(indices, 1))):
            start, end = match.span(group)
            text = text[:start] + str(counts[index]) + text[end:]
    return text


def check_phos_lengths(problems: list[str], suno: Path | None = None) -> None:
    directory = SUNO if suno is None else suno
    try:
        counts = phos_counts(directory)
        desc, p1, p2 = counts
        print(f"PHOS-001: description {desc}; pinned comments {p1}/{p2} characters")
        if not DESC_MIN <= desc <= DESC_MAX or desc > YT_LIMIT:
            problems.append(f"PHOS-001: description {desc}, outside {DESC_MIN}-{DESC_MAX}")
        for index, value in enumerate((p1, p2), 1):
            if value > PHOS_PIN_MAX:
                problems.append(f"PHOS-001: pinned comment {index} is {value}, over {PHOS_PIN_MAX}")
        for name in PHOS_COUNT_SITES:
            original = (directory / name).read_text(encoding="utf-8")
            try:
                if rewrite_phos_counts(name, original, counts) != original:
                    problems.append(f"{name}: stale PHOS-001 copy length(s); run sync_copy_counts.py")
            except ValueError as exc:
                problems.append(str(exc))
    except (OSError, ValueError) as exc:
        problems.append(str(exc))


def main() -> int:
    problems: list[str] = []

    yt = (SUNO / "DUTCH-005_YOUTUBE.md").read_text(encoding="utf-8")
    tg = (SUNO / "DUTCH-005_TELEGRAM.md").read_text(encoding="utf-8")

    desc = len(description())
    pins = [len(block) for block in pinned()]
    tg_len = len(telegram_visible())

    print(f"description: {desc} characters")
    margin = re.search(r"до лимита (\d+) остаётся (\d+)", yt)
    if margin:
        limit, stated = int(margin.group(1)), int(margin.group(2))
        if limit - desc != stated:
            problems.append(
                f"DUTCH-005_YOUTUBE.md: margin to the {limit}-character limit is stated as {stated}, it is {limit - desc}"
            )

    check_quoted_description_lengths(desc, problems)
    for value in claimed(
        [r"(\d+)\s*знак\w*, до лимита 5000", r"- \[x\] (\d+) знак"],
        yt,
        "DUTCH-005_YOUTUBE.md description",
        problems,
    ):
        if value != desc:
            problems.append(f"DUTCH-005_YOUTUBE.md says the description is {value}, it is {desc}")

    if len(pins) != 2:
        problems.append(f"DUTCH-005_PINNED.md: expected 2 pinned comments, found {len(pins)}")
    for index, length in enumerate(pins, 1):
        print(f"pinned comment {index}: {length} characters")
        stated = claimed(
            [rf"\*\*Закреп {index}\*\*[^\n]*?(\d+) знак"],
            yt,
            f"DUTCH-005_YOUTUBE.md § 3, pinned comment {index}",
            problems,
        )
        for value in stated:
            if value != length:
                problems.append(
                    f"DUTCH-005_YOUTUBE.md says pinned comment {index} is {value}, it is {length}"
                )

    print(f"Telegram post: {tg_len} visible characters")
    for value in claimed([r"Длина: \*\*(\d+)\*\* видимых знаков"], tg, "DUTCH-005_TELEGRAM.md", problems):
        if value != tg_len:
            problems.append(f"DUTCH-005_TELEGRAM.md says the post is {value}, it is {tg_len}")

    for label, actual, stated in extra_telegram_posts() + telegram_html_pages():
        print(f"{label}: {actual} visible characters")
        if stated is None:
            problems.append(f"{label}: the document does not state its length")
        elif stated != actual:
            problems.append(f"{label}: states {stated} characters, it is {actual}")
        if actual > TG_LIMIT:
            problems.append(f"{label}: {actual} characters, over the {TG_LIMIT} limit")

    if desc > YT_LIMIT:
        problems.append(f"YouTube description is {desc} characters, over the {YT_LIMIT} limit")
    if desc > DESC_MAX:
        problems.append(
            f"YouTube description is {desc} characters, over the channel range of {DESC_MIN}-{DESC_MAX}"
        )
    if desc < DESC_MIN:
        problems.append(
            f"YouTube description is {desc} characters, under the channel range of {DESC_MIN}-{DESC_MAX}"
        )
    if tg_len > TG_LIMIT:
        problems.append(f"Telegram post is {tg_len} visible characters, over the {TG_LIMIT} limit")

    check_phos_lengths(problems)

    for problem in problems:
        print(f"FAIL: {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
