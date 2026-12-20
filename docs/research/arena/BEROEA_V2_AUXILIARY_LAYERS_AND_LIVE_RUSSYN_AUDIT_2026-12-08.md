# BEROEA — Этап 7: аудит вспомогательных слоёв `data/genealogy/v2/`, live `public-domain-russyn.json` и сверка `v2/publishable/relations.json`

- **Статус документа:** `REFERENCE` · `PUBLICATION_HOLD` (`researchPresenceIsNotPublication: true`; политика `RESEARCH-EVIDENCE-POLICY-V2-2026-08-02`)
- **Дата и позывной:** `2026-12-08` · `BEROEA` (`arena/0f559fe6-research`, Draft PR `#667`)
- **Закреплённый срез исходного репозитория (read-only):** `FedorMilovanov/gb-is-my-strength@a8820c6b2021` (upstream без изменений с Этапа 6; см. также `Research@a6a6d2fb0555`, `AuditRepo@b9377339861e` `#683`)
- **Границы мандата и разграничение слоёв:**
  - **Без дублирования и конкурирующих веток:** `Block 1` (`16/106`, Stage 4 `9404d78c`) остаётся финальным handoff по pending-связям; новых promotion-рекомендаций и новых батчей нет. Не дублирует scope `G05`, `G06`, `BASALISK` (`gb#2495@0d66102d25`), `SIFT` (`#2459`), `STADION` (`#659`).
  - **Критическое разграничение LIVE vs DRAFT (статическая проверка `grep`/AST, не live-рендер браузера):**
    1. **`LIVE` (импортируется в `src/`):** `data/bible/public-domain-russyn.json` (`src/components/reader-platform/ScriptureDataProjection.astro:3`) и сертифицированная проекция `data/genealogy/v2/publishable/relations.json` + `src/components/genealogy/{publishableAdapter.mjs,DetailPanel.tsx}` (`HO-S7-01`, `HO-S7-02`).
    2. **`DRAFT` (не импортируется в live `src/`):** `data/genealogy/v2/name-etymology.json` (`phase1-curated`), `data/genealogy/v2/table-of-nations.json` (`phase2-verified`), `data/genealogy/v2/groups.json` (`phase1-draft`), `v2/research/{etymology,nations}/*.json` и `v2/persons.json` (`HO-S7-03..HO-S7-10`).
- **Сводка:** `10` верифицированных дефектов/находок (**`HO-S7-01..HO-S7-10`**), `1` самоисправление (erratum к Этапу 6 `L103`), **`INV-10`** (`4` детерминированных инварианта), **`14` строк** реестра источников **`S7-01..S7-14`** (совокупно в `#667`: `115 + 14 = 129` строк `policy-v2`).

---

## §0. Инвентарь проверенных файлов и сводная таблица `HO-S7-01..HO-S7-10`

| Файл (`gb-is-my-strength@a8820c6b2021`) | Git blob SHA | Размер | Статус подключения |
|---|---|---:|---|
| `data/bible/public-domain-russyn.json` | `bab05142471395b62d60f92a000c5035a2985fae` | 6 362 270 B | **LIVE** (`ScriptureDataProjection.astro:3`) |
| `scripts/build-public-synodal-corpus.py` | `b8dcd952375dd1d63b5203b55ac5614fcdb95292` | 111 L | генератор `public-domain-russyn.json` |
| `src/components/reader-platform/ScriptureDataProjection.astro` | `1c13d98a0801fdb9397c9755af002e5140907493` | live Astro | **LIVE** потребитель `RUSSYN` |
| `data/genealogy/v2/publishable/relations.json` | `a7a9ba0b9790b679508275c541bc1c95c7fb0fb9` | 112 360 B | **LIVE** (`181` связь) |
| `src/components/genealogy/publishableAdapter.mjs` | `8c526e86892d7b946b3480aecca01f2d4b75ca9c` | runtime JS | **LIVE** адаптер `/rodosloviye/` |
| `src/components/genealogy/DetailPanel.tsx` | `c3ed537245d348c4f04b93adbe4145cf9129ef97` | 286 L | **LIVE** UI карточки персоны |
| `data/genealogy/v2/name-etymology.json` | `a0737344f9894c0e1b7dfb969efed7f3ecfcec48` | 198 828 B | `phase1-curated` (вне `src/`; `256` записей) |
| `scripts/genealogy-build/apply-etymology-research.mjs` | `fdeecd4fe76de4bf3849711569d9e6181cc168dd` | 92 L | слияние `v2/research/etymology/*.json` (`18` ф., `213` зап.) |
| `data/genealogy/v2/table-of-nations.json` | `6d6ff89fb4770f78134ab6ccbb2b5086a1bee91e` | 87 361 B | `phase2-verified` (вне `src/`; `74` узла; `3` батча `nations/*.json`) |
| `data/genealogy/v2/groups.json` | `4c03c44e2ed98632874ef01190cfb542c91bbd93` | 73 940 B | `phase1-draft` (вне `src/`; `14` кластеров, `76` народов) |
| `data/genealogy/gospel-sequences.json` | `26efe0cd4213a5263d7baf5c494b957012c0077c` | 24 619 B | v1 (`entries`, `42`/`76`) |
| `data/genealogy/v2/gospel-sequences.json` | `8062db2bdcb9a8c14b0934779df8f97e1ba44f43` | 31 575 B | v2 (`occurrences`, `42`/`76`) |
| `data/genealogy/v2/publishable/gospel-sequences.json` | `1127b006679f8f769fef1dcc1f743ed758a52b55` | 36 750 B | publishable (`occurrences`, `42`/`76`, `0` diff с v2) |

