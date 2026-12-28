#!/usr/bin/env python3
"""Аудит согласованности реестров: то, что гейты не проверяют.

`validate_project_registry.py` следит за схемой внутри JSON. Этот скрипт
проверяет связи **между файлами** — там, где расхождение не вызовет падения
гейта, но исказит работу:

1. дубликаты идентификаторов;
2. ссылки из претензий на несуществующие источники;
3. источники и претензии, отсутствующие в зеркалах Markdown;
4. идентификаторы, упомянутые в исследовательских документах, но не
   существующие в реестрах;
5. числа источников и претензий, названные в прозе, против факта;
6. токены со смешанной кириллицей и латиницей — опечатки вроде «Сисebut».

Внешние ссылки. Документы отдела законно ссылаются на источники и тезисы соседних ветвей,
которых в нашем реестре ещё нет. Такие идентификаторы объявляются в `data/foreign-ids-v1.json`
(ветка, PR, note) — иначе аудит не отличит осознанную внешнюю ссылку от опечатки в своём ID.
Заимствовано у PR #705; список не «глушилка»: если объявленный внешний ID появился в реестре,
аудит напомнит убрать запись.

Числа в прозе. Проверка строгая, но строки, где число привязано к дате, к хешу коммита или к
пометке «на тот момент», пропускаются: это исторические срезы, а не текущее утверждение
(именно так в досье остаются законные «185/225 на тот момент»). Порог «разница меньше десяти
не считается» здесь не применяется — он бы скрыл и настоящую опечатку, и устаревшее число.

Только чтение. Код возврата 1, если найдено хоть что-то.
"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "HYMNS_RESEARCH" / "data"
RESEARCH = ROOT / "HYMNS_RESEARCH" / "RESEARCH"
SUNO = ROOT / "SUNO_HYMNS" / "SUNO"

SRC_JSON = DATA / "source-registry-v1.json"
CLM_JSON = DATA / "claim-ledger-v1.json"
SRC_MD = RESEARCH / "SOURCE_REGISTER.md"
CLM_MD = RESEARCH / "CLAIM_LEDGER.md"
FOREIGN_JSON = DATA / "foreign-ids-v1.json"
ALIASES_JSON = DATA / "source-aliases-v1.json"

ID_RE = re.compile(r"\b((?:SRC|CLM)-[A-Z0-9-]+)")
COUNT_RE = re.compile(
    r"(\d+)\s+(источник(?:а|ов)?|претензи(?:я|й|и)|claims?|sources?)", re.IGNORECASE
)
CYR = re.compile(r"[а-яА-ЯёЁ]")
LAT = re.compile(r"[a-zA-Z]")
CYR_CHARS = "а-яА-ЯёЁ"


def load(path, key):
    return json.loads(path.read_text(encoding="utf-8"))[key]


def load_foreign():
    """Идентификаторы, объявленные внешними (соседние ветви)."""
    if not FOREIGN_JSON.exists():
        return {}
    doc = json.loads(FOREIGN_JSON.read_text(encoding="utf-8"))
    return {e["id"]: e for e in doc.get("ids", [])}


HISTORICAL_RE = re.compile(r"\b(?:19|20)\d\d\b|\b[0-9a-f]{7,40}\b|на тот момент")


def load_aliases():
    """Псевдонимы источников: alias -> canonical для одной и той же физической страницы.

    Введено ветвью CRIT-004 (#705): две полосы могут независимо зарегистрировать один и тот же
    разбор под своими ID. Запись-alias не удаляется (на неё уже ссылаются тезисы), но в счёте
    свидетелей учитывается один раз.
    """
    if not ALIASES_JSON.exists():
        return {}
    doc = json.loads(ALIASES_JSON.read_text(encoding="utf-8"))
    return {e["alias"]: e for e in doc.get("aliases", [])}


def main():
    problems = []
    notes = []

    sources = load(SRC_JSON, "sources")
    claims = load(CLM_JSON, "claims")
    src_ids = [s["id"] for s in sources]
    clm_ids = [c["id"] for c in claims]

    # 1. duplicates
    for label, ids in (("sources", src_ids), ("claims", clm_ids)):
        seen, dupes = set(), set()
        for i in ids:
            (dupes if i in seen else seen).add(i)
        if dupes:
            problems.append(f"дубликаты в {label}: {sorted(dupes)}")

    # 2. dangling source references from claims
    src_set = set(src_ids)
    for c in claims:
        for sid in c.get("sourceIds", []):
            if sid not in src_set:
                problems.append(f"{c['id']} ссылается на несуществующий {sid}")

    # 2b. псевдонимы источников и группы «одна страница — несколько ID»
    aliases = load_aliases()
    for alias, entry in aliases.items():
        canonical = entry.get("canonical")
        if alias not in src_set:
            problems.append(f"{ALIASES_JSON.name}: псевдоним {alias} отсутствует в реестре источников")
        if canonical not in src_set:
            problems.append(f"{ALIASES_JSON.name}: canonical {canonical} отсутствует в реестре источников")
        if canonical in aliases:
            problems.append(f"{ALIASES_JSON.name}: цепочка {alias} -> {canonical} -> {aliases[canonical]['canonical']}")
    by_url = {}
    for s in sources:
        u = (s.get("url") or "").strip().rstrip("/").lower()
        if u:
            by_url.setdefault(u, []).append(s["id"])
    for u, ids in sorted(by_url.items()):
        if len(ids) < 2:
            continue
        explained = sum(1 for i in ids if i in aliases)
        if explained == len(ids) - 1:
            continue
        notes.append(
            f"одна страница, {len(ids)} записи: {u[:70]} — {', '.join(ids[:4])}"
            + (" …" if len(ids) > 4 else "")
            + (" (часть объяснена псевдонимами)" if explained else "")
        )

    # 3. mirrors
    src_md = SRC_MD.read_text(encoding="utf-8") if SRC_MD.exists() else ""
    clm_md = CLM_MD.read_text(encoding="utf-8") if CLM_MD.exists() else ""
    missing_src_md = [i for i in src_ids if i not in src_md]
    missing_clm_md = [i for i in clm_ids if i not in clm_md]
    if missing_src_md:
        problems.append(f"нет в {SRC_MD.name}: {len(missing_src_md)} — "
                        f"например {missing_src_md[:5]}")
    if missing_clm_md:
        problems.append(f"нет в {CLM_MD.name}: {len(missing_clm_md)} — "
                        f"например {missing_clm_md[:5]}")

    # 4. ids mentioned in prose but absent from the registries
    known = src_set | set(clm_ids)
    foreign = load_foreign()
    used_foreign = set()
    docs = sorted(RESEARCH.glob("*.md")) + sorted(SUNO.glob("*.md"))
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        for m in ID_RE.findall(text):
            if m in known:
                continue
            if m in foreign:
                used_foreign.add(m)
                continue
            problems.append(f"{doc.relative_to(ROOT)}: упомянут несуществующий {m}")

    for fid in sorted(set(foreign) - used_foreign):
        notes.append(f"{FOREIGN_JSON.name}: «{fid}» объявлен внешним, но ни один документ на него не ссылается — запись можно снять")
    for fid in sorted(used_foreign & known):
        notes.append(f"{FOREIGN_JSON.name}: «{fid}» уже есть в реестре — запись о внешнем ID пора удалить")

    # 5. counts stated in prose
    n_src, n_clm = len(sources), len(claims)
    for doc in docs:
        for i, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            for num, word in COUNT_RE.findall(line):
                n = int(num)
                w = word.lower()
                if w.startswith("источник"):
                    expected = n_src
                elif w.startswith("претензи"):
                    expected = n_clm
                elif w.startswith("claim"):
                    expected = n_clm
                else:
                    expected = n_src
                if len(num) == 4 and 1500 <= n <= 2099:
                    continue  # год перед словом («1674 source») — не счётчик записей
                if num.startswith("0"):
                    continue  # обрывок ID («002 source» из …-002)
                if n != expected and not HISTORICAL_RE.search(line):
                    notes.append(
                        f"{doc.relative_to(ROOT)}:{i}: названо «{num} {word}», "
                        f"в реестрах {expected} — проверить, не устарело ли"
                    )

    # 6. mixed-script tokens
    scanned = sorted(ROOT.glob("SUNO_HYMNS/**/*.md")) + sorted(ROOT.glob("HYMNS_RESEARCH/**/*.md"))
    for doc in scanned:
        for i, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            for tok in line.split():
                core = tok.strip(".,;:()«»\"'—–-")
                adj = re.search(f"[{CYR_CHARS}][A-Za-z]|[A-Za-z][{CYR_CHARS}]", core)
                if adj and len(core) > 2:
                    notes.append(f"{doc.relative_to(ROOT)}:{i}: смешанная запись «{core}»")

    print(f"источников: {n_src} (записей), псевдонимов: {len(aliases)}, "
          f"различных свидетелей: {n_src - len(aliases)}   претензий: {n_clm}")
    print(f"документов проверено: {len(docs) + len(scanned)}")
    print(f"внешних ID (объявленных в {FOREIGN_JSON.name}): {len(foreign)}, использовано: {len(used_foreign)}")
    print()
    if problems:
        print("ПРОБЛЕМЫ:")
        for p in problems:
            print("  ✗", p)
    else:
        print("ПРОБЛЕМ НЕТ: идентификаторы, ссылки и зеркала согласованы.")
    if notes:
        print()
        print("К ПРОВЕРКЕ ВРУЧНУЮ:")
        for n in notes:
            print("  ?", n)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
