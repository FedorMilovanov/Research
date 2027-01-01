# OPEN_HOLDS — открытые HOLD-ы реестров HYMNS_RESEARCH

Файл собран скриптом `scripts/render_hold_ledger.py` из `data/source-registry-v1.json` и `data/claim-ledger-v1.json`; сборка от 2027-01-01. **Вручную не править** — при изменении реестров пересобрать: `python3 scripts/render_hold_ledger.py`.

Смысл сводки: HOLD — это обещание, которое ещё не исполнено. Список ниже — перечень того, что в текстах рубрики **нельзя** выдавать за проверенное.

## Что означает каждый вид

- `ARCHIVE_HOLD` — источник существует, но содержание недоступно: пейволл, закрытый архив, недоступная книга, файл, который не удалось открыть.
- `LOCATOR_HOLD` — цитата есть, а точного локатора нет или он не сверен с печатным изданием: нет страницы, столбца, номера строки.
- `EVIDENCE_HOLD` — свидетельству не хватает силы: источник не приобретён, содержание известно по вторичному пересказу, утверждение держится на одном косвенном свидетельстве.
- `RIGHTS_HOLD` — права на воспроизведение не выяснены: цитировать минимально необходимым объёмом, целиком текст не перепечатывать.
- `PUBLICATION_HOLD` — публикация приостановлена до отдельного решения по записи.

## Сводка

| Вид | У источников | У тезисов |
|---|---|---|
| `ARCHIVE_HOLD` | 65 | 86 |
| `LOCATOR_HOLD` | 77 | 64 |
| `EVIDENCE_HOLD` | 27 | 50 |
| `RIGHTS_HOLD` | 247 | 86 |
| `PUBLICATION_HOLD` | 49 | 38 |

В каждой строке учитываются ID с явной отметкой в `holds`. Псевдонимы остаются отдельными записями. У одного ID может быть несколько ограничений. Отсутствие отметки само по себе не даёт разрешения на публикацию.

## `ARCHIVE_HOLD`

**Источники**

- `SRC-CRIT-AM-1861` — Hymns Ancient and Modern for use in the services of the Church, with accompanying tunes (London: Novello, 1861; musical editor W. H. Monk) — copy of the University of Toronto, Faculty of Music Library  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-BROOKS-1903` — Phillips Brooks, *Christmas Songs and Easter Carols* (New York: E. P. Dutton, 1904; copyright 1903)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-NEALE-1851` — J. M. Neale, Mediaeval Hymns and Sequences (1851)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-NEWVERSION-1782` — A New Version of the Psalms of David, by N. Brady and N. Tate (1782)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-WATTS-1719` — Isaac Watts, The Psalms of David, imitated in the language of the New Testament (1719)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-WESLEY-1739` — John Wesley and Charles Wesley, Hymns and Sacred Poems (London, 1739; the scan collated is the second edition), 'Hymn for Christmas-Day'  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-WHITEFIELD-1753` — George Whitefield, A Collection of Hymns for Social Worship (London: William Strahan, 1753)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-ENSIE-VANDALE-1898` — Groot woordenboek der Nederlandsche taal (Van Dale, 1898) on Ensie  
  доступ: `LINK_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-GTB-WNT-INTERFACE` — Geïntegreerde Taalbank — WNT/MNW/VMNW search interface  
  доступ: `LINK_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-HYMH004-GLASGOW-EUING-RD90-2` — Archives Hub (JISC): "Manuscripts from the personal library of William Euing, 1788-1874" — item record "[John Francis Wade. Modus intonandi Gloria Patri in…]", ref GB 247 MS Euing R.d.90 (superscript 2), dated 1750, University of Glasgow Special Collections  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-HYMH004-STEPHAN-1947` — Dom John Stephan, OSB, "Adeste Fideles: A Study on its Origin and Development" (Buckfast Abbey, 1947) — the founding study of the hymn's manuscript sources, read as a full-text web transcription  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-MUS-CHOIX-1842-IMAGE` — Choix de cantiques sur des airs nouveaux (1842), figure 3  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHURCH-PORCH-1874-IMAGE` — William R. Huntington — The Church Porch (1874), figure 2 / ST. LOUIS no. 43  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHURCH-PORCH-1874-OCR` — William R. Huntington, The Church Porch (1874) — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-1856-IMAGE` — William H. Cummings — Hark the herald angels sing, J.J. Ewer & Co. (1856), figure 10  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-IMSLP` — IMSLP — Hark! The Herald Angels Sing (Cummings, William Hayman)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-DNAH-6445` — Hymnary node 6445 — archived DNAH methodology post  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-ENGLISH-HYMNAL-1906-IMAGE` — The English Hymnal (1906) — FOREST GREEN, no. 15, p. 24  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ANTIOCH` — Hymnary — ANTIOCH / Handel attribution record  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-FOREST-GREEN` — Hymnary — FOREST GREEN / English  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-GLORIA` — Hymnary — GLORIA / French tune and score-media leads  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ST-LOUIS` — Hymnary — ST. LOUIS / Lewis Henry Redner  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1836-IMAGE` — Lowell Mason — Occasional Psalm and Hymn Tunes, No. 3 (1836), figure 6  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1836-OCR` — Lowell Mason, Occasional Psalm and Hymn Tunes, No. 3 — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1848-IMAGE` — Lowell Mason — The National Psalmist (1848), ANTIOCH figure 7  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MODERN-PSALMIST-1839-CATALOG` — Lowell Mason, The Modern Psalmist (1839) — Morgan Library catalog record 113753  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-GRUBER7-IMAGE` — Gruber autograph VII image lead — gruber_autograph7.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-MOHR-IMAGE` — Mohr autograph image lead — mohr_autograph.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WATTS-1719-OCR` — Isaac Watts, The Psalms of David (1719) — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1782-IMAGE` — Samuel Webbe — An Essay on the Church Plain Chant, Part Second (1782), figure 12  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1792-IMAGE` — Samuel Webbe — A Collection of Motetts or Antiphons (1792), figure 13  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK` — Nederlandse Liederenbank (Meertens Instituut / KNAW) — Dutch Song Database  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK-9086` — Nederlandse Liederenbank record 9086 — Heerlijckheyds Loff (offline 2026-10-26; catalogue accessible 2026-11-15)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-NL-LIEDERENBANK-INDEX` — Nederlandse Liederenbank — records surfaced through search indexing while the site is offline  
  доступ: `LINK_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-COSGROVE` — Charles H. Cosgrove, «Clement of Alexandria and Early Christian Music», Journal of Early Christian Studies 14/3 (2006): 255–282  
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-HYMNARC` — Hymnology Archive (Chris Fenner), страница о гимне «Στόμιον πώλων ἀδαῶν» — рукописи, издания, переводы, оценки  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-OXY-PAPYRI` — Blumell & Wayment, Christian Oxyrhynchus: Texts, Documents, and Sources (Baylor, 2015) — сводка христианских папирусов Оксиринха  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-PHILLIPS` — C. S. Phillips, «Hymnody Past and Present» (1937) — формулировка о древнейшем датируемом христианском гимне (известна в цитате)  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-EPIPHANIUS-PANARION-78` — Епифаний Саламинский, «Панарион», гл. 78 (против коллиридиан) — греческий текст по Migne PG 42, стб. 736–738, набранный и переведённый Eric Sowell (2012)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-TEXT` — Cosgrove 2011, текст и перевод Оксиринхского гимна (P.Oxy. XV 1786) с разметкой лакун  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-PRAVENC` — «Свете тихий» — Православная энциклопедия, т. 62, с. 54–55 (свящ. Михаил Желтов)  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SHOEMAKER-2008-KOLLYRIDIANS` — Stephen J. Shoemaker, «Epiphanius of Salamis, the Kollyridians, and the Early Dormition Narratives: The Cult of the Virgin in the Fourth Century», Journal of Early Christian Studies 16.3 (2008): 371–401, DOI 10.1353/earl.0.0185 — аннотация прочитана, полный текст за пейволлом  
  доступ: `LINK_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SUBTUUM-RYL-PLATE` — P.Ryl. III 470 — цифровая копия папируса с текстом Ὑπὸ τὴν σὴν εὐσπλαγχνίαν (Манчестер, John Rylands Library, цифровые коллекции)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-TEXT` — Латинский текст Te Deum по римской официальной редакции (Liber Usualis) и древнейший список — Бангорский антифонарий  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-BERRY-1966` — Mother Thomas More (Mary Berry), «O come, O come, Emmanuel», The Musical Times 107/1483 (сентябрь 1966), с. 772  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-CAECILIA-1874-MDZ` — MDZ / BSB `bsb11179857` — *Cäcilia. Organ für katholische Kirchenmusik*, 13.1874 (Trier: Grach), 122 скана  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-COFFIN-1916` — Henry Sloane Coffin, Ambrose White Vernon (eds.), Hymns of the Kingdom of God, revised (New York: A. S. Barnes Company, 1916), № 37  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-DANIEL-1844` — Hermann Adalbert Daniel, Thesaurus Hymnologicus, t. II (Leipzig, 1844), с. 336  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-DANIEL-1844-SCAN` — Hermann Adalbert Daniel, Thesaurus hymnologicus, t. II (Leipzig: J. T. Loeschke, 1844) — скан Internet Archive `thesaurushymnol02danigoog` (New York Public Library, Google)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-DRIVE-ARCHIVE-2026-12` — Google Drive, архив «РУССКИЕ БАПТИСТЫ»: лист управления каталога (первая вкладка) и сквозной поиск Drive по именам файлов и по полному тексту  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PRIVATE_STUDY_ONLY`
- `SRC-PHOS-VE-FENNER-2014` — Chris Fenner, «VENI EMMANUEL and its manuscript sources», The Hymn 65/1 (зима 2014), 21–26  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-GUILLOUX-2012` — Fabien Guilloux, «Musique et liturgie aux cordelières de Saint-Marcel, à propos de quatre processionnaux manuscrits (15e-17e siècles)», Archivum franciscanum historicum 105 (2012), 9–50  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VE-HYMNAL-NOTED-P2` — The Hymnal Noted, Part II (слова 1855; издание с напевами 1856; London: J. A. Novello)  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-KNOX-1939` — Ronald A. Knox, «O come, thou Wisdom whose decree», The Westminster Hymnal (London, 1939)  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-MOHR` — Joseph Hermann Mohr, Cäcilia (1874) и Cantiones Sacrae (1878) — семистрофная форма; припев этой формы в описаниях расходится  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-MUSIC-CHURCH-HYMNARY-1901` — The Music of the Church Hymnary, ed. J. Cowen, J. Love (London, 1901), с. 156 — о проверке лиссабонских миссалов  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM` — Psalteriolum Cantionum Catholicarum, Sirenes Adventuales, Siren II, с. 269–270. Атрибуция Кёльну 1710 года по подписи к Fig. 4b  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM-1715-GB` — Запись Google Books об издании Psalteriolum Cantionum Catholicarum (Fromart, 1715), 324 с. — без просмотра текста  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-RAINBOW-1959` — Bernarr Rainbow, «Thomas Helmore—II. The mystery of Veni Emmanuel», The Musical Times 100/1401 (ноябрь 1959), 621–622  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-SIRENES-1715-VD18` — Sirenes, sive Hymnodia Sacra (Mainz: Mayerus, 1715), 142 с. — VD18 digital, Staatsbibliothek zu Berlin, Public Domain; приложение к Triplex Horologium  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693` — Triplex Horologium Juventutis Studiosae (Вестфалия, 1693) — сборник, где метрический текст стоит раньше 1710 г.  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693-SCAN` — Triplex Horologium Iuventutis studiosae (Westphalia: Deierlein, 1693) — скан Google Books `bJI8AAAAcAAJ`, экземпляр Баварской государственной библиотеки, 409 с., оцифровано 9 июля 2009  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-WESTMINSTER-1939-BIB` — The Westminster Hymnal (London: Burns & Oates, 1939), «New, revised ed.» — библиографические записи Open Library OL17200206M (с предисловием Дэвида Мэтью) и OL14967099M (music ed., ISBN 0223302945, OCLC 233140422)  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-FONTAINE` — Жак Фонтен, «Ambroise de Milan: Hymnes» (Paris: Les Éditions du Cerf, 1992), с. 266–275  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-PSALMENGEZ-1938-75` — Psalmen en Gezangen (Hervormde Bundel 1938), Gezang 75, p. 501, nr. 239  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-CRIT-004-ADESTE-1760-ENGLISH-TRINITARIAN` — Adeste: первый английский перевод усилил «Dominum» до «Three in One»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-ADESTE-1846-VS-1852` — Adeste: «первая известная публикация 1846» против «Мюррей ввёл начало в 1852»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-ADESTE-AM-1861-TEXT` — Adeste: точный печатный текст 1861 года  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-ADESTE-REFRAIN-VARIANT` — Adeste: «venite adorate» в рукописях против «venite adoremus» в печати  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-ADESTE-WEBBE-FIRST` — Adeste: «ноты с латинским текстом впервые опубликовал Веббе (1782)»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-AM-1861-SHALL-COME` — Veni Emmanuel: A&M 1861 и припев «shall come to thee»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-HARK-1782-EDITION-NEGATIVE` — Hark: в «New Version» 1782 года гимна нет  
  статус: `VERIFIED_NEGATIVE`