| ID | Слой / происхождение | Слой runtime | Приоритет | Объект | Суть дефекта / находки |
|---|---|---|---|---|---|
| **HO-S7-01** | `UPSTREAM_EBIBLE_RUSSYN` | **LIVE** | `P1` | `data/bible/public-domain-russyn.json` | **`0` квадратных скобок `[`/`]` в 31 169 стихах** (унаследовано 1:1 от `eBible.org RUSSYN 2022-11-25`, не от `build-public-synodal-corpus.py`): склеенные двойные имена (`GEN 4:18` *«Ирад Гаидад»*, *«Мехиаеля Малелеила»*; `GEN 11:13` *«Арфаксад Каинан»*), немаркированные LXX-вставки (`GEN 10:2,22,24; 11:12; 1CH 1:5,18,24; EXO 6:20; 12:40`), арифметический конфликт `GEN 46:27` (`две` vs `семьдесят пять`) и 3 опечатки (`HEB 11:11` *«получила сила»*, `HEB 11:32` *«времени. чтобы»*, `1CH 8:33` *«Иоанафана»*). |
| **HO-S7-02** | `LOCAL_RUNTIME` | **LIVE** | `P1` | `publishable/relations.json`, `publishableAdapter.mjs`, `DetailPanel.tsx` | Статическое подтверждение `gb#2479#7505987983` (read-only, без конкурирующей ветки): `rahab--jos-2-1 ↔ salmon--rut-4-20` — **единственная** `pending`-пара из `10` `spouse`; `105` `pending` `parent` + `1` `pending` `spouse` материализуются без проверки `evidence.refsStatus` (`L160`, `L180–185`), а `DetailPanel.tsx:70–76` не показывает бейдж статуса. |
| **HO-S7-03** | `UPSTREAM_TIPNR` | `DRAFT` (`v2`) | `P1` | `TIPNR L5486, L5494` → `v2/persons.json` | Обе персоны `Dedan` (`Dedan@Gen.10.7` `H1719B` и `Dedan@Gen.25.3` `H1719C`) имеют **неверный иврит `רֹדָן` (`Rodan`)** вместо `דְּדָן` (`WLC` `Gen 10:7; 25:3; 1Chr 1:9,32`), тогда как топоним `Dedan@Isa.21.13` (`L28429`, `H1719A`) сохранил верное `דְּדָן`. Скопировано в `v2/persons.json`. |
| **HO-S7-04** | `UPSTREAM_TIPNR` | `DRAFT` (`v2`) | `P1` | `TIPNR L5469` → `v2/persons.json` | `Deborah@Gen.35.8=H1683G` (кормилица Ревекки, `WLC` `מֵינֶקֶת רִבְקָה`) названа **`Prophetess living at the time of the Patriarchs`** — смешение с пророчицей `Deborah@Jdg.4.4`. |
| **HO-S7-05** | `UPSTREAM_TIPNR` | `DRAFT` (`v2`) | `P2` | `TIPNR L15205` → `v2/persons.json` | `Luke@2Co.13.13-Phm=G3065` привязан к `2Co.13.13` (*«first mentioned at 2Co.13.14»*) по поздней византийской/KJV-подписке (в `SBLGNT 2Cor 13:13` Луки нет); в `v2/persons.json` также падеж/англицизмы `'Луке'`, `'Силас'`, `'Титус'`. |
| **HO-S7-06** | `LOCAL_PIPELINE` + `CURATED` | `DRAFT` (`v2`) | `P0` | `v2/name-etymology.json`, `apply-etymology-research.mjs` | **20 доказанных ошибочных привязок к чужому омониму** (из `256` записей), включая **3 логических дубля** (`[69]↔[250]`, `[80]↔[103]`, `[112]↔[3]`). Первопричина: `apply-etymology-research.mjs:61` (`!enToKey.has(p.en)` берёт первый омоним по каноническому порядку) + ошибочный ручной override `L44` (`'Mary Magdalene': 'Mary@Mat.27.56'` `G3137K` вместо `Mary_Magdalene@Mat.27.56` `G3137I`). |
| **HO-S7-07** | `LOCAL_PIPELINE` + `CURATED` | `DRAFT` (`v2`) | `P1` | `v2/name-etymology.json`, `apply-etymology-research.mjs` | Структурная фрагментация (`256` записей / `242` уник. ненулевых ключа): `11` точных дублей `key` (`22` строки), `2` дубля со сломанным ключом (`[9] Eber@Gen.10.24`, `[104] Uzziah@2Ki.15.13` — зашито в `L29`), `3` синтетических не-персоны (`Edom/Bozrah/Molech`), `3` записи без `key` (`[33..35]`), `13` греч./лат. строк в поле `heb`, `[206]` сливает `2` персон (`Акила и Прискилла`), `8` схем ключей, `elements: []` зашито в `L81` (заполнено лишь `17/256` = `6.6%`), устаревшее `_meta` (`70+34=104`). |
| **HO-S7-08** | `LOCAL_CURATED` | `DRAFT` (`v2`) | `P2` | `v2/name-etymology.json` `[16]` vs `[63]` | Внутреннее филологическое противоречие: `[16] Judah@Gen.29.35` утверждает *«ТЕОФОРНОЕ — содержит Йехо-/Яхве»* (вопреки BDB `H3063`: форма *hophal* от `ידה`, «сомнительно»), прямо противореча `[63] Jochebed@Exo.6.20` (*«первое имя с именем Бога в Библии»*). |
| **HO-S7-09** | `LOCAL_CURATED` | `DRAFT` (`v2`) | `P1` | `v2/table-of-nations.json` (дополнение к `HO-V2-13`) | Новые дефекты сверх `HO-V2-13`: ложные `_meta.cainanNote` (якобы Каинана нет в Синодальном ВЗ) и `_meta.verification` (якобы тройное совпадение `70` с Синодальным); `2` битых `tipnrKey` (`Arphaxad@Gen.10.22`, `Eber@Gen.10.24`), `66/74` без `tipnrKey`, `71/74` без `heb`; рассинхрон `identSource` (`disputed:true` на `7` и `(?)` на `3` vs `17` `disputed` + `18` `obscure` + `Answers in Genesis` в научном консенсусе); `anamim` смешивает аккад. клинопись с египтологической транскрипцией `ʿ-nꜣmi` (`LOCATOR_HOLD`); `riphath`/`dodanim` без пометки «МТ» расходятся с live `RUSSYN` (`1CH 1:6–7`); опечатка `dedan-c` `«историчн о»`. |
| **HO-S7-10** | `LOCAL_PIPELINE` | `DRAFT` (`v2`) | `P2` | `v2/groups.json`, `gospel-sequences.json` (3 копии) | `disciples-apostles` (`14`, regex `apostle\|disciple`) ошибочно включает **`james--luk-6-16`** (*«Father of an apostle»* — отец Иуды!) и пропускает **`matthias--act-1-23`** (`Деян 1:26`) и `barnabas--act-4-36` (`Деян 14:14`); `nations-of-noah` (`63` = `52` `Gen.10` + `11` `Gen.11`) смешивает Таблицу народов с патриархами `Быт 11` (включая Авраама) и теряет `18` `Group` из `Быт 10`; `51/76` народов без `progenitorId`. Позитивная проверка: `v2` и `publishable` `gospel-sequences.json` содержат **`0` смысловых расхождений**. |

---

## §1. LIVE-слой продакшена (`HO-S7-01`, `HO-S7-02`)

### 1.1. `HO-S7-01` (`P1`, `UPSTREAM_EBIBLE_RUSSYN`, LIVE): утрата квадратных скобок и склейка вариантов в `data/bible/public-domain-russyn.json`

**Подключение в production (статический `grep` по `src/` и `scripts/`):** файл `data/bible/public-domain-russyn.json` (`66` книг, `31 169` стихов, `_meta.publicationState = "PUBLICATION_APPROVED"`, `zipSHA256 = acd200046b4a4cb9bca8ca375544bc9d58ae10dc64f1862a2b7b73e225931a77`) импортируется **напрямую в live-компонент** `src/components/reader-platform/ScriptureDataProjection.astro:3` (используется для всплывающих библейских подсказок/цитат), а также в 5 служебных скриптах (`build-public-synodal-corpus.py:108`, `build-scripture-occurrence-index.mjs:416,509`, `public-synodal-regression.mjs:7`, `scripture-occurrence-index-contract.mjs:251`, `scripture-tooltip-projection-browser-test.mjs:141`).

**Атрибуция первоисточника (upstream vs local):** проверка `scripts/build-public-synodal-corpus.py:22,52–74` (*S7-02*) показывает, что скрипт удаляет лишь мета-теги (`SKIP = {"f","x","note","fig","s","h",...}`) и соединяет текст дочерних элементов без вырезания `[`/`]`. Прямая выборка HTML-издания на `https://ebible.org/russyn/` (*S7-03*, релиз `2022-11-25`, Public Domain) подтвердила **посимвольное совпадение** всех дефектов на стороне upstream (`GEN04.htm`, `GEN10.htm`, `GEN11.htm`, `GEN46.htm`, `1CH01.htm`, `1CH08.htm`, `HEB11.htm`):

