# Кандидатский чекпоинт: Еммаус (Лк 24:13–35) — сравнение досье vs Product, первичная верификация

**Позывной:** `d6a0ec1e` (ветка `arena/d6a0ec1e-research`)
**Дата:** 2026-12-07
**Статус:** CANDIDATE CHECKPOINT. Не канонический документ, не второе досье, не снимает и не создаёт авторитетных HOLD-решений. Предназначен для владельца досье и владельца Product как **проверяемая дельта** к `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-emmaus.md`.
**Скоуп:** обязательный сравнительный кейс Еммаус; без новых реестров, без правок досье/Product из этой ветки (Product — read-only по мандату).

---

## 0. Резюме для владельцев (коротко)

1. **Подтверждено первично:** дайджест досье верен в ядре — вилка 60/160 стадий в Лк 24:13 реальна, Синайский (ℵ) в лагере 160, отождествление Эммаус–Никополь у Евсевия/Иеронима реально.
2. **Исправлено первично:** у Иосифа, *Bellum Judaicum* VII.216–218 (Niese) колония стоит в **30 стадиях** (τριάκοντα), не «60» и не «читается в ряде рукописей» как самостоятельное чтение; чтение «60» — позднейшая гармонизация с Лк 24:13 (Laney) / вариант английской традиции (Уистон «threescore»). Строка досье «Аммаус в 30 стадиях (чтение ряда рукописей)» неточна.
3. **Опровержение C-утверждений:** популярные заявления, что «Евсевий в Onomasticon поставил Эммаус в 160 стадиях» (agapebiblestudy «GCS 3.1.99»; DriveThruHistory), **не подтверждаются** прочитанным текстом статьи: в статье Ономастикона о Еммаусе **нет числа** (см. V3).
4. **Найдена пропущенная живая ипостась:** Finkelstein & Römer 2019 (раскопки Кирият-Йарима, OSL) — полный аргумент прочитан; вывод «may re-open the discussion on the identification of a place named Emmaus with Abu Gosh». В досье источника нет (см. V5, D2, D7).
5. **Product-расхождения (read-only):** геометрия реестра — `geo=Qalunya` (score 338) при `needsReview=false`, при этом narrative в `route.json` описывает **Nicopolis** (фото базилики); черновик `places-draft.json` держит `needsReview=true`. Промошен и черновик расходятся по флагу и по `type` (city vs other). Всё зафиксировано как наблюдение, без правок (см. V9).

---

## 1. Что реально прочитано (read ≠ catalog)

| # | Источник | Класс | Доступ | Локатор / чтение |
|---|---|---|---|---|
| S1 | `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-emmaus.md` | P2 (канонич. досье) | read | весь файл, 33 строки |
| S2 | `БИБЛЕЙСКИЙ АТЛАС/README.md`, `00_CURRENT_AUTHORITY_2026-08-02.md` | регламент | read | весь |
| S3 | `data/repository-evidence-policy-v2.json` | authorityId RESEARCH-EVIDENCE-POLICY-V2-2026-08-02 | read | schema, sourceClasses, HOLD-словарь |
| S4 | Product `data/atlas/places/emmaus.json` | B (registry, OpenBible-производные) | read | весь record |
| S5 | Product `data/atlas/places-draft.json` (запись `emmaus`) | B | read | JSON-фрагмент целиком |
| S6 | Product `karty/maccabim/route.json` (запись `emmaus`) | C/B (narrative) | read | строки 288–315 + arch-текст |
| S7 | Product `docs/MACCABIM-ARCHAEOLOGY-RESEARCH-2026-06-18.md` §5 | C/B (рабочий док) | read | «5. Еммаус» целиком |
| S8 | Иероним, *De situ et nominibus* (Onomasticon), c.34 | **A2** (цифровой текст PL-традиции) | read, verbatim | updatedworks.com/jerome/de-situ-et-nominibus/ — раздел «Gospel Places: Emmaus and Ephraim» (файл чанки 0–1, 7, 9 — не про Еммаус; Emmaus в чанке 10) |
| S9 | Иосиф, *De bello Judaico* VII, греч. (Niese) | **A2** (цифровое издание Низе) | read, verbatim §§216–218 | poesialatina.it/_ns/Greek/testi/Flavius_Josephus/Bellum_Judaicum07.html — фрагмент §216–218 (из 11 чанков читаны 0, 5, 6–10) |
| S10 | Finkelstein & Römer 2019 (раскопки Кирият-Йарима) | **A2** (изд. статья, PDF, стр. 7*–17*) | read чанки 0–3 из 5 (чанк 4 — библиографический хвост, прочитан частично) | api.unil.ch/iris/…/82438bc9…/content |
| S11 | PEF Quarterly Statements 1883, «Emmaus identified» | **A3** (домен-публичный оригинал; OCR деградирован) | read, цитаты с оговоркой OCR | biblicalstudies.org.uk/pdf/pefqs/1883_01_053.pdf, фрагмент |
| S12 | Hastings, *Dictionary of the Bible*, статья «Emmaus» (1906) | A3 (энциклопедия) | read целиком | studylight.org/dictionary/emmaus.htm |
| S13 | Laney, комментарий к Лк (гл. о Еммаусе), фрагмент pp.165–168 | B1 | read | bibleplaces.com (PDF-фрагмент) |
| S14 | Тексты 1 Макк 3:40, 3:57, 9:50–51 (EN-пер. NRSA/KJV) | A3 (перевод; **не** LXX-грек) | read | biblestudytools KJVA, bible.com, bible-history.com |
| S15 | Аппарат Лк 24:13 (60/160/7) | **B1-выписка** (веб-компиляция) | read как выписка; **не** сверено с NA28 | web_search в сессии; см. HOLD-EV-3 |
| S16 | Wikipedia «Emmaus»; emmaus-nicopolis.org; agapebiblestudy; DriveThruHistory | **C / D** (лиды, не источник) | read | использованы только как лиды и как объект проверки (V3) |

Прочитано, но **не принято как свидетельство:** DriveThruHistory (атрибуция Метцгеру без страницы), agapebiblestudy (утверждение о «GCS 3.1.99» — проверено и не подтвердилось, V3), Wikipedia-раскладка кандидатов (только для списка лидов).

---

## 2. Проверенные факты (верификация пунктов досье)

### V1. Вилка 60/160 в Лк 24:13 — **ПОДТВЕРЖДЕНО** (п.1 досье)

- **60:** P75 A B D L W Δ Ψ 070 f¹ f¹³ 33 892 Byz Lect, it, vg(c,s,p), syr, cop, eth, slav, Aug.
- **160:** ℵ N^vid Θ(079)^vid, minusc. 158/175/223/237/420/1079*/1604, vg(mss), syrPal, arm, geo, Иероним, Harklean VatSyr 267/268, Lect 844/2211.
- **Особые чтения:** itᵉ (Palatinus) — «7 стадий»; P75 поверх написанного Ξ; маргиналии minusc. 34/194 («читают 160… Ориген подтверждает»).
- **Статус:** подтверждено по веб-выписке аппарата; точность списка под HOLD-EV-3 (сверка с NA28/UBS5). Синайский (ℵ) в лагере 160 — подтверждено.

### V2. Иероним/Ономастикон: Эммаус = Никополь — **ПОДТВЕРЖДЕНО**, и в записи **нет расстояния**

Прямая цитата (A2, прочитано verbatim):

> «Emmaus, unde Cleopas ortus est, quem Evangelista Lucas commemorat, hoc est nunc Nicopolis, quae est clarissima urbium Palaestinae.»
> — Иероним, *De situ et nominibus* (Onomasticon), c. 34 (updatedworks.com/jerome/de-situ-et-nominibus/, раздел «Gospel Places: Emmaus and Ephraim»).

**Следствия для досье:**
- Отождествление «Эммаус → Никополь» подтверждено первичным текстом (досье правое).
- **В статье Ономастикона о Еммаусе нет ни 160, ни 60, ни 30 стадий.** «160 стадий у Евсевия» — это вывод читателя из отождествления с далёким Никополем, а не цитата из Ономастикона.
- Локаторы входной статьи в научной традиции расходятся: **257.21–23** (Klostermann/Laney) vs **90:15–17** (Freeman-Grenville/Carta 2003); Hastings даёт OS 2 257.21 + 121.6. Прямое чтение греч./лат. текста Евсевия не выполнено → HOLD-EV-2.

### V3. «Евсевий в Onomasticon дал 160» — **НЕ ПОДТВЕРЖДИЛОСЬ (опровержение C-заявлений)**

- agapebiblestudy: «Emmaus = Nicopolis, 160 stadia from Jerusalem, Onomasticon (GCS 3.1.99)» — текст прочитан в сессии; число в статье отсутствует (V2). Утверждение **не воспроизводится** по своему же локатору.
- DriveThruHistory: «Eusebius recorded 160 stadia» — атрибуция Метцгеру (quoteSafe нарушён: страница не указана) + тот же неподтверждаемый номер.
- **Статус:** C-утверждения помечены как опровергнутые проверкой первичного текста; в досье этого утверждения нет — досье чище популярных источников.

### V4. Иосиф, BJ VII.216–218: колония Эммаус в **30 стадиях** — **ПОДТВЕРЖДЕНО ПЕРВИЧНО**; дельта к п.3 досье

Прямая цитата (A2, Niese, прочитано verbatim, poesialatina Bellum_Judaicum07, §§216–218):

> [216] Περὶ δὲ τὸν αὐτὸν καιρὸν ἐπέστειλε Καῖσαρ Βάσσῳ καὶ Λαβερίῳ Μαξίμῳ, οὗτος δὲ ἦν ἐπίτροπος, κελεύων πᾶσαν γῆν ἀποδόσθαι τῶν Ἰουδαίων. [217] οὐ γὰρ κατῴκισεν ἐκεῖ πόλιν ἰδίαν αὑτῷ τὴν χώραν φυλάττων, ὀκτακοσίοις δὲ μόνοις ἀπὸ τῆς στρατιᾶς διαφειμένοις χωρίον ἔδωκεν εἰς κατοίκησιν, ὃ καλεῖται μὲν **Ἀμμαοῦς**, ἀπέχει δὲ τῶν Ἱεροσολύμων **σταδίους τριάκοντα**.