- `CLM-CRIT-004-HARK-AM-1861-DROP-7-9` — Hark: кто усек текст дальше — сборник, а не Уайтфилд  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-HARK-KING-SURVEY` — Hark: «51 из 52 сборников» и «великая четвёрка»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-HARK-WHITEFIELD-FULL-SCOPE` — Hark: объём правки Уайтфилда (перечень целиком)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-HARK-WHITEFIELD-OMISSIONS` — Hark: «Уайтфилд опустил восьмой и десятый куплеты»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-NEALE-1851` — Veni Emmanuel: текст Нила 1851 года  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-NEALE-ANTIPHON-VERSIFICATION` — Veni Emmanuel: «перевод» или версификация антифонов — говорит сам переводчик  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-OLT-BROOKS-1903-TEXT` — O Little Town: что печатает сборник самого Брукса (1903/1904)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-OLT-LITERAL-DEFECTS-CONFIRMED` — O Little Town: две правки подстрочника подтверждены печатью  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-SILENT-1833-EDITION` — Silent Night: первое издание — 1832, а не 1833  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-SILENT-HOCHHEILIG` — Silent Night: «пресвятая пара» как перевод «hochheilige Paar»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-WESLEY-1739-EDITIONS` — Wesley 1739: какой экземпляр я читал и на какой странице  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HF-CHURCH-I-CENT` — «Церковь пела с I века» — подтверждено для I в.; III–IV вв. — дата древнейших сохранившихся гимнических текстов  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-AF-02` — Adeste fideles: what "Cantus Diversi 1751" is  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-AF-08` — Adeste fideles: the Glasgow Euing manuscript exists — Stephan's 1947 denial is wrong  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-SN-09` — Silent Night: the Friese print read at first hand — what its own pages say  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-ADESTE-AUTHORSHIP` — Adeste Fideles — attribution is not proof  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ADESTE-LATER` — Adeste Fideles — later arrangements and tune names  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ADESTE-PUBLICATION` — Adeste Fideles — early publication and Webbe settings  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD` — Angels We Have Heard on High — Roche, Choix and Chadwick  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD-AUTHORSHIP` — Angels We Have Heard on High — Roche and W.M. attribution boundaries  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ANGELS-REALMS` — Angels from the Realms of Glory — text and pairing chronology  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-REALMS-TEXT` — Angels from the Realms of Glory — Montgomery text and editions  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-DNAH-1387` — DNAH — reported 1,387 count and scope  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-MUS-GLORIA-16-NOTES` — GLORIA — unverified 16-note claim  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-GLORIA-ARRANGEMENTS` — GLORIA — Chadwick, Hémy, Hutchins and Barnes arrangements  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-CUMMINGS-DATE` — Hark! The Herald Angels Sing — Cummings date conflict  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-HARK-LATER` — Hark! The Herald Angels Sing — later We'll Walk in the Light tradition  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-SEQUENCE` — Hark! The Herald Angels Sing — tune transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-TEXT` — Hark! The Herald Angels Sing — text authorship and revisions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-MASON` — Joy to the World — Mason 1836 identification open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-MASON-ARCHIVE` — Joy to the World — narrow Mason No. 3 archive evidence and date conflict  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-JOY-TEXT` — Joy to the World — Watts text date  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-JOY-TRANSMISSION` — Joy to the World — early COMFORT transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-JOY-WATTS-OCR` — Joy to the World — narrow Watts 1719 archive OCR evidence  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-OLITTLE-CHURCH-PORCH-OCR` — O Little Town of Bethlehem — narrow Church Porch OCR evidence  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-OLITTLE-FACSIMILES` — O Little Town of Bethlehem — facsimile collation open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-LATER` — O Little Town of Bethlehem — FOREST GREEN provenance and later tune  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-OLITTLE-TEXT` — O Little Town of Bethlehem — Brooks and Redner text/tune chronology  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-TUNES` — O Little Town of Bethlehem — two tune traditions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-STILLE-AUTOGRAPHS` — Stille Nacht — autograph descriptions  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-STILLE-COLLATION` — Stille Nacht — note-for-note collation remains open  
  статус: `EVIDENCE_HOLD`
- `CLM-NL-LIEDERENBANK-OFFLINE` — Access state of the Dutch Song Database  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-AUTHORSHIP` — Authorship  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-METRE-WILAMOWITZ` — Размер по Виламовицу: исправен, с бытовой параллелью  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-MS-ABSENT` — Новое препятствие: гимн отсутствует в одной из основных рукописей  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-NEXT-READING` — Найдено и не открыто: следующее чтение  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-2` — Следующее чтение: список уточнён до семи позиций с точными локаторами  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-3` — Что читать следующим: список после прочтения описания кодекса  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-4` — Что читать следующим: список после части 10  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NEXT-READING-5` — Что читать следующим: список после части 11  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-NO-SECOND-EDITION` — Второго независимого издания греческого текста нет  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-PAPYRUS-SEARCH` — Папирусный свидетель гимна: прямой поиск  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-CLEM-SECOND-GREEK-TEXT` — Второй греческий текст найден и расходится с первым  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-STRUCTURE-DISPUTED` — Счёт строк, деление и ссылка на место  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-VERSE-COUNT` — Счёт стихов гимна по аппарату издания: 65  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-WITNESS` — Рукописные свидетели гимна Климента  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-COLLYRIDIANS-RECONSIDERED` — Коллиридиане пересмотрены: по Шумейкеру 2008, это не язычницы и не поклонницы богини, а почитательницы святой  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-DATING-OPEN` — Date of composition  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-DORMITION-ORIGINS-PALESTINE` — Сказания об Успении — древнейшие свидетельства молитвы к Марии, и они из той же Палестины, что наш гимнал  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-EARLIEST-INTERCESSION-LIBER-REQUIEI` — Древнейшее свидетельство веры в ходатайство Марии — в сказании III века; и оно не делает её исключительной  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-EPIPHANIUS-COLLYRIDIANS` — Что Епифаний на самом деле говорит о почитании Марии: жертва запрещена, почитание — нет, а конца её он не знает  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-EPIPHANIUS-TIME-PROSKYNEO` — Граница Епифания проходит внутри почитания (τιμή против προσκυνέω), и он не протопротестант  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-MARIAN-DEVOTION-ORIGINS` — Откуда пошло почитание: свидетельств до 150 г. нет, культа — до середины IV в., а Ефес 431-го не создал его, а поджёг  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-MARIAN-EVIDENCE-KINDS` — Где лежат ранние свидетельства: не у отцов, а в апокрифах и богослужении — и главное из них то, что мы читали  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-NORELLI-INTERCESSION-CAUSE` — Норелли: сказания об Успении возникли из веры в ходатайство Марии — того самого, о котором наш гимн  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-OXY-LINE2-READING` — Строка 2 Оксиринхского гимна: чтением издания признано τὰν ἠῶ, πρυτανήω оставлено в аппарате  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PLATE-LOCATED` — Снимок папируса P.Oxy. XV 1786 получен и визуально проверен; спорные детали остаются неразрешёнными  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PW-EXTENT` — Что именно сохранилось на папирусе по строкам: строка 4 цела кроме одной буквы, строка 5 — последняя, её начало пропало, но ноты остались  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-PW-NOTATION-DISPUTED` — Спорят не только о словах: отдельные ноты Оксиринхского гимна читаются по-разному у Ханта, Вагнера, Пёльманна, Уиннингтон-Инграма и Уэста  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-SIX-BOOKS-BETHLEHEM-DATING` — «Шестикнижное сказание» — вифлеемская традиция: не менее пяти сирийских рукописей V–VI вв., датировка IV веком  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-VE-1710-FIVE-STANZAS` — Пять строф Siren II на с. 269–270 воспроизведения у Феннера  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-BERRY-1966-FIND` — Берри 1966: BnF Latin 10581, «Bone Iesu dulcis cunctis»  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-BNF10581-ORIGIN` — Происхождение рукописи: женский францисканский монастырь в Париже, а не Mo и не мужской Сен-Марсель  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-HN-DOUBLE-DATE` — Hymnal Noted, ч. II: слова 1855, музыка 1856 — одна дата недопустима  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-KNOX-FIRST-FULL` — Превосходная степень: Нокс 1939 — первый полный одноавторский семистрофный перевод как один гимн  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-PSALTERIOLUM-1633` — Psalteriolum: первое издание 1633, 7-е — 1710, переиздания до 1868  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-REFRAIN-VARIANT` — Припев: «nascetur» и «est natus» — два чтения, а не одно  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-TENEBRAS-VARIANT` — «Dirasque noctis tenebras» и «Dirasque mortis tenebras» — две редакции одной строки  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-TRIPLEX-1693` — Triplex Horologium 1693: свидетельство старше 1710  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`