| Стих | Текст в live `public-domain-russyn.json` (= `ebible.org/russyn`) | Сравнение с МТ (`WLC`, *S7-04*) и Swete LXX (*S7-05*) | Тип дефекта |
|---|---|---|---|
| `GEN 4:18` | *«У Еноха родился **Ирад Гаидад**; Ирад родил **Мехиаеля Малелеила**; Мехиаель родил Мафусала...»* | МТ: `עִירָד` / `מְחוּיָאֵל`; LXX: `Γαιδάδ` / `Μαιήλ` | **Склейка двойных имён** (сняты `[...]` вокруг чтений LXX) |
| `GEN 11:13` | *«По рождении Салы **Арфаксад Каинан** жил четыреста три года и родил сынов и дочерей и умер.»* | МТ: `אַרְפַּכְשַׁד ... שָׁלֹשׁ שָׁנִים וְאַרְבַּע מֵאוֹת` (`403`); LXX: два субъекта (`Ἀρφαξάδ 430` + `Καινάν 330`) | **Неграмматичное двойное подлежащее** (слияние `Арфаксад [Каинан]`) |
| `GEN 11:12` | *«Арфаксад жил **тридцать пять** лет и родил **Каинана**. По рождении Каинана Арфаксад жил триста тридцать лет... Каинан жил сто тридцать лет, и родил Салу.»* | МТ: `35` лет → `שָׁלַח` (без Каинана); LXX: `135` лет → `Καινάν` | Немаркированная LXX-вставка, смешанная с числом МТ (`35`, `[135]` опущено) |
| `GEN 10:2, 22, 24` | `10:2`: *«...Иаван, **Елиса**, Фувал...»*; `10:22`: *«...Луд, Арам **и Каинан**»*; `10:24`: *«Арфаксад родил **Каинана, Каинан** родил Салу...»* | МТ: нет `Елисы` в `10:2`, нет `Каинана` в `10:22,24`; Swete LXX (`B`): `Ἔλισά` в `10:2`, `Καινάμ` в `10:24`, **нет** в `10:22` | Сняты `[...]`; противоречит `_meta.cainanNote` и `verification` в `table-of-nations.json` |
| `1CH 1:5, 18, 24` | `1:5`: *«...Иаван, **Елиса**...»*; `1:18`: *«Арфаксад родил **Каинана, Каинан же** родил Салу...»*; `1:24`: *«Арфаксад, **Каинан**, Сала»* | МТ: нет `Елисы` в `1:5`, нет `Каинана` в `1:18,24`; Swete LXX (`B`): `Ἐλεισά` в `1:5`, **нет** `Каинана` в `1:24` | Сняты `[...]` вокруг LXX/славянских вставок |
| `GEN 46:27` | *«Сынов Иосифа... **две** души. Всех душ дома Иаковлева... **семьдесят пять**.»* | МТ: `שְׁנָיִם` (`2`) и `שִׁבְעִים` (`70`); LXX: `ἐννέα` (`9`) и `ἑβδομήκοντα πέντε` (`75`) | **Арифметическое противоречие:** `[девять]` удалено, `[пять]` слито с `семьдесят` (`66 + 1 + 1 + 2 = 70 ≠ 75`) |
| `EXO 6:20; 12:40` | `6:20`: *«...и Мариам, сестру их»*; `12:40`: *«...и отцы их ... и в земле Ханаанской»* | В классическом Синодальном `1876` — LXX-дополнения в `[...]` | Сняты `[...]` |
| `1CH 1:6–7` | `1:6`: *«**Рифат**»*; `1:7`: *«**Доданим**»* | МТ: `דִּיפַת` (*Дифат*), `רוֹדָנִים` (*Роданим*); Swete LXX: `Ἐρειφάθ`, `Ῥόδιοι` | Штатное расхождение Синодального с МТ (важно для тултипов `table-of-nations.json`) |
| `HEB 11:11, 32`; `1CH 8:33` | `HEB 11:11`: *«получила **сила**»*; `HEB 11:32`: *«**времени. чтобы**»*; `1CH 8:33`: *«**Иоанафана**»* | Ср. `1CH 8:34` *«Ионафана»*; в `31 169` стихах `HEB 11:32` — **единственное** совпадение `[а-яё]\. [а-яё]` | Опечатки upstream `eBible RUSSYN` (проникли в live) |

**Глобальная метрика скобок:** во всех `31 169` стихах `public-domain-russyn.json` — **`0` символов `[` и `]`**; круглые скобки `(` сохранились лишь в **`18` стихах** (`GEN 2:13,14; 4:22; 26:33; EXO 3:14; 6:3; JDG 20:27; 2SA 8:7; 14:27; HAB 3:19; JHN 20:20; HEB 1:3; 11:7,11,31,32; 12:20; 13:20`).

**Рекомендация (без правки исходного репозитория):** задокументировать в `gb-is-my-strength` статус `eBible RUSSYN` как де-скобированной версии Синодального; для критичных мест (`GEN 4:18`, `GEN 11:12–13`, `GEN 46:27`, `HEB 11:11,32`, `1CH 8:33`) предусмотреть либо явный overlay/editorial-patch с трассировкой к печатному Синодальному изданию 1876 г., либо переключение источника после отдельной проверки прав (сохраняя запрет на импорт `RIGHTS_UNKNOWN` / Кассиана из `build-public-synodal-corpus.py:7`).

### 1.2. `HO-S7-02` (`P1`, `LOCAL_RUNTIME`, LIVE): статическая сверка `v2/publishable/relations.json` к `gb#2479#7505987983`

*(Строго read-only подтверждение и уточнение статистики для владельца ветки; конкурирующая ветка по `#2479` не открывается, `Block 1` не расширяется.)*

В `v2/publishable/relations.json` (`181` связь, blob `a7a9ba0b`, поля `refsStatus` и `directScripture` вложены в `relation.evidence`):

| `kind` | `authority` | `evidence.refsStatus` | `evidence.directScripture` | Кол-во |
|---|---|---|---:|---:|
| `legal-parent` | `explicit-qualified-textual-annotation` | `editorially-reviewed` | `true` | `1` |
| `parent` | `curated-v1-children-index` | `editorially-reviewed` | `true` | `12` |
| `parent` | `curated-v1-explicit-field` | `editorially-reviewed` | `true` | `52` |
| `parent` | `curated-v1-explicit-field` | `editorially-reviewed` | `false` | `1` (`heli--luk-3-23 → mary--mat-1-16`) |
| `parent` | `curated-v1-explicit-field` | **`relation-level-review-pending`** | `null` | **`105`** |
| `spouse` | `curated-v1-reciprocal-spouse` | `editorially-reviewed` | `true` | `9` |
| `spouse` | `curated-v1-reciprocal-spouse` | **`relation-level-review-pending`** | `null` | **`1`** (`rahab--jos-2-1 ↔ salmon--rut-4-20`, `refs: []`) |
| **Итого** | | **`75` reviewed / `106` pending** | | **`181`** |

- Подтверждается наблюдение `gb#2479#7505987983`: **`rahab--jos-2-1 ↔ salmon--rut-4-20`** — **единственная** неревьюированная супружеская связь из `10` (остальные `9` — `adam↔eve`, `abraham↔sarah`, `isaac↔rebekah`, `israel↔leah`, `israel↔rachel`, `amram↔jochebed`, `boaz↔ruth`, `bathsheba↔david`, `joseph↔mary` — имеют `editorially-reviewed`, `directScripture: true` и заполненные `refs`).
- В `publishableAdapter.mjs` (`8c526e86`, `PUBLISHABLE_RUNTIME_POLICY`, `L13–19`) ветки `materializedParentAuthorities` (`L160–162`, включая `105` `pending`) и `materializedSpouseAuthorities` (`L180–185`, включая `rahab↔salmon`, безусловный `pushUnique`) **не проверяют `evidence.refsStatus`**, в отличие от `reviewGatedParentAuthorities` (`L166–176`, требует `role === 'mother'`, `editorially-reviewed` и `directScripture === true`).
- В `DetailPanel.tsx:70–76` (`c3ed5372`) список `spouses` формируется напрямую из `person.spouse` (`label: 'Супруги'`) без inline-маркера `pending` (тогда как нижняя таблица связей `L249–255` вызывает `relationshipEvidenceLabel(relation)`).
- Единственная `editorially-reviewed` родительская связь с `directScripture: false` — `heli--luk-3-23 → mary--mat-1-16` (`provenanceClass: "editorial-qualified"`, `confidence: "disputed"`, корректно аннотирована как предпочитаемая гармонизация проекта).

---

