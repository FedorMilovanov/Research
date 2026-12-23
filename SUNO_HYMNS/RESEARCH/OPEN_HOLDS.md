# OPEN_HOLDS — открытые HOLD-ы реестров SUNO_HYMNS

Файл собран скриптом `scripts/render_hold_ledger.py` из `data/source-registry-v1.json` и `data/claim-ledger-v1.json`; сборка от 2026-12-13. **Вручную не править** — при изменении реестров пересобрать: `python3 scripts/render_hold_ledger.py`.

Смысл сводки: HOLD — это обещание, которое ещё не исполнено. Список ниже — перечень того, что в текстах рубрики **нельзя** выдавать за проверенное.

## Что означает каждый вид

- `ARCHIVE_HOLD` — источник существует, но содержание недоступно: пейволл, закрытый архив, недоступная книга, файл, который не удалось открыть.
- `LOCATOR_HOLD` — цитата есть, а точного локатора нет или он не сверен с печатным изданием: нет страницы, столбца, номера строки.
- `EVIDENCE_HOLD` — свидетельству не хватает силы: источник не приобретён, содержание известно по вторичному пересказу, утверждение держится на одном косвенном свидетельстве.
- `RIGHTS_HOLD` — права на воспроизведение не выяснены: цитировать минимально необходимым объёмом, целиком текст не перепечатывать.

## Сводка

| Вид | У источников | У тезисов |
|---|---|---|
| `ARCHIVE_HOLD` | 33 | 31 |
| `LOCATOR_HOLD` | 31 | 15 |
| `EVIDENCE_HOLD` | 14 | 14 |
| `RIGHTS_HOLD` | 224 | 45 |

`RIGHTS_HOLD` стоит почти на всём: это общая оговорка о правах, а не конкретная дыра. Отдельного внимания требуют три остальных вида.

## `ARCHIVE_HOLD`

**Источники**