## `LOCATOR_HOLD`

**Источники**

- `SRC-CRIT-NEALE-1851` — J. M. Neale, Mediaeval Hymns and Sequences (1851)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-NEWVERSION-1782` — A New Version of the Psalms of David, by N. Brady and N. Tate (1782)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-STILLENACHT-GESELLSCHAFT` — Stille-Nacht-Gesellschaft, 'Die Entstehung' (stillenacht.at/geschichtliches)  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PERMISSION_REQUIRED`
- `SRC-HB-1938-PRINT` — Psalmen en Gezangen voor den Eeredienst (Hervormde Bundel, 1938) — printed object  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-HYMH004-BEATTIE-CAROLS` — Simon Beattie, catalogue "Christmas carols", item 01: Whitefield, Hymns for Social Worship (London: William Strahan, 1753)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-HYMH004-STONYHURST-CATALOGUE-2024` — Joseph Reed (College Archives Manager), A Descriptive Catalogue of the Early Modern MSS (c.1550-1799), Stonyhurst College, 2024 — C VII 7, p. 159 (cf. pp. 5, 115, 158)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-MEDITATIEN-1674` — Meditatien over eenige van 's Heeren Gods Eygenschappen (1674)  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHOIX-1842-IMAGE` — Choix de cantiques sur des airs nouveaux (1842), figure 3  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHURCH-PORCH-1874-IMAGE` — William R. Huntington — The Church Porch (1874), figure 2 / ST. LOUIS no. 43  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHURCH-PORCH-1874-OCR` — William R. Huntington, The Church Porch (1874) — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-1856-IMAGE` — William H. Cummings — Hark the herald angels sing, J.J. Ewer & Co. (1856), figure 10  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-IMSLP` — IMSLP — Hark! The Herald Angels Sing (Cummings, William Hayman)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-DNAH-6445` — Hymnary node 6445 — archived DNAH methodology post  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-ENGLISH-HYMNAL-1906-IMAGE` — The English Hymnal (1906) — FOREST GREEN, no. 15, p. 24  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ANTIOCH` — Hymnary — ANTIOCH / Handel attribution record  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-FOREST-GREEN` — Hymnary — FOREST GREEN / English  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-GLORIA` — Hymnary — GLORIA / French tune and score-media leads  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ST-LOUIS` — Hymnary — ST. LOUIS / Lewis Henry Redner  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1836-IMAGE` — Lowell Mason — Occasional Psalm and Hymn Tunes, No. 3 (1836), figure 6  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1836-OCR` — Lowell Mason, Occasional Psalm and Hymn Tunes, No. 3 — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1848-IMAGE` — Lowell Mason — The National Psalmist (1848), ANTIOCH figure 7  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MODERN-PSALMIST-1839-CATALOG` — Lowell Mason, The Modern Psalmist (1839) — Morgan Library catalog record 113753  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-GRUBER7-IMAGE` — Gruber autograph VII image lead — gruber_autograph7.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-MOHR-IMAGE` — Mohr autograph image lead — mohr_autograph.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WATTS-1719-OCR` — Isaac Watts, The Psalms of David (1719) — Internet Archive digitized object and OCR  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1782-IMAGE` — Samuel Webbe — An Essay on the Church Plain Chant, Part Second (1782), figure 12  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1792-IMAGE` — Samuel Webbe — A Collection of Motetts or Antiphons (1792), figure 13  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-CAROLS-ADESTE` — carols.dbs.org — Adeste Fideles (John Francis Wade, 1751)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-HACC-JOY` — The Hymns and Carols of Christmas — Joy To The World (Original Version by Watts, 1719)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-HYMNARCH-ADESTE` — Hymnology Archive — Adeste Fideles (Stonyhurst College MS C vii 7, Cantus Diversi, 1751, pp. 181–183; Dom John Stephan, 1947)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-HYMNARY-JOY` — Hymnary.org — Joy to the World (Isaac Watts, Psalms of David Imitated, 1719, Psalm 98, Part 2)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-WATTS-1719-IA` — Isaac Watts, The Psalms of David Imitated in the Language of the New Testament (London: J. Clark, R. Ford, R. Cruttenden, 1719), p. 253 (Archive.org leaf n287)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-OTM-002-BST-1CHR25` — Bible Study Tools — 1 Chronicles 25:1–7 (NIV)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-002-SEFARIA-TAMID74` — Sefaria — Mishnah Tamid 7:4 (Shir Shel Yom, Psalm of the Day)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-AZBYKA` — Азбука веры, статья «Свете Тихий» — церковнославянский текст, русский перевод, толкование  
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-BASIL-DATE` — Новая католическая энциклопедия, статья «Basil, St.» — датировка трактата De Spiritu Sancto  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-COSGROVE` — Charles H. Cosgrove, «Clement of Alexandria and Early Christian Music», Journal of Early Christian Studies 14/3 (2006): 255–282  
  доступ: `NOT_ACQUIRED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-OXY-PAPYRI` — Blumell & Wayment, Christian Oxyrhynchus: Texts, Documents, and Sources (Baylor, 2015) — сводка христианских папирусов Оксиринха  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CLEM-PHILLIPS` — C. S. Phillips, «Hymnody Past and Present» (1937) — формулировка о древнейшем датируемом христианском гимне (известна в цитате)  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-COOGAN-2019-ODES` — Jeremiah Coogan, приложение «16 Appendix: The Odes» (Oxford University Research Archive, 2019) — научный разбор рукописной традиции библейских Од: Александрийский кодекс, составление, издания  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-CPDL` — ChoralWiki (CPDL), 'Phos Hilaron' — Greek text and translations  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `COARSE_LOCATOR_ONLY`, права: `PUBLICATION_ELIGIBLE`
- `SRC-PHOS-DOXOLOGIA` — «Η Μεγάλη Δοξολογία» — греческий богослужебный текст Великого славословия  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-EPIPHANIUS-PANARION-78` — Епифаний Саламинский, «Панарион», гл. 78 (против коллиридиан) — греческий текст по Migne PG 42, стб. 736–738, набранный и переведённый Eric Sowell (2012)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-LATIN-RENDERINGS` — Латинские переложения Φῶς ἱλαρόν — `Lumen hilare` и `Iucunda lux tu gloriae` (форумные и блоговые свидетельства)  
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-ODES` — Odes of Solomon — date, language and manuscripts (survey article, read as excerpts)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-ODES-BOOK` — 'Book of Odes (Bible)' — survey of the Greek ode collections and of Codex Alexandrinus  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-COSGROVE-2011` — Cosgrove Ch. H., An Ancient Christian Hymn with Musical Notation: Papyrus Oxyrhynchus 1786: Text and Commentary (STAC 65; Tübingen: Mohr Siebeck, 2011) — прочитаны предисловие, оглавление и глава первая «Introduction» (с. V–11) по издательскому фрагменту PDF  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-MIHALYKO-2019` — Mihálykó Á. T., The Christian Liturgical Papyri: An Introduction (STAC 114; Tübingen: Mohr Siebeck, 2019) — прочитаны титул, предисловие, оглавление, сокращения, издательское примечание и введение первой главы по издательскому фрагменту PDF  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-OXY-TEXT` — Cosgrove 2011, текст и перевод Оксиринхского гимна (P.Oxy. XV 1786) с разметкой лакун  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-POXY` — Oxyrhynchus hymn, P.Oxy. XV 1786 — datings and description (search excerpts, 2025 reporting)  
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-RUSKLINE-BALMONT` — Л. Яцкевич, «Свете тихий… Заметки литературоведа» (Русская линия, 2018) — цитирует переложение К. Бальмонта  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SDAMP` — Московская Сретенская духовная академия, «Песнопение вечерни „Свете Тихий“: богословско-филологический комментарий»  
  доступ: `PARTIAL_OBJECT`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SUBTUUM` — 'Sub tuum praesidium' — survey of the Greek text, the Rylands papyrus 470 and the dating dispute  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-SUBTUUM-TEXT` — Греческий текст Ὑπὸ τὴν σὴν εὐσπλαγχνίαν (Sub tuum praesidium) и спор о датировке Райландского папируса 470  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM` — 'Te Deum' — authorship, date and liturgical history  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-NCE` — Новая католическая энциклопедия, статья Te Deum (Мишель Угло): атрибуции по рукописям, датировка, состав, мелодия  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-TEDEUM-TEXT` — Латинский текст Te Deum по римской официальной редакции (Liber Usualis) и древнейший список — Бангорский антифонарий  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-ANTIPHONS-BNF17436` — BnF, Archives et manuscrits, notice «Latin 17436» (Antiphonaire dit de Compiègne / de Charles le Chauve)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-BAPTIST-VOLGA-2018` — М. Шевцов, «Классика рождественских гимнов–1. Приди, приди, Эммануил!», baptist-volga.ru, 19.12.2018  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-BAPTIST-VOLGA-ZEN` — Перепубликация того же материала в канале «Баптисты Нижней Волги» (Дзен), 19.12.2018  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-BNF10581` — BnF, Latin 10581, vers 1500 — «Rituel à l'usage d'une abbaye de femmes»: заупокойный троп «Bone Iesu dulcis cunctis» на ff. 89v–101r  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-CAECILIA-1874-MDZ` — MDZ / BSB `bsb11179857` — *Cäcilia. Organ für katholische Kirchenmusik*, 13.1874 (Trier: Grach), 122 скана  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-HN-SCAN` — The Hymnal Noted, Parts I & II (London: Novello) — скан Internet Archive `bub_gb_2E3Dya5ON5oC`, гимн 65 (или 30), с. 131  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-HYMNAL-NOTED-P2` — The Hymnal Noted, Part II (слова 1855; издание с напевами 1856; London: J. A. Novello)  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-HYMNOLOGY-ARCHIVE` — Chris Fenner, «O come, O come, Emmanuel», Hymnology Archive (21 ноября 2018, ред. 29 сентября 2022)  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-HYMNSTUDIES-2021` — hymnstudiesblog, статья об «O come, O come, Emmanuel» (13 мая 2021)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-KNOX-1939` — Ronald A. Knox, «O come, thou Wisdom whose decree», The Westminster Hymnal (London, 1939)  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-MOHR` — Joseph Hermann Mohr, Cäcilia (1874) и Cantiones Sacrae (1878) — семистрофная форма; припев этой формы в описаниях расходится  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-MOHR-1878-SCAN` — Joseph Mohr, Cantiones Sacrae (Ratisbon – New York – Cincinnati: Frederick Pustet, 1878) — оцифрованный экземпляр University of Virginia (Internet Archive, CantionesSacrae)  
  доступ: `FULL_OBJECT_VERIFIED`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693` — Triplex Horologium Juventutis Studiosae (Вестфалия, 1693) — сборник, где метрический текст стоит раньше 1710 г.  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693-SCAN` — Triplex Horologium Iuventutis studiosae (Westphalia: Deierlein, 1693) — скан Google Books `bJI8AAAAcAAJ`, экземпляр Баварской государственной библиотеки, 409 с., оцифровано 9 июля 2009  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-B3` — Universitätsbibliothek Düsseldorf, MS B-3, л. 269r, ок. 810–829 — древнейший список семистрофной формы  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-BNF12044` — BnF, Paris, Latin 12044, л. 7v, XII в. — мелодический инципит  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-BNF15181` — BnF, Paris, Latin 15181, л. 157r, ок. 1300 — полная мелодия, бревиарий Нотр-Дам  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-EINS121` — Stiftsbibliothek Einsiedeln, Codex 121, ок. 1120 — древнейшее свидетельство напева  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-VATREG11` — Biblioteca Apostolica Vaticana, Reg. lat. 11, л. 233r — древнейший список гимна, 2-я половина VIII в.  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-R-OVER-YSSEL-1630-WORK` — Over-Ysselsche sangen en dichten — 1630 edition as underlying work  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-CRIT-004-ANGES-CE-CHANT` — Les Anges: «Redit leur chant» вместо «Redit ce chant»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-ANGES-MELISMA-IRIS` — Les Anges: «шестнадцать нот» в мелизме и имя «Iris»  
  статус: `EVIDENCE_HOLD`