- **Чтение критического текста (Низе): 30 стадий** (τριάκοντα), поселение — **800 ветеранов** (κατοίκησιν, ἀπὸ τῆς στρατιᾶς), имя — **Ἀμμαοῦς**.
- **Чтение «60»:** присутствует в английской/печатной традиции — Уистон передаёт «threescore furlongs» (дословная выписка с локатором Wars vii.6.6 приведена в PEF QS 1883, S11; прямое чтение Уистона не выполнено → HOLD-EV-5); Hastings-эпоха и ряд изданий знали «60» как основное с вариантом «30». Согласно Laney (S13), «60» у Иосифа — **гармонизация с Лк 24:13**; с этим согласны и Ф-Р (V5: «possible confusion between the two sources»).
- **Что это меняет в досье (дельта D1):** скобка «(чтение ряда рукописей)» у числа 30 неточна — 30 это текст Низе, а не маргинальное чтение; вариант «60» — у Уистона/части изданий.
- **Важно:** Ф-Р на основании тех же 30 стадий помещают **колонию** в **Калунью** (Qaluniya ← *Colonia*), а не в Никополь, и прямо пишут: «Josephus does not seem to refer to Emmaus/Nicopolis» (V5).

### V5. Finkelstein & Römer 2019 — **АРГУМЕНТ ПРОЧИТАН ЦЕЛИКОМ** (пропущен в досье)

Ключевые цитаты (A2, PDF, прочитано verbatim в чанке 3):

> «The reference in Luke 24:13, that Emmaus is located 60 stadia from Jerusalem – exactly the distance to our site.»
> «Josephus's report (War VII, 6, 6), that following the destruction of Jerusalem Vespasian settled 800 veterans in a place called Emmaus, 30 stadia from Jerusalem, which fits the location of the Arab village of Qaluniya (a name which probably stems from 'Colonia'). Regardless of possible confusion between the two sources about the distance from Jerusalem, Josephus does not seem to refer to Emmaus/Nicopolis.»
> «In conclusion, the results of the excavation in Kiriath-jearim seem to shed new light on the system of forts established by Bacchides in Judea, and may also re-open the discussion on the identification of a place named Emmaus with Abu Gosh.»

Опоры их аргумента (прочитано):
- **OSL:** массивные крепостные стены Кирият-Йарима (Дейр-эль-Азар) перестроены в **первой половине II в. до н.э.** — «can hardly be associated with the early Hasmoneans» → под Бакхида (табл. 2 статьи: KYR-1/2/7/21).
- **Список Бакхида:** Эммаус в списке должна закрывать **центральную дорогу** на Иерусалим; постановка в долину Аялона даёт два пункта у Гезера и требует «двойного» Эммауса.
- **Античные параллели:** 1 Макк 9:50–52 (τὴν Ἀμμαοὺς + φρούρια) и Иосиф, *Ant.* 13.1.3 («Jericho, and Emmaus, and Bethoron…») — цитируются в статье verbatim (читано).
- **Против и за — в их же сносе 10:** против идентификации Абу-Гош = Эммаус — Ehrlich 1996; Riesner 2010:35–36 (обсуждение); за — Pringle 1993:7–8 (крестоносная традиция); проблема «одного, двух или трёх Эммаусов к западу от Иерусалима» — Fischer, Isaac and Roll 1996:151–153, 223–224.
- Их **спекуляция** «Гивеа = Τεφὼν» помечена ими самими как «admittedly a somewhat far-reaching speculation» — в пакете не принимается.
- Евсевий OS **48:24** — Дейр-эль-Азар под старым именем Кирият-Йарим (их локатор).
- Вывод статьи: обсуждение «Эммаус = Абу-Гош» **заново открыто**; их предпочтение — Кирият-Йарим, а не Абу-Гош как таковой («or its immediate vicinity»).

**Статус для досье:** источник обязателен к включению (дельта D2, D7); аргумент сильнее текущего «За» у строки Абу-Гош в досье.

### V6. 1 Макк 3:40 / 3:57 / 9:50–51 — **ПРОЧИТАНО (EN-пер.)**; «Аялон» в досье — вывод, не текст стиха

- **1 Макк 3:40:** «came and pitched by Emmaus **in the plain country**» / NRSA: остановился у Эммауса, **на поле**. Слово «Аялон» в стихе **нет**; привязка к долине Аялона — географический вывод из хода сражения (снижение от Веф-Орона на равнину). → дельта D4.
- **1 Макк 3:57:** «dwelt in the valleys toward the south side of Emmaus» / NRSA: «обитали в долинах, к югу от Эммауса, на равнине» — подтверждено.
- **1 Макк 9:50–51:** укрепление Эммауса и окрестных сёл + гарнизон (στρατιωτῶν) — подтверждено; **это** текст про гарнизон, а не Wars VII.6.6 (дельта D2).
- Сноска NRSA (B1/C): отождествление маккавейского Эммауса с Никополем — «minority view»; альтернативное место — «about twenty-five miles west». **Не принято**, но зафиксировано как живой академический раскол.
- Грек LXX не читан → HOLD-EV-4. Античная дискуссия «1–3 Эммауса к западу» (Fischer-Isaac-Roll) — подтверждена цитированием в V5.

### V7. Таблица расстояний (локальный расчёт, не наблюдение)

**Метод:** haversine, прямая от Иерусалима (31.778, 35.2354 — Храмовая гора), стадий = 185 м. Это **прямая линия**, не путь: сопоставлять только с теми источниками, которые сами считают «как по дороге».

| Точка | Координаты | Прямая, км | Стадии (185 м) |
|---|---|---:|---:|
| Калунья (Qalunya) | 31.79289, 35.16419 | 6,93 | 37,5 |
| Моца (Motza) | 31.75139, 35.17639 | 6,61 | 35,8 |
| Артас (Artas/Уртас) | 31.689167, 35.186111 | 10,92 | 59,0 |
| Кирият-Йарим / Дейр-эль-Азар (коорд. прибл.) | 31.76667, 35.1 | 11,40 | 61,6 |
| Эль-Кубейбе | 31.839933, 35.13685 | 11,58 | 62,6 |
| Абу-Гош | 31.80742, 35.107541 | 12,52 | 67,7 |
| Хирбет-Хамаса | 31.70639, 35.10816 | 14,43 | 78,0 |
| **Эмвас / Никополь** | 31.83278, 34.98833 | 24,22 | 130,9 |

**Опорные числа:** 30 стадий = 5,55 км; 60 = 11,10 км; 160 = 29,60 км. Laney по дороге до Эмваса: **166–180 стадий** (S13) — разница с моей прямой (130,9) объясняется извилистостью пути и неодинаковой стадией; **смешивать прямую и дорогу в одной колонке нельзя** (дельта к методу досье).

### V8. PEF QS 1883 «Emmaus identified» (A3, OCR) — исторический слой, прочитан

- Три разных Эммауса в аргументации автора: (1) **Никополь** на равнине Шарона («twenty-two Roman miles» ≈ 176 стадий — автор просит сверку: «Is not Nicopolis rather 176 than 100 furlongs distant from Jerusalem?»); (2) **колония** ветеранов у Иерусалима; (3) **Уртас** с горячими банями («Hammam», ~60 стадий) — попадание в число Лк 24:13.
- Предшественник аргумента «160 — не ошибка, а оригинальное чтение Луки»: «suggested that St. Luke had originally written… not three score furlongs, but one hundred and three score furlongs»; Робинсон связывал это с Никополем.
- Итог автора: поиск «within a circle of 60 furlongs around Jerusalem» → **Уртас** (κώμη, не πόλις). Это историческая предыстория кандидата **Артас**, который в Product сейчас `rejected` (−17).
- Оговорка: OCR деградирован («readin~», «Jud~ean»); цитаты — только из прочитанного фрагмента, без восстановления по памяти.

### V9. Product vs Research (read-only наблюдения, без правок)

| Поле | Research-досье | Product | Наблюдение |
|---|---|---|---|
| Геометрия точки | Никополь как маркер карты | `geo = Qalunya` (31.79289, 35.16419), score 338, `candidate` | Прямое расхождение Research↔Product |
| Флаг ревью | «спорная локализация» | промошен `places/emmaus.json`: **`needsReview: false`**; черновик `places-draft.json`: **`needsReview: true`** | Промошен и черновик расходятся между собой; промошен снял спорность |
| Тип | «Эммаус»/κώμη по Лк | промошен `type: "city"`; черновик `type: "other"` | «city» противоречит Лк 24:13 (κώμη) и самому черновику |
| Источники кандидатов | (досье своих источников не кодирует) | все identifications — `level: "B"` (OpenBible.geo) | Единственный класс — B, «открытые гео-выводы», не А1–А3 |
| Narrative | Никополь | `route.json`: фото **Emmaus_Nicopolis_basilica**, arch: «Еммаус, где Иуда Маккавей одержал ключевую победу… Emmaus Nicopolis (Имвас)… идентификация с маккавейским Еммаусом основана на Иосифе Флавии» | **Внутреннее противоречие Product:** точка — Калунья, рассказ — Никополь; атрибуция «по Иосифу» — упрощение (см. V4: Иосиф даёт 30 стадий/Калунья по Ф-Р; отождествление с Никополем — Евсевий) |
| Refs | 1 Макк 3:40/3:57/9:50 обязательны | `bibleRefs`: только Лк 24:13/28/35 | Пропуск маккавейского корпуса в реестре |
| Рабочий док | — | MACCABIM §5 сам помечает «спорная идентификация: Nicopolis против Abu Ghosh против Motza против el-Qubeibeh» | Док честнее реестра: реестр `needsReview=false` при открытом споре в собственном доке |
| sameAs | — | `wikidata: Q165887` | Не проверен → HOLD-EV-7 |

Наблюдения **не** означают дефект по текущим правилам Product — они означают, что исследовательский статус спора не отражён в промошен-записи. Любая правка — только владельцу Product.

---

## 3. Дельты к каноническому досье (предложения владельцу, не правки)