- `SRC-ENSIE-VANDALE-1898` — Groot woordenboek der Nederlandsche taal (Van Dale, 1898) on Ensie<br>
  доступ: `LINK_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-GTB-WNT-INTERFACE` — Geïntegreerde Taalbank — WNT/MNW/VMNW search interface<br>
  доступ: `LINK_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK` — Nederlandse Liederenbank (Meertens Instituut / KNAW) — Dutch Song Database<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK-9086` — Nederlandse Liederenbank record 9086 — Heerlijckheyds Loff (offline 2026-10-26; catalogue accessible 2026-11-15)<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK-INDEX` — Nederlandse Liederenbank — records surfaced through search indexing while the site is offline<br>
  доступ: `LINK_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-COSGROVE` — Charles H. Cosgrove, «Clement of Alexandria and Early Christian Music», Journal of Early Christian Studies 14/3 (2006): 255–282<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-HYMNARC` — Hymnology Archive (Chris Fenner), страница о гимне «Στόμιον πώλων ἀδαῶν» — рукописи, издания, переводы, оценки<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-OXY-PAPYRI` — Blumell & Wayment, Christian Oxyrhynchus: Texts, Documents, and Sources (Baylor, 2015) — сводка христианских папирусов Оксиринха<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-PHILLIPS` — C. S. Phillips, «Hymnody Past and Present» (1937) — формулировка о древнейшем датируемом христианском гимне (известна в цитате)<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-EPIPHANIUS-PANARION-78` — Епифаний Саламинский, «Панарион», гл. 78 (против коллиридиан) — греческий текст по Migne PG 42, стб. 736–738, набранный и переведённый Eric Sowell (2012)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-TEXT` — Cosgrove 2011, текст и перевод Оксиринхского гимна (P.Oxy. XV 1786) с разметкой лакун<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-PRAVENC` — «Свете тихий» — Православная энциклопедия, т. 62, с. 54–55 (свящ. Михаил Желтов)<br>
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SERIES-JUSTIN-ACTA-SANCTORUM-1675` — Acta Sanctorum, Aprilis tomus II (Antwerp, 1675), candidate print source for comparison with the project PDF<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-SERIES-JUSTIN-ACTA-SANCTORUM-JUNII-I-1695` — Acta Sanctorum, Junii tomus I (1695), target p. 20<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-BAGHOS-2019` — Chris Baghos, The Apologetic and Literary Value of the Acts of Justin, Phronema 34/1 (2019), 25–54<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-BIS-OSEO-PAGE-2025` — BIS Sorbonne, «Oxford Scholarly Editions Online (OSEO)» — indexed resource-page excerpt, last modified 28 February 2025<br>
  доступ: `LINK_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-BISBEE-1983` — Gary A. Bisbee, The Acts of Justin Martyr: A Form-Critical Study, Second Century 3/3 (Fall 1983), 129–157<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-BISBEE-1988` — Gary A. Bisbee, Pre-Decian Acts of Martyrs and Commentarii (Harvard Dissertations in Religion 22; Philadelphia: Fortress Press, 1988)<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-LAMPE-2003` — Peter Lampe, From Paul to Valentinus: Christians at Rome in the First Two Centuries (Fortress Press, 2003), p. 365<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-LEONHARD-2018` — Clemens Leonhard, ‘No Liturgical Need for a Gospel in the Second Century’, in Das Neue Testament und sein Text im 2. Jahrhundert, ed. Jan Heilmann and Matthias Klinghardt, TANZ 61 (2018), 89–106<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-MIGNE-PG6-1567-RR` — Migne Reading Room, PG 6, cols. 1567–1571, The Martyrdom of Saint Justin and His Companions<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-MIGNE-PG6-1857-SCAN` — Migne, Patrologia Graeca 6 (1857), target cols. 1567–1568<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-MINNS-PARVIS-2009` — Denis Minns and Paul Parvis (eds.), Justin, Philosopher and Martyr: Apologies (Oxford Early Christian Texts; Oxford University Press, 2009), pp. 58, 259<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-MUSURILLO-1972` — Herbert Musurillo (ed.), The Acts of the Christian Martyrs (Oxford Early Christian Texts; Clarendon Press, 1972), pp. 42–61<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-OSEO-TITLELIST-2026` — Oxford Scholarly Editions Online, официальный полный title list (XLSX, October 2026)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-OTTO-TOMUS-II-1843` — Otto (ed.), S. Justini philosophi et martyris opera, Tomus Secundus (1843), target p. 564<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-PAULING-TEI-2017` — Eastern Non-Interpolations, TEI transcriptions of 1 Apol. 65–67 in Parisinus gr. 450 and Ottobonianus gr. 274 (2017)<br>
  доступ: `LINK_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-SERIES-JUSTIN-REIF-1993` — Stefan C. Reif, Judaism and Hebrew Prayer: New Perspectives on Jewish Liturgical History (Cambridge: Cambridge University Press, 1993), cited locator p. 59 n. 12<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SHOEMAKER-2008-KOLLYRIDIANS` — Stephen J. Shoemaker, «Epiphanius of Salamis, the Kollyridians, and the Early Dormition Narratives: The Cult of the Virgin in the Fourth Century», Journal of Early Christian Studies 16.3 (2008): 371–401, DOI 10.1353/earl.0.0185 — аннотация прочитана, полный текст за пейволлом<br>
  доступ: `LINK_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SUBTUUM-RYL-PLATE` — P.Ryl. III 470 — цифровая копия папируса с текстом Ὑπὸ τὴν σὴν εὐσπλαγχνίαν (Манчестер, John Rylands Library, цифровые коллекции)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-TEXT` — Латинский текст Te Deum по римской официальной редакции (Liber Usualis) и древнейший список — Бангорский антифонарий<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-FONTAINE` — Жак Фонтен, «Ambroise de Milan: Hymnes» (Paris: Les Éditions du Cerf, 1992), с. 266–275<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-PSALMENGEZ-1938-75` — Psalmen en Gezangen (Hervormde Bundel 1938), Gezang 75, p. 501, nr. 239<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-NL-LIEDERENBANK-OFFLINE` — Access state of the Dutch Song Database<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-AUTHORSHIP` — Authorship<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-METRE-WILAMOWITZ` — Размер по Виламовицу: исправен, с бытовой параллелью<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-MS-ABSENT` — Новое препятствие: гимн отсутствует в одной из основных рукописей<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-NEXT-READING` — Найдено и не открыто: следующее чтение<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-2` — Следующее чтение: список уточнён до семи позиций с точными локаторами<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-3` — Что читать следующим: список после прочтения описания кодекса<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-4` — Что читать следующим: список после части 10<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-5` — Что читать следующим: список после части 11<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NO-SECOND-EDITION` — Второго независимого издания греческого текста нет<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-PAPYRUS-SEARCH` — Папирусный свидетель гимна: прямой поиск<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-CLEM-SECOND-GREEK-TEXT` — Второй греческий текст найден и расходится с первым<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-STRUCTURE-DISPUTED` — Счёт строк, деление и ссылка на место<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-VERSE-COUNT` — Счёт стихов гимна по аппарату издания: 65<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-WITNESS` — Рукописные свидетели гимна Климента<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-COLLYRIDIANS-RECONSIDERED` — Коллиридиане пересмотрены: по Шумейкеру 2008, это не язычницы и не поклонницы богини, а почитательницы святой<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-DATING-OPEN` — Date of composition<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-DORMITION-ORIGINS-PALESTINE` — Сказания об Успении — древнейшие свидетельства молитвы к Марии, и они из той же Палестины, что наш гимнал<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-EARLIEST-INTERCESSION-LIBER-REQUIEI` — Древнейшее свидетельство веры в ходатайство Марии — в сказании III века; и оно не делает её исключительной<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-EPIPHANIUS-COLLYRIDIANS` — Что Епифаний на самом деле говорит о почитании Марии: жертва запрещена, почитание — нет, а конца её он не знает<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-EPIPHANIUS-TIME-PROSKYNEO` — Граница Епифания проходит внутри почитания (τιμή против προσκυνέω), и он не протопротестант<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-MARIAN-DEVOTION-ORIGINS` — Откуда пошло почитание: свидетельств до 150 г. нет, культа — до середины IV в., а Ефес 431-го не создал его, а поджёг<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-MARIAN-EVIDENCE-KINDS` — Где лежат ранние свидетельства: не у отцов, а в апокрифах и богослужении — и главное из них то, что мы читали<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-NORELLI-INTERCESSION-CAUSE` — Норелли: сказания об Успении возникли из веры в ходатайство Марии — того самого, о котором наш гимн<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-OXY-LINE2-READING` — Строка 2 Оксиринхского гимна: чтением издания признано τὰν ἠῶ, πρυτανήω оставлено в аппарате<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PLATE-LOCATED` — Снимок папируса P.Oxy. XV 1786 получен и визуально проверен; спорные детали остаются неразрешёнными<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PW-EXTENT` — Что именно сохранилось на папирусе по строкам: строка 4 цела кроме одной буквы, строка 5 — последняя, её начало пропало, но ноты остались<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PW-NOTATION-DISPUTED` — Спорят не только о словах: отдельные ноты Оксиринхского гимна читаются по-разному у Ханта, Вагнера, Пёльманна, Уиннингтон-Инграма и Уэста<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-SERIES-JUSTIN-67-PROVENANCE` — Происхождение воскресного блока 1 Апологии 67: гипотеза интерполяции Shea остаётся на HOLD<br>
  статус: `EVIDENCE_HOLD`
- `CLM-PHOS-SERIES-JUSTIN-OSEO-ACCESS` — Доступ к Minns–Parvis через OSEO/BIS: ISBN подтверждены, но item-level модуль и коды SUB/PA не установлены<br>
  статус: `EVIDENCE_HOLD`
- `CLM-PHOS-SIX-BOOKS-BETHLEHEM-DATING` — «Шестикнижное сказание» — вифлеемская традиция: не менее пяти сирийских рукописей V–VI вв., датировка IV веком<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`