- `CLM-CRIT-004-ANGES-ROCHE-1805` — Les Anges: «традиционная песнь с неизвестным автором»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-HARK-WESLEY-TEXT` — Hark: текст 1739 года и подстрочник поста  
  статус: `VERIFIED_NEGATIVE`
- `CLM-CRIT-004-NEALE-FIRST` — Veni Emmanuel: «первый опубликованный поэтический английский перевод»  
  статус: `EVIDENCE_HOLD`
- `CLM-CRIT-004-SILENT-AUTHENTISCHE-VERANLASSUNG` — Silent Night: что говорит документ 1854 года (по изложению Общества)  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-SILENT-BASS-VS-BARITONE` — Silent Night: «Грубер — басом» против «баритон»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-SILENT-FIRST-PERFORMANCE` — Silent Night: обстоятельства первого исполнения и объём текста  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-SILENT-HAYDN-ATTRIBUTION` — Silent Night: приписывание авторства Михаилу Гайдну  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-001-DATE` — Date attributed to Schepselen niet en Jesus al  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-001-TITLE-TUNE` — Schepselen niet en Jesus al title and tune  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-003-SONNET-DRAMATURGY` — DUTCH-003: the sonnet's structure, turn and closing line  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-004-TEXT` — DUTCH-004 source text and title  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HF-GLORIA-EUDOKIA` — Лк 2:14: εὐδοκίας (крит.) vs εὐδοκία (богосл.)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-AF-02` — Adeste fideles: what "Cantus Diversi 1751" is  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-SN-02` — Silent Night: Gruber-Autograph VII  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-ADESTE-AUTHORSHIP` — Adeste Fideles — attribution is not proof  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ADESTE-LATER` — Adeste Fideles — later arrangements and tune names  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ADESTE-PUBLICATION` — Adeste Fideles — early publication and Webbe settings  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD` — Angels We Have Heard on High — Roche, Choix and Chadwick  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD-AUTHORSHIP` — Angels We Have Heard on High — Roche and W.M. attribution boundaries  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ANGELS-REALMS` — Angels from the Realms of Glory — text and pairing chronology  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-REALMS-TEXT` — Angels from the Realms of Glory — Montgomery text and editions  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-DNAH-1387` — DNAH — reported 1,387 count and scope  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-MUS-GLORIA-16-NOTES` — GLORIA — unverified 16-note claim  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-GLORIA-ARRANGEMENTS` — GLORIA — Chadwick, Hémy, Hutchins and Barnes arrangements  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-CUMMINGS-DATE` — Hark! The Herald Angels Sing — Cummings date conflict  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-HARK-LATER` — Hark! The Herald Angels Sing — later We'll Walk in the Light tradition  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-SEQUENCE` — Hark! The Herald Angels Sing — tune transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-TEXT` — Hark! The Herald Angels Sing — text authorship and revisions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-MASON` — Joy to the World — Mason 1836 identification open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-MASON-ARCHIVE` — Joy to the World — narrow Mason No. 3 archive evidence and date conflict  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-JOY-TEXT` — Joy to the World — Watts text date  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-JOY-TRANSMISSION` — Joy to the World — early COMFORT transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-JOY-WATTS-OCR` — Joy to the World — narrow Watts 1719 archive OCR evidence  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-OLITTLE-CHURCH-PORCH-OCR` — O Little Town of Bethlehem — narrow Church Porch OCR evidence  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-OLITTLE-FACSIMILES` — O Little Town of Bethlehem — facsimile collation open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-LATER` — O Little Town of Bethlehem — FOREST GREEN provenance and later tune  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-OLITTLE-TEXT` — O Little Town of Bethlehem — Brooks and Redner text/tune chronology  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-TUNES` — O Little Town of Bethlehem — two tune traditions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-STILLE-COLLATION` — Stille Nacht — note-for-note collation remains open  
  статус: `EVIDENCE_HOLD`
- `CLM-OTM-001-ADESTE-PS95` — OTM-001: Adeste Fideles — рефрен Venite adoremus из Пс 95:6 (94:6), не Пс 96 (95)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-OTM-001-JOY-PS98` — OTM-001: Joy to the World = Уоттс 1719, Пс 98 (англ.) / 97 (рус.), ч. 2, ст. 4–9  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-OTM-002-LEVITES-288` — OTM-002: Организация левитского хора (1 Пар 25:1–7)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-OTM-002-SHIR-SHEL-YOM` — OTM-002: Семь ежедневных псалмов Второго храма (Мишна Tamid 7:4)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-CLEM-NEXT-READING-2` — Следующее чтение: список уточнён до семи позиций с точными локаторами  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-CLEM-PAPYRUS-SEARCH` — Папирусный свидетель гимна: прямой поиск  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-CLEM-WITNESS` — Рукописные свидетели гимна Климента  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-EPIPHANIUS-COLLYRIDIANS` — Что Епифаний на самом деле говорит о почитании Марии: жертва запрещена, почитание — нет, а конца её он не знает  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-IDENTITY` — Text of the hymn  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-OXY-COSGROVE-AUTOPSY` — Текст и нотация у Косгроува проверены по папирусу, в том числе под большим увеличением  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-HYMNS-CORPUS-COMING` — Корпус христианских греческих гимнов на папирусе готовит Селин Грасьен: более 200 гимнов — адрес для будущих номеров серии  
  статус: `RESEARCH_OPEN`