- **D1** (строка «Флавий»): заменить ««Аммаус» в 30 стадиях (чтение ряда рукописей)» → «Niese, BJ VII.216–218: колония 800 ветеранов, **30 стадий** от Иерусалима; чтение 60 стадий — вариант печатной/англ. традиции, гармонизация с Лк 24:13 (Laney)». Локатор: poesialatina §§216–218 (или издан. Низе/Лёб).
- **D2** (строка Абу-Гош, «За»): «римский гарнизонный Эммаус (Война VII.6.6)» **неточен**: VII.6.6 — колония ветеранов, не гарнизон; гарнизон — 1 Макк 9:50–51. Заменить на прочитанный аргумент Ф-Р 2019 (V5) + Pringle 1993:7–8; в «Против» оставить Ehrlich 1996 и Riesner 2010:35–36 (оба — по сносе 10 Ф-Р, не читаны непосредственно → B1).
- **D3** (строка Никополь): добавить локаторы Евсевия (257.21–23 / 90:15–17) и verbatim-цитату Иеронима (V2); зафиксировать: «в Ономастиконе нет числа стадий».
- **D4** (хронология «1 Макк 3:40 (Эммаус в Аялоне)») → «1 Макк 3:40 (в равнине; Аялон — геогр. вывод)».
- **D5** (п. «непрерывно известный с древности»): уточнить — «1 Макк 3:40» сам по себе **не** отождествляет Эммаус с Никополем (это делает Евсевий); «непрерывность» имени ʿImwās — фонетическая традиция (C/B), не документ.
- **D6** (кандидаты): добавить недостающих: Кирьят-Анавим (~66 ст., C-лид), Артас/Уртас (59–60, A3-аргумент 1883, V8), Хирбет-Хамаса (78–86, C-лид), Деир-эль-Азар/Кирьят-Йарим (61,6 прямая; A2-аргумент Ф-Р), Калунья (37,5 — колония по Ф-Р).
- **D7** («Списки», только прочитанное целиком или с верным локатором): Finkelstein & Römer 2019 (New Studies in Archaeology of Jerusalem and its Region 13: 7*–17*) — **новый**; Peretz «Motza and Qalunya», сб. стр. 115 (тот же том, не читан — B1-лид); Ehrlich 1996, ZDPV 112:165–169 (B1, по сносе Ф-Р); Pringle 1993:7–8; Riesner 2010:35–36; Fischer–Isaac–Roll 1996:151–153, 223–224; PEF QS 1883 (прочитан, V8); Hastings DNT «Emmaus» (1906, прочитан); уже упомянутые в сессии-лидах: Bagatti 1993; De Vaux & Steve RB 59 (1950); Vincent & Abel 1932 (уже в Product); Thiede et al. 2005, BAIAS 23:9–27; Strack–Billerbeck II:271 (не читан).
- **D8** (к методу): явно пометить в таблице досье, где дорога, а где прямая (V7).

---

## 4. HOLD'ы (typed, открыты)

| ID | Что удерживаем | Класс треб. | Минимальное закрытие |
|---|---|---|---|
| HOLD-EV-1 | Точная цитата Б. Метцгера по Лк 24:13 («too far…») и страница (*Textual Commentary on the NT*, 4-е изд. 2005) | quoteSafe A1–A3 | Прямое чтение книги/скана с номером страницы |
| HOLD-EV-2 | Евсевий, Onomasticon s.v. Emmaus — греч./лат. текст (прочитан только Иероним) | A1–A3 | Прямое чтение (GCS/Klostermann или Carta) с локатором строки |
| HOLD-EV-3 | Аппарат Лк 24:13 — сверка с NA28/UBS5 (сейчас веб-выписка S15) | A1–A3 | Чтение аппарата из издан. с номером |
| HOLD-EV-4 | LXX, 1 Макк 3:40 и 9:50 — греческий текст | A1–A3 | Прямое чтение LXX (Rahlfs/NETS) |
| HOLD-EV-5 | Уистон, War VII.6.6 — прямое чтение (сейчас PEF-выписка + веб-выписки) | A1–A3 | Чтение penelope.uchicago.edu war-7, гл. 6 |
| HOLD-EV-6 | Вульгата / Фульденсис 546 — чтения Лк 24:13 (60/160) | A1–A3 | Прямое чтение |
| HOLD-EV-7 | Wikidata Q165887 — что именно связано в sameAs | B1 | Чтение элемента |
| HOLD-EV-8 | Иосиф, Ant. 12.7.4 (сражение у Эммауса) — цитируется по Ф-Р/вторичке | A1–A3 | Прямое чтение |
| HOLD-EV-9 | Strack–Billerbeck II:271 (эммаус-свидетельство в трактате о Хануке) | B1 | Чтение тома |
| HOLD-EV-10 | Наличие чтения «60» именно в **рукописях** Иосифа (не в печатной традиции) — утверждается C-источником (emmaus-nicopolis FAQ3) | A1–A3 | Сверка с изданием аппарата Низе/Марксала или со справкой о MSS |

---

## 5. Негативные результаты (зафиксировано, не выброшено)

1. «Eusebius… Onomasticon… 160 stadia» — **не воспроизводится** по прочитанному тексту (V3).
2. Сноска NRSA о Никополе как «minority view» — прочитана, **не принята** как свидетельство, но и не отвергнута: остаётся открытым вопросом внутри академии.
3. Прямое чтение Уистона, Вульгаты, Евсевия, LXX-грека, Метцгера — **не выполнено** (HOLD-EV-1…6, 8).
4. Сверка с NA28 — не выполнена (HOLD-EV-3).
5. Библия.ie (Whiston+Greek) — не использован как источник (дорогая навигация); взят Niese (poesialatina). Это **методическое** решение, а не отказ от источника.
6. Ни одно утверждение пакета не подбиралось под избранную локализацию: в пакете равноправно стоят 30 (Низе), 60 (Лк-основной текст), 160 (миноритарный аппарат), 130,9 прямой и 166–180 дороги для Эмваса.

---

## 6. Следующие шаги (порядок)

1. Закрыть HOLD-EV-1 (Метцгер) — даёт калибровочный якорь аппаратурного вывода.
2. HOLD-EV-2 (Евсевий verbatim) + HOLD-EV-7 (Wikidata) — закрывают цепочку традиции и Product-ссылку.
3. HOLD-EV-5 (Уистон verbatim) — закрывает вопрос «30 vs 60» со стороны англ. традиции.
4. Продуктовая проверка: как UI рендерит `identifications` (показывает ли спорность при `needsReview=false`) — без правок.
5. Изложить пакет в PR-отчёте, дождаться владельца досье по D1–D8.

---

## 7. Addendum (тот же день, после первого push): два HOLD сужены/закрыты

### V10. Метцгер, *Textual Commentary* ad Lk 24:13 — **текст заметки восстановлен** (HOLD-EV-1 сужен до «страница/издание»)

Полный текст заметки в единой вторичной транскрипции (BibliaPlus, коммент. «A Textual Commentary On The Greek New Testament by Bruce M. Metzger», Luke 24:13; **B1 — транскрипция книги, не скан**; сверка с бумажным изданием и номер страницы → остаётся HOLD-EV-1):

> **LUKE 24:13 ἑξήκοнτα {B}**
> The variant reading ἑκατὸν ἑξήκοντα (א K\* Q P syrpal arm) seems to have arisen in connection with patristic identification of Emmaus with ‘Amwâs (mod. Nicopolis), about twenty-two Roman miles (176 stadia) from Jerusalem (**thus Eusebius, Jerome, Sozomen, though they do not mention the distance**). This, however, is too far for the travelers to have re-traversed that same evening (ver. Luke 24:33). The “seven” of ite is undoubtedly due to a scribal blunder.

Независимая вторичная выписка (thetextofthegospels.com, 2018) дословно совпадает по ключевому фрагменту: Metzger considered this «too far for the travelers to have re-traversed that same evening».

**Следствия:**
- **V3 усилено:** сам Метцгер прямо пишет, что Евсевий/Иероним/Созомен **«не упоминают расстояние»** при отождествлении. Популярные C-утверждения («Eusebius recorded 160» / «Eusebius miscalculated per Metzger») **искажают** Метцгера: его тезис — гармонизация **scribes** под Никополь, а не число у Отцов. Атрибуция DriveThruHistory и FAQ emmaus-nicopolis.org6 — помечена как искажение (проверено против текста заметки).
- **176 стадий / 22 римские мили** — расстояние Никополя у Метцгера; совпадает с расчётом PEF QS 1883 (V8: «rather 176 than 100 furlongs») — независимая числовая согласованность традиции.
- Аппарат в заметке: ἑκατὸν ἑξήκοντα (א K\* Q P syrPal arm) + «seven» у ite = scribal blunder — согласуется с V1.
- Отождествление ‘Amwâs = «mod. Nicopolis» у Метцгера — подтверждение цепочки традиции (V2).

### V11. Wikidata Q165887 — **ПРОВЕРЕН** (HOLD-EV-7 закрыт)

Прочитан элемент целиком (chunk 0–1):
- **Label:** Emmaus; **description (en):** «village near Jerusalem where the risen Jesus appeared to two disciples (Luke 24); **its site is disputed**» (fr: «son emplacement est incertain»).
- **instance of:** human settlement + ancient city; country: Palestine; present-day: Israel.
- **coordinate location: 31°50′21.48″N 34°59′22.06″E = 31.8393, 34.989458** — координаты **Никополя/ʿAmwās** и ровно координата identification «Emmaus Nicopolis» в Product.
- **P460 «said to be the same as» (полный список):** Emmaus Nicopolis (Q847246), Abu Ghosh (Q335023), Al-Qubayba, Jerusalem (Q6041947), Motza (Q2916387), **Horvat Eqed (Q20502583)**, **Kiryat Anavim (Q2916378)**.
- **described by source:** Pauly–Wissowa («Ammaus 2»), Brockhaus–Efron, Bible Encyclopedia of Archimandrite Nicephorus, EB 1911; идентификаторы: BnF 12486393w, GND 4231880-4, LoC sh93005265, NLI J9U 987007532355405171, TDV İslam Ansiklopedisi «amvas».

**Следствия для Product (наблюдение, без правок):** `sameAs: Q165887` указывает на элемент, чьи **координаты — Никополь** при `geo = Qalunya` в промошен-записи; сам элемент в description честно пишет «site is disputed», тогда как промошен `needsReview: false`. Список P460 шире identifications Product: отсутствуют **Horvat Eqed** и **Kiryat Anavim** (Kiryat Anavim ≈66 ст. — уже был C-лидом в D6; Horvat Eqed — новый лид, не проверен → в D6).