## `LOCATOR_HOLD`

**Источники**

- `SRC-HB-1938-PRINT` — Psalmen en Gezangen voor den Eeredienst (Hervormde Bundel, 1938) — printed object<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MEDITATIEN-1674` — Meditatien over eenige van 's Heeren Gods Eygenschappen (1674)<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-AZBYKA` — Азбука веры, статья «Свете Тихий» — церковнославянский текст, русский перевод, толкование<br>
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-BASIL-DATE` — Новая католическая энциклопедия, статья «Basil, St.» — датировка трактата De Spiritu Sancto<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-COSGROVE` — Charles H. Cosgrove, «Clement of Alexandria and Early Christian Music», Journal of Early Christian Studies 14/3 (2006): 255–282<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-OXY-PAPYRI` — Blumell & Wayment, Christian Oxyrhynchus: Texts, Documents, and Sources (Baylor, 2015) — сводка христианских папирусов Оксиринха<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-PHILLIPS` — C. S. Phillips, «Hymnody Past and Present» (1937) — формулировка о древнейшем датируемом христианском гимне (известна в цитате)<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-COOGAN-2019-ODES` — Jeremiah Coogan, приложение «16 Appendix: The Odes» (Oxford University Research Archive, 2019) — научный разбор рукописной традиции библейских Од: Александрийский кодекс, составление, издания<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CPDL` — ChoralWiki (CPDL), 'Phos Hilaron' — Greek text and translations<br>
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-DOXOLOGIA` — «Η Μεγάλη Δοξολογία» — греческий богослужебный текст Великого славословия<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-EPIPHANIUS-PANARION-78` — Епифаний Саламинский, «Панарион», гл. 78 (против коллиридиан) — греческий текст по Migne PG 42, стб. 736–738, набранный и переведённый Eric Sowell (2012)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-LATIN-RENDERINGS` — Латинские переложения Φῶς ἱλαρόν — `Lumen hilare` и `Iucunda lux tu gloriae` (форумные и блоговые свидетельства)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-ODES` — Odes of Solomon — date, language and manuscripts (survey article, read as excerpts)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-ODES-BOOK` — 'Book of Odes (Bible)' — survey of the Greek ode collections and of Codex Alexandrinus<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-COSGROVE-2011` — Cosgrove Ch. H., An Ancient Christian Hymn with Musical Notation: Papyrus Oxyrhynchus 1786: Text and Commentary (STAC 65; Tübingen: Mohr Siebeck, 2011) — прочитаны предисловие, оглавление и глава первая «Introduction» (с. V–11) по издательскому фрагменту PDF<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-MIHALYKO-2019` — Mihálykó Á. T., The Christian Liturgical Papyri: An Introduction (STAC 114; Tübingen: Mohr Siebeck, 2019) — прочитаны титул, предисловие, оглавление, сокращения, издательское примечание и введение первой главы по издательскому фрагменту PDF<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-TEXT` — Cosgrove 2011, текст и перевод Оксиринхского гимна (P.Oxy. XV 1786) с разметкой лакун<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-POXY` — Oxyrhynchus hymn, P.Oxy. XV 1786 — datings and description (search excerpts, 2025 reporting)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-RUSKLINE-BALMONT` — Л. Яцкевич, «Свете тихий… Заметки литературоведа» (Русская линия, 2018) — цитирует переложение К. Бальмонта<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SDAMP` — Московская Сретенская духовная академия, «Песнопение вечерни „Свете Тихий“: богословско-филологический комментарий»<br>
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SUBTUUM` — 'Sub tuum praesidium' — survey of the Greek text, the Rylands papyrus 470 and the dating dispute<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SUBTUUM-TEXT` — Греческий текст Ὑπὸ τὴν σὴν εὐσπλαγχνίαν (Sub tuum praesidium) и спор о датировке Райландского папируса 470<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM` — 'Te Deum' — authorship, date and liturgical history<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-NCE` — Новая католическая энциклопедия, статья Te Deum (Мишель Угло): атрибуции по рукописям, датировка, состав, мелодия<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-TEXT` — Латинский текст Te Deum по римской официальной редакции (Liber Usualis) и древнейший список — Бангорский антифонарий<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-B3` — Universitätsbibliothek Düsseldorf, MS B-3, л. 269r, ок. 810–829 — древнейший список семистрофной формы<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-BNF12044` — BnF, Paris, Latin 12044, л. 7v, XII в. — мелодический инципит<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-BNF15181` — BnF, Paris, Latin 15181, л. 157r, ок. 1300 — полная мелодия, бревиарий Нотр-Дам<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-EINS121` — Stiftsbibliothek Einsiedeln, Codex 121, ок. 1120 — древнейшее свидетельство напева<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-VATREG11` — Biblioteca Apostolica Vaticana, Reg. lat. 11, л. 233r — древнейший список гимна, 2-я половина VIII в.<br>
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-R-OVER-YSSEL-1630-WORK` — Over-Ysselsche sangen en dichten — 1630 edition as underlying work<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-DUTCH-001-DATE` — Date attributed to Schepselen niet en Jesus al<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-001-TITLE-TUNE` — Schepselen niet en Jesus al title and tune<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-003-SONNET-DRAMATURGY` — DUTCH-003: the sonnet's structure, turn and closing line<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-004-TEXT` — DUTCH-004 source text and title<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-NEXT-READING-2` — Следующее чтение: список уточнён до семи позиций с точными локаторами<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-PAPYRUS-SEARCH` — Папирусный свидетель гимна: прямой поиск<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-CLEM-WITNESS` — Рукописные свидетели гимна Климента<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-EPIPHANIUS-COLLYRIDIANS` — Что Епифаний на самом деле говорит о почитании Марии: жертва запрещена, почитание — нет, а конца её он не знает<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-IDENTITY` — Text of the hymn<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-OXY-COSGROVE-AUTOPSY` — Текст и нотация у Косгроува проверены по папирусу, в том числе под большим увеличением<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-HYMNS-CORPUS-COMING` — Корпус христианских греческих гимнов на папирусе готовит Селин Грасьен: более 200 гимнов — адрес для будущих номеров серии<br>
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-OXY-MIHALYKO-CORPUS` — По новейшему своду, литургических папирусов III века сохранился ровно один — на фоне 323 учтённых предметов<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-SETTING-HYPOTHESES` — Где пелся Оксиринхский гимн: евхаристия (Вольбергс), агапа и солист (Уршпрунг) — три гипотезы, ни одна не доказана<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-VRG-SEVEN-STANZAS` — Семистрофная форма — выбор самой рукописной традиции, а не правка проекта<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-REVIUS-1630` — Hy droech onse smerten: first publication and genre<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`