- `CLM-PHOS-OXY-MIHALYKO-CORPUS` — По новейшему своду, литургических папирусов III века сохранился ровно один — на фоне 323 учтённых предметов  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-OXY-SETTING-HYPOTHESES` — Где пелся Оксиринхский гимн: евхаристия (Вольбергс), агапа и солист (Уршпрунг) — три гипотезы, ни одна не доказана  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-PHOS-VE-BAPTIST-VOLGA-ERRORS` — Русский первичный свидетель 2018 г.: две ошибки и границы атрибуции  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-BNF10581-CONFLICT` — ЗАКРЫТО: BnF Latin 10581 — «Rituel à l'usage d'une abbaye de femmes», vers 1500, cordelières de Saint-Marcel  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-BNF10581-ORIGIN` — Происхождение рукописи: женский францисканский монастырь в Париже, а не Mo и не мужской Сен-Марсель  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-HN-DOUBLE-DATE` — Hymnal Noted, ч. II: слова 1855, музыка 1856 — одна дата недопустима  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-KNOX-FIRST-FULL` — Превосходная степень: Нокс 1939 — первый полный одноавторский семистрофный перевод как один гимн  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-NEALE-1855-REVISION` — Ревизия 1855: «ransom» и «shall be born»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-VE-OLDEST-LIST-BNF17436` — Древнейшая серия антифонов: BnF Latin 17436, 860–877  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-TRIPLEX-1693` — Triplex Horologium 1693: свидетельство старше 1710  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-PHOS-VRG-SEVEN-STANZAS` — Семистрофная форма — выбор самой рукописной традиции, а не правка проекта  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-REVIUS-1630` — Hy droech onse smerten: first publication and genre  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`

## `EVIDENCE_HOLD`

**Источники**

- `SRC-CRIT-LES-ANGES-FRWIKI` — fr.wikipedia, 'Les Anges dans nos campagnes' (Histoire, Un noël languedocien)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-CRIT-STILLE-NACHT-DEWIKI` — de.wikipedia, 'Stille Nacht, heilige Nacht' (sections Entstehung, Verbreitung, Frühe Drucke, Authentische Veranlassung)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `PUBLICATION_ELIGIBLE`
- `SRC-HB-1938-PRINT` — Psalmen en Gezangen voor den Eeredienst (Hervormde Bundel, 1938) — printed object  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-HYMH004-SALZBURGERLAND-VERBREITUNG` — SalzburgerLand (SalzburgerLand Tourismus), "Verbreitung" — page on the spread of "Stille Nacht"  
  доступ: `LINK_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MEDITATIEN-1674` — Meditatien over eenige van 's Heeren Gods Eygenschappen (1674)  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHOIX-1842-IMAGE` — Choix de cantiques sur des airs nouveaux (1842), figure 3  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CHURCH-PORCH-1874-IMAGE` — William R. Huntington — The Church Porch (1874), figure 2 / ST. LOUIS no. 43  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-1856-IMAGE` — William H. Cummings — Hark the herald angels sing, J.J. Ewer & Co. (1856), figure 10  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-CUMMINGS-IMSLP` — IMSLP — Hark! The Herald Angels Sing (Cummings, William Hayman)  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-DNAH-6445` — Hymnary node 6445 — archived DNAH methodology post  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-ENGLISH-HYMNAL-1906-IMAGE` — The English Hymnal (1906) — FOREST GREEN, no. 15, p. 24  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ANTIOCH` — Hymnary — ANTIOCH / Handel attribution record  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-FOREST-GREEN` — Hymnary — FOREST GREEN / English  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-GLORIA` — Hymnary — GLORIA / French tune and score-media leads  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-HYMNARY-ST-LOUIS` — Hymnary — ST. LOUIS / Lewis Henry Redner  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1836-IMAGE` — Lowell Mason — Occasional Psalm and Hymn Tunes, No. 3 (1836), figure 6  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-MASON-1848-IMAGE` — Lowell Mason — The National Psalmist (1848), ANTIOCH figure 7  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-GRUBER7-IMAGE` — Gruber autograph VII image lead — gruber_autograph7.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-STILLE-MOHR-IMAGE` — Mohr autograph image lead — mohr_autograph.jpg  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1782-IMAGE` — Samuel Webbe — An Essay on the Church Plain Chant, Part Second (1782), figure 12  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-MUS-WEBBE-1792-IMAGE` — Samuel Webbe — A Collection of Motetts or Antiphons (1792), figure 13  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-OTM-001-COOK-TITLES` — Stephen Cook — Titles of Psalms (6), Mikra: Biblical studies (2015)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM` — Psalteriolum Cantionum Catholicarum, Sirenes Adventuales, Siren II, с. 269–270. Атрибуция Кёльну 1710 года по подписи к Fig. 4b  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM-1715-GB` — Запись Google Books об издании Psalteriolum Cantionum Catholicarum (Fromart, 1715), 324 с. — без просмотра текста  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693` — Triplex Horologium Juventutis Studiosae (Вестфалия, 1693) — сборник, где метрический текст стоит раньше 1710 г.  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VRG-AUG372` — Проповедь 372 «На Рождество Господне», приписываемая Августину, — цитата шестой строфы с именем Амвросия  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-R-OVER-YSSEL-1630-WORK` — Over-Ysselsche sangen en dichten — 1630 edition as underlying work  
  доступ: `NOT_ACQUIRED`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`

**Тезисы**

- `CLM-CAND-006-CRUYCE` — Candidate DUTCH-CAND-006: 't Cruyce van een christen, item 57  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-CRIT-004-ANGES-MELISMA-IRIS` — Les Anges: «шестнадцать нот» в мелизме и имя «Iris»  
  статус: `EVIDENCE_HOLD`
- `CLM-CRIT-004-ANGES-ROCHE-1805` — Les Anges: «традиционная песнь с неизвестным автором»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-HARK-1787-POCKET` — Hark: 1787 год — «официальная уэслианская редакция» по B1  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-JOY-PREPARE-ROOM` — Joy: «prepare Him room — отсылка к Лк 2:7»  
  статус: `VERIFIED_NEGATIVE`
- `CLM-CRIT-004-NEALE-FIRST` — Veni Emmanuel: «первый опубликованный поэтический английский перевод»  
  статус: `EVIDENCE_HOLD`
- `CLM-CRIT-004-OLT-FOREST-GREEN` — O Little Town: «Forest Green, собранную Ральфом Воэном Уильямсом»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-CRIT-004-RU-TEXT-ATTRIBUTION` — Русский песенный текст: атрибуция и права  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-CRIT-004-SILENT-BASS-VS-BARITONE` — Silent Night: «Грубер — басом» против «баритон»  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-DUTCH-002-STANZAS-14-7-5` — DUTCH-002: stanza counts across the three forms  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-003-SONNET-DRAMATURGY` — DUTCH-003: the sonnet's structure, turn and closing line  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-TRANSMISSION-1681-1718` — DUTCH-005: reprints between the first edition and the nineteenth century  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-TUNE-SHIFT` — DUTCH-005: the tune direction changes between 1676 and 1718  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-DUTCH-005-VARIANTS` — DUTCH-005: variants between the 1676 and 1727 printings  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HB-1938-75-TEXT` — 1938 hymnal: Gezang 75 is a three-stanza reworking  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-HEERLIJCKHEYD-RECEPTION` — Transmission of 'Heerlijckheyds Loff' and the 1938 trap  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-HERT-II-DATE-1674` — Date of II. Hert-sterckte in Jehova  
  статус: `EVIDENCE_HOLD`
- `CLM-HYMH004-AF-07` — Adeste fideles: the year of the Stonyhurst manuscript — 1750 against 1751  
  статус: `RESEARCH_OPEN`
- `CLM-HYMH004-SN-04` — Silent Night: the first print  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-MUS-ADESTE-AUTHORSHIP` — Adeste Fideles — attribution is not proof  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ADESTE-LATER` — Adeste Fideles — later arrangements and tune names  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ADESTE-PUBLICATION` — Adeste Fideles — early publication and Webbe settings  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD` — Angels We Have Heard on High — Roche, Choix and Chadwick  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-HEARD-AUTHORSHIP` — Angels We Have Heard on High — Roche and W.M. attribution boundaries  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-ANGELS-REALMS` — Angels from the Realms of Glory — text and pairing chronology  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-ANGELS-REALMS-TEXT` — Angels from the Realms of Glory — Montgomery text and editions  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-DNAH-1387` — DNAH — reported 1,387 count and scope  
  статус: `REPORTED_NOT_INDEPENDENTLY_VERIFIED`