## §2. Новые дефекты upstream `STEPBible TIPNR@b86d26cd` (`HO-S7-03..HO-S7-05`)

Все три дефекта обнаружены в сыром файле `TIPNR@b86d26cd` (blob `c4b14ec6`, *S7-06*, дополняют Этап 6 `HO-V2-01..06`) и напрямую унаследованы `v2/persons.json` (`phase1-draft`, вне live `src/`):

### 2.1. `HO-S7-03` (`P1`, `UPSTREAM_TIPNR`): неверный иврит `רֹדָן` (`Rodan`) у обеих персон `Dedan`
- `TIPNR L5485–5486`: `Dedan@Gen.10.7-1Ch=H1719B` → `– Named ... H1719B«H1719b=רֹדָן`.
- `TIPNR L5493–5494`: `Dedan@Gen.25.3-1Ch=H1719C` → `– Named ... H1719C«H1719c=רֹדָן`.
- Для сравнения, топоним `Dedan@Isa.21.13-Ezk=H1719A` (`L28428–28430`) сохранил правильный иврит `H1719A«H1719a=דְּדָן`, но в `L28430` помечен текстологический вариант `Rhodes =NIV` (ср. `Иез 27:15`, LXX `Ῥοδίων` ↔ `רֹדָן`), откуда путаница `ד/ר` ошибочно попала в `H1719b` и `H1719c`.
- **Первоисточник (`WLC`, `openscriptures/morphhb@db6c5c9b`, *S7-04*):** во всех 4 стихах стоит **`דְּדָן`**: `Gen 10:7` `וּדְדָֽן`, `1Chr 1:9` `וּדְדָֽן`, `Gen 25:3` `אֶת דְּדָ֑ן ... וּבְנֵי דְדָן`, `1Chr 1:32` `וּדְדָֽן` (в Swete LXX: `Δαδάν` в `Gen 10:7`, `Ἰουδαδάν` в `1Chr 1:9`, *S7-05*).
- **Последствие в `v2/persons.json`:** у обоих узлов `Dedan@Gen.10.7` и `Dedan@Gen.25.3` записано `names[0].original = "רֹדָן"` (при этом `v2/name-etymology.json[242]` независимо содержит правильное `heb: "דְּדָן"`).

### 2.2. `HO-S7-04` (`P1`, `UPSTREAM_TIPNR`): кормилица Ревекки `Deborah@Gen.35.8` названа «пророчицей»
- `TIPNR L5469`: `Deborah@Gen.35.8=H1683G` → `Prophetess living at the time of the Patriarchs`.
- **Первоисточник (`WLC Gen 35:8`, *S7-04*; Sefaria, *S7-07*):** `וַתָּמׇת דְּבֹרָה מֵינֶקֶת רִבְקָה` (*«И умерла Девора, кормилица Ревекки»*; Swete LXX *S7-05*: `Δεββωρὰ ἡ [τροφὸς] Ῥεβέκκας`). Никакого упоминания пророческого служения в тексте нет — очевидное смешение с `Deborah@Jdg.4.4` (`אִשָּׁה נְבִיאָה`).

### 2.3. `HO-S7-05` (`P2`, `UPSTREAM_TIPNR`): ключ `Luke@2Co.13.13-Phm` опирается на небиблейскую подписку
- `TIPNR L15205`: `Luke@2Co.13.13-Phm=G3065` указывает *"first mentioned at 2Co.13.14"*.
- **Первоисточник (`SBLGNT@1c804c41` `2Cor.txt`, blob `9fa2dfda`, *S7-08*):** `2Cor 13:13` — последний стих послания (`ἡ χάρις τοῦ κυρίου Ἰησοῦ Χριστοῦ ... μετὰ πάντων ὑμῶν`); имени `Λουκᾶς` в тексте нет. Ссылка происходит исключительно из поздней византийской/KJV-подписки (*«written from Philippi... by Titus and Lucas»*). Первые канонические упоминания Луки — `Кол 4:14`, `Флм 1:24`, `2Тим 4:11`.
- Попутный дефект `v2/persons.json` (`ru-extract.mjs`): Лука, Сила и Тит получили формы **`'Луке'`** (косвенный дат. падеж), **`'Силас'`** и **`'Титус'`** (англицизмы вместо синодальных *Лука*, *Сила*, *Тит*).

---

## §3. Аудит `v2/name-etymology.json` и `apply-etymology-research.mjs` (`HO-S7-06..HO-S7-08`)

Файл `data/genealogy/v2/name-etymology.json` (`198 828` B, `256` записей, blob `a0737344`, используется в 4 скриптах `genealogy-build/{apply-etymology-research,build-atlas,build-graph,build}.mjs`, вне live `src/`) пополняется из `18` батчей `v2/research/etymology/*.json` (`213` записей; **`0` имеют поле `key`**, **`0` имеют `elements`**).

### 3.1. `HO-S7-06` (`P0`, `LOCAL_PIPELINE` + `LOCAL_CURATED`): 20 ошибочных привязок к чужому омониму

**Первопричина в коде (`scripts/genealogy-build/apply-etymology-research.mjs`, blob `fdeecd4f`):**
1. **`L60–61` и `L70`:** `if (p.en && p.key && !enToKey.has(p.en)) enToKey.set(p.en, p.key);` — для любого имени, не перечисленного в `KEY_OVERRIDES`, скрипт **вслепую привязывает этимологическую карточку к первому омониму в `v2/persons.json` по каноническому порядку**.
2. **`L44`:** ручной override `'Mary Magdalene': 'Mary@Mat.27.56'` указывает на **`Mary@Mat.27.56=G3137K`** (`TIPNR L16119`, жена Алфея/Клеопы, мать Иакова и Иосии), тогда как Мария Магдалина в `TIPNR` имеет отдельный ключ **`Mary_Magdalene@Mat.27.56=G3137I`** (`TIPNR L16136`).

Все **20** целевых ключей ниже программно проверены (`assert good_k in persons.json`):