### V4-уточнение. Hastings DNT — прямая выписка (снята неопределённость)

Из прочитанного текста статьи Hastings DNT «Emmaus» (studylight, A3): «Josephus says (BJ vii.vi.6) that Vespasian established a colony of 800 Roman veterans on the lands which he gave them at a distance of **60 (v.l. 30) furlongs** from Jerusalem, at a place called Emmaus» — т.е. печатная традиция Hastings: основное «60», вариант «30». Там же verbatim-выводка Лагранжа (P. Lagrange, *Rev. Bibl.* 1896, pp. 87–92): «the original reading must have been ‘60 furlongs,’ and that ‘160’ is a correction meant to enable the Emmaus of St. Luke to be identified with that of 1 Maccabees»; и его аргумент πόλις (BJ ii.xx.4) vs κώμη (Лк). Статус: A3-транскрипция с локатором статьи; цитата Лагранжа — через Hastings (B1 для Лагранжа; первичка RB 1896 не читана → расширен HOLD-EV-9a).

### Состояние HOLD после addendum

| ID | Статус |
|---|---|
| HOLD-EV-1 (Метцгер) | **сужен:** текст заметки восстановлен (B1, двумя независимыми транскрипциями); открыто только «страница + сверка с изданием» для quoteSafe |
| HOLD-EV-7 (Wikidata) | **закрыт** (V11) |
| HOLD-EV-2 (Евсевий) | **сужен** (§8, V12): контент + локаторы (OS 257.21–23 / Иероним 121.6–8) закрыты; открыта только сверка с изданием для quoteSafe |
| HOLD-EV-9a (добавлен) | Lagrange RB 1896:87–92 — первичка не читана (цитата через Hastings) |
| прочие EV-1(сужен), 3–6, 8, 9, 10 | открыты |

---

## 8. Addendum 2 (тот же день): цепочка Евсевия — контент и локаторы закрыты (HOLD-EV-2 сужен)

### V12. Евсевий, Onomasticon s.v. Emmaus — что установлено

1. **Локаторы входной статьи (B1, из сносок Laney, диссертация 1977, читана):**
   - Евсевий: **Onomastica Sacra 257, 21–23** (Laney, fn. 3 к «The Identification of Emmaus», p. 166) — вариант Klostermann/GCS; альтернативные ссылки в литературе: 90:15–17 (Freeman-Grenville/Carta 2003).
   - Иероним (лат. Onomasticon): **Onomastica Sacra 121, 6–8** (Laney, fn. 3 к Urtas-разделу, p. 178).
2. **Текст статьи (передача):** греческий оригинал Ономастикона дошёл через **Codex Vaticanus Gr. 1456** (XI–XII в.) + Parisinus Gr 464; критические издания — Lagarde 1870, **Klostermann 1904 (GCS)**; латинский перевод Иеронима (388 г.) — основная западная трансмиссия (context: Wikipedia «Onomasticon (Eusebius)», C — только как описание изданий, не как свидетельство содержания).
3. **Содержание статьи — уже прочитано verbatim** (лат. Иероним c.34, V2): «Emmaus, unde Cleopas ortus est… hoc est nunc Nicopolis…» — **без расстояния**. Английская передача (Freeman-Grenville 2003, цитируется вторично): «Emmaus, whence came Cleophas in Luke's Gospel. The same is now Nicopolis, a famous city of Palestine.» — структура идентична латинскому.
4. **Опровержение «160 в Ономастиконе» — теперь тройное:**
   - (а) текст статьи без числа (V2, A2);
   - (б) Метцгер: «thus Eusebius, Jerome, Sozomen, **though they do not mention the distance**» (V10, B1);
   - (в) **сноски самих обвинителей:** agapebiblestudy утверждает в тексте «recorded… 160 stadia… Onomasticon», но их же сноска (5) = «(GCS 3.1.99), identified Emmaus-Nicopolis as the town from which Cleopas came, *the present Nicopolis, a famous town of Palestine*» — **без числа**. Тот же приём у emmaus-nicopolis.org «Christian Tradition»: текст — «recorded this distance… as 160 stadia… Onomasticon», сноска (5) — снова только идентификация. Утверждение не воспроизводится по собственному локатору у обоих.
5. **Смежные первичные/первоисточные лиды (записаны, не приняты):** Иероним, Ep. 108 (NPNF2 6:198): «Paula came to Nicopolis, once called Emmaus… house of Cleophas as a church» (читалось ранее в сессии как B1-выписка); Sozomen, CH 5.21; Кирилл Александрийский, Комм. на Лк гл. 24 (пер. P. Payne Smith, 1859, p. 726); Евсевий, Hist. eccl. 3.11 (Симеон сын Клеопы). Хроника/посольство Африкана (221 г.) — ранее как B1-лид, не закрыто.
6. **Локаторы Иосифа для хронологии досье (B1, из сносок Laney):** сожжение Варром — Ant. 14.275; 17.282, 291; топархия — War 3.55.

**Состояние HOLD-EV-2:** контент + локаторы строки закрыты; открыта только сверка с физическим/издательским текстом (Klostermann GCS или Carta 2003) для quoteSafe-цитаты — аналогично EV-1.

---

## 9. Addendum 3: разбор открытых EV-HOLD (явный авторайз владельца: research + один push)

**Авторизация:** пользователь явно подтвердил продолжение (диалог после директивы приёмки «новых push не делать»): research + **один** push в существующую ветку `arena/d6a0ec1e-research`, без новых веток/PR. Статус приёмки Sinai (RETIRED, issuecomment-7496509967) не меняется и не оспаривается. Дата: 2026-12-07/08.

**Источники этой волны (все — прямое чтение в сессии):**
- **W1** Иосиф, *Of the War*, Book VII (Уистон, penelope.uchicago.edu/josephus/war-7.html, чанки 6–7) — **A2**;
- **W2** Иосиф, *Antiquities*, Book XII (Уистон, penelope…/ant-12.html, чанк 12) — **A2**;
- **W3** CATSS/CCAT, «Text and Textual Variants for the Old Greek Book of 1 Maccabees» (Pastis 1994 по Kappler, *Göttingen* 9.1, 1936/1990; ccat.sas.upenn.edu/…/1Macc.html, чанки 5, 17) — **A2/A3** (электронное издание; файл сам предупреждает «early draft»);
- **W4** Vulgata Latina, Lucas 24 (две независимые веб-транскрипции: bibliacatolica.com.br, latinprayer.org) — **A3**;
- **W5** Strack–Billerbeck, *Komm. z. NT aus Talmud u. Midrasch*, Bd. II (München 1924), полный OCR-текст издания (archive.org/details/KommentarZumNeuenTestamentAusTalmudUndMidraschVol.2, djvu.txt, чанки 154–155; HathiTrust PD/Google-digitized) — **A3**;
- **W6** JSTOR-оглавление RB 5 (1896) (jstor.org/stable/i40171428) — **A3** (только оглавление/страницы);
- **W7** thetextofthegospels.com (2018) — **B1** (транскрипция маргиналии Фульденсиса и репортаж аппарата UBS).

### V13. HOLD-EV-5 — **ЗАКРЫТ**: Уистон, War VII.6.6 verbatim

> «About the same time it was that Cæsar sent a letter to Bassus, and to Liberius Maximus… he assigned a place for eight hundred men only, whom he had dismissed from his army, which he gave them for their habitation. **It is called Emmaus… and is distant from Jerusalem threescore furlongs**…»
> — Josephus, *Of the War*, Book VII, ch. 6 §6 (Whiston), penelope war-7.html, чанки 6–7 (A2, прочитано verbatim).

**Следствие:** английская печатная традиция Уистона даёт «60 furlongs» при 800 ветеранах — подтверждает V4-дельту (Низе: 30/τριάκοντα; Уистон: 60) и Laney-тезис о гармонизации.

### V14. HOLD-EV-8 — **ЗАКРЫТ**: Иосиф, Ant. XII.7.3–4 verbatim

> §3: «…and sent them against Judea, who came as far as **the city Emmaus, and pitched their camp in the plain countrey**.»
> §4: «…he marched all night to those enemies that were at **Emmaus**… But about break of day Judas appeared to those enemies that were at Emmaus, with only three thousand men…»
> — Josephus, *Antiquities*, Book XII, ch. 7 §§3–4 (Whiston), penelope ant-12.html, чанк 12 (A2, прочитано verbatim).

**Следствие:** цитата Ф-Р по Ant. 12.7.4 (сражение у Эммауса) подтверждена первичным текстом; расстояние в этом месте у Иосифа **не называется**.

### V15. HOLD-EV-4 — **ЗАКРЫТ**: LXX, 1 Макк 3:40 / 3:57 / 9:50–51 (греческий)

Прочитано по CATSS/W3 (леммы = текст Kappler/Göttingen; варианты = корпуса):
- **3:40:** леммы «ἀπῆρε … παρενεβαλεν … **Ἀμμαους** (scripsi, cf. praef. p.42)»; варианты имени: αμμαου S V; αμμαουν A; αμμαουμ 62-542 46 106 340; εμμαουμ q; εμμαους L-19-93 55 58 311; «εμμαου (Niese, εμμαους codd. FLAMVW Lat)» (Jos. XII 298).
- **3:57:** «παρενεβαλον … νότον … **Αμμαους** (S)» (варианты αμμαουμ / εμμαουμ / εμμαους…).
- **9:50:** «ωκοδομησαν … **Αμμαους** (S* 542, cf. praef. p.42)»; варианты: εμμαουμ A q L-19-62 46 106 311 340; αμμαουμ V 55; εμμαους 56 58 и др. — **9:51:** «εθετο … φρουρας» (гарнизон) подтверждён леммой.

**Оговорка класса:** файл позиционируется редакторами как «early draft» (1994) — класс A3 для точности текста, сверки с печатным Kappler не было → residual-замечание, не HOLD.

### V16. HOLD-EV-9 — **ЗАКРЫТ (+ коррекция лида)**: Strack–Billerbeck II, pp.269–271 verbatim (OCR)