- `CLM-MUS-GLORIA-16-NOTES` — GLORIA — unverified 16-note claim  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-GLORIA-ARRANGEMENTS` — GLORIA — Chadwick, Hémy, Hutchins and Barnes arrangements  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-CUMMINGS-DATE` — Hark! The Herald Angels Sing — Cummings date conflict  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-HARK-LATER` — Hark! The Herald Angels Sing — later We'll Walk in the Light tradition  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-SEQUENCE` — Hark! The Herald Angels Sing — tune transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-HARK-TEXT` — Hark! The Herald Angels Sing — text authorship and revisions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-HANDEL` — Joy to the World — Handel attribution boundary  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-MASON` — Joy to the World — Mason 1836 identification open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-JOY-TEXT` — Joy to the World — Watts text date  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-JOY-TRANSMISSION` — Joy to the World — early COMFORT transmission  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-OLITTLE-FACSIMILES` — O Little Town of Bethlehem — facsimile collation open  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-LATER` — O Little Town of Bethlehem — FOREST GREEN provenance and later tune  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-MUS-OLITTLE-TEXT` — O Little Town of Bethlehem — Brooks and Redner text/tune chronology  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-OLITTLE-TUNES` — O Little Town of Bethlehem — two tune traditions  
  статус: `EVIDENCE_HOLD`
- `CLM-MUS-STILLE-COLLATION` — Stille Nacht — note-for-note collation remains open  
  статус: `EVIDENCE_HOLD`
- `CLM-OTM-001-PSALM-TERMS` — OTM-001: Музыкальные термины и надписания Псалтири (למנצח, עלמות, שגיון, שיר חדש)  
  статус: `EVIDENCE_HOLD`
- `CLM-OTM-002-LEVITES-288` — OTM-002: Организация левитского хора (1 Пар 25:1–7)  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-1710-FIVE-STANZAS` — Пять строф Siren II на с. 269–270 воспроизведения у Феннера  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-MELODY-NOT-ADVENT` — Напев не адвентский: функция и датировка по письменным источникам  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-REFRAIN-VARIANT` — Припев: «nascetur» и «est natus» — два чтения, а не одно  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-PHOS-VE-TRIPLEX-1693` — Triplex Horologium 1693: свидетельство старше 1710  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`
- `CLM-REES-MEDITATIEN-1674` — The four-poem Rees group and the 1674 pamphlet  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-REVIUS-1630` — Hy droech onse smerten: first publication and genre  
  статус: `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`

## `PUBLICATION_HOLD`

**Источники (49)**

- `SRC-CRIT-HYMNSFORGOD-CYCLE-V1`, `SRC-HYMH004-AM-1861`, `SRC-HYMH004-BEATTIE-CAROLS`, `SRC-HYMH004-BREED-1903`, `SRC-HYMH004-DAV-MUSEUM-STILLE-NACHT`
- `SRC-HYMH004-DAV-VIER-TYROLER-LIEDER`, `SRC-HYMH004-ENGLISH-HYMNAL-1906`, `SRC-HYMH004-ESSAY-1782`, `SRC-HYMH004-GLASGOW-EUING-RD90-2`, `SRC-HYMH004-HA-ADESTE`
- `SRC-HYMH004-HA-ANGELS`, `SRC-HYMH004-HA-HARK`, `SRC-HYMH004-HA-JOY`, `SRC-HYMH004-HA-OLT`, `SRC-HYMH004-HA-SILENTNIGHT`
- `SRC-HYMH004-HOCHRADNER-EXPERTISE`, `SRC-HYMH004-KING-1885`, `SRC-HYMH004-LK214-EUDOKIAS`, `SRC-HYMH004-MADAN-1760`, `SRC-HYMH004-MADAN-1774`
- `SRC-HYMH004-MAIER-BIBLIOGRAFIE`, `SRC-HYMH004-MUSIKLAND-TIROL`, `SRC-HYMH004-RISM-650004799`, `SRC-HYMH004-SALZBURGERLAND-VERBREITUNG`, `SRC-HYMH004-STEPHAN-1947`
- `SRC-HYMH004-STILLENACHT-GREIS-2017`, `SRC-HYMH004-STILLENACHT-TEXTMUSIK`, `SRC-HYMH004-STILLENACHT-ZEITTAFEL`, `SRC-HYMH004-STONYHURST-CATALOGUE-2024`, `SRC-HYMH004-UNESCO-AT-275`
- `SRC-HYMH004-UNESCO-BEWERBUNG`, `SRC-HYMH004-WATTS-1719-BIM`, `SRC-HYMH004-WESLEY-1739`, `SRC-HYMH004-WHITEFIELD-1753`, `SRC-HYMH004-WHITEFIELD-1753B`
- `SRC-HYMH004-WHITEFIELD-1754`, `SRC-HYMH004-WHITEFIELD-1758`, `SRC-HYMH004-WHITEFIELD-1761`, `SRC-HYMH004-WHITEFIELD-1764`, `SRC-HYMH004-WHITEFIELD-1775`
- `SRC-HYMH004-WHITEFIELD-1785`, `SRC-HYMH004-WHITEFIELD-1790`, `SRC-HYMH004-WHITEFIELD-1795`, `SRC-HYMH004-WHITEFIELD-1798`, `SRC-HYMH004-WHITEFIELD-1798B`
- `SRC-HYMH004-WHITEFIELD-1800`, `SRC-HYMH004-ZON-1996`, `SRC-PHOS-VE-DRIVE-ARCHIVE-2026-12`, `SRC-PHOS-VE-HYMNSFORGOD-ARTICLE`

**Тезисы (38)**

- `CLM-CRIT-004-HARK-1782-STANDARD-FORM`, `CLM-HYMH004-AF-01`, `CLM-HYMH004-AF-02`, `CLM-HYMH004-AF-03`, `CLM-HYMH004-AF-04`
- `CLM-HYMH004-AF-05`, `CLM-HYMH004-AF-06`, `CLM-HYMH004-AF-07`, `CLM-HYMH004-AF-08`, `CLM-HYMH004-ANG-01`
- `CLM-HYMH004-ANG-02`, `CLM-HYMH004-ANG-03`, `CLM-HYMH004-ANG-04`, `CLM-HYMH004-HK-01`, `CLM-HYMH004-HK-02`
- `CLM-HYMH004-HK-03`, `CLM-HYMH004-HK-04`, `CLM-HYMH004-HK-05`, `CLM-HYMH004-HK-06`, `CLM-HYMH004-HK-07`
- `CLM-HYMH004-HK-08`, `CLM-HYMH004-HK-09`, `CLM-HYMH004-HK-10`, `CLM-HYMH004-HK-11`, `CLM-HYMH004-JTW-01`
- `CLM-HYMH004-OLT-01`, `CLM-HYMH004-OLT-02`, `CLM-HYMH004-OLT-03`, `CLM-HYMH004-OLT-04`, `CLM-HYMH004-SN-01`
- `CLM-HYMH004-SN-02`, `CLM-HYMH004-SN-03`, `CLM-HYMH004-SN-04`, `CLM-HYMH004-SN-05`, `CLM-HYMH004-SN-06`
- `CLM-HYMH004-SN-07`, `CLM-HYMH004-SN-08`, `CLM-HYMH004-SN-09`

## Статус публикации источников

Число записей со статусом `BLOCKED` составляет 11. Из них также имеют `PUBLICATION_HOLD` — 0. Всего записей с одним или обоими ограничениями — 60. Сводка выше считает только явные отметки в `holds`. Здесь перечислены ID со статусом `BLOCKED` независимо от этих отметок.

**Источники со статусом `BLOCKED` (11)**

- `SRC-MUS-CHOIX-1842-IMAGE`, `SRC-MUS-CHURCH-PORCH-1874-IMAGE`, `SRC-MUS-CUMMINGS-1856-IMAGE`, `SRC-MUS-DNAH-6445`, `SRC-MUS-ENGLISH-HYMNAL-1906-IMAGE`
- `SRC-MUS-MASON-1836-IMAGE`, `SRC-MUS-MASON-1848-IMAGE`, `SRC-MUS-STILLE-GRUBER7-IMAGE`, `SRC-MUS-STILLE-MOHR-IMAGE`, `SRC-MUS-WEBBE-1782-IMAGE`
- `SRC-MUS-WEBBE-1792-IMAGE`

## `RIGHTS_HOLD`: где права требуют отдельного решения

**Требуется разрешение, нет полной проверки источника (24)**

- `SRC-AFR-L271` — Afrikaans Lied 271 — modern source-chain page  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-AFR-L276` — Afrikaans Lied 276 — modern source-chain page  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-CRIT-HA-ADESTE` — Hymnology Archive, 'Adeste fideles' (ed. Bruce J. Fenner)  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-CRIT-HA-HARK` — Hymnology Archive, 'Hark how all the welkin rings' (ed. Bruce J. Fenner)  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-CRIT-STILLENACHT-ZEITTAFEL` — Stille-Nacht-Gesellschaft, 'Zeittafel' (stillenacht.at/forschung/zeittafel)  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-ENSIE-VANDALE-1898` — Groot woordenboek der Nederlandsche taal (Van Dale, 1898) on Ensie  
  доступ: `LINK_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-HB-1938-PRINT-CALIBRATION` — Page map of the 1938 Hervormde Bundel — calibration points for locating an item  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-HB-1938-PRINT-COLLATED` — Gezang 205 in the printed 1938 Hervormde Bundel — collated page images 724-725  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-HYMH004-ZON-1996` — Bennett Zon, "The origin of 'Adeste fideles'", Early Music 24/2 (Oxford University Press, May 1996), pp. 279-288, doi:10.1093/earlyj/XXIV.2.279  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CHRISTEN-SANGERS` — Christen sangers — preface in the critical edition  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005` — Uyt-spanningen — critical edition and apparatus (2005)  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-HEERLIJCKHEYD` — Critical-edition item 56 — Heerlijckheyds loff, p. 263  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-INTRO` — Critical-edition introduction, 'Ds. Jodocus van Lodenstein en zijn Uyt-spanningen 1676', pp. 645-647  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-CRIT-2005-MELODIEREGISTER` — Melodie-register of the 2005 critical edition, printed pp. 663-664  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-HERT-I-1673-34` — I. Hert-sterckte in Jehova, Op 1 Sam. 30:6 — critical-edition item 34  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-L-SCHEPSELEN-51` — Schepselen niet en Jesus al — critical-edition item 51  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-SHOEMAKER-2008-KOLLYRIDIANS` — Stephen J. Shoemaker, «Epiphanius of Salamis, the Kollyridians, and the Early Dormition Narratives: The Cult of the Virgin in the Fourth Century», Journal of Early Christian Studies 16.3 (2008): 371–401, DOI 10.1353/earl.0.0185 — аннотация прочитана, полный текст за пейволлом  
  доступ: `LINK_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VE-GUILLOUX-2012` — Fabien Guilloux, «Musique et liturgie aux cordelières de Saint-Marcel, à propos de quatre processionnaux manuscrits (15e-17e siècles)», Archivum franciscanum historicum 105 (2012), 9–50  
  доступ: `CATALOG_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VRG-FONTAINE` — Жак Фонтен, «Ambroise de Milan: Hymnes» (Paris: Les Éditions du Cerf, 1992), с. 266–275  
  доступ: `CATALOG_ONLY`, права: `PERMISSION_REQUIRED`