| # | Индекс | Зашитый `key` (ошибочный носитель в `TIPNR`) | `ru` в записи | Прямое свидетельство из поля `note` / контекста батча | Верный `key` в `v2/persons.json` | Дубль? |
|---:|---:|---|---|---|---|---|
| 1 | `[42]` | `Lamech@Gen.4.18` (каинит, сын Мафусаила) | `Ламех` | *«тот же корень — у Ламеха из рода Каина»* (речь о сифите, отце Ноя) | `Lamech@Gen.5.25` | — |
| 2 | `[69]` | `Zerah@Gen.36.13` (идумеянин, сын Рагуила) | `null` | Вставлен в блок сыновей Иуды `[66..69]` (`Er, Onan, Perez, Zerah`) | `Zerah@Gen.38.30` | **дубль `[250]`** |
| 3 | `[80]` | `Abijah@1Sa.8.2` (левит, сын Самуила) | `null` | *«в МТ Царств אֲבִיָּם Авиам ... 2Пар ... Мф 1:7»* (царь Иудеи) | `Abijah@1Ki.14.31` | **дубль `[103]`** |
| 4 | `[82]` | `Jehoshaphat@2Sa.8.16` (дееписатель Давида) | `Иосафат` | *«Благочестивый царь, судебная реформа (2Пар 19). Мф 1:8»* | `Jehoshaphat@1Ki.15.24` | — |
| 5 | `[85]` | `Jotham@Jdg.9.5` (сын Гедеона) | `Иоафам` | *«Мф 1:9: Ἰωάθαμ»* (царь Иудеи) | `Jotham@2Ki.15.5` | — |
| 6 | `[88]` | `Manasseh@Gen.41.51` (сын Иосифа) | `Манассия` | Отличает от `Быт 41:51`, описывает царя `2Пар 33`, `Мф 1:10` | `Manasseh@2Ki.20.21` | — |
| 7 | `[111]` | `Korah@Gen.36.5` (идумеянин, сын Исава) | `Корей` | Левит из рода Каафа, мятеж `Чис 16` | `Korah@Exo.6.21` | — |
| 8 | `[112]` | `Enoch@Gen.4.17` (сын Каина) | `Енох` | *«Ходил Енох пред Богом»* (`Быт 5:24`), предупреждает: *«ТЁЗКА: сын Каина»* | `Enoch@Gen.5.18` | **дубль `[3]`** |
| 9 | `[119]` | `Deborah@Gen.35.8` (кормилица Ревекки) | `Девора` | *«Пророчица и единственная женщина-судья (Суд 4:4); тёзка — кормилица Ревекки»* | `Deborah@Jdg.4.4` | — |
| 10 | `[126]` | `Hezron@Gen.46.9` (сын Рувима) | `Есром` | *«Сын Фареса, внук Иуды и Фамари (Быт 46:12)»* | `Hezron@Gen.46.12` | — |
| 11 | `[128]` | `Joel@1Sa.8.2` (левит, сын Самуила) | `Иоиль` | Батч `minor-prophets.json`, цитирует `Иоил 2:27` | `Joel@Jol.1.1` | — |
| 12 | `[130]` | `Obadiah@1Ki.18.3` (начальник дворца Ахава) | `Авдий` | Батч `minor-prophets.json` (`12` малых пророков), *«LXX Ἀβδιού → Авдий»* | `Obadiah@Oba.1.1` | — |
| 13 | `[132]` | `Micah@Jdg.17.1` (ефремлянин `Суд 17`) | `Михей` | Батч `minor-prophets.json`, отсылает к `Мих 7:18` | `Micah@Jer.26.18` | — |
| 14 | `[135]` | `Zephaniah@2Ki.25.18` (второй священник) | `Софония` | Батч `minor-prophets.json`, отсылает к `Соф 2:3` | `Zephaniah@Zep.1.1` | — |
| 15 | `[137]` | `Zechariah@2Ki.14.29` (царь Израиля) | `Захария` | Батч `minor-prophets.json`, *«Отец — Берехья»* | `Zechariah@Ezr.5.1` | — |
| 16 | `[140]` | `Nehemiah@Ezr.2.2` (возвращенец) | `Неемия` | *«Виночерпий»* (правитель Иудеи) | `Nehemiah@Neh.1.1` | — |
| 17 | `[141]` | `Mordecai@Ezr.2.2` (возвращенец) | `Мардохей` | Описывает героя книги Есфири (`Есф 2:5`) | `Mordecai@Est.2.5` | — |
| 18 | `[147]` | `Lazarus@Luk.16.20` (нищий из притчи) | `Лазарь` | Воскрешение *«четверодневного (Ин 11)»* | `Lazarus@Jhn.11.1` | — |
| 19 | `[155]` | `Jehu@1Ki.16.1` (пророк, сын Анании) | `Ииуй` | *«истребителя ваализма»*; сам `note` разводит пророка `3Цар 16:1` и царя `3Цар 19:16` | `Jehu@1Ki.19.16` | — |
| 20 | `[198]` | `Mary@Mat.27.56` (`G3137K`, жена Алфея) | `Мария Магдалина` | *«из Магдалы на Галилейском озере»*; ошибочный `KEY_OVERRIDES` (`L44`) | `Mary_Magdalene@Mat.27.56` | — |

*(Позитивный контроль: `[87] Hezekiah`, `[89] Josiah`, `[167] Joash@2Ki.13.9` [царь Израиля, `northern-kings.json`], `[177] Simon@Mat.10.4`, `[178] Judas@Mat.10.4`, `[179] Matthias`, `[180] Jonathan`, `[181] Michal`, `[238] Eliphaz@Gen.36.4`, `[239] Timna`, `[250] Zerah@Gen.38.30`, `[251] Ram@Rut.4.19` привязаны к правильным персонам.)*

### 3.2. `HO-S7-07` (`P1`, `LOCAL_PIPELINE` + `LOCAL_CURATED`): дубли, битые ключи и фрагментация схемы

1. **Итоговая арифметика ключей:** `256` записей = `3` без `key` + `253` с `key` (`242` уникальных ненулевых ключа + **`11` точных дублей**):
   - **`11` точных дублей `key` (`22` строки):** `Eve@Gen.3.20` `[1,99]`, `Ham@Gen.5.32` `[7,70]`, `Japheth@Gen.5.32` `[8,71]`, `Mary@Mat.1.16` `[30,98]`, `Nahor@Gen.11.22` `[46,77]`, `Peleg@Gen.10.25` `[10,74]`, `Reu@Gen.11.18` `[44,75]`, `Sarah@Gen.11.29` `[12,90]`, `Serug@Gen.11.20` `[45,76]`, `Shelah@Gen.10.24` `[43,72]`, `Terah@Gen.11.24` `[47,78]`. (`apply-etymology-research.mjs:62,65` строит `Set`/`Map` без дедупликации существующих дублей.)
   - **`5` ключей отсутствуют в `v2/persons.json`:** `2` битых ключа-дубля — **`[9] Eber@Gen.10.24`** (дубль `[73] Eber@Gen.10.21`) и **`[104] Uzziah@2Ki.15.13`** (дубль `[84] Uzziah@2Ki.14.21`, жёстко зашит в **`apply-etymology-research.mjs:29`**!) — плюс `3` синтетических не-персоны (`L51–53`): `[234] Edom@Gen.25.30`, `[241] Bozrah@Gen.36.33` (в `TIPNR` — `Place`), `[244] Molech@Lev.18.21` (божество). Итого с тремя омонимными дублями из `HO-S7-06` — **`16` логически дублированных персон**.
   - **`3` записи без поля `key`:** `[33] John` (`יוֹחָנָן`), `[34] Michael` (`מִיכָאֵל`), `[35] Gabriel` (`גַּבְרִיאֵל`) — используют `en` вместо `key`.
2. **Нетипизированное поле `heb` и слияние персон:** `13` записей (`[169,171,198..208]`) хранят греческие строки в поле `heb` (из них `5` — `[199,200,203,206,207]` — ещё и латиницу, напр. `Λουκᾶς / lat. Lucanus`); **`[206] Aquila@Act.18.2`** сливает **двух разных людей** (`Акила и Прискилла`, `heb: "Ἀκύλας / lat. Aquila; Πρίσκιλλα"`).
3. **Заглушка `elements: []` (`L81`):** скрипт принудительно записывает `elements: []` во все вливаемые записи (и в батчах `elements` также отсутствуют), поэтому словарь `components` задействован лишь в **`17 / 256` (`6.6%`)** записей. Всего в массиве сосуществуют **`8` разных наборов ключей** (`184, 39, 20, 4, 4, 2, 2, 1`).
4. **Устаревшее `_meta.status`:** описывает `«ядро 70 имён ... +34 имён (2026-07-14)»` (`= 104`), при фактических **`256`** записях.

### 3.3. `HO-S7-08` (`P2`, `LOCAL_CURATED`): внутреннее противоречие `[16] Judah` vs `[63] Jochebed`
- **`[16] Judah@Gen.29.35`** утверждает: *«ТЕОФОРНОЕ — содержит Йехо-/Яхве»*. Однако классическая лексикография (`BDB H3063`, *S7-09*) толкует `יְהוּדָה` в `Быт 29:35; 49:8` как форму *hophal* от корня `ידה` (*«восхваляемый»*, с пометкой *«but this dubious; relation to יְהֻד ... unexplained»*), а не как стандартное теофорное имя с элементом `יְהוֹ-`.
- В том же файле **`[63] Jochebed@Exo.6.20`** заявляет: *«первое имя с именем Бога в Библии»* — что **прямо противоречит** `[16]` (Иуда рождается задолго до Иохаведы, матери Моисея).