## `EVIDENCE_HOLD`

**Источники**

- `SRC-HB-1938-PRINT` — Psalmen en Gezangen voor den Eeredienst (Hervormde Bundel, 1938) — printed object<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-IGNATIUS-EPHESIANS-LAKE-CCEL` — Ignatius of Antioch, Epistula ad Ephesios IV.1–2, Greek text in Kirsopp Lake, The Apostolic Fathers, LCL 24 (1912), CCEL transcription<br>
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MEDITATIEN-1674` — Meditatien over eenige van 's Heeren Gods Eygenschappen (1674)<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-ACTA-SANCTORUM-1675` — Acta Sanctorum, Aprilis tomus II (Antwerp, 1675), candidate print source for comparison with the project PDF<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-SERIES-JUSTIN-ACTA-SANCTORUM-JUNII-I-1695` — Acta Sanctorum, Junii tomus I (1695), target p. 20<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-BISBEE-1988` — Gary A. Bisbee, Pre-Decian Acts of Martyrs and Commentarii (Harvard Dissertations in Religion 22; Philadelphia: Fortress Press, 1988)<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-DIGITAL-PATROLOGY-ACTA` — Digital Patrology (University of Aegean), Acta justini et septem sodalium (PDF; project credit © 2006; category label PG 06)<br>
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-SERIES-JUSTIN-MIGNE-PG6-1567-RR` — Migne Reading Room, PG 6, cols. 1567–1571, The Martyrdom of Saint Justin and His Companions<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-MIGNE-PG6-1857-SCAN` — Migne, Patrologia Graeca 6 (1857), target cols. 1567–1568<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-OSEO-TITLELIST-2026` — Oxford Scholarly Editions Online, официальный полный title list (XLSX, October 2026)<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-OTTO-TOMUS-II-1843` — Otto (ed.), S. Justini philosophi et martyris opera, Tomus Secundus (1843), target p. 564<br>
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SERIES-JUSTIN-REIF-1993` — Stefan C. Reif, Judaism and Hebrew Prayer: New Perspectives on Jewish Liturgical History (Cambridge: Cambridge University Press, 1993), cited locator p. 59 n. 12<br>
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-AUG372` — Проповедь 372 «На Рождество Господне», приписываемая Августину, — цитата шестой строфы с именем Амвросия<br>
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-R-OVER-YSSEL-1630-WORK` — Over-Ysselsche sangen en dichten — 1630 edition as underlying work<br>
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-CAND-006-CRUYCE` — Candidate DUTCH-CAND-006: 't Cruyce van een christen, item 57<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-002-STANZAS-14-7-5` — DUTCH-002: stanza counts across the three forms<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-003-SONNET-DRAMATURGY` — DUTCH-003: the sonnet's structure, turn and closing line<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-TRANSMISSION-1681-1718` — DUTCH-005: reprints between the first edition and the nineteenth century<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-TUNE-SHIFT` — DUTCH-005: the tune direction changes between 1676 and 1718<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-VARIANTS` — DUTCH-005: variants between the 1676 and 1727 printings<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HB-1938-75-TEXT` — 1938 hymnal: Gezang 75 is a three-stanza reworking<br>
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-HEERLIJCKHEYD-RECEPTION` — Transmission of 'Heerlijckheyds Loff' and the 1938 trap<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-HERT-II-DATE-1674` — Date of II. Hert-sterckte in Jehova<br>
  статус: `EVIDENCE_HOLD`