- `SRC-PHOS-VRG-GRMS2017` — «Ambrosian Hymns: Evidence for Roman Music of Late Antiquity?», Greek and Roman Musical Studies 5/1 (2017), 104–122  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-R-HY-DROEG` — Hy droech onse smerten — poem page in the W.A.P. Smit edition  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-R-OVER-YSSEL-CONTENTS` — Over-Ysselsche sangen en dichten — scholarly edition contents  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-UTRECHT-HYMNI-1615-1967` — Hymni ofte Loff-sangen — 1967 facsimile of a work first printed in 1615  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`
- `SRC-UTRECHT-HYMNI-1615-WORK` — Hymni ofte Loff-sangen — underlying 1615 original work  
  доступ: `PARTIAL_OBJECT`, права: `PERMISSION_REQUIRED`

**Права не выяснены, нет полной проверки источника (205)**

- `SRC-CONF-BFM-2000`, `SRC-CONF-DISP-VLACH-2024`, `SRC-DORDRECHT-1578`, `SRC-DORDRECHT-69`, `SRC-ETYMOLOGIEBANK-STIKKEN`
- `SRC-EVANGELISCHE-GEZANGEN-1806`, `SRC-EVANGGEZ-1806-43`, `SRC-GENEVE-PSAUTIER-42`, `SRC-GEZANGBOEK-PS42`, `SRC-GTB-WNT-INTERFACE`
- `SRC-HB-1938-205-WEB`, `SRC-HB-1938-75-WEB`, `SRC-HB-1938-PRINT`, `SRC-HF-BIBLEHUB-GNT`, `SRC-HF-PHOS-003`
- `SRC-HF-POSTS-VCM`, `SRC-HF-RULES-17`, `SRC-HF-SBLGNT`, `SRC-HF-SING-001`, `SRC-HF-SING-002`
- `SRC-HF-SING-003`, `SRC-HF-SING-007`, `SRC-HF-SING-008`, `SRC-HF-VULGATE-IS11-REV3`, `SRC-HYMH004-BEATTIE-CAROLS`
- `SRC-HYMH004-SALZBURGERLAND-VERBREITUNG`, `SRC-L-1676`, `SRC-L-1676-ALGENOEGSAAMHEYD`, `SRC-L-1676-COLOPHON`, `SRC-L-1676-DEN-NEDRIGEN`
- `SRC-L-1676-HEERLIJCKHEYD-155-158`, `SRC-L-1676-HERT-I-78-81`, `SRC-L-1676-HERT-II-82-84`, `SRC-L-1676-JESUS-LIJDENDE`, `SRC-L-1676-NIET-EN-AL`
- `SRC-L-1676-NIEUWJAAR`, `SRC-L-1676-SCHEPSELEN-131-134`, `SRC-L-1676-SIMEONS-29`, `SRC-L-1676-TOESANG`, `SRC-L-1676-VERHEVEN-85-87`
- `SRC-L-BUIJNSTERS-1971`, `SRC-L-CRIT-2005-PSALM1-27`, `SRC-L-HERT-II-1674-1971`, `SRC-L-REES-CONTEXT`, `SRC-L-UYT-1727`
- `SRC-L-UYT-1727-HEERLIJCKHEYD`, `SRC-MEDITATIEN-1674`, `SRC-MUS-ADESTE-HYMNA`, `SRC-MUS-ANGELS-HEARD-HYMNA`, `SRC-MUS-ANGELS-REALMS-HYMNA`
- `SRC-MUS-CHOIX-1842-IMAGE`, `SRC-MUS-CHURCH-PORCH-1874-IMAGE`, `SRC-MUS-CHURCH-PORCH-1874-OCR`, `SRC-MUS-CUMMINGS-1856-IMAGE`, `SRC-MUS-CUMMINGS-IMSLP`
- `SRC-MUS-DNAH-6445`, `SRC-MUS-ENGLISH-HYMNAL-1906-IMAGE`, `SRC-MUS-HARK-HYMNA`, `SRC-MUS-HYMNARY-ANTIOCH`, `SRC-MUS-HYMNARY-FOREST-GREEN`
- `SRC-MUS-HYMNARY-GLORIA`, `SRC-MUS-HYMNARY-ST-LOUIS`, `SRC-MUS-JOY-HYMNA`, `SRC-MUS-MASON-1836-IMAGE`, `SRC-MUS-MASON-1836-OCR`
- `SRC-MUS-MASON-1848-IMAGE`, `SRC-MUS-MODERN-PSALMIST-1839-CATALOG`, `SRC-MUS-OLITTLE-HYMNA`, `SRC-MUS-STILLE-GRUBER7-IMAGE`, `SRC-MUS-STILLE-HISTORY`
- `SRC-MUS-STILLE-MOHR-IMAGE`, `SRC-MUS-STILLE-NOTATION`, `SRC-MUS-WATTS-1719-OCR`, `SRC-MUS-WEBBE-1782-IMAGE`, `SRC-MUS-WEBBE-1792-IMAGE`
- `SRC-MUSIC-ROSEMONT`, `SRC-NL-LIEDERENBANK`, `SRC-NL-LIEDERENBANK-9086`, `SRC-NL-LIEDERENBANK-INDEX`, `SRC-OTM-001-CAROLS-ADESTE`
- `SRC-OTM-001-CHABAD-PS96`, `SRC-OTM-001-CHR-ADESTE`, `SRC-OTM-001-COOK-TITLES`, `SRC-OTM-001-HACC-JOY`, `SRC-OTM-001-HYMNARCH-ADESTE`
- `SRC-OTM-001-HYMNARY-JOY`, `SRC-OTM-001-NEON-ANGELS`, `SRC-OTM-001-TGC-SUPERSCRIPTIONS`, `SRC-OTM-001-UMC-CAROLS`, `SRC-OTM-001-VANROOY-2022`
- `SRC-OTM-002-BST-1CHR25`, `SRC-OTM-002-MJL-DAILY-PSALMS`, `SRC-OTM-002-SEFARIA-TAMID74`, `SRC-PHOS-AZBYKA`, `SRC-PHOS-BASIL-DATE`
- `SRC-PHOS-BL-ALEX`, `SRC-PHOS-CLEM-APOSTOLIKI`, `SRC-PHOS-CLEM-BRILL-BIBL`, `SRC-PHOS-CLEM-COSGROVE`, `SRC-PHOS-CLEM-DIOG-LAERT-VI85`
- `SRC-PHOS-CLEM-ECW-BAPTIZED`, `SRC-PHOS-CLEM-GORDLEY`, `SRC-PHOS-CLEM-HARNACK-1904`, `SRC-PHOS-CLEM-HYMNARC`, `SRC-PHOS-CLEM-MESSENGER-VI`
- `SRC-PHOS-CLEM-OXY-PAPYRI`, `SRC-PHOS-CLEM-PHILLIPS`, `SRC-PHOS-CLEM-STAEHLIN-1905`, `SRC-PHOS-CLEM-WEBSTER`, `SRC-PHOS-COOGAN-2019-ODES`
- `SRC-PHOS-DOXOLOGIA`, `SRC-PHOS-EPIPHANIUS-PANARION-78`, `SRC-PHOS-EPIPHANIUS-PANARION-79`, `SRC-PHOS-FIRST-HYMN-2025`, `SRC-PHOS-FULTON-BROWN-2017`
- `SRC-PHOS-GLORIA-LATIN`, `SRC-PHOS-GLORIA-LATIN-DATING`, `SRC-PHOS-KATEUSZ-2017`, `SRC-PHOS-LATIN-RENDERINGS`, `SRC-PHOS-LXX-ODES-14`
- `SRC-PHOS-LXX-ODES-GREEK-WIKISOURCE`, `SRC-PHOS-MESSENGER-ACHYMNS`, `SRC-PHOS-ODES`, `SRC-PHOS-ODES-BOOK`, `SRC-PHOS-OXY-COSGROVE-2011`
- `SRC-PHOS-OXY-EDITIO-PRINCEPS-1922`, `SRC-PHOS-OXY-EUCHOLOGION-PARALLEL`, `SRC-PHOS-OXY-MIHALYKO-2019`, `SRC-PHOS-OXY-POHLMANN-WEST-2001`, `SRC-PHOS-OXY-TEXT`
- `SRC-PHOS-OXY-TRANSCRIPTION-BRANNAN`, `SRC-PHOS-OXY-WIKIVERSITY-1000-SONGS`, `SRC-PHOS-POXY`, `SRC-PHOS-RUSKLINE-BALMONT`, `SRC-PHOS-SDAMP`
- `SRC-PHOS-SERIES-JUSTIN-DATE-ECW`, `SRC-PHOS-SERIES-PLINY-DATE-WHE`, `SRC-PHOS-SERIES-TERTULLIAN-APOL-II6`, `SRC-PHOS-SHOEMAKER-DORMITION-APOCRYPHA`, `SRC-PHOS-SHOEMAKER-LECTURE-PDF`
- `SRC-PHOS-SUBTUUM`, `SRC-PHOS-SUBTUUM-RYL-PLATE`, `SRC-PHOS-SUBTUUM-SHOEMAKER-2018`, `SRC-PHOS-SUBTUUM-TEXT`, `SRC-PHOS-SUBTUUM-TOWAREK-2021`
- `SRC-PHOS-TEDEUM`, `SRC-PHOS-TEDEUM-NCE`, `SRC-PHOS-TEDEUM-TEXT`, `SRC-PHOS-VE-AM1861`, `SRC-PHOS-VE-ANTIPHONS-BNF17436`
- `SRC-PHOS-VE-BAPTIST-VOLGA-ZEN`, `SRC-PHOS-VE-BERRY-1966`, `SRC-PHOS-VE-BNF10581`, `SRC-PHOS-VE-BURGERT-1921`, `SRC-PHOS-VE-CAECILIA-1874-MDZ`
- `SRC-PHOS-VE-CHRISTIAN-PURE-2026`, `SRC-PHOS-VE-CHRISTOFFERSEN-2015`, `SRC-PHOS-VE-COFFIN-1916`, `SRC-PHOS-VE-COFFIN-1916-SCAN`, `SRC-PHOS-VE-DANIEL-1841-PROLEGOMENA`
- `SRC-PHOS-VE-DANIEL-1844`, `SRC-PHOS-VE-DANIEL-1844-APPENDIX`, `SRC-PHOS-VE-DANIEL-1844-SCAN`, `SRC-PHOS-VE-DANIEL-1856-INDEX`, `SRC-PHOS-VE-DEUTSCHE-BIOGRAPHIE`
- `SRC-PHOS-VE-DEWIKI-HERINGSDORF`, `SRC-PHOS-VE-DIAMM-10581`, `SRC-PHOS-VE-FENNER-2014`, `SRC-PHOS-VE-HAMACHER-1960`, `SRC-PHOS-VE-HN-SCAN`
- `SRC-PHOS-VE-HYMNAL-NOTED-P2`, `SRC-PHOS-VE-HYMNEN-1868`, `SRC-PHOS-VE-HYMNS-AND-CAROLS`, `SRC-PHOS-VE-HYMNSOCIETY-T34`, `SRC-PHOS-VE-HYMNSTUDIES-2021`
- `SRC-PHOS-VE-KNOX-1939`, `SRC-PHOS-VE-MDZ-1693-OCR`, `SRC-PHOS-VE-MOHR`, `SRC-PHOS-VE-MOHR-1878-MDZ`, `SRC-PHOS-VE-MUSIC-CHURCH-HYMNARY-1901`
- `SRC-PHOS-VE-NEALE-1851`, `SRC-PHOS-VE-NOVELLO-EWER-1867`, `SRC-PHOS-VE-OLDROMAN-2026`, `SRC-PHOS-VE-PSALTERIOLUM`, `SRC-PHOS-VE-PSALTERIOLUM-1715-GB`
- `SRC-PHOS-VE-RAINBOW-1959`, `SRC-PHOS-VE-SIRENES-1715-VD18`, `SRC-PHOS-VE-TRIPLEX-1693`, `SRC-PHOS-VE-TRIPLEX-1693-SCAN`, `SRC-PHOS-VE-WESTMINSTER-1939-BIB`
- `SRC-PHOS-VE-WIKIPEDIA-OCE`, `SRC-PHOS-VRG-AUG372`, `SRC-PHOS-VRG-B3`, `SRC-PHOS-VRG-BNF12044`, `SRC-PHOS-VRG-BNF15181`
- `SRC-PHOS-VRG-CELEST430`, `SRC-PHOS-VRG-EINS121`, `SRC-PHOS-VRG-VATREG11`, `SRC-PSALMENGEZ-1938-75`, `SRC-R-GEERDS-1976`
- `SRC-R-OVER-YSSEL-1630-WORK`, `SRC-R-REVIUS-AUTHOR`, `SRC-RUTGERS-1806-68`, `SRC-RUTGERS-BIO`, `SRC-STAPEL-1681-LUSTHOF`