---

## §4. Аудит `v2/table-of-nations.json`, `v2/groups.json` и `gospel-sequences.json` (`HO-S7-09`, `HO-S7-10`)

### 4.1. `HO-S7-09` (`P1`, `LOCAL_CURATED`): новые дефекты `v2/table-of-nations.json` (`phase2-verified`, `74` узла)

*Ранее в Этапе 6 (`HO-V2-13`) уже зафиксированы и здесь **не дублируются**: перевёрнутый порядок слов `Быт 10:14` в `nameOverlaps[2]` (`casluhim-caphtor`), отнесение LXX-`Елисы` к Иавану вместо Иафета в `seventyNote` (ср. Swete LXX `Gen 10:2` / `1Chr 1:5`, *S7-05*), а также абсолютные пути в `apply-nations-research.mjs:6–7` (`HO-V2-14`). Позитивные проверки: `0/74` расхождений орфографии `ru` против `RUSSYN GEN 10`; узел `philistines` корректно подвешен к `casluhim` по МТ `Быт 10:14` (*S7-04*) с оговоркой об `Ам 9:7`; ссылки на Иосифа Флавия `A.J. 1.122–147` сверены напрямую (*S7-10*).*

Новые дефекты `table-of-nations.json` (`87 361` B, `3` корня + `71` узел = `14` Иафет + `30` Хам + `1` `philistines` + `26` Сим; `3` батча `research/nations/{japheth,ham,shem}.json` = `14+31+26`):

1. **Ложное `_meta.cainanNote`:** утверждает *«в масоретском Быт 10/11 **и Синодальном ВЗ его нет**»*. В действительности Каинан **есть** в Синодальном ВЗ (в скобках `[...]` в печатном издании 1876 г. и **даже без скобок** в собственном live `public-domain-russyn.json` репозитория: `GEN 10:22, 24; 11:12–13; 1CH 1:18, 24`).
2. **Ложное `_meta.verification`:** заявляет *«счёт 70 = 14 + 30 + 26 сверены **тройным совпадением** первоисточников: масоретский текст (Ленинградский кодекс), KJV **и русский Синодальный**»*. Синодальный текст `Быт 10` не даёт `70` (добавляет `Елису` в `10:2` и `Каинана` в `10:22, 24`).
3. **`2` битых `tipnrKey` и неполное покрытие:** `arphaxad` → `Arphaxad@Gen.10.22` (в `v2/persons.json` — **`Arpachshad@Gen.10.22`**), `eber` → `Eber@Gen.10.24` (в `v2/persons.json` — **`Eber@Gen.10.21`**). Из `74` узлов `tipnrKey` заполнен лишь у **`8`**, а `heb` — лишь у **`3`** (только корни `japheth/ham/shem`).
4. **Дрейф разметки спорности и неакадемический источник в `_meta.identSource`:** текст обещает *«Спорные помечены `disputed:true` и `«(?)»`»*. По факту `confidence: "disputed"` стоит у **`17`** узлов, `confidence: "obscure"` — у **`18`** (итого **`35`** спорных/неясных; плюс `19` `probable`, `17` `certain`, `3` `null`), тогда как legacy-флаг `disputed: true` есть только у **`7`** (`riphath, magog, tarshish, tiras, nimrod, arphaxad, ophir`), а `«(?)»` — у **`3`**. Кроме того, апологетический младоземельный сайт **`Answers in Genesis`** перечислен внутри *«консенсус консервативной библеистики»* рядом с `ISBE` и `Keil–Delitzsch`.
5. **`anamim.spravka` (смешение транскрипций, `LOCATOR_HOLD`):** пишет *«связи с **клинописным `ʿ-nꜣmi`**»*, соединяя аккадскую клинопись (у Саргона II в литературе фигурирует `Anami`) с **египтологическими** символами `ʿ` и `ꜣ` и не приводя номера первичной таблички. *(Аналогично в `put.spravka` формулировка «трёхъязычная надпись Дария I» приравнивает др.-перс. `Putāya` / вавил. `Puṭa` к егип. `ṯmḥw` — египетский столбец присутствует лишь в **четырёхъязычных** суэцких стелах / сузской статуе Дария I, а не в стандартной трёхъязычной клинописной `DNa`; без сверки первичного издания эпиграфики помечается `LOCATOR_HOLD`.)*
6. **`riphath` и `dodanim` (неочевидное расхождение с live `RUSSYN`):** оба узла ссылаются на `1 Пар 1:6` (*«Дифат»*) и `1 Пар 1:7` (*«Роданим»*) без уточнения «в МТ». В собственном live `public-domain-russyn.json` там стоит *«Рифат»* и *«Доданим»* (см. §1.1), что вызовет видимое противоречие в UI-тултипе.
7. **Опечатка в `dedan-c.spravka`:** лишний пробел **`«историчн о»`**.

### 4.2. `HO-S7-10` (`P2`, `LOCAL_PIPELINE`): `v2/groups.json` и сверка 3 копий `gospel-sequences.json`

- **`disciples-apostles` (`14` членов, `rule: {type: "description", re: "apostle|disciple"}`):**
  - **Ложноположительное включение:** **`james--luk-6-16`** (*«Иаков»*, отец апостола Иуды Иаковлева) попал в список апостолов, потому что его описание в `TIPNR` буквально гласит: **`"Father of an apostle living at the time of the New Testament"`** — подстрока `apostle` сработала без учёта `Father of an`.
  - **Ложноотрицательные пропуски:** **`matthias--act-1-23`** (избран 12-м апостолом в `Деян 1:26`, `SBLGNT` *S7-08*: `συγκατεψηφίσθη μετὰ τῶν ἕνδεκα ἀποστόλων`) **исключён**, так как его `TIPNR`-описание — `"Man living at the time of the New Testament"`; аналогично отсутствует `barnabas--act-4-36` (`Деян 14:14`: `οἱ ἀπόστολοι Βαρναβᾶς καὶ Παῦλος`).
- **`nations-of-noah` (`63` члена, `rule: {type: "refRange", books: ["Gen"], chapters: [10, 11]}`):** сумма **`52`** персон с `firstRef = Gen.10.*` + **`11`** персон с `firstRef = Gen.11.*` (включая `abraham--gen-11-26` и послепотопных патриархов `Быт 11:10–32`, не входящих в Таблицу народов!). При этом **`18`** коллективных этнонимов `Быт 10` (`Amorites, Anamim, Arkites, Arvadites, Caphtorim, Casluhim, Dodanim, Girgashites, Hamathites, Hivites, Jebusites, Kittim, Lehabim, Ludim, Naphtuhim, Pathrusim, Sinites, Zemarites`) в `TIPNR` имеют тип `Group` и лежат в отдельном массиве `groups.nations` (`76` записей, из них **`51` без `progenitorId`**).
- **`lords-relatives` (`4` члена, `siblingsOf Jesus@Isa.7.14`):** `james--mat-13-55`, `joses--mat-13-55`, `jude--mat-13-55`, `simon--mat-13-55` (целостно, `0` висячих `id`; но трактует `ἀδελφοί` исключительно как буквальных братьев — ср. замечание Этапа 6 по `joses → Иосия` vs `Мф 13:55` `Иосий`).
- **Сверка 3 копий `gospel-sequences.json` (позитивный результат):** корневой v1 (`24 619` B, `26efe0cd`) хранит строки под ключом `entries`; `v2/gospel-sequences.json` (`31 575` B, `8062db2b`) и `v2/publishable/gospel-sequences.json` (`36 750` B, `1127b006`) используют идентичную схему `occurrences` (`42` Мф / `76` Лк) и имеют **`0` смысловых расхождений** на всех общих ключах (`shared key diffs: 0`; разница в `5 175` B — исключительно отступы JSON).

---

## §5. Инварианты `INV-10`, erratum к Этапу 6 и relay-блок для `gb#2479`

