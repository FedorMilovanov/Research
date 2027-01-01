#!/usr/bin/env python3
"""Fail-closed, read-only whole-book navigation and release-gate checks.

Internal integrity of existing manuscripts is testable; independent history,
theological review, original-language collation and image/translation rights are
not inferred from a passing test.
"""
from pathlib import Path
from urllib.parse import unquote
import json
import re
import unittest

if __package__:
    from .validate_corpus import EXPECTED_CLAIM_IDS
else:
    from validate_corpus import EXPECTED_CLAIM_IDS

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2].resolve()
PARTS = (
    "00_introduction_manuscript.md",
    "episode01_historical_gateway_draft.md",
    "episode02_indulgences_1517_manuscript.md",
    "episode03_luther_worms_1520_1521_manuscript.md",
    "episode04_zurich_zwingli_1523_1525_manuscript.md",
    "episode05_marburg_colloquy_1529_manuscript.md",
    "episode06_schleitheim_1527_1529_manuscript.md",
    "episode07_luther_peasants_war_1524_1525_manuscript.md",
    "episode08_justification_confessions_1530_1563_manuscript.md",
    "episode09_calvin_geneva_1535_1555_manuscript.md",
    "episode10_england_scotland_1534_1581_manuscript.md",
    "episode11_france_catholic_reform_nantes_1545_1599_manuscript.md",
    "episode12_reformation_everyday_life_1520_1600_manuscript.md",
    "epilogue_reformation_last_restoration_manuscript.md",
)
LINK_RE = re.compile(r"\]\(([^)]+)\)")
REF_RE = re.compile(r"\bREF-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")
READER_BACKSTAGE_RE = re.compile(
    r"(?i)(?:\bв\s+источниковедческом\s+(?:аппарате|языке)\b"
    r"|\bв\s+исследовательском\s+досье\b"
    r"|\bв\s+нынешней\s+исследовательской\s+работе\b"
    r"|\bисследователь\s+книги\s+обязан\b"
    r"|\bточные\s+сигнатуры\s+приведены\b"
    r"|\bналичие\s+онлайн-скана\s+не\s+означает\b"
    r"|\bмы\s+не\s+вставляем\b)"
)
CLAIM_RE = re.compile(r"^\| C([0-9]+) \|", flags=re.MULTILINE)


class BookContinuityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = {
            name: (HERE / name).read_text(encoding="utf-8") for name in PARTS
        }

    def test_wave471_readings_in_all_parts(self):
        refs = ("116", "113", "01", "43", "114", "74", "117", "115",
                "116", "22-TRANSLATION", "93", "27", "80", "82")
        for name, ref in zip(PARTS, refs, strict=True):
            reader, notes = (HERE / name).read_text(encoding="utf-8").split("\n---\n", 1)
            _, audit = notes.split("### Повторная сверка · волна 471", 1)
            self.assertIn("REF-P" + ref + ".", audit)
            if ref == "74":
                self.assertIn("знаком", reader)
                self.assertNotIn("Скуку свидетеля", reader)
                self.assertNotIn("утомило Осиандера", reader)
            if ref == "115":
                self.assertIn("покинуть страну", reader)
                self.assertIn("Landsteuer", audit)
            if name.startswith("episode08"):
                for phrase in ("Иак. 2:25", "Евр. 11:31", "Раав", "В стихе 19"):
                    self.assertIn(phrase, reader)

    def test_wave470_rejected_readings_stay_in_the_apparatus(self):
        ledger = (HERE / '03_claim_verification_register.md').read_text(encoding='utf-8')
        for claim, chapter in enumerate([*range(8), 8, 8, 8, 8, 9, 10, 11, 12, 12, 13], 421):
            with self.subTest(claim=claim):
                rows = [r for r in ledger.splitlines() if r.startswith(f'| C{claim} |')]
                self.assertEqual(len(rows), 1)
                _, _, rejected, source, _, status, _ = map(str.strip, rows[0].split('|'))
                self.assertEqual(status, 'REJECTED_FORMULATION')
                prose, apparatus = (HERE / PARTS[chapter]).read_text(encoding='utf-8').split('\n---\n', 1)
                self.assertNotIn(rejected, prose.replace('**', ''))
                self.assertIn(f"- C{claim} · {source.split(',')[0]}", apparatus)

    def test_single_complete_ordered_fourteen_part_book(self):
        self.assertEqual(len(PARTS), 14)
        self.assertEqual(len(PARTS), len(set(PARTS)))
        self.assertEqual(PARTS[0], "00_introduction_manuscript.md")
        self.assertEqual(PARTS[-1], "epilogue_reformation_last_restoration_manuscript.md")
        for i, name in enumerate(PARTS[1:-1], 1):
            with self.subTest(chapter=i):
                self.assertTrue(self.texts[name].startswith(f"# Эпизод {i:02}."))
        actual = {p.name for p in HERE.glob("episode[0-9][0-9]_*_manuscript.md")}
        actual.add("episode01_historical_gateway_draft.md")
        self.assertEqual(actual, set(PARTS[1:-1]),
                         "Do not silently create or omit a thirteenth historical chapter")

    def test_all_fourteen_readers_have_no_operational_status_prologue(self):
        """The book allows prose-first or section-first openings, but no status scaffolding."""
        for name, content in self.texts.items():
            with self.subTest(part=name):
                self.assertRegex(content, r"\A# [^\n]+\n\n")
                reader, apparatus = content.split("## Источниковедчес", 1)
                self.assertNotIn("**Статус:**", reader)
                self.assertNotIn("RESEARCH_MANUSCRIPT_DRAFT", reader)
                self.assertNotIn("## Рабочий текст", reader)
                self.assertNotIn("## Исторический рассказ", reader)
                for status in ("RESEARCH_MANUSCRIPT_DRAFT", "NOT_EDITORIAL_READY",
                               "PUBLICATION_HOLD"):
                    self.assertIn(status, apparatus)

    def test_backstage_process_language_does_not_leak_into_book(self):
        """Operational research notes belong in apparatus, not reader paragraphs."""
        forbidden = (
            "Сигнатуры приведены в источниковедческом аппарате",
            "Находящаяся в исследовательском досье републикация",
            "дошедший до нас в нынешней исследовательской работе",
            "В источниковедческом языке это вопрос",
            "исследователь книги обязан отдельно обосновать",
            "точные сигнатуры приведены здесь",
            "Наличие онлайн-скана не означает, что мы уже прочитали",
            "поэтому мы не вставляем показатели",
        )
        for value in forbidden:
            with self.subTest(forbidden=value):
                self.assertIsNotNone(READER_BACKSTAGE_RE.search(value))
        legitimate = (
            "Источниковедческий спор о датировке остаётся открытым.",
            "Историки исследуют несколько рукописных редакций.",
            "В Шотландии парламент принял исповедание в 1560 году.",
        )
        for value in legitimate:
            with self.subTest(allowed=value):
                self.assertIsNone(READER_BACKSTAGE_RE.search(value))
        for name, content in self.texts.items():
            reader = content.split("## Источниковедчес", 1)[0]
            with self.subTest(part=name):
                self.assertIsNone(READER_BACKSTAGE_RE.search(reader))

    def test_wave427_first_historical_reader_bibliography_is_in_apparatus(self):
        """Scientific bibliography stays searchable without interrupting the book."""
        content = self.texts["episode01_historical_gateway_draft.md"]
        reader, apparatus = content.split("## Источниковедческий", 1)
        self.assertNotRegex(reader, r"https?://")
        self.assertNotIn("](https://", reader)
        for historical_anchor in (
            "Констанцском соборе 1414–1418",
            "Библия Гутенберга",
            "27 июня 1466 года",
            "4 сентября 1517 года",
            "однолистовая печать 97 тезисов 1517 года действительно сохранилась",
            "в первом блоке отсутствует номер XVIII",
            "критическое издание HAB",
        ):
            with self.subTest(historical_anchor=historical_anchor):
                self.assertIn(historical_anchor, reader)
        self.assertNotIn("— **архивная структура, не полное чтение всех актов**",
                         reader)
        urls = (
            "https://pages.uoregon.edu/sshoemak/323/texts/Sacrosancta.htm",
            "https://www.e-manuscripta.ch/bau/content/structure/6067490",
            "https://guides.loc.gov/gutenberg/introduction?loclr=blogbib",
            "https://www.loc.gov/resource/gdcwdl.wdl_18191/?st=gallery",
            "https://www.routledge.com/The-Decrees-of-the-Fifth-Lateran-Council-1512-17-Their-Legitimacy-Origins-Contents-and-Implementation/Minnich/p/book/9780815366737",
            "https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/ghdi:document-4205",
            "https://dev2.hab.de/apps/edoc/view.html?id=kgk_058_introduction",
            "https://brill.com/display/book/edcoll/9789004340312/B9789004340312_007.pdf",
            "https://plato.stanford.edu/archives/spr2023/entries/luther/",
        )
        for url in urls:
            with self.subTest(url=url):
                self.assertIn(url, apparatus)
        self.assertIn("29 из 30 исходных URL", apparatus)
        self.assertIn("**вторичная**", apparatus)
        for hold in ("NOT_EDITORIAL_READY", "RIGHTS_HOLD", "PUBLICATION_HOLD"):
            self.assertIn(hold, apparatus)

    def test_wave428_all_fourteen_readers_have_separate_source_apparatus(self):
        """Book text stays readable; original institutional links remain in notes."""
        for name, content in self.texts.items():
            reader, apparatus = content.split("## Источниковедчес", 1)
            with self.subTest(book=name):
                self.assertNotRegex(reader, r"https?://")
                self.assertNotIn("RESEARCH_MANUSCRIPT_DRAFT", reader)
                self.assertIn("PUBLICATION_HOLD", apparatus)

        special = (
            ("episode03_luther_worms_1520_1521_manuscript.md",
             "оксфордское академическое издание",
             "https://editions.mml.ox.ac.uk/editions/freiheit-1520/"),
            ("episode10_england_scotland_1534_1581_manuscript.md",
             "парламентский текст 1560 года",
             "https://www.rps.ac.uk/search.php?action=print&filename=maryi_trans&id=8733&type=trans"),
            ("episode10_england_scotland_1534_1581_manuscript.md",
             "публикация парламентского комплекса 1567 года",
             "https://www.rps.ac.uk/search.php?action=print&filename=jamesvi_trans&id=9539&type=trans"),
        )
        for name, key_phrase, url in special:
            with self.subTest(book=name, url=url):
                reader, apparatus = self.texts[name].split(
                    "## Источниковедчес", 1
                )
                self.assertIn(key_phrase, reader)
                self.assertNotIn(url, reader)
                self.assertIn(url, apparatus)
        self.assertEqual(len(PARTS), 14)

    def test_timeless_historical_reader_across_all_fourteen_parts(self):
        """Current-year archival correspondence and acquisition updates stay in apparatus."""
        for name, content in self.texts.items():
            reader, apparatus = content.split("## Источниковедчес", 1)
            with self.subTest(file=name):
                self.assertNotRegex(reader, r"\b2026\b")
                self.assertNotIn("CorrMss", reader)
                self.assertNotIn("Теперь доступны **две разные академические презентации", reader)
                for marker in ("RESEARCH_MANUSCRIPT_DRAFT", "PUBLICATION_HOLD"):
                    self.assertIn(marker, apparatus)
        chapter11reader, chapter11notes = self.texts[PARTS[11]].split(
            "## Источниковедчес", 1
        )
        self.assertIn("22 мая 1599 года", chapter11reader)
        self.assertNotIn("29 мая 1599 года", chapter11reader)
        self.assertIn("10.11.2026", chapter11notes)
        self.assertIn("FOLIO_IMAGES_UNREAD", chapter11notes)

    def test_wave414_editorial_voice_outside_first_and_last_historical_readers(self):
        """Reader retains historical claims; unresolved collation/review notes stay in apparatus."""
        first_reader, first_notes = self.texts[PARTS[1]].split(
            "## Источниковедческий аппарат", 1
        )
        for editorial_marker in (
            "**Закрыто на уровне критического аппарата:**",
            "**Дополнительный библиографический конфликт:**",
        ):
            with self.subTest(marker=editorial_marker):
                self.assertNotIn(editorial_marker, first_reader)
                self.assertEqual(first_notes.count(editorial_marker), 1)
        for historical_marker in (
            "однолистовая печать 97 тезисов 1517 года действительно сохранилась",
            "в первом блоке отсутствует номер XVIII",
            "Веймарское издание",
            "Luther-Studienausgabe",
        ):
            with self.subTest(fact=historical_marker):
                self.assertIn(historical_marker, first_reader)
        # Hypothetical lost print belongs to the evidence apparatus, not reader.
        self.assertNotIn("USTC 710962", first_reader)
        self.assertIn("USTC 710962", first_notes)

        last_reader, last_notes = self.texts[PARTS[12]].split(
            "## Источниковедческий аппарат", 1
        )
        sentence = ("Ей нужны независимая литературная и историческая рецензия, "
                    "точные варианты первопечатей, правовая проверка иллюстраций "
                    "и цитат, и окончательная редакторская приёмка.")
        self.assertNotIn(sentence, last_reader)
        self.assertEqual(last_notes.count(sentence), 1)
        self.assertIn("Здесь заканчивается **двенадцатая историческая глава**.", last_reader)
        self.assertIn("](epilogue_reformation_last_restoration_manuscript.md)", last_reader)
        for notes in (first_notes, last_notes):
            self.assertIn("NOT_EDITORIAL_READY", notes)
            self.assertIn("PUBLICATION_HOLD", notes)

    def test_chapter01_single_reader_pass_keeps_historical_and_evidence_layers_distinct(self):
        """Historical book chapter: correct building, financing, primary objects and release gates."""
        text = self.texts["episode01_historical_gateway_draft.md"]
        reader, apparatus = text.split("## Источниковедческий аппарат", 1)
        self.assertIn("базилики Святого Петра в Риме", reader)
        self.assertNotIn("собора Святого Петра", reader)
        self.assertIn("базилики Святого Петра", apparatus)
        self.assertNotIn("собора Святого Петра", apparatus)
        self.assertIn("Фуггеров", reader)
        self.assertIn("Фуггеров", apparatus)
        self.assertIn("1520 году", reader)
        self.assertIn("критическое издание HAB", reader)
        self.assertIn("в первом блоке отсутствует номер XVIII", reader)
        self.assertIn("USTC 710962", apparatus)
        self.assertNotIn("LCCN 49036018", reader)
        self.assertIn("LCCN 49036018", apparatus)
        self.assertIn("20 марта 1508 года", reader)
        self.assertIn("31 октября 1517 года", reader)
        self.assertNotRegex(reader, r"https?://")
        self.assertIn("](episode02_indulgences_1517_manuscript.md)", reader)
        for gate in ("NOT_EDITORIAL_READY", "EVIDENCE_HOLD",
                     "RIGHTS_HOLD", "PUBLICATION_HOLD"):
            self.assertIn(gate, apparatus)

    def test_no_cyrillic_latin_confusables_or_invisible_controls_in_book(self):
        """Detect Latin lookalikes inside Cyrillic words in all 14 book parts."""
        mixed_letters = re.compile(r"[A-Za-zА-Яа-яЁё]+")
        latin = re.compile(r"[A-Za-z]")
        cyrillic = re.compile(r"[А-Яа-яЁё]")
        zero_width = re.compile(r"[\u200B-\u200F\u2060\uFEFF]")
        for name, source in self.texts.items():
            with self.subTest(book=name):
                self.assertIsNone(zero_width.search(source),
                                  "invisible formatting character in manuscript")
                without_urls = re.sub(r"https?://[^\s)]+", "", source)
                mixed = [word for word in mixed_letters.findall(without_urls)
                         if latin.search(word) and cyrillic.search(word)]
                self.assertEqual(mixed, [],
                                 "mixed-script words may hide transcription defects")

    def test_all_thirteen_forward_transitions_in_reader_text(self):
        for src, dest in zip(PARTS, PARTS[1:]):
            reader = self.texts[src].split("## Источниковедчес", 1)[0]
            with self.subTest(src=src, dest=dest):
                self.assertIn("](" + dest + ")", reader,
                              "Forward book navigation must be present in reader prose")
        self.assertIn("1530, 1547 и 1563", self.texts[PARTS[8]])
        self.assertIn("1535–1555", self.texts[PARTS[8]])
        self.assertIn("1534–1581", self.texts[PARTS[9]])
        self.assertIn("1545–1599", self.texts[PARTS[10]])

    def test_every_local_markdown_link_resolves_inside_repository(self):
        for name, content in self.texts.items():
            for raw in LINK_RE.findall(content):
                dest = raw.split(None, 1)[0]  # ignore optional Markdown title
                if dest.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                rel = unquote(dest).split("#", 1)[0].split("?", 1)[0]
                if not rel.lower().endswith(".md"):
                    continue
                target = (HERE / rel).resolve()
                with self.subTest(chapter=name, target=rel):
                    self.assertTrue(target.is_relative_to(REPO), "link leaves repository")
                    self.assertTrue(target.is_file(), "local book reference is broken")

    def test_source_ids_are_registered_and_claims_remain_contiguous(self):
        registry = json.loads(
            (HERE / "source-registry-v1.json").read_text(encoding="utf-8")
        )
        sources = registry["sources"]
        ids = [entry["id"] for entry in sources]
        self.assertGreaterEqual(registry["sourceCount"], 205)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), registry["sourceCount"])
        known = set(ids)
        for name, content in self.texts.items():
            for sid in set(REF_RE.findall(content)):
                with self.subTest(book=name, source=sid):
                    self.assertIn(sid, known, "do not cite invented source IDs")
        claims = (HERE / "03_claim_verification_register.md").read_text(encoding="utf-8")
        numbered = [int(x) for x in CLAIM_RE.findall(claims)]
        self.assertEqual(numbered, list(EXPECTED_CLAIM_IDS))
        self.assertIn("| C302 |", claims)
        # C315 must follow the actual 14-part book without promoting publication.
        c315 = next((line for line in claims.splitlines() if line.startswith("| C315 |")), None)
        self.assertIsNotNone(c315)
        self.assertIn("уже написанный богословский эпилог", c315)
        self.assertIn("14 частей", c315)
        self.assertIn("REJECTED_FORMULATION", c315)
        self.assertIn("PUBLICATION_HOLD", c315)
        self.assertNotIn("ещё не написанный богословский эпилог", c315)
        self.assertIn("95 общих статей", claims)
        self.assertIn("92", claims)

    def test_source_reference_width_does_not_hide_unregistered_ids(self):
        if __package__:
            from .validate_corpus import EXACT_REF_RE
        else:
            from validate_corpus import EXACT_REF_RE
        ids = ["REF-C01", "REF-P24-BSB1", "REF-P117", "REF-S114", "REF-P999-TEST"]
        self.assertEqual(EXACT_REF_RE.findall(" / ".join(ids)), ids)

    def test_schleitheim_english_witness_has_precise_locations_only(self):
        rows = json.loads((HERE / "source-registry-v1.json").read_text(encoding="utf-8"))["sources"]
        item = next(row for row in rows if row["id"] == "REF-P10")
        self.assertIn("germanhistorydocs.org/en/", item["url"])
        self.assertEqual(item["accessState"], "PARTIAL_OBJECT")
        self.assertEqual(item["locatorState"], "EXACT_LOCATOR_VERIFIED")
        for hold in ("ARCHIVE_HOLD", "RIGHTS_HOLD", "PUBLICATION_HOLD"):
            self.assertIn(hold, item["holds"])
        for detail in ("article I ", "II final paragraph", "III opening", "VI opening", "VD16 S 1882 not collated"):
            self.assertIn(detail, item["verificationNote"])

    def test_german_witnesses_are_distinct_from_translations(self):
        rows = json.loads((HERE / "source-registry-v1.json").read_text(encoding="utf-8"))["sources"]
        registry = {row["id"]: row for row in rows}
        for key, document in (("REF-P113", "4205"), ("REF-P114", "4313"), ("REF-P115", "4323")):
            item = registry[key]
            self.assertIn("/de/", item["url"])
            self.assertTrue(item["url"].endswith("document-" + document))
            self.assertEqual(item["accessState"], "PARTIAL_OBJECT")
            for hold in ("ARCHIVE_HOLD", "RIGHTS_HOLD", "PUBLICATION_HOLD"):
                self.assertIn(hold, item["holds"])
        for translated in ("REF-P71", "REF-P76"):
            self.assertIn("/en/", registry[translated]["url"])
        self.assertNotIn("1963", registry["REF-P76"]["title"])
        self.assertIn("1904", registry["REF-P76"]["verificationNote"])
        self.assertIn("1963", registry["REF-P115"]["verificationNote"])
        self.assertIn("MS.1.392", registry["REF-P81"]["verificationNote"])

    def test_reader_locations_and_edition_boundaries(self):
        rows = json.loads((HERE / "source-registry-v1.json").read_text(encoding="utf-8"))["sources"]
        registry = {row["id"]: row for row in rows}
        for source, name, suffix in (("REF-P116", "josiah", "2KI23.htm"),
                                     ("REF-P116", "gift", "MAT05.htm"),
                                     ("REF-P82", "rider", "REV19.htm"),
                                     ("REF-P88", "order", "1Cor.txt#L379-L380"),
                                     ("REF-P13", "de", "document-4311")):
            row = registry[source]
            self.assertTrue(row["readingUrls"][name].endswith(suffix))
            self.assertIn("PUBLICATION_HOLD", row["holds"])
        ledger = (HERE / "03_claim_verification_register.md").read_text(encoding="utf-8")
        for n, edition in ((413, "P113"), (414, "P114"), (415, "P115"),
                           (416, "P13"), (417, "P22-TRANSLATION"), (418, "P81"),
                           (419, "P117"), (420, "P116")):
            line, = [l for l in ledger.splitlines() if l.startswith(f"| C{n} |")]
            self.assertIn("REF-" + edition, line)
            self.assertIn("REJECTED_FORMULATION", line)

    def test_wave402_independent_review_packets_are_complete_not_approved(self):
        """Cross-book review coverage is testable; expert endorsement is not."""
        packet = (HERE / "independent_review_packets.md").read_text(encoding="utf-8")
        self.assertIn("Пакет A — независимый историк", packet)
        self.assertIn("Пакет B — независимый богослов", packet)
        self.assertIn("REVIEW_PACKETS_PREPARED / NOT_SENT", packet)
        self.assertIn("INDEPENDENT_EXTERNAL_REVIEW_OPEN", packet)
        self.assertIn("THEOLOGICAL_PEER_REVIEW_OPEN", packet)
        self.assertIn("PUBLICATION_HOLD", packet)
        self.assertIn("ORIGINAL_PRINT_COLLATION_HOLD", packet)
        self.assertIn("ARCHIVE_HOLD", packet)
        self.assertIn("RIGHTS_HOLD", packet)
        for name in PARTS:
            with self.subTest(part=name):
                self.assertIn("](" + name + ")", packet)
        for prefix, total in (("H", 9), ("T", 8)):
            for i in range(1, total + 1):
                with self.subTest(review=f"{prefix}-{i:02}"):
                    self.assertIn(f"{prefix}-{i:02}", packet)
            self.assertNotIn(f"{prefix}-{total + 1:02}", packet)

        plan = (HERE / "SELF_PLAN.md").read_text(encoding="utf-8")
        # Wave 402's evidence contract persists after its passport becomes history.
        self.assertRegex(
            plan,
            r"(?m)^## (?:ТЕКУЩИЙ ПАСПОРТ И ОЧЕРЕДЬ — волна 402\b|ИСТОРИЧЕСКИЙ СРЕЗ ВОЛНЫ 402\b)",
        )
        active = re.findall(r"(?m)^## ТЕКУЩИЙ ПАСПОРТ И ОЧЕРЕДЬ — волна \d+\b", plan)
        self.assertEqual(len(active), 1, "the self-plan must have exactly one active wave")
        self.assertIn("ИСТОРИЧЕСКИЙ СРЕЗ ВОЛНЫ 401", plan)
        self.assertIn("](independent_review_packets.md)", plan)
        self.assertIn("NOT_SENT", plan)

        # Editorial handoff must cover omitted physical witnesses and chronology.
        rows = {label: next(
            (line for line in packet.splitlines() if line.startswith("| " + label + " /")),
            None,
        ) for label in ("H-03", "H-04", "H-08", "T-02")}
        for label, row in rows.items():
            with self.subTest(review=label):
                self.assertIsNotNone(row)
        for marker in ("C257–C261", "C181, C207", "REF-P24-BSB1/BSB2",
                       "REF-P11/P12"):
            self.assertIn(marker, rows["H-03"])
        for marker in ("C248–C256", "Z/K", "7, 13, 15"):
            self.assertIn(marker, rows["H-04"])
        for marker in ("C292–C303", "35-статейный", "02.04", "12.04.1571"):
            self.assertIn(marker, rows["H-08"])
        self.assertIn("статьи 38, 42 Цвингли", rows["T-02"])
        self.assertNotIn("``38,42", packet)
        self.assertIn("вне совершенства Христова", packet)
        self.assertIn("не** выполнена", packet)

    def test_review_outreach_not_confused_with_expert_review(self):
        """An introductory email is not delivery or approval of either packet."""
        plan = (HERE / "SELF_PLAN.md").read_text(encoding="utf-8")
        active = plan.split("---", 1)[0]
        packet = (HERE / "independent_review_packets.md").read_text(encoding="utf-8")
        archive = (HERE / "nantes_bge_ms_fr_413_archival_request.md").read_text(encoding="utf-8")
        # The active passport rotates between waves; the review packet is the
        # canonical current record for correspondence and handoff state.
        self.assertIn("INDEPENDENT_EXTERNAL_REVIEW_OPEN", active)
        self.assertIn("THEOLOGICAL_PEER_REVIEW_OPEN", active)
        self.assertIn("PUBLICATION_HOLD", active)
        self.assertIn("REVIEWER_OUTREACH_SENT", packet)
        self.assertIn("REVIEW_PACKETS_PREPARED / NOT_SENT", packet)
        self.assertIn("ARCHIVE_FOLLOWUP_SENT", archive)
        self.assertIn("REPLY_TO_FOLLOWUP_PENDING", archive)
        self.assertIn("FOLIO_IMAGES_UNREAD", archive)
        self.assertIn("EARLY_XI_COLLATION_HOLD", archive)

    def test_nantes_two_editions_and_non_evidence_of_third(self):
        text = self.texts["episode11_france_catholic_reform_nantes_1545_1599_manuscript.md"]
        for key in ("95 общих статей", "92 статей", "93",
                    "Ms fr. 413", "25 февраля 1599",
                    "ARTICLE_COUNT_ORIGINAL_COLLATION_HOLD",
                    "CATALOG_ONLY", "56 особых статей"):
            with self.subTest(key=key):
                self.assertIn(key.lower(), text.lower())
        self.assertIn("не** считать это доказанным третьим текстовым состоянием", text)

    def test_draft_not_misrepresented_as_independently_approved(self):
        for name, s in self.texts.items():
            with self.subTest(name=name):
                for key in ("RESEARCH_MANUSCRIPT_DRAFT", "NOT_EDITORIAL_READY",
                            "PUBLICATION_HOLD"):
                    self.assertIn(key, s)
        registry = json.loads(
            (HERE / "source-registry-v1.json").read_text(encoding="utf-8")
        )
        for item in registry["sources"]:
            with self.subTest(id=item["id"]):
                self.assertEqual(item["publicationState"], "REFERENCE")
                self.assertIn("PUBLICATION_HOLD", item["holds"])
        plan = (HERE / "SELF_PLAN.md").read_text(encoding="utf-8")
        for gate in ("RF-BOOK-FINAL-REVIEW", "INDEPENDENT_EXTERNAL_REVIEW_OPEN",
                     "THEOLOGICAL_PEER_REVIEW_OPEN", "ORIGINAL_PRINT_COLLATION_HOLD",
                     "RIGHTS_HOLD", "EDITORIAL_HANDOFF_HOLD", "STOP_DISCOVERY"):
            self.assertIn(gate, plan)
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        blueprint = (HERE / "04_series_blueprint.md").read_text(encoding="utf-8")
        for name in PARTS:
            self.assertIn("](" + name + ")", readme)
            self.assertIn("](" + name + ")", blueprint)


if __name__ == "__main__":
    unittest.main()