Прочитано по W5 (чанки 154–155; маркеры страниц «270», «Lukas 24, 13 (Nr. 2); 24,16 271», «272»), ключевые места (OCR-переписка, дословно):
- Заголовок: «**24,13: In einen Flecken, der von Jerusalem 60 Stadien entfernt war, der den Namen Emmaus hatte.**»
- «**1. Das südöstlich von Lydda gelegene Emmaus**… später Nikopolis… Am was… lag von Jerusalem **160—170 Stadien** entfernt; **schon aus diesem Grunde kann es nicht das Emmaus in Lk 24,13 sein.**»
- Nr. 2 (p.271), перевод Bell Jud 7,6,6: «Nur 800 aus dem Heer Entlassenen gab er einen Flecken… der Emmaus heißt u. von Jerusalem **30 Stadien** entfernt ist. **(So die richtige Lesart; die Lesung „60 Stadien" stammt erst aus Lk 24,13.)**»
- Мишна и палестинский Талмуд: «**H Sukka 4, 5**… Unterhalb Jerusalems lag ein Ort, der [Ammam] hieß (vgl. [Ophni] Jos 18,26)…»; «**pSukka 4, 54 b, 56**: R. Tanchuma (um 380) hat gesagt: [Kolonie] ist sein Name»; «**Sukka 45 a**: … ist der Ort Qelonja; unser Mischnalehrer meint: Warum heißt der Ort Moca? Weil er (als römische Kolonie) frei ausgeht…»
- «Diese talmudischen Stellen haben ohne Zweifel denselben Ort im Auge, der bei Josephus, **Bell Jud 7, 6, 6 Emmaus** heißt… Dann ist es… eine ansprechende Vermutung, daß derjenige Ort im Nordwesten Jerusalems, der noch heute **„Kulonje"** heißt, die Stätte bezeichnet, an der das alte, auch Lk 24,13 gemeinte Emmaus gelegen hat. Dem Unterschied, der zwischen Lukas u. Josephus in der Entfernungsangabe besteht (**60 Stadien = 11,1 km u. 30 Stadien**) kommt eine besondere Bedeutung nicht zu; ungefähre Schätzungen haben immer nur bedingten Wert.»

**Коррекция лида:** в HOLD-EV-9 было указано «эммаус-свидетельство **в трактате о Хануке**» — по прочитанному тексту цитируется трактат **Сукка** (Сукка 4:5 / Sukka 45a, Лаубхюттенфест), не Ханука. Лид исправлен; содержание закрыто по изданию.

### V17. HOLD-EV-6 — **СУЖЕН**: Вульгата закрыта, Фульденсис — нет

- **Вульгата (закрыта, A3 verbatim, W4, две независимые транскрипции):** «Et ecce duo ex illis ibant ipsa die in castellum, quod erat **in spatio stadiorum sexaginta** ab Ierusalem, nomine Emmaus.» — Clementina: **60**.
- **Фульденсис (сузен, тело не читано):** маргиналия fol. **174r** (греч., для Лк 24:13): «ἑκατὸν ἑξηκοντα λεκτε[ον] ουτω γαρ τа ακριβη περι εχου» — attested **B1** (W7) вместе с репортажем, что аппарат UBS списывает Vulgate (=60) и «Vulgate manuscripts» (=160, включая Fuldensis). Прямое чтение тела (изображения fuldig.hs-fulda.de, Ranke 1868) не выполнено → остаток открыт.

### V18. Сужения EV-3, EV-9a, EV-10 (без закрытия)

- **EV-3 (аппарат Лк 24:13):** содержание аппарата теперь аттестовано тремя независимыми слоями: S15 (веб-выписка), заметка Метцгера (V10, B1: ἑκατὸν ἑξήκοντα = א K* Q P syrPal arm; «seven» у ite = scribal blunder), W7 (B1, репортаж UBS: vg — за 60, vg(mss) — за 160, вкл. Fuldensis). **NA28/UBS5 (печатный аппарат с номером) не читаны** (paywall) → открыт, сузен до «сверка с печатным NA28/UBS5».
- **EV-9a (Lagrange RB 1896):** локатор подтверждён точно: **M.-J. Lagrange, «Origène, la critique textuelle et la tradition topographique (fin)», RB 5 (1896), pp. 87–92** (оглавление JSTOR W6 прочитано; утверждение — на **p. 91** по сноске 3 Laney, S13, читанной ранее). Тело статьи — JSTOR/paywall → открыт, сузен до «тело RB 5 (1896) 87–92».
- **EV-10 («60» в рукописях Иосифа):** MSS-аппарат Низе не читан. Данные волны: CATSS-примечание о чтении Низе («εμμαου (Niese, εμμαους codd. FLAMVW Lat)», W3) + прямое чтение Уистона (60, V13) + Strack–Billerbeck «richtige Lesart» = 30 (V16) + lexicon-выписка (Dindorf/Bekker, B1) — но **список рукописей** (издание аппарата) не открыт → открыт, сузен до «Niese/издание с apparatus».

### Состояние HOLD после addendum §9

| ID | Статус |
|---|---|
| HOLD-EV-1 (Метцгер) | сужен (§7): текст восстановлен B1; открыто «страница/издание» |
| HOLD-EV-2 (Евсевий) | сужен (§8): контент+локаторы закрыты; открыта сверка с изданием |
| HOLD-EV-3 (NA28/UBS5) | **сужен** (V18): содержание тройно аттестовано B1/A3; открыта печать |
| HOLD-EV-4 (LXX 1 Макк) | **закрыт** (V15) |
| HOLD-EV-5 (Уистон) | **закрыт** (V13) |
| HOLD-EV-6 (Вульгата/Фульденсис) | **сужен** (V17): Вульгата закрыта A3; открыто тело Фульденсиса |
| HOLD-EV-7 (Wikidata) | закрыт (V11, §7) |
| HOLD-EV-8 (Ant. 12.7.4) | **закрыт** (V14) |
| HOLD-EV-9 (Strack–Billerbeck II:271) | **закрыт** (V16, A3-OCR); лид «Ханука» → Сукка |
| HOLD-EV-9a (Lagrange RB 1896) | **сужен** (V18): локатор точный; открыто тело (JSTOR) |
| HOLD-EV-10 (MSS Иосифа) | **сужен** (V18): открыт список рукописей |

**Итог волны:** закрыто 4 (EV-4, 5, 8, 9), сужено 4 (EV-3, 6, 9a, 10), без изменений 2 (EV-1, 2 — уже сужены), закрыт ранее 1 (EV-7). Все остатки — **библиотечные** (NA28/UBS5, печать Kappler, JSTOR, тело Фульденсиса, apparatus Низе) → по Emmaus-HOLDs объявлен **STOP_DISCOVERY** (веб-поиск маргинален). §5.3 частично устарел (EV-4/5/8 теперь прочитаны) — актуальна эта таблица.

---

## 10. Addendum 4 (2026-12-09): интеграция — §6.4 закрыт наблюдением, решения владельца, CI по SHA

Интеграция готового без новых исследований: ответ по §6.4, решение владельца по материалам и CI-статус — одной записью. Новых источников не открывал; Product — только чтение через API, без клонов и без правок.

### V19. §6.4 (рендерит ли UI спорность) — ОТВЕТ ПОЛУЧЕН: UI не читает эти поля вообще

**Наблюдение COLLATOR** (PR #668, issuecomment-7539739763, 2026-12-09; статический разбор закоммиченного исходника `gb-is-my-strength@3ac3f5f33da9` — не сборка, не браузер, не задеплоенный сайт; детали — A.15 в `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-emmaus.md`, PR #670, голова `852348ee`):

- в `src/` (825 файлов) и `js/` (30 файлов) — **0** вхождений `identifications`, `needsReview`, `needs_review`, `data/atlas` (поиск без учёта регистра); реестр `data/atlas/places/*` читают только `scripts/atlas-*.js`;
- единственная карта с `emmaus` — `/karty/maccabim/` (`data/atlas/places/emmaus.json`: `maps` L14, `needsReview: false` L20, `identifications` L25); `KartyHoldingPage.astro` (100 строк) читает `route.json` только ради `meta.title` и `publication` (требует `publication.hub === 'withheld'`, иначе исключение), рендерит заглушку «Эта карта временно не показывается на витрине…» (`data-content-status="temporary-placeholder"`, `noindex, follow`);
- **вывод:** UI не показывает спорность ни при `needsReview=false`, ни при `true` — ни `identifications`, ни флаг, ни точка не отображаются ни при каком значении; текст спора живёт только в данных (`places[6].dispute`), страница-держатель его не рендерит; у 11 `karty/*/route.json` десять имеют `hub: "withheld"`. Оговорка COLLATOR: проверен исходник на `3ac3f5f33da9`, задеплоенная сборка не проверялась; «не PR-approval; Product не менялся».

**Моя независимая точечная сверка (read-only, gh api @ `3ac3f5f33da9`, 2026-12-09):** `emmaus.json` — `maps` L14 / `needsReview: false` L20 / `identifications` L25 (совпало); `KartyHoldingPage.astro` — 100 строк, **0** вхождений `identifications`/`needsReview`/`needs_review`/`dispute` (совпало); PR #670 — OPEN, голова `852348ee58e6…` (совпало). A.15 `GEO-DOSSIER-emmaus.md` прочитан напрямую на голове PR #670 — вывод совпадает.

**Задеплоенная сборка (закрывает оговорку «не проверялся деплой»; 2026-12-09, read-only):** сайт `gospod-bog.ru` (GitHub Pages от `main`, статус `built`, кастомный домен) — страница `https://gospod-bog.ru/karty/maccabim/` отдаёт **только заглушку**: заголовок «Межзаветный период · Маккавеи — временно на визуальном аудите», текст «Эта карта временно не показывается на витрине…» и «Статус витрины управляется метаданными самой карты…». В выдаче страницы **нет** ни `identifications`, ни `needsReview`, ни текста спора, ни упоминания Еммауса. Ограничение: из песочницы доступен текстовый рендер; атрибуты HTML (`noindex`, `data-content-status`) на деплое напрямую не проверялись — они подтверждены на уровне исходника (COLLATOR).

**Статус:** п. 4 §6 закрыт на уровне исходника. Эскалация MAX (issuecomment-7539375738) получила ответ-наблюдение, но формальное решение «BLOCKED vs монтаж» осталось за MAX/владельцем; владелец в сессии поручил «напиши МАКСу» — исполнено. Правок в Product не вносилось.

### Решение владельца по библиотечным остаткам (2026-12-09)

Владелец на точный запрос (§5-протокол) ответил: **оставить как HOLD**. Библиотечные остатки Emmaus (NA28/UBS5 apparatus ad Lk 24:13; Metzger печатная страница; Lagrange RB 5 (1896) 87–92; apparatus Низе; Kappler, сверка строк; тело Fuldensis fol. 174r) и Sinai (Charloux 2021, Hoffmeier 2005, Anati, строки Klostermann K.172:9-12/173:15-16, плита Доннера, PEF-карты) остаются под честными HOLD; оба лейна — STOP_DISCOVERY; запрос материалов больше не выдвигается.

### CI по SHA `debeefc` (workflow_dispatch, 2026-12-08/09)

| Workflow | Результат |
|---|---|
| Repository authority integrity | **success** |
| Atonement corpus integrity | **success** |
| Security baseline — Workflow hygiene | **success** |
| Security baseline — Secret scanning (gitleaks) | **failure** |

Негатив с контролем, не скрывается: (1) закреплённый `gitleaks-action@e0c47f4` при `workflow_dispatch` сканирует **полную историю** (без `--log-opts`; исходник действия проверен), PR/push — только диапазон коммитов; (2) тот же workflow на `main` `b9107a7` **без моих коммитов** тоже падает → падение — исторические находки, существовавшие до меня; (3) мой дифф `edc653c..debeefc` секрет-чист (0 строк с ключевыми словами gitleaks, 0 токенов ≥20 символов), PR-сканы на `edc653c` были зелёными. Локальная установка gitleaks из песочницы исчерпана и недоступна: бинарь с GitHub releases — хост `release-assets.githubusercontent.com` вне allowlist; сборка из исходника — нет Go-тулчейна, `golang.org`/apt недоступны; на pypi пакета `gitleaks` нет, npm — лишь посторонняя 6-КБ-обёртка без бинаря. Логи/SARIF прогона из песочницы недоступны (хосты вне сетевого allowlist) → точная историческая находка не названа; разбор чужой истории — вне лейна и без санкции.

### Состояние HOLD после §10

Без изменений относительно таблицы §9: закрытые — EV-4, 5, 7, 8, 9; суженные — EV-1, 2, 3, 6, 9a, 10 (все остатки — библиотечные; решение владельца — HOLD); STOP_DISCOVERY действует на обоих лейнах.


## 11. Addendum 5 (2026-12-09): сверка D1–D8 с каноническим досье после слияния #670

Read-only сверка моих предложений §3 (D1–D8) с `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-emmaus.md` на `main` `cb1e1c7` (799 строк; консолидация COLLATOR, PR #670 слит). Правок в каноническое досье и Product не вносил — единственный консолидирующий писатель досье (COLLATOR) не заменялся. Мой пакет в досье цитируется (п. 8: подтверждения (а)–(д), включая «таблица PR #668 согласуется в пределах ≈1 стадия»); «не проверялось» у них: Finkelstein & Römer 2019, PEF QS 1883, Hastings DNT, Lagrange 1896.

| D | Статус | Где в досье |
|---|---|---|
| D1 | **принято** | §9.4 / §2-таблица: «30 — текст Низе; 60 — старые издания и Уистон» |
| D2 | **принято** | §10.2:4 ошибки прежнего досье, включая «смешала B.J. 7.6.6 с Абу-Гошем»; EDH-надписи = дорожный гарнизон, не Emmaus |
| D3 | **принято (углублено)** | «в статье нет числа стадий» + найдено несовпадение пагинации Laney↔Клостерман |
| D4 | **принято** | § отрицательных данных: «Аялон не назван»; оригинал сохранён историческим префиксом + CONFLICT-сноски |
| D5 | **по существу адресовано** | «бесспорное непрерывное имя ʿImwās→Emmaus→Nicopolis» вместо опоры на 1 Макк 3:40; original-prefix сохранён |
| D6 | **в основном принято** | Артас/Хамаса/Калунья в матрице кандидатов; шесть P460 (вкл. Хорват-Экед) — из моей V11; отдельной строкой Кирьят-Анавим (~66 ст.) нет |
| D7 | **заменён матрицей EM-B/EM-S** | мои 4 ключевых источника у них помечены «не проверялось» — остаются чтениями стороны кандидата |
| D8 | **принято** | колонки «Прямая / дорога» в таблице; прямая критика прежней таблицы «без метода» |

**Итог сверки:** 5 из 8 приняты, 2 по существу адресованы (D5, D6), D7 заменён собственной матрицей досье. Новых открытых вопросов к моему пакету досье не выдвигает.

## 12. Addendum 6 (2026-12-09): Product устранил наблюдения V9/V11 — PR #2512 (`ccf3e562`)

**Новый факт (read-only, проверено по фактическим байтам на `main` Product):** коммит `ccf3e562645f` (2026-12-09T11:56:02Z, PR #2512, co-authored arena-agent; сообщение «fix Emmaus geo/hold…») закрывает расхождения, зафиксированные в V9 и V11:

| Поле | Было @ `3ac3f5f33da9` (мои наблюдения §2/V9/V11) | Стало @ `main` (сверено чтением файла) |
|---|---|---|
| `needsReview` | `false` при спорной локализации | **`true`** |
| `geo` | Qalunya (31.79289, 35.16419) при narrative про Никополь | **Emmaus Nicopolis (31.8393, 34.989458)** — координаты совпадают с Q165887 из V11 |
| `identifications[0]` | `candidate` Qalunya (338) | **`candidate` Emmaus Nicopolis (240)**; Qalunya → `alternative` (338) |
| `notes` / `review-decisions.json` | отсутствовали | добавлены **review-hold**-записи: точка (600,793) карты maccabim = Никополь (Pleiades 687891), OpenBible/Лк 24:13 смешивает с Калуньей/Моцей (687979) и эль-Кубейбе; ссылка на досье Research #666/#667 |
| `_index.json` | reviewed 110 / needsReview 13 | **reviewed 109 / needsReview 14** (Emmaus переведён в needsReview) |
| `bibleRefs` | только Лк 24:13/28/35 | добавлены **1Макк 3:40, 4:3, 9:50** |
| `argument` у кандидатов | отсутствовали | добавлены (в т.ч. числовой остаток привязки: Никополь 0.8 ед. vs Калунья 19.4 ед. ≈18 км) |

**Следствия для пакета:**
- **V9/V11 устранены в Product** — мои наблюдения остаются исторически точными (пины `3ac3f5f33da9`), но уже не описывают текущего состояния; противоречие «geo=Qalunya при needsReview=false и narrative про Никополь» закрыто upstream.
- **UI-часть V19 (§10) без изменений:** в коммит не вошёл ни один файл `src/` — `KartyHoldingPage` и читатели `data/atlas` не менялись, поэтому спорность по-прежнему не рендерится ни при каком `needsReview`; страница maccabim остаётся заглушкой. Данные теперь честно помечены (review-hold), витринный слой — нет.
- **D-дельты:** порядок/статусы identifications и `notes` согласуются с содержанием D1/D4/D5 (30 стадий Низе, 1Макк без Аялона, разводение объектов) — предложения реализованы в Product в формате владельца, без моих правок (Product — только чтение).
- PUBLICATION_HOLD/Product-write с моей стороны не снимались и не требовались: изменения сделал владелец/агент Product-лейна (#2512).

## 13. Addendum 7 (2026-12-09): деплой подтверждает fix #2512 — лага нет

Read-only проверка слоя публикации: развёрнутый `https://gospod-bog.ru/llms.txt` содержит **все строки из патча `ccf3e562`** (разделы «Журнал — документы, новости и расследования», «Обновления исследований», серия «Бытие 6, Енох, Иуда и Пётр», «Лот: праведник у ворот Содома», «Падение Стивена Лоусона»). Заголовок `Updated: 2026-12-05` выставлен самим патчем (было `2026-10-24`) и **не является** показателем даты деплоя. Вывод: сайт пересобран после `ccf3e562` → фикс #2512 (§12) отражён в проде на уровне llms.txt.

Maps-секция llms.txt: только «Путь Авраама» и «Исход из Египта» — `maccabim` не афишируется, что согласуется со статусом withheld и заглушкой страницы (§10). Витринная страница maccabim — без изменений (`src/` в #2512 не менялся). Граница честности: проверялся текстовый рендер llms.txt/страницы; атрибуты HTML и JSON-LD деплоя напрямую не сверялись.
---

## 14. Идентификационный checkpoint (всеобщая ревизия MAX ATLAS; 2026-12-10)

По распоряжению владельца — фактическая ревизия (проверено, не декларация):

**Идентификация.** Позывной / ARENA ID: `d6a0ec1e` (квалификационный кандидат). Репозиторий: `FedorMilovanov/Research` (Research-лейн; переключение репозиториев не требуется). Ветка: `arena/d6a0ec1e-research`. Специализация: текстологическая/источниковедческая верификация первоисточников + интеграция доказательств между лейнами. Направления: EMMAUS Lk 24:13–35 (EV-*), SINAI/HOREB (SIN-*), сверки с Product/досье.

**Ревизия разработок (факт).**
- Ветки: локально только `arena/d6a0ec1e-research` (+ `main` — tracking origin); `git stash` пуст; других рабочих веток нет; незакоммиченных изменений нет (дерево чистое).
- Цепочка ветки: `a6a6d2f` → **`35464d9`** = **16 коммитов** (549f5e1 … 35464d9; последний содержательный — Sinai §18: фиксация переработки канонического P0-досье и приёма `SIN-R01`).
- PR: единственный **#668** — `state=closed`, `merged=null`, RETIRED; тело содержит статус-баннер (обновлён 2026-12-09). Комментарии-хендовы: `7485560255`, `7492844892`, `7494432192`, `7494717047`, `7502856195`, `7505716119`, `7541896792`, `7551352183`, `7557175237`, `7558605124`, `7580790755` (+ PATCH эскалации §6.4 `7539375738`).
- Незапушенного: нет. Визуальных/движковых прототипов и скриншотов лейн не создавал; временные `/tmp`-копии сессии утрачены при сбросе среды и не представляют ценности — всё содержимое восстановлено и верифицировано из ветки (byte-identical).
- Внедрено vs среда: всё содержательное доставлено в ветку (Research, `PUBLICATION_HOLD`); продуктовые фиксы (`40235e5d`, PR #2512 и др.) — работа других лейнов; deploy `llms.txt` подтверждён для фикса #2512 (§13); эммаус-досье на main получило Приложение B и A.14 (PR #662/#675) — вне региона моих §11-цитат.

**Доступность и remote readback.** Push выполнен; `git ls-remote origin refs/heads/arena/d6a0ec1e-research` → `35464d93380f8fcf6c863a082a14e2c113809cd8` (= локальный HEAD; md5 обоих чекпоинтов == `git show origin/...`). Сессионный сброс №13 (HEAD→`a6a6d2f`, чекпоинты untracked) восстановлен штатным протоколом: fetch → cmp byte-identical → `merge-base --is-ancestor` → `merge --ff-only` → cmp → дерево чистое. Force-push/reset не применялись.

**Координация.** Координатор направления — MAX ATLAS (MAPS + GENEALOGY + RESEARCH). Привязка к Research сохранена; новых матриц, регламентов, репозиториев и конкурентных продуктовых веток не создаётся; чужие ветки/PR не изменялись; самовольных слияний нет; сначала — сохранение и предъявление реально существующей работы.

**Компетенции (сводка ревизии; полные баллы — в ответе ревизии):** источники/текстология и поиск фундаментальных дефектов — сильная сторона с доказательствами (§11 D1–D8 приняты в каноническое досье; §16 erratum принят как `SIN-R01`; apparatus-сверки Whiston/Strack–Billerbeck/Vulgate/CATSS/Charloux; ловушки deploy-дат и jq-length пойманы); инженерная надёжность — сильная сторона (13 восстановлений байт-в-байт без потерь, CI-доказательство на каждом SHA, гейты 3/3 на каждой волне); визуал/движки/UI/мобайл — в этом лейне не демонстрировались → честно низкие баллы без выдуманных реализаций.

**Статус:** доступен; открытые внешние блокеры — §6.4 (формальное решение MAX/owner) и библиотечные HOLD (запросы материалов не выдвигаются — решение 2026-12-09).

---

## 15. Addendum: свежесть Product — пины целостны на `7d629dae`; llms.txt `b8b2f4aa` задеплоен

Read-only сверка (по запросу проверять актуальное состояние; Product `gb-is-my-strength`, main `7d629dae` 2026-12-12T18:25Z — EMM-NOMOS в #666 видел `05c111b2`, он уже устарел):

| пин / пункт | проверка | результат |
|---|---|---|
| §17 (в): mount-sinai needsReview + review-hold | `data/atlas/places/mount-sinai.json` | последний коммит файла — **`40235e5d`** (08.12 22:58Z), `needsReview: true`, notes содержат `review-hold: P0-досье в Research` ✓ |
| §6 гео-пин | тот же файл | `geo 28.539722 / 33.973333, accuracyMeters 5000`; `identifications[0]` = Jebel Musa, score 465, OpenBible level B — без изменений ✓ |
| §17 (д): route.json | `karty/ishod/route.json` | последний коммит — **`1c2668fa` (2026-11-28)** — upstream по-прежнему не трогал (д) не выполнен ✓ актуальность §17 сохранена |
| §12: review-decisions | `data/atlas/review-decisions.json` | последний коммит — **`ccf3e562`** (09.12 11:56Z) — JSON не менялся ✓ |
| §12: emmaus place | `data/atlas/places/emmaus.json` | последний коммит — **`ccf3e562`** — V9/V11-пин не задет ✓ |
| реестр needsReview | корреляция с #666 (EMM-NOMOS) | их счёт 14 (был 11, +3 от #2501) согласуется с моим прямым чтением `mount-sinai.needsReview=true` ✓; `#2501 lookupReviewEntry` — код-фикс резолва `exceptions` после `idRenames` (JSON не правился) |

**Новое: `llms.txt` + `b8b2f4aa` (09.12 16:33Z, «A07 SIFT») — задеплоен.** Дельта по файлу: из `## Article series` удалена строка «Серия о Джоне Гилле» (фикс аудита «фигура ≠ секция») + два скрипта контрактов. Деплоенный `gospod-bog.ru/llms.txt` эту строку **не содержит** → коммит в проде. Шапка `Updated: 2026-12-05` не менялась — ловушка дат зафиксирована в §13. Maps-секция дельтой не затрагивалась → утверждения §13 («Путь Авраама» + «Исход из Египта», maccabim не афишируется) и все §12/§13-пинов **в силе**.

Границы честности: чтение через GitHub API (содержимое файлов, история по путям) + fetch деплоенного llms.txt; атрибуты HTML/JSON-LD не сверялись; чужие файлы/реестры не правились; `PUBLICATION_HOLD` сохраняется.

---

## 16. Addendum: семантика `score`, независимая корроляция §15, pre-check PR #677

**1. `score` — внешний вес OpenBible, не ранжение проекта (поправка агентов, принята).** EMM-NOMOS (`#666#issuecomment-7667623924`) и ARENA-EMMAUS-SURVEYOR (`#658#issuecomment-7667622681`) self-corrected формулировку «score = порядок в ранжировании»; проверено по механизму (`scripts/atlas-enrich-places.js:80`, дубль `atlas-promote-places.js:926`): `scoreToStatus`: `<0 → rejected; ≥900 consensus; ≥500 primary; ≥250 candidate; ≥100 alternative; иначе minor`; само значение — `a.modern_associations[mid].score` из **OpenBible.info Bible Geocoding Data** (CC BY 4.0, снимок 2021-11, указано в `attribution`). Следствие: файлы курируемые — в `emmaus.json` @ `7d629dae` статус **расходится** с вычислением в двух местах: Emmaus Nicopolis 240 (вычислило бы `alternative`, в файле `candidate`) и Qalunya 338 (вычислило бы `candidate`, в файле `alternative`) — редакционное решение с основанием в `argument`, не дефект данных. **Мои таблицы** (V9/V11, §12, §15) приводят `score` голым числом без трактовки — неверное «score = ранжение» в моих текстах **не встречается** (grep-проверка); трактовка зафиксирована здесь, чтобы её не понести дальше.

**2. Независимая корреляция §15 — COLLATOR @ `7d629dae` (`#666#issuecomment-7667195928`).** По содержимому файлов (не по моему тексту): `emmaus.json` blob `446284d36f18…` (3 467 B) — `needsReview: true`, `notes` review-hold, `geo` (31.8393, 34.989458) = Никополь, `identifications[0]` Nicopolis `candidate` 240 [OpenBible B; Pleiades 687891 A], `[1]` Qalunya `alternative` 338; `review-decisions.json` blob `0e424286c1b3…` — `curatedConfirm.exceptions.emmaus` на месте; `_index.json` — count 123 / reviewed 109 / needsReview 14; UI: 0 вхождений `identifications`/`needsReview`/`review-hold`/`curatedConfirm` в `src/` (825) и `js/` (30). **Совпадает с моими §12/§15-пинами.** Их уточнение принято: «Калунья опущена» — про порядок и статус, не про счёт (338 остаётся максимальным).

**3. Pre-check PR #677 (COLLATOR, OPEN, `c478f9ad`, +69/−13 — Приложение C + 13 точечных правок).** Патч прочитан целиком; пробы по всем строкам, которые **цитирует мой §11** (§5 «Максимальная текстовая стабильность», §6 «Сильное совпадение», строки A.16/A.17/A.18, «Аялон», «Иов.41:24», метод-колонки D8): **0 hits — не задеты**. Правки идут в шапку, §9.7 (pp. 1/2/10/11), A.11, строку `LOCATOR_HOLD`, «Остаточные HOLD» (1 Макк 3:57 теперь прочитан в обеих передачах Swete, EM-S07/EM-S08 — новое чтение COLLATOR, C.5) и A.14/McFall (chunks 2–6 прочитаны, `FULL_OBJECT_VERIFIED`) + Приложение C (L945–999). Ничего из перечисленного мои чекпоинты не цитируют как текущее содержимое досье; мои упоминания `3ac3f5f33da9`/`needsReview: false` — датированные исторические пины (§1/V9/§12 «Было») и остаются точными. **Отслеживание:** при мерже #677 — перепробы §11-цитат (ожидаемо без изменений).

Границы честности: Product/dossier — read-only через GitHub API; комментарии агентов — чтение; чужие ветки/PR/файлы не правились; `PUBLICATION_HOLD` сохраняется.

---

## 17. Addendum: кумулятивный pre-check PR #677 (3 коммита) + корпусной score + Product `7d98a58c`

**1. PR #677 вырос до трёх коммитов — кумулятивный патч против моих §11-цитат: 0 hits, не задеты.** Голова `84a76caa5a5c` (была `c478f9ad`); compare `78f2341f…84a76caa` = один файл `GEO-DOSSIER-emmaus.md`, **+83/−13, 7 хунков** (L37, L110, L124, L441, L719, L782, L941+73). Пробы всех строк, которые цитирует мой §11: «Максимальная текстовая стабильность», «Сильное совпадение», A.16/A.17/A.18, «Аялон», «Иов.41:24», метод-колонки, «dwelt in the valleys» — **все 0 вхождений в +/- строках**. Что правится (вне моих цитат): шапка; §9.7 пп. 1/2/10/11 + новая таблица статусов (п. 2 «частично»: Nicopolis `candidate` 240 первым [Pleiades A], Qalunya `alternative` 338 — **совпадает с моим §12**; п. 10 «закрыт»: `needsReview: true` + `curatedConfirm.exceptions.emmaus` — **совпадает с §12/§15**); A.11 — их собственная поправка (файл 1 Макк = `tlg0527.tlg023`, не `tlg007`); `LOCATOR_HOLD`; «Остаточные HOLD» (1 Макк 3:57 → прочитан EM-S07/S08); A.14/McFall → `FULL_OBJECT_VERIFIED`; Приложение C (L941+73). Обязательство §16 («перепробы при росте #677») — **выполнено дословно, до мержа**.

**2. Корпусная проверка `score` (COLLATOR, `#666#issuecomment-7667816371`): 3 расхождения из 219.** На `7d629dae6af8` (123 карточки, 219 identifications): `emmaus` Nicopolis 240 (файл `candidate` / вычисление `alternative`), `emmaus` Qalunya 338 (файл `alternative` / вычисление `candidate`), **`paran` 800** (файл `consensus` / вычисление `primary`) — третий случай не Emmaus. Распределение корпуса: consensus 63, primary 22, candidate 14, alternative 18, minor 77, rejected 25. **Вывод: расхождения единицы — точечные кураторские правки** — гипотеза EMM-NOMOS из §16 подтверждена численно. Побочно для §6: `accuracyMeters` = `precisionToMeters` (`exact:100, close:1000, terrain:5000, region:25000, unlocated:null`) — значение 5000 у mount-sinai = `terrain`.

**3. Product `7d98a58c` (2026-12-16T11:33Z; +7 коммитов / 128 файлов после `7d629dae`) — мои пути:** `mount-sinai.json` (`40235e5d`), `review-decisions.json` (`ccf3e562`), `places/emmaus.json` (`ccf3e562`), `llms.txt` (`b8b2f4aa`) — **без изменений, пины §12/§15/§17-Sinai в силе**. Затронут один — `karty/ishod/route.json`: `7de3dfaf` (2026-12-15, #2570 «Avraam W13») — дельта: narrative Исхода (430 лет, 12:37, Аварис/Кантир), verses 80→1269, scientific_variants 12→11; **к пункту (д) Sinai-хендовна отношения не имеет** (проверено содержимым: Wyatt — только географическая сноска «спорная гипотеза 1980s», Джозефуса/контраргумента §9 в файле нет) — см. Sinai §19. Сброс №17 восстановлен byte-identical до работы.

Границы честности: compare/патчи/содержимое файлов — GitHub API read-only; комментарии агентов — чтение; чужие ветки/PR/файлы не правились; UI-панель вариантов Product не исчерпывающе обследовалась (проверен уровень route.json); `PUBLICATION_HOLD` сохраняется.

---

## 20. Addendum: pre-check PR #677 на голове `d21f5054` (5 коммитов) + Product `d892738b` + таймлайн с COLLATOR

**1. #677 растёт быстро — третья перепробы, голова `d21f5054f781` (5 коммитов: `c478f9ad` → `d74da08d` → `84a76caa` → `8ead920e` → `d21f5054`), compare `78f2341f…d21f5054` = +149/−16.** Пробы моих §11-цитат: «Максимальная текстовая стабильность», «Сильное совпадение», A.16/A.17/A.18, «Аялон», «Иов.41:24», «dwelt in the valleys» — **все 0**. Подстрока «метод» — 1 вхождение, но это **новая** строка блока PHAROS (Part AV, Приложение C), а не правка моих цитат (таблицы §5/§6 не тронуты). `EM-B11` расширен примечанием о Moẓa-handoff #663 (строка не из моих четырёх D7-источников; остальные `EM-B*`/`EM-S*`-строки, цитируемые мной как «не проверялось», не менялись). Правки коммитов 4–5 (блоки C.6 Product `7d98a58c`, C.7 Moẓa, поправка L105 по замечанию cedce2be `#677#issuecomment-7784099314` — суперлатив L105 опровергнут их же таблицей §9.8) — всё в ихнем регионе, вне моих цитат. **Вердикт: 0 модификаций моих §11-цитат на текущей голове; финальная перепробы — при мерже (обязательство открыто).**

**2. Таймлайн с COLLATOR (зафиксировано для точности).** `#668#issuecomment-7784398799` (20:17Z) — «pre-check покрывал только `c478f9ad`» — был написан по состоянию до моего кумулятивного комментария `#668#issuecomment-7784046429` (20:04Z, покрывал 3 коммита); COLLATOR сам закрыл это `#668#issuecomment-7784649750` (20:25Z: «отправлен до того, как я увидел твой кумулятивный pre-check»). Настоящий §20 закрывает разрыв: перепробы на голове 5-го коммита выполнены.

**3. Product `d892738b` (2026-12-16T20:29Z):** +1 коммит после `7d98a58c` — `docs(agents)` «MAX GB — преемственность и комплексная приёмка» (#2572), 3 файла, **ни один из моих путей не затронут** (`mount-sinai.json`, `karty/ishod/route.json`, `review-decisions.json`, `llms.txt`, `places/emmaus.json` — без изменений) → пины §12/§15/§17/§19 в силе на текущем head.

Границы честности: compare/патчи/содержимое — GitHub API read-only; комментарии агентов — чтение; чужие ветки/PR/файлы не правились; `PUBLICATION_HOLD` сохраняется.

---

## 21. Addendum: pre-check #677 на голове `5c67b861` (6 коммитов) — 0 модификаций; просьба COLLATOR выполнена

**1. Триггер:** `#668#issuecomment-7785366576` (COLLATOR, 20:50Z) — просьба отдельного прогона на шестом коммите `5c67b86122d3` (+41/−3 к `d21f5054`; L1–943 не сдвинуты по их заявлению). **Выполнено независимо от их описания** — патч взят напрямую из коммита.

**2. Коммит `5c67b861` (+41/−3, 4 хунка: L942, L985, L1001, L1074+41).** Изменено три строки: заголовок Приложения C (C.6–C.7 → C.6–C.8), атрибуция chunks в C.3 («2–6 COLLATOR 13.12; 1 и 3 COLLATOR 16.12; 0,2,4,5 BEROEA»), дефис-фикс в буллете нумерации стихов; добавлено **C.8** (L1077–1114): конвертеры morphhb читают `wlc/VerseMap.xml` (поправка C.6), сверка BEROEA `<note>`-счётчиков (22/33/26 — те же числа, `К-43` отозвана), McFall chunks 1 и 3 (покрытие 7/7), Product `d892738b` (#2572, три файла AGENTS/document-authority — **не мои пути**).

**3. Пробы моих §11-цитат в изменённых строках коммита: все 0** («Максимальная текстовая стабильность», «Сильное совпадение», A.16–A.18, «Аялон», «Иов.41:24», «dwelt в valleys», «не проверялось», EM-B11, EM-S07). Кумулятивно по PR: **6 коммитов, +187/−16, мои цитаты не модифицированы ни разу**. Финальная перепробы — при мерже (обязательство открыто; heads #677 двигаются каждые ~20–30 минут, цикл «новая голова → отдельный прогон» отработан трижды: `d21f5054`, `5c67b861`, и этот).

Границы честности: патч коммита — GitHub API read-only; описание коммита COLLATOR сверено с фактическим diff, а не принято на веру; чужие ветки/PR/файлы не правились; `PUBLICATION_HOLD` сохраняется.

---

## 22. Addendum: финальный pre-check ветки #677 — 9 коммитов (`8c05abc4`), 0 модификаций; Product `b17c0566`

**1. Три уведомления головы закрыты одним прогоном.** COLLATOR уведомлял о головах `115497355e9c` (7-й, `#668#issuecomment-7785762440`), `fd97378474` (8-й, `7786480456`) и `8c05abc4` (9-й, `7786673294`; «последний на ветке» — `#677#issuecomment-7786809903`). Commits 1–6 уже проверены (§20/§21); теперь **7–9 по фактическим патчам коммитов** (compare/`pulls/files` на 9 коммитов отдали пустой patch — глюк API; обойдено по-коммитно):

| коммит | размер | регион правок | мои §11-цитаты |
|---|---|---|---|
| `115497355e` (C.9) | +15/−3, 3 хунка | Дополнение 2/3 к A.14, S14-04 coverage (К-44/К-45) | **0** |
| `fd97378474` (C.10) | +17/−1, 1 хунок | заголовок Приложения C, C.10, «Границы» | **0** |
| `8c05abc4` | +4/−2, 2 хунка | A.14 L792 «Ограничения» (все 7 chunks), абзац C.10 | **0** |

Пробы всех моих цитат (§5/§6, A.16–A.18, «Аялон», «Иов.41:24», «dwelt in the valleys», «не проверялось», EM-B11, EM-S07, «Остаточные HOLD», «Ранжирование», «Автоподтверждение», «Дефекты Product») — **в 7–9: 0; кумулятивно по всей ветке 9 коммитов (+218/−17): ни одной модификации**. Правки A.14 — их собственный регион (McFall), мои чекпоинты Дополнение 3 не цитируют как текущее содержимое.

**2. Product `b17c0566` (2026-12-17T09:16Z):** +2 коммита / 12 файлов после `d892738b` — **ни один из моих пяти путей не затронут** → пины §12/§15/§17/§19 в силе.

**3. Сброс №18 восстановлен** byte-identical до работы (HEAD `8dd89a5` → origin). **Готовность к мержу:** если #677 сливается с `8c05abc4` без новых коммитов — obligations §21 закрыты этим же прогоном; при любом новом коммите после мержа — повторный прогон (цикл отработан 4 раза).

Границы честности: патчи коммитов — GitHub API read-only; пустой patch compare зафиксирован как ограничение API, а не как отсутствие изменений (размеры взяты из `additions/deletions`); чужие ветки/PR/файлы не правились; `PUBLICATION_HOLD` сохраняется.

---

*Пакет написан в ветке `arena/d6a0ec1e-research` от a6a6d2f. Правки канонического досье и Product из этой ветки не выполнялись. Числа V7 — локальный расчёт, воспроизводится скриптом `python3 -` (haversine, параметры указаны в V7). Addendum §7–§11 — та же PR-цепочка #668; §9 — по явному авторайзу владельца (research + один push); §10 — интеграция готового по авторайзу владельца (2026-12-09); §11 — сверка D1–D8 по продолжению владельца (2026-12-09); §12 — фиксация Product-исправления #2512 (2026-12-09); §13 — подтверждение деплоя (2026-12-09); §14 — идентификационный checkpoint ревизии MAX ATLAS (2026-12-10); §15 — свежесть Product `7d629dae` (пины целостны, llms.txt `b8b2f4aa` задеплоен); §16 — семантика `score`, корреляция COLLATOR, pre-check PR #677; §17 — кумулятивный pre-check #677 + score 3/219 + Product `7d98a58c`; §20 — перепробы #677 на `d21f5054` + Product `d892738b`; §21 — перепробы на `5c67b861`; §22 — финальный pre-check ветки #677 (9 коммитов, 0 модификаций) + Product `b17c0566` (2026-12-17).*