- `CLM-PHOS-SERIES-JUSTIN-67-PROVENANCE` — Происхождение воскресного блока 1 Апологии 67: гипотеза интерполяции Shea остаётся на HOLD<br>
  статус: `EVIDENCE_HOLD`
- `CLM-PHOS-SERIES-JUSTIN-OSEO-ACCESS` — Доступ к Minns–Parvis через OSEO/BIS: ISBN подтверждены, но item-level модуль и коды SUB/PA не установлены<br>
  статус: `EVIDENCE_HOLD`
- `CLM-PHOS-SERIES-JUSTIN-SHEA-PEER-REVIEW` — Индивидуальная процедура рецензирования статьи Shea в JATS 12/2 (2001) не установлена<br>
  статус: `EVIDENCE_HOLD`
- `CLM-REES-MEDITATIEN-1674` — The four-poem Rees group and the 1674 pamphlet<br>
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-REVIUS-1630` — Hy droech onse smerten: first publication and genre<br>
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`

## `RIGHTS_HOLD`: где права требуют отдельного решения

Источники, у которых права помечены как требующие разрешения или не выясненные и при этом текст не прочитан полностью:

- `SRC-AFR-L271` — Afrikaans Lied 271 — modern source-chain page<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-AFR-L276` — Afrikaans Lied 276 — modern source-chain page<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-ENSIE-VANDALE-1898` — Groot woordenboek der Nederlandsche taal (Van Dale, 1898) on Ensie<br>
  доступ: `LINK_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-HB-1938-PRINT-CALIBRATION` — Page map of the 1938 Hervormde Bundel — calibration points for locating an item<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-HB-1938-PRINT-COLLATED` — Gezang 205 in the printed 1938 Hervormde Bundel — collated page images 724-725<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CHRISTEN-SANGERS` — Christen sangers — preface in the critical edition<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005` — Uyt-spanningen — critical edition and apparatus (2005)<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-HEERLIJCKHEYD` — Critical-edition item 56 — Heerlijckheyds loff, p. 263<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-INTRO` — Critical-edition introduction, 'Ds. Jodocus van Lodenstein en zijn Uyt-spanningen 1676', pp. 645-647<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-MELODIEREGISTER` — Melodie-register of the 2005 critical edition, printed pp. 663-664<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-HERT-I-1673-34` — I. Hert-sterckte in Jehova, Op 1 Sam. 30:6 — critical-edition item 34<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-SCHEPSELEN-51` — Schepselen niet en Jesus al — critical-edition item 51<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-OXY-HAGEL-2016` — Stefan Hagel, ‘Leading Notes’ in Ancient Near Eastern and Greek Music and Their Relation to Instrument Design, Studien zur Musikarchäologie X (2016), p. 138<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SHOEMAKER-2008-KOLLYRIDIANS` — Stephen J. Shoemaker, «Epiphanius of Salamis, the Kollyridians, and the Early Dormition Narratives: The Cult of the Virgin in the Fourth Century», Journal of Early Christian Studies 16.3 (2008): 371–401, DOI 10.1353/earl.0.0185 — аннотация прочитана, полный текст за пейволлом<br>
  доступ: `LINK_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VRG-FONTAINE` — Жак Фонтен, «Ambroise de Milan: Hymnes» (Paris: Les Éditions du Cerf, 1992), с. 266–275<br>
  доступ: `CATALOG_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VRG-GRMS2017` — «Ambrosian Hymns: Evidence for Roman Music of Late Antiquity?», Greek and Roman Musical Studies 5/1 (2017), 104–122<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-R-HY-DROEG` — Hy droech onse smerten — poem page in the W.A.P. Smit edition<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-R-OVER-YSSEL-CONTENTS` — Over-Ysselsche sangen en dichten — scholarly edition contents<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-UTRECHT-HYMNI-1615-1967` — Hymni ofte Loff-sangen — 1967 facsimile of a work first printed in 1615<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-UTRECHT-HYMNI-1615-WORK` — Hymni ofte Loff-sangen — underlying 1615 original work<br>
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`

## Порядок закрытия

1. HOLD снимается только после того, как сделано дело: источник прочитан, локатор сверен, права выяснены. Формулировки «проверено» без этого не пишутся.
2. При снятии HOLD правится и реестр, и зеркала; затем этот файл пересобирается.
3. Если дыру закрыть нельзя (архив недоступен), она остаётся в списке и прямо оговаривается в тексте рубрики.