### 5.1. Предлагаемые машинопроверяемые инварианты `INV-10` (reference-спецификация, без создания CI-гейта)
- **`INV-10a` (`name-etymology`):** в `v2/name-etymology.json` `0` записей с `key == null`, `0` дубликатов `key`, `100%` не-синтетических `key ∈ persons.json`; в `apply-etymology-research.mjs` запрещён молчаливый fallback на первый омоним (`persons.filter(p => p.en === e.en).length > 1` обязан требовать явный `key` в батче или `KEY_OVERRIDES`).
- **`INV-10b` (`table-of-nations`):** каждый непустой `tipnrKey` обязан резолвиться в `v2/persons.json`; boolean `disputed` либо удаляется в пользу `confidence ∈ {certain, probable, disputed, obscure}`, либо синхронизируется с ним (`disputed === (confidence === 'disputed')`).
- **`INV-10c` (`groups`):** regex-правила по `TIPNR.description` не допускают матчей после префиксов родства (`(?:Father|Mother|Son|Daughter|Wife|Brother|Sister) of (?:a|an|the) `); `disciples-apostles` и `nations-of-noah` должны задаваться явным списком ключей или явной ссылкой на `table-of-nations.json`.
- **`INV-10d` (`public-domain-russyn`):** регрессионный тест проверяет отсутствие склеенных субъектов/имён (`Ирад Гаидад`, `Мехиаеля Малелеила`, `Арфаксад Каинан`), обрывов предложения `[а-яё]\. [а-яё]` и несогласованных опечаток (`получила сила`, `Иоанафана`).

### 5.2. Самоисправление (Erratum) к Этапу 6 (`990edcd0`)
- В `BEROEA_V2_TIPNR_CORPUS_PROSOPOGRAPHY_AUDIT_2026-12-08.md:103` указано, что вставка `Cainan@Luk.3.36` между Арфаксадом и Салой противоречит *«МТ Быт 10:24; 11:12, **СП**, A.J. 1.146»*. **Уточнение:** классический Синодальный перевод ВЗ (`1876`) **включает** Каинана в квадратных скобках `[...]` по LXX (`Быт 10:22,24; 11:12–13; 1Пар 1:18,24`), а используемый в `gb` `public-domain-russyn.json` — даже без скобок. Без Каинана читают МТ, Самаритянское Пятикнижие, Вульгата, *A.J.* 1.146, `v1` и `v2/table-of-nations.json`.

### 5.3. Relay-блок для `gb-is-my-strength#2479` *(прямой POST невозможен: `HTTP 403`)*

> **Relay `BEROEA` (Этап 7, `gb@a8820c6b2021`, вне scope `#2495` и `Block 1`):**
> 1. **LIVE `data/bible/public-domain-russyn.json`** (`ScriptureDataProjection.astro:3`, `bab05142`): **`0` квадратных скобок `[`/`]` в 31 169 стихах** — подтверждено 1:1 против upstream `ebible.org/russyn/` (`2022-11-25`; `build-public-synodal-corpus.py` не виноват). В продакшене видны склейки **`GEN 4:18`** (*«Ирад Гаидад»*, *«Мехиаеля Малелеила»*), **`GEN 11:13`** (*«Арфаксад Каинан»*), арифметический конфликт **`GEN 46:27`** (`две` vs `семьдесят пять`), немаркированные LXX-вставки (`GEN 10:2,22,24; 11:12; 1CH 1:5,18,24`) и опечатки `HEB 11:11` (*«получила сила»*), `HEB 11:32` (*«времени. чтобы»*), `1CH 8:33` (*«Иоанафана»*).
> 2. **LIVE `publishable/relations.json`** (подтверждение `#2479#7505987983`, read-only): `75` `editorially-reviewed` + `106` `pending` (`105` `parent` + **`1` `spouse`: `rahab--jos-2-1 ↔ salmon--rut-4-20`**, единственная pending-супруга из `10`). `publishableAdapter.mjs` (`L160`, `L180–185`) материализует оба типа без проверки `evidence.refsStatus`; `DetailPanel.tsx:70–76` не показывает статус.
> 3. **DRAFT `v2/name-etymology.json`** (`a0737344`, `256` зап.): **`20` неверных привязок к чужому омониму (`P0`)** из-за `apply-etymology-research.mjs:61` (первый омоним по `en`) + `L44` (`Mary@Mat.27.56` `G3137K` вместо `Mary_Magdalene@Mat.27.56` `G3137I`) + `L29` (`Uzziah@2Ki.15.13` не существует); `11` точных дублей + `5` логических, `3` без `key`, `elements: []` (`L81`, заполнено `17/256`), противоречие `[16] Judah` vs `[63] Jochebed`.
> 4. **DRAFT новые `UPSTREAM_TIPNR` (`@b86d26cd`):** `Dedan@Gen.10.7` (`L5486`) и `Dedan@Gen.25.3` (`L5494`) → неверный иврит `רֹדָן` вместо `דְּדָן` (`WLC`); `Deborah@Gen.35.8` (`L5469`) → *«Prophetess»* вместо кормилицы; `Luke@2Co.13.13` (`L15205`) → византийская подписка.
> 5. **DRAFT `v2/table-of-nations.json` & `v2/groups.json`:** ложные `_meta.cainanNote` и `verification` (по Синодальному), `2` битых `tipnrKey` (`Arphaxad`, `Eber`), дрейф `disputed:true` (`7` vs `17+18`), `Answers in Genesis`, `anamim` `ʿ-nꜣmi`, опечатка `историчн о`; в `groups.json` `disciples-apostles` включает отца Иуды **`james--luk-6-16`** (*«Father of an apostle»*) и пропускает **`matthias--act-1-23`**. `v2` vs `publishable` `gospel-sequences.json`: **`0` смысловых diff**. Полное досье: `Research#667`.

---

## §6. Реестр источников `S7-01..S7-14` (`policy-v2`) и `STOP_DISCOVERY`

*Все `accessState` строго локально-ориентированы (`PARTIAL_OBJECT`); для GitHub-объектов blob SHA проверены через `api.github.com` / `git hash-object`. Открытые лицензии (`Public Domain`, `CC-BY-4.0`, `CC-BY-SA-4.0`) удерживаются в `REFERENCE` + `PUBLICATION_HOLD` (`researchPresenceIsNotPublication: true`). Веб-хосты без независимо подтверждённой лицензии версии (`sefaria.org`, `biblehub.com`, `lexundria.com`) маркируются `RIGHTS_UNKNOWN` + `RIGHTS_HOLD, PUBLICATION_HOLD`. **`0` `PROMOTE`, `0` `FULL_OBJECT_VERIFIED`, `0` неканонических HOLD-меток.***

