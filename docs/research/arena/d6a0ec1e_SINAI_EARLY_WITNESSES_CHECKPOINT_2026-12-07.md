# Кандидатский чекпоинт: Синай/Хорив — ранние свидетельства IV–VI вв. и статус традиции (узел «молчание ранних источников»)

**Позывной:** `d6a0ec1e` (ветка `arena/d6a0ec1e-research`)
**Дата:** 2026-12-07
**Задание:** CONDITIONAL (комментарий MAX в PR #668, проверенный HEAD `39703cc2`) — историческая география горы Синай/Хорив: история и аргументация конкурирующих локализаций (не геометрия Atlas). **Attribution сохранена в PR #668** (один Draft PR на кандидата); новых веток/PR не создаётся.
**Статус:** CANDIDATE CHECKPOINT. Не канонический документ, не второе досье, не снимает HOLD, не меняет реестры. Правки `GEO-DOSSIER-mount-sinai.md` и Product — только как дельты владельцу.
**Скоуп узла:** «молчание ранних источников» у Джебель-Мусы и тезис досье «непрерывная традиция с IV в.» — проверка по реальным первоисточникам (Onomasticon Евсевия/Иеронима, ранние паломнические тексты, историческая карта), позиция-за-позицией с разделением слоёв: наблюдение / датировка / авторская интерпретация / паломническая традиция / текстовая гипотеза.

---

## 1. Сверка стартового состояния (лично проверено)

| Проверка | Результат |
|---|---|
| Remote HEAD моей ветки | `39703cc2e0d8ae6ef133daaaa3508feb5ed8b834` = локальный HEAD (локальная ветка между сессиями была на базе a6a6d2f — восстановлена `merge --ff-only` до remote, без force/reset; рабочее дерево идентично) |
| origin/main | `a6a6d2fb055557e3d0c4ada0ceffd55bed95b0c2` (не двигался) |
| Открытые PR | конкурентных Sinai-PR нет; остальные — Emmaus/прочие (662/658/659/666/667/668/670 и др.) |
| Research-досье | `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-mount-sinai.md` прочитано целиком (P0; реестр `places/mount-sinai.json`; статус «review-hold в реестре снят будет после утверждения досье владельцем») |
| Atlas README | строка P0: `mount-sinai` — «owner-review» (README.md:45) |
| Product (read-only) | клон пере-создан после исчезновения между сессиями: **HEAD `56fb3ea2d09aa90dfacd148214f84e43b1c0ec63`** (новее контрактного якоря `e522af4…`; якорь достижим в depth-50 — сверено `git cat-file -e`). Прочитан `data/atlas/places/mount-sinai.json` |

**Наблюдения по Product (без правок):**
- `needsReview: false` при открытом owner-review в досье/README (обещанное снятие review-hold «после утверждения» — не дождалось утверждения; тот же паттерн, что у Еммауса).
- identifications: Jebel Musa `candidate` 465, Har Karkom `alternative` 103, Jebel Sin Bishar `minor` 89, Ras es Safsafeh 55, Jebel Serbal 54, Jebel Katerina… — **все sources level B (OpenBible.geo)**, никаких A-свидетельств.
- `sameAs`: openbible + **wikidata Q377485** (не проверен → HOLD-SIN-6).
- `notes`: «SUB-LOCATION: проверить parentId | parent-candidate: sinai (записи нет — место самостоятельное)» — открытая техническая задача Product.

## 2. Выбор узла и метод

Досье само указывает на узел: у Джебель-Мусы «слабость — **молчание ранних источников**», а первенство держится на «непрерывной христианской традиции с IV в. (Египерия, монастырь)». При этом **сам досье не цитирует ни одного раннего текста по локализации** (его источники для Мусы: Египерия — не прочитана в досье, обзоры Carta/Anchor, OpenBible). Незакрытый узел: **что именно говорят самые ранние сохранившиеся христианские географические/паломнические тексты (III–VI вв.) — и совпадает ли их география с «традицией Джебель-Мусы»?**

Метод: позиция-за-позицией (традиционная южно-синая / Аравия-Мадиан / Негев-Северный Синай), для каждой — слои: **наблюдение** (что текст фиксирует) / **датировка** / **авторская интерпретация** / **паломническая традиция** / **текстовая гипотеза**. Геометрия Atlas и подгонка маршрута — вне скоупа (по заданию).

## 3. Первичные чтения: Onomasticon Евсевия в латинской редакции Иеронима (A2)

Источник чтения: modern-English transcription of Jerome, *De situ et nominibus locorum Hebraicorum* (PL 23), updatedworks.com/jerome/de-situ-et-nominibus/ — тот же цифровой текст, что верифицирован для Еммауса (чанк 10). Локаторы чтения — номера чанков. Греческие line-локаторы оригинала (Klostermann) — из вторичной выписки (B1, HOLD-SIN-2).

**S1. Choreb (чанк 8, «Numbers and Deuteronomy Places: Choreb and Chennereth»):**
> «**Choreb, the mountain of God in the region of Madian, near Mount Sina above Arabia in the desert** (to which is joined the mountain and desert of the Saracens, which is called **Pharan**. But it seems to me that the same mountain is called by two names, now Sinai, now Choreb).»

**S2. Madian (чанк 14, «From Genesis — Places Beginning with M: Mambre, Madian, Moab»):**
> «**Madian, a city** so named from one of the sons of Abraham by Chetthura. **It is across Arabia toward the south in the desert of the Saracens, opposite the East of the Red Sea**: whence they are called Madianites, and the Madianite region. … But this is another city, of the same name, near the Arnon and Areopolis, of which now only ruins are shown.»

**S3. Sin (чанк 17, «From Exodus — Places Beginning with S: Soccoth, Sin»):**
> «Sin, a desert between the Red Sea and the wilderness of Sinai. For from this desert the children of Israel came to Raphidim, and from Raphidim into the desert of Sinai, **near Mount Sinai, where Moses received the tablets of the Law**. Scripture says that the desert of Sin is the same as Cades, but this is also according to the Hebrews. This, however, is not found in the Seventy Translators.»

**S4. Raphidim (чанк 16):** «Raphidim, a place in the desert **near Mount Horeb**, in which waters flowed from the rock, and which was named Temptation: **where also Joshua fought against Amalek near Pharan**.»

**S5. Sur Choreb (чанк 17):** «Sur Choreb, which is interpreted '**rock of Choreb**'.»

**S6. Cata ta chrysea (чанк 7):** «mountains rich in gold in the desert, **eleven stations distant from Choreb**, near which Moses is said to have written Deuteronomy.»

**S7. Отрицательное чтение (важно):** отдельной словарной статьи «Sinai-гора» с привязкой к местности **нет** — гора проходит только через статью Choreb и контекст статьи Sin. Статьи «Rhaithou/Раифа» в латинском Onomasticon **не обнаружено** (R-секция чанка 16 прочитана: Rooboth, Ramesse, Raphidim, Rathma, Remmon Phares, Ressa, Rammoth — без Rhaithou). Статьи «Pharan» отдельной в P-секции (чанк 16: Wells + Petra) **нет** — Pharan входит в состав статей S1/S4.

**Локаторы издания (B1, вторичная выписка, не читано в издании — HOLD-SIN-2):** Josephus *Ant.* 3.49; Onomasticon **172,12** (Евсевий) / **173,15-16** (Иероним, глосса «duplici nomine idem mons…») — по статье «‘And This Shall Be a Token to Thee’ (Ex. 3.12): Lapis Sinaiticus…» (researchgate, 2003).

### 3.1 Что это делает с досье (анализ, не правка)

1. **Ранний христианский газеттир (до/рано IV в.) не знает «Джебель-Мусы».** Он ставит Choreb/Sinai «in the region of Madian» + «above Arabia», где Madian = город «across Arabia toward the south… opposite the East of the Red Sea» (S1+S2), «сшивая» это с пустыней Pharan (S1/S4) — северо-западно-синайской ориентацией. Это **не** южно-синая традиция и **не** чистая Аравия: текст держит обе привязки одновременно (Madian-регион + Pharan).
2. **Тезис досье «непрерывная традиция с IV в. (Египерия, монастырь)» требует разбора на слои:** сам досье не показывает, что говорит Египерия (слой паломнической традиции — чтение запланировано, HOLD-SIN-3), а самый ранний географический текст (Onomasticon) даёт иную картину. «Непрерывность с IV в.» — гипотеза, а не показанное наблюдение.
3. **Слой «текстовая гипотеза»:** Иеронимова глосса «одна гора — два имени» (S1) есть авторская интерпретация IV в., а не наблюдение; у Евсевия (греч.) эта пара — «two mountains side by side» (B1, HOLD-SIN-2) — если подтвердится по изданию, расхождение Евсевий↔Иероним само по себе ценно для досье.
4. **Слой «наблюдение» для аравийской позиции:** Onomasticon — раннее **небиблейское** свидетельство ориентации Choreb к Мадиану (до Джебель-аль-Лавз и Wyatt). Оно не подтверждает конкретную вершину (ни Маклы, ни Мусы), но снимает тезис «Аравия — поздняя новация»: ориентация есть уже у Евсевия/Иеронима. Для позиции Негев/Северный Синай — свидетельство Pharan-связи (S1/S4).
5. **Граница доказательства:** ни одна из статей не даёт координат/дистанции для горы — аргументация локализаций не может опираться на Onomasticon как на «измерение».

## 4. Собственная гипотеза и протокол независимой проверки

**H1 (собственная, проверяемая):** «„Непрерывная традиция с IV в." для Джебель-Мусы — это непрерывность **монастырской топографии**, а не независимое географическое свидетельство о пике: ранние тексты (Onomasticon, Египерия, Антонин Мученик) привязывают событие к региону/монастырю, но не фиксируют пик независимо от монастыря.»

**Протокол (три независимых чтения):**
1. Египерия (Itinerarium, 381–384): называет ли она гору/пик и чем — прочитать оригинал (HOLD-SIN-3).
2. Онтонин Мученик (ок. 570): то же (HOLD-SIN-4).
3. Косма Индикоплост (ок. 545): то же (HOLD-SIN-5).
**Критерий фальсификации:** если ЛЮБОЙ из трёх текстов даёт независимую привязку пика (вне монастырской топографии) — H1 отвергается частично; если все три привязывают через монастырь/регион — H1 подтверждается в заявленных границах. Результат — отдельным разделом после чтений; заранее не декларируется.

## 5. HOLD (typed, открыты)

| ID | Что удерживаем | Класс | Закрытие |
|---|---|---|---|
| HOLD-SIN-1 | Физическое/издательское чтение Onomasticon (Klostermann GCS или Carta/Freeman-Grenville) — цитаты S1–S6 идут из modern-English transcription (A2) | A1–A3 | Чтение издания с line-локатором |
| HOLD-SIN-2 | Греческие line-локаторы 172,12 / 173,15-16 и тезис «Евсевий: две горы рядом» — только B1-выписка | A1–A3 | Чтение издания; сверка с researchgate-статьёй |
| HOLD-SIN-3 | Египерия, Itinerarium — текст о горе/монастыре не читан | A1–A3 | Прямое чтение критич. издания/перевода |
| HOLD-SIN-4 | Антонин Мученик — не читан | A1–A3 | Прямое чтение |
| HOLD-SIN-5 | Косма Индикоплост — не читан | A1–A3 | Прямое чтение |
| HOLD-SIN-6 | Wikidata Q377485 (sameAs Product) — не проверен | B1 | Чтение элемента |
| HOLD-SIN-7 | Josephus Ant. 3.49 (Sinai=Horeb) — не читан первично | A1–A3 | Прямое чтение (два независимых digital-свидетеля) |
| HOLD-SIN-8 | Историческая карта (Мадабская карта, VI в.: панель Madian/Horeb) — содержание не проверено | A1–A3/B1 | Чтение опубликованного описания/плиты |
| HOLD-SIN-9 | Археология-якоря: изданная работа по каждому кандидату (St Catherine mission / Anati Har Karkom / критика Hoffmeier) — цитирование не выполнено | B1 | Проверка выходных данных |
| HOLD-SIN-10 | PEF/прочие XIX-вековые карты маршрутов Исхода — не читаны | B1/A3 | По необходимости |

## 6. Что сделано в этом чекпоинте (границы честности)

- Прочитано: Research-досье mount-sinai (целиком), atlas README/authority (строка P0), Product `mount-sinai.json` (текущий main `56fb3ea`), Onomasticon Иеронима — чанки 7, 8, 14, 16, 17 (+10 ранее для Еммауса).
- Не читал: Египерия, Антонин, Косма, Josephus Ant первично, Мадаба, NA/издания Onomasticon, архео-публикации — все под HOLD.
- Ничего не подогнано: тексты приведены как есть, включая «неудобную» для обеих сторон двойную привязку Madian+Pharan.
- Product/AuditRepo — только чтение; правок нет.

## 7. Следующие шаги (порядок)

1. Египерия → Антонин → Косма: тест H1 (три независимых чтения).
2. Josephus Ant. 3.49 (два digital-свидетеля — независимая проверка собственного добавленного факта).
3. Мадабская карта: панель Madian/Horeb (историческая карта по заданию).
4. Архео-якоря: по одной проверенной публикации на позицию (HOLD-SIN-9).
5. Сведение в финальный пакет + handoff владельцу атласа; отдельно: что лично проверено / что нового / что опровергнуто / что готово Product-владельцу.

---
*Ветка `arena/d6a0ec1e-research`; PR #668 (attribution сохранена). Правки досье/реестров из ветки не выполнялись.*