**Другие источники с ограничением прав (18)**

- `SRC-CONF-1689-LBCF`, `SRC-CRIT-RPO-WESLEY-1739`, `SRC-CRIT-STILLENACHT-GESELLSCHAFT`, `SRC-CRIT-STILLENACHT-TEXTMUSIK`, `SRC-HYMH004-STILLENACHT-TEXTMUSIK`
- `SRC-PHOS-CLEM-EB1911`, `SRC-PHOS-CLEM-MCCLINTOCK`, `SRC-PHOS-CLEM-TEXT`, `SRC-PHOS-EPIPHANIUS-COLLYRIDIANS-LOCATORS`, `SRC-PHOS-PRAVENC`
- `SRC-PHOS-SHOEMAKER-LECTURE-2017`, `SRC-PHOS-VE-BAPTIST-VOLGA-2018`, `SRC-PHOS-VE-BNF10581-NOTICE`, `SRC-PHOS-VE-GREEN-1885`, `SRC-PHOS-VE-HOLYCHORDS-25380`
- `SRC-PHOS-VE-HOLYCHORDS-31471`, `SRC-PHOS-VE-HYMNOLOGY-ARCHIVE`, `SRC-PHOS-VE-MOHR-1878-SCAN`

**Тезисы (86)**

- `CLM-AFR-L276-CHAIN`, `CLM-BACKLOG-SOURCE-INVENTORY`, `CLM-CAND-006-CRUYCE`, `CLM-CRIT-004-ADESTE-LATIN-STRATA`, `CLM-CRIT-004-REFRAIN-TENSE-CHAIN`
- `CLM-CRIT-004-RU-TEXT-ATTRIBUTION`, `CLM-CRIT-004-SILENT-1854-DOCUMENT-LOST`, `CLM-CRIT-004-SILENT-1854-NOT-COMMISSION`, `CLM-CRIT-004-SILENT-AUTHENTISCHE-VERANLASSUNG`, `CLM-CRIT-004-SILENT-AUTOGRAPH-DATES`
- `CLM-CRIT-004-SILENT-AUTOGRAPH-VII-DATING`, `CLM-CRIT-004-SILENT-HOCHHEILIG`, `CLM-CRIT-004-SILENT-URSCHRIFT-CHOIR`, `CLM-DELPHER-PAGE-OCR`, `CLM-DORDRECHT-ARTICLE-69`
- `CLM-DUTCH-001-ADDRESSES`, `CLM-DUTCH-001-ARCHAIC-LEXIS`, `CLM-DUTCH-001-DATE`, `CLM-DUTCH-001-TITLE-TUNE`, `CLM-DUTCH-001-TRANSLATION-DECISIONS`
- `CLM-DUTCH-002-EXPRESSIONS`, `CLM-DUTCH-002-RUTGERS`, `CLM-DUTCH-002-STANZAS-14-7-5`, `CLM-DUTCH-003-SONNET-DRAMATURGY`, `CLM-DUTCH-004-DATE`
- `CLM-DUTCH-004-PRENDETE-TWO-KEYS`, `CLM-DUTCH-004-PS131`, `CLM-DUTCH-004-RIGHTS`, `CLM-DUTCH-004-TEXT`, `CLM-DUTCH-004-TUNE`
- `CLM-DUTCH-005-ADAPTATION`, `CLM-DUTCH-005-MELODY-REGISTER`, `CLM-DUTCH-005-STRUCTURE-SPINE`, `CLM-DUTCH-005-TEXT`, `CLM-DUTCH-005-TUNE`
- `CLM-DUTCH-005-TUNE-EXCLUDED`, `CLM-DUTCH-005-VARIANTS`, `CLM-HB-1938-205-CREDITS`, `CLM-HEERLIJCKHEYD-IDENTITY`, `CLM-HEERLIJCKHEYD-RECEPTION`
- `CLM-HERT-EMENDATION-SCOPE`, `CLM-HERT-I-DATE-1673`, `CLM-HERT-I-VS-II`, `CLM-HERT-II-DATE-1674`, `CLM-HERT-II-DATE-1727-WITNESS`
- `CLM-HERT-II-SEQUEL`, `CLM-L-1676-IMPRINT`, `CLM-L-UTRECHT-1653`, `CLM-MUS-ADESTE-AUTHORSHIP`, `CLM-MUS-ADESTE-LATER`
- `CLM-MUS-ADESTE-PUBLICATION`, `CLM-MUS-ANGELS-HEARD`, `CLM-MUS-ANGELS-HEARD-AUTHORSHIP`, `CLM-MUS-ANGELS-REALMS`, `CLM-MUS-ANGELS-REALMS-TEXT`
- `CLM-MUS-DNAH-1387`, `CLM-MUS-GLORIA-16-NOTES`, `CLM-MUS-GLORIA-ARRANGEMENTS`, `CLM-MUS-HARK-CUMMINGS-DATE`, `CLM-MUS-HARK-LATER`
- `CLM-MUS-HARK-SEQUENCE`, `CLM-MUS-HARK-TEXT`, `CLM-MUS-JOY-HANDEL`, `CLM-MUS-JOY-MASON`, `CLM-MUS-JOY-MASON-ARCHIVE`
- `CLM-MUS-JOY-TEXT`, `CLM-MUS-JOY-TRANSMISSION`, `CLM-MUS-JOY-WATTS-OCR`, `CLM-MUS-OLITTLE-CHURCH-PORCH-OCR`, `CLM-MUS-OLITTLE-FACSIMILES`
- `CLM-MUS-OLITTLE-LATER`, `CLM-MUS-OLITTLE-TEXT`, `CLM-MUS-OLITTLE-TUNES`, `CLM-MUS-STILLE-AUTOGRAPHS`, `CLM-MUS-STILLE-COLLATION`
- `CLM-MUS-STILLE-DATES`, `CLM-NL-LIEDERENBANK-OFFLINE`, `CLM-PHOS-RU-TRADITION`, `CLM-PHOS-VE-COFFIN-SCOPE`, `CLM-PHOS-VE-DANIEL-INDEX-336`
- `CLM-PHOS-VE-DANIEL-LOCATOR-CONTESTED`, `CLM-PHOS-VE-MOHR-ADDITIONS`, `CLM-PHOS-VE-MOHR-REFRAIN-CONFLICT`, `CLM-REES-MEDITATIEN-1674`, `CLM-REVIUS-1630`
- `CLM-UTRECHT-1615-FACSIMILE`

## Порядок закрытия

1. HOLD снимается только после того, как сделано дело: источник прочитан, локатор сверен, права выяснены. Формулировки «проверено» без этого не пишутся.
2. При снятии HOLD правится и реестр, и зеркала; затем этот файл пересобирается.
3. Если дыру закрыть нельзя (архив недоступен), она остаётся в списке и прямо оговаривается в тексте рубрики.