| ID | Источник, редакция и URL / локатор | `sourceClass` | `accessState` | `locatorState` | `rightsState` | `publicationState` | `holds` | Проверенный объём (locus) |
|---|---|---|---|---|---|---|---|---|
| **S7-01** | **`gb-is-my-strength@a8820c6b2021` — `data/bible/public-domain-russyn.json`** (blob `bab05142471395b62d60f92a000c5035a2985fae`, `6 362 270` B) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `PUBLICATION_HOLD` | `_meta` (`zipSHA256 acd20004...1a77`), сплошной скан `[`/`]`/`(` (`31 169` ст.), `GEN 4:18; 10:2,22,24; 11:12–13; 46:27`, `EXO 6:20; 12:40`, `1CH 1:5–7,18,24; 8:33`, `HEB 11:11,32` |
| **S7-02** | **`gb-is-my-strength@a8820c6b2021` — `scripts/build-public-synodal-corpus.py`** (`b8dcd952`) и `src/components/reader-platform/ScriptureDataProjection.astro` (`1c13d98a`) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | `build-public-synodal-corpus.py:1–111` (`SKIP`, `walk()`); `ScriptureDataProjection.astro:3` (live-импорт `RUSSYN`) |
| **S7-03** | **eBible.org `RUSSYN` (Синодальный перевод, `2022-11-25`, Public Domain)** — `https://ebible.org/find/details.php?id=russyn` и главы `GEN04, GEN10, GEN11, GEN46, 1CH01, 1CH08, HEB11` (`https://ebible.org/russyn/*.htm`) | `A3` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `PUBLICATION_HOLD` | Метаданные `2022-11-25` + прямой HTML-текст `Быт 4:18; 10:2,22,24; 11:12–13; 46:27`, `1Пар 1:5–7,18,24; 8:33`, `Евр 11:11,32` (подтверждено upstream-происхождение дефектов) |
| **S7-04** | **Westminster Leningrad Codex (`openscriptures/morphhb@db6c5c9b46b8f39346f10915ddb1a70dcd429901`, текст — Public Domain, морфология — `CC-BY-4.0`)** — `wlc/Gen.xml` (`09ac9cab0a47c5fae8d747c2868f1cf50d6d1131`), `wlc/1Chr.xml` (`614ceb107774d9ed4010d3ecf33e46d189768a83`) | `A1` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `PUBLICATION_HOLD` | `Gen 4:18; 10:2,4,7,14,22,24; 11:12–13; 25:3; 29:35; 35:8; 46:9,12,27`; `1Chr 1:6,7,9,18,24,32; 3:18` (консонанты и огласовка сверены `ET.parse`) |
| **S7-05** | **Swete LXX TEI (`OpenGreekAndLatin/First1KGreek@ed91552c52530c8f5a3ddf2dd767e899372a804c`, `CC-BY-SA-4.0`)** — `Gen` (`tlg0527.tlg001`, blob `d8af91b2`) и `1Chr` (`tlg0527.tlg015`, blob `2884f8fa48919aea2c58d666ece2f85750036b2d`) | `A2` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `LOCATOR_HOLD, PUBLICATION_HOLD` | `Gen 4:18; 10:2,7,22,24; 11:12–13; 35:8; 46:27`; `1Chr 1:5–7,9,24`; `LOCATOR_HOLD` на печатный скан из-за OCR-опечаток XML (`Φειπάς`, `οργαμά`) |
| **S7-06** | **STEPBible TIPNR (`CC-BY-4.0`, L12)** — `STEPBible/STEPBible-Data@b86d26cdb1f51729e73b5b4eb7f7ccadc5dfba39`, blob `c4b14ec61438a14a410e3a89c52d3532d998447c` (SHA-256 `1a3b7d7d...3b637c`) | `B1` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `PUBLICATION_HOLD` | `L5469` (`Deborah@Gen.35.8`), `L5485–5486` (`Dedan@Gen.10.7`), `L5493–5494` (`Dedan@Gen.25.3`), `L5674`, `L15205` (`Luke@2Co.13.13`), `L16119–16120` (`Mary@Mat.27.56`), `L16136` (`Mary_Magdalene@Mat.27.56`), `L20386–20387`, `L28428–28430` (`Dedan` `H1719A`) |
| **S7-07** | **МТ (Sefaria)** — `https://www.sefaria.org/Genesis.4.18?lang=he`, `Genesis.35.8?lang=he`, `Genesis.46.27?lang=bi`, `I_Chronicles.1.6?lang=bi` | `A1` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | Независимая сверка `Быт 4:18; 35:8; 46:9,12,27`, `1Пар 1:6–12,18,24,32` (4 успешно загруженных страницы; 4 параллельных запроса к `?lang=bi` вернули SPA `Loading...` и заменены `S7-04`) |
| **S7-08** | **SBLGNT (2010, `CC-BY-4.0`)** — `Faithlife/SBLGNT@1c804c41b98a92f4d3be04260d2e03e4cf7654fc`: `2Cor.txt` (`9fa2dfdaf9736f102f4377084c6176cc92ff7e89`), `Acts.txt` (`4cdcc5176134a1b9802c87dbdf3a90ffb6c284aa`) | `A1` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `PUBLICATION_ELIGIBLE` | `REFERENCE` | `PUBLICATION_HOLD` | `2Cor 13:8–13` (окончание послания без Луки); `Acts 1:26` (Матфий), `Acts 14:14` (Варнава и Павел), `Acts 18:24` |
| **S7-09** | **Brown–Driver–Briggs (`BDB`) `H3063` `יְהוּדָה`** (BibleHub) — `https://biblehub.com/bdb/3063.htm` | `B1` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | Статья `יְהוּדָה` (*«treated Gen 29:35; 49:8 as if derived from Hoph'al of ידה ... but this dubious»*) |
| **S7-10** | **Иосиф Флавий, *Иудейские древности* 1.122–147** (пер. W. Whiston, Lexundria) — `https://lexundria.com/j_aj/1.122-147/wst` | `A2` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | `A.J. 1.122–147` (`§§122–147`, оба чанка: сыны Иафета, Хама и Сима, вкл. Рифата = пафлагонцы `§126`, Фута = Ливия `§132`, Салу без Каинана `§146`) |
| **S7-11** | **`gb-is-my-strength@a8820c6b2021` — `v2/name-etymology.json`** (`a0737344`, `198 828` B), `v2/research/etymology/*.json` (`18` ф.) и `scripts/genealogy-build/apply-etymology-research.mjs` (`fdeecd4f`, `92` L) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | Все `256` записей `name-etymology.json`, `213` записей батчей, `apply-etymology-research.mjs:1–92` (`L29, L44, L60–61, L81`) |
| **S7-12** | **`gb-is-my-strength@a8820c6b2021` — `v2/table-of-nations.json`** (`6d6ff89f`, `87 361` B) и `v2/research/nations/*.json` (`3` ф., `71` зап.) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | Все поля `_meta`, обход `74` узлов, `anamim, casluhim, philistines, caphtorim, put, riphath, dodanim, dedan-c, arphaxad, eber, elishah` |
| **S7-13** | **`gb-is-my-strength@a8820c6b2021` — `v2/groups.json`** (`4c03c44e`, `73 940` B) и 3 копии `gospel-sequences.json` (`26efe0cd`, `8062db2b`, `1127b006`) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | `14` кластеров, `76` народов (`51` без `progenitorId`), `disciples-apostles`, `nations-of-noah`, `lords-relatives`; пообъектный diff `v2` vs `publishable` `gospel-sequences.json` (`0` diff) |
| **S7-14** | **`gb-is-my-strength@a8820c6b2021` — `v2/publishable/relations.json`** (`a7a9ba0b`, `181` связь), `publishableAdapter.mjs` (`8c526e86`), `DetailPanel.tsx` (`c3ed5372`) | `C` | `PARTIAL_OBJECT` | `EXACT_LOCATOR_VERIFIED` | `RIGHTS_UNKNOWN` | `REFERENCE` | `RIGHTS_HOLD, PUBLICATION_HOLD` | Полный разбор `181` связи (`75` reviewed / `106` pending), `10` `spouse`; `publishableAdapter.mjs:1–35, 130–210`; `DetailPanel.tsx:67–78, 249–255` |

**`STOP_DISCOVERY` (Этап 7):** внешний поиск остановлен. Удерживаются **`LOCATOR_HOLD`** на: (1) первичный номер клинописной таблички Саргона II для `Anami` (`anamim.spravka`), (2) первичное эпиграфическое издание четырёхъязычных надписей Дария I (`DZc` / `DSab`) для `Putāya ↔ Puṭa ↔ ṯmḥw` (`put.spravka`), (3) печатный скан Swete LXX (*S7-05*, компенсация мелкого OCR в TEI XML). Все `14` строк остаются в `REFERENCE` + `PUBLICATION_HOLD`.
