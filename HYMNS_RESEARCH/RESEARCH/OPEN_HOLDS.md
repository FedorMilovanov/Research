# OPEN_HOLDS — открытые HOLD-ы реестров SUNO_HYMNS

Файл собран скриптом `scripts/render_hold_ledger.py` из `data/source-registry-v1.json` и `data/claim-ledger-v1.json`; сборка от 2026-12-28. **Вручную не править** — при изменении реестров пересобрать: `python3 scripts/render_hold_ledger.py`.

Смысл сводки: HOLD — это обещание, которое ещё не исполнено. Список ниже — перечень того, что в текстах рубрики **нельзя** выдавать за проверенное.

## Что означает каждый вид

- `ARCHIVE_HOLD` — источник существует, но содержание недоступно: пейволл, закрытый архив, недоступная книга, файл, который не удалось открыть.
- `LOCATOR_HOLD` — цитата есть, а точного локатора нет или он не сверен с печатным изданием: нет страницы, столбца, номера строки.
- `EVIDENCE_HOLD` — свидетельству не хватает силы: источник не приобретён, содержание известно по вторичному пересказу, утверждение держится на одном косвенном свидетельстве.
- `RIGHTS_HOLD` — права на воспроизведение не выяснены: цитировать минимально необходимым объёмом, целиком текст не перепечатывать.

## Сводка

| Вид | У источников | У тезисов |
|---|---|---|
| `ARCHIVE_HOLD` | 63 | 82 |
| `LOCATOR_HOLD` | 78 | 64 |
| `EVIDENCE_HOLD` | 27 | 49 |
| `RIGHTS_HOLD` | 233 | 86 |

`RIGHTS_HOLD` стоит почти на всём: это общая оговорка о правах, а не конкретная дыра. Отдельного внимания требуют три остальных вида.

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
- `SRC-PHOS-VE-BURGERT-1921` — Edward Burgert, The Dependence of Part I of Cynewulf's Christ upon the Antiphonary (Washington, D.C.: Catholic University of America, 1921), с. 51, 62–63  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-CAECILIA-1874-MDZ` — MDZ / BSB `bsb11179857` — *Cäcilia. Organ für katholische Kirchenmusik*, 13.1874 (Trier: Grach), 122 скана  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-COFFIN-1916` — Henry Sloane Coffin, Ambrose White Vernon (eds.), Hymns of the Kingdom of God, revised (New York: A. S. Barnes Company, 1916), № 37  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-DANIEL-1844` — Hermann Adalbert Daniel, Thesaurus Hymnologicus, t. II (Leipzig, 1844), с. 336  
  доступ: `PARTIAL_OBJECT`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-DANIEL-1844-SCAN` — Hermann Adalbert Daniel, Thesaurus hymnologicus, t. II (Leipzig: J. T. Loeschke, 1844) — скан Internet Archive `thesaurushymnol02danigoog` (New York Public Library, Google)  
  доступ: `PARTIAL_OBJECT`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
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
- `SRC-PHOS-VE-PSALTERIOLUM` — Psalteriolum Cantionum Catholicarum (Кёльн: 1-е изд. 1633 — утрачено; 7-е изд. 1710, с. 269; переиздания до 1868)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM-1715-GB` — Запись Google Books об издании Psalteriolum Cantionum Catholicarum (Fromart, 1715), 324 с. — без просмотра текста  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-RAINBOW-1959` — Bernarr Rainbow, «Thomas Helmore—II. The mystery of Veni Emmanuel», The Musical Times 100/1401 (ноябрь 1959), 621–622  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-SIRENES-1715-VD18` — Sirenes, sive Hymnodia Sacra (Mainz: Mayerus, 1715), 142 с. — VD18 digital, Staatsbibliothek zu Berlin, Public Domain; приложение к Triplex Horologium  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693` — Triplex Horologium Juventutis Studiosae (Вестфалия, 1693) — сборник, где метрический текст стоит раньше 1710 г.  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693-SCAN` — Triplex Horologium Iuventutis studiosae (Westphalia: Deierlein, 1693) — скан Google Books `bJI8AAAAcAAJ`, экземпляр Баварской государственной библиотеки, 409 с., оцифровано 9 июля 2009  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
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
- `CLM-PHOS-VE-1710-FIVE-STANZAS` — Форма 1710 г.: пять строф, без Sapientia и Rex gentium  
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
- `SRC-HYMH004-STONYHURST-CATALOGUE-2024` — Joseph Reed (College Archives Manager), A Descriptive Catalogue of the Early Modern MSS (c.1550-1799), Stonyhurst College, 2024 — section C VII, p. 158  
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
- `SRC-PHOS-VE-DANIEL-1844` — Hermann Adalbert Daniel, Thesaurus Hymnologicus, t. II (Leipzig, 1844), с. 336  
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
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693-SCAN` — Triplex Horologium Iuventutis studiosae (Westphalia: Deierlein, 1693) — скан Google Books `bJI8AAAAcAAJ`, экземпляр Баварской государственной библиотеки, 409 с., оцифровано 9 июля 2009  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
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
- `CLM-HYMH004-AF-02` — Adeste fideles: what "Cantus Diversi 1751" is  
  статус: `SUPPORTED_WITH_SCOPE_LIMITS`
- `CLM-HYMH004-HK-03` — Hark! The Herald Angels Sing: pagination of the 1753 first issue  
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
- `SRC-PHOS-VE-PSALTERIOLUM` — Psalteriolum Cantionum Catholicarum (Кёльн: 1-е изд. 1633 — утрачено; 7-е изд. 1710, с. 269; переиздания до 1868)  
  доступ: `CATALOG_ONLY`, локатор: `EXACT_LOCATOR_VERIFIED`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-PSALTERIOLUM-1715-GB` — Запись Google Books об издании Psalteriolum Cantionum Catholicarum (Fromart, 1715), 324 с. — без просмотра текста  
  доступ: `CATALOG_ONLY`, локатор: `LOCATOR_MISSING`, права: `RIGHTS_UNKNOWN`
- `SRC-PHOS-VE-TRIPLEX-1693` — Triplex Horologium Juventutis Studiosae (Вестфалия, 1693) — сборник, где метрический текст стоит раньше 1710 г.  
  доступ: `CATALOG_ONLY`, локатор: `COARSE_LOCATOR_ONLY`, права: `RIGHTS_UNKNOWN`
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
- `CLM-PHOS-VE-1710-FIVE-STANZAS` — Форма 1710 г.: пять строф, без Sapientia и Rex gentium  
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

## `RIGHTS_HOLD`: где права требуют отдельного решения

Источники, у которых права помечены как требующие разрешения или не выясненные и при этом текст не прочитан полностью:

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

## Порядок закрытия

1. HOLD снимается только после того, как сделано дело: источник прочитан, локатор сверен, права выяснены. Формулировки «проверено» без этого не пишутся.
2. При снятии HOLD правится и реестр, и зеркала; затем этот файл пересобирается.
3. Если дыру закрыть нельзя (архив недоступен), она остаётся в списке и прямо оговаривается в тексте рубрики.

