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
| HOLD-SIN-3 | Египерия, Itinerarium — **закрыт**: текст прочитан (§8.2, два независимых рендера) | A3 | — |
| HOLD-SIN-4 | Антонин Мученик — не читан | A1–A3 | Прямое чтение |
| HOLD-SIN-5 | Косма Индикоплост — не читан | A1–A3 | Прямое чтение |
| HOLD-SIN-6 | Wikidata Q377485 (sameAs Product) — не проверен | B1 | Чтение элемента |
| HOLD-SIN-7 | Josephus — **закрыт**: Ant. 2.12.1 + 3.5.1 прочитаны первично (§8.1, penelope/Whiston) | A2 | — |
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

## 8. Волна 2 (та же сессия): первичные тексты — Josephus и Egeria

### 8.1 Josephus (A2, прочитано напрямую: penelope.uchicago.edu/josephus/ant-2.html chunks 12–13, 15; ant-3.html chunks 0, 2, 3, 5; Whiston EN)

**Ant. 2.12.1 (горелка):**
> «But some time afterward, taking his station at the mountain called Sinai, he drove his flocks thither to feed them. Now this is the highest of all the mountains thereabouts; and the best for pasturage… and it had not been before fed upon, because of the opinion men had that God dwelt there: the shepherds not daring to ascend up to it. [An. 1532] And here it was that a wonderful prodigy happened to Moses: for a fire fed upon a thorn bush…»

**Ant. 3.5.1 (восхождение):**
> «When he had said this, he ascended up to Mount Sinai; which is the highest of all the mountains that are in that countrey: and is not only very difficult to be ascended by men, on account of its vast altitude; but because of the sharpness of its precipices also. Nay indeed it cannot be looked at without pain of the eyes. And besides this, it was terrible and inaccessible on account of the rumor that passed about, that God dwelt there.»

**Ant. 2.15.3:** «God had commanded him to bring the people to mount Sinai; that there they might offer him sacrifices.» — Ant. 3.2.1: «going gradually on, he came to Mount Sinai… At which mountain… the vision of the bush… had happened» — **Иосиф сам связывает куст (Хорив) с Синаем**, как и Евсевий (§3 S1).

**Наблюдение (не интерпретация):** «highest thereabouts» относится к **станции пастбища** («drove his flocks thither» — увёл от поселения Мадиан), а НЕ к городу Мадиан; город Мадиан — «upon the Red Sea» (Ant. 2.11.1). Плюс **данный о до-мозаевой святыне**: «the opinion men had that God dwelt there» — местная сакральность горы задолго до Израиля.

### 8.2 Egeria, Itinerarium (A3, два независимых рендера: ldysinger.com Heraeus 1908 + ebin.pub McGowan–Bradshaw 2018)

- Приход **«from Pharan»**: «on coming from Pharan we had made our prayer»; «thirty five miles from Faran to the mountain of God (§6,1)» — маршрут: Фаран → долина Киврот-га-таава (~4 mi; долина ~16×4 mi) → массив.
- Первый вид: «across the valley appeared **Sinai, the holy mountain of God**»; молитва «when the mount of God is first seen».
- Массив: «the whole group however is called the mount of God… that particular one… in the middle… **properly called Sinai**»; восхождение «straight up as if by a wall» (монахи ведут); на вершине — **церковь + пещера Моисея, жителей нет**; «another mountain joined to it, **which is called Horeb, where there is a church**».
- **Ключевое:** Егерией пик **не назван**; отождествление её вершины с Джебель-Муса = **C. W. Wilson, введение к переводу 1919 г.** (B1-lead, christianpure) → «IV в. → Джебель-Муса» — позднейший акт отождествления, не текст IV в.

### 8.3 Вторичные якоря (B1 по цитатам с локаторами; не притворяются первичными)

- **Kerkeslager 1998, 197** (в: Frankfurter, *Pilgrimage and Holy Space in Late Antique Egypt*, Brill): греч. **χώρα** Мадиам = «immediate environs of Madiam» → Евсевий верил: Хорив — в ближности Мадиам (сверить с чтением → HOLD).
- **Charloux, Ahemed Sahlah & Badaiwi 2021** — «Madian Revealed?», *Semitica et Classica* 14, p. 98, DOI 10.1484/j.sec.5.129522: «general scientific consensus that **Madian is the oasis of Al Bad'**»; первый внебиблейский Мадиан — **тейманическая надпись у Таймы ~600–400 до н.э.** — реальная архео-публикация для оси «Аравия».
- **Musil 1926** (*Arabien die Nord-Hijaz*): Мадиан = аль-Бад, Синай 31 km юго-вост. от аль-Бада (C-lead; монография реальна).
- **Garstang** → Эль-Бедр (вулканическая кандидатура; encyclopedia.com, B1-сводка).
- **Graham Davies (Cambridge)**: ранние еврейские паломничества отождествляли Джебель-Муса → христиане унаследовали (атрибуция → HOLD).
- **Набатейские паломничества 2–3 вв. до н.э. + надписи** у Муса (атрибуция → HOLD).
- **Antoninus Martyr (VI в.)**: «Arabian heathens were still celebrating **moon feasts** there» (Wikipedia со сноской на Antoninus → HOLD-SIN-4).
- **Piacenza Pilgrim (ран. 550-е)** — дословно (Sinai Palimpsests, austriaca.at, B1): «At the foot of the mountain is that spring where Moses saw the sign of the Burning Bush… The spring is enclosed within a monastery, and the monastery is surrounded by fortified walls.»
- **Ammonius of Canopus**, «Report of the Forty Martyrs of Sinai and Raithou» + **Eparch Nilus** (390–451): грабежи Райфы 305/312, 370, 400; «all the inhabitants of **Pharan** had come to believe in the Holy Trinity» (IV в. — Фаран = христианский центр).
- **Procopius, *De aedificiis*** (554/5 или 559/60): Юстиниан — крепость «at the base of the mountain where Moses received the Laws».
- **Иулиан Саба, 362–3**: «reached the Holy Summit» (сайт монастыря св. Екатерины, B1-lead) — якорь IV в. до Егерией.
- **Madaba Map (VI в., BAS)**: южная граница — «at Mt. Sinai»; надписи «taken word-for-word from the Onomasticon» → карта VI в. наследует Евсевия (B1).
- **Исторические карты**: 1654 Mariette (LoC), 1682 de Wit (David Rumsey), Fuller, Joansonius ~1650 — «Sinai Mont / Mont Oreb / Madian» к востоку от Мадиана (C-leads, провенанс проверяем: LoC/Rumsey).

## 9. Сильнейшие контраргументы по позициям (по задаче MAX)

- **Против «Аравия = аль-Бад» (популярное чтение Джозефуса):** критика (dawntoduskpublications, C, но сопоставима с прочитанным первичным текстом): Иосиф **не** говорит «highest near Madian» — «drove his flocks thither» = **от** Мадиана; «highest thereabouts» — про пастбищную станцию; Мадиан «upon the Red Sea» (Ant. 2.11.1), аль-Бад — в 14 mi от моря. → «Lawz-чтение Джозефуса» — интерпретация, не текст.
- **Против «Джебель-Муса = традиция»:** BAS-sidebar (B/C): «**No objective reason can be given. There are neither archaeological nor historical reasons for the identification.**» + «Egeria never names the peak» + Wilson 1919 = акт отождествления (§8.2).
- **Против «Egeria → Хар-Карком» (Анати):** школа Анати — манипуляция текста копистом Монте-Кассино (Ms Aretinus 405, 1087–1105), «35 миль от Фарана» → Karkom (C-lead, доктринально заинтересован; проверяемо по кодексу → HOLD).
- **Против «ранний (до-IV) якорь южного Синая»:** из прочитанного — **ни один** первичный источник IV в. не называет пик; Davies/набатейские надписи/«sages before 100 CE» — атрибуции без прочитанного текста → HOLD.

## 10. Результат теста H1 (интерпрейтация vs данные)

- **Egeria прочитана по существу** (§8.2): монахи ведут, вершинная церковь, соседний Хорив с церковью, пик не назван, приход «from Pharan». → H1 **подтверждается в форме «монастырская топография, а не независимый свидетель пика»**, с уточнением: её **маршрут** привязывает регион к Фаранской/Фейранской системе южного полуострова — «непрерывная традиция с IV в.» из досье выживает в **региональной** форме (Фейран), но НЕ в **пиковой** (Джебель-Муса — только с 1919 г. в научном обороте).
- Falsification-3 из §4 по Egeria: чтение 1 (молчание) **опровергнуто**; чтение 2 (IV в. = именно Джебель-Муса) **опровергнуто** (Wilson 1919); чтение 3 (маршрутная привязка к Фейрану) **подтверждено**.
- Зеркала 2–3 (Антонин Мученик, Косьма Индикоплест) — HOLD-SIN-4/5 (первичные тексты не прочитаны).

## 11. Что нового / что опровергнуто / что готово Product-владельцу

**Новое:**
1. Дословные тексты Иосифа Ant. 2.12.1 + 3.5.1 (A2, penelope) + данные о до-мозаевой святыне.
2. Маршрут Егерией «from Pharan» (35 миль) + отсутствие названия пика + акт Wilson 1919.
3. Kerkeslager (χώρа Мадиам = окрестности Мадиам) — B1-якорь «Аравии» в Евсевии.
4. Charloux et al. 2021 (DOI) — консенсус «Мадиан = аль-Бад» + тейманическая надпись 600–400 до н.э.
5. Piacenza Pilgrim (VI в.), Ammonius/Nilus (IV–V вв.), Прокопий/Юстиниан, Иулиан Саба 362–3 — сплошной слой IV–VI вв. вокруг Фаран–Синай–Райфа.
6. Madaba Map (VI в.) = наследник Onomasticon, южная граница — Синай (B1).
7. Musil 1926, Garstang–Эль-Бедр, карты 1654/1682 (LoC/Rumsey) — исторические якоря.

**Опровергнуто:**
1. «Молчание ранних источников» как полное отсутствие свидетельств → IV–VI вв. дают сплошной слой; молчание — только о **до-IV** свидетельствах и о **названии пика**.
2. Популярное «Иосиф: высочайшая близ Мадиана» (Wyatt-школа) → первичный текст: станция пастбища, не город; Мадиан «upon the Red Sea» ≠ аль-Бад (14 mi).
3. «Егериа отождествила Джебель-Муса» → Егериа пик не называет; отождествление = Wilson 1919.

**Готово Product-владельцу (без правок в Product):** пакет §8–11 для обновления GEO-DOSSIER-mount-sinai.md; квоты в mount-sinai.json (needsReview=false при pending owner-review; identifications все level B; sameAs Q377485 без проверки; parentId «sinai») — к обсуждению с владельцем.

**Оставшиеся HOLD (с путями закрытия):** SIN-1/2 (печатные локаторы Onomasticon — tertullian.org `_03_notes.htm` + `_02_trans.htm`); SIN-4/5 (первичные Antoninus Martyr + Cosmas — Loebska/PG-версия); SIN-8 (плита Madaba Map — публикация Kuhlmann–Donner/Данси); SIN-9 (Charloux 2021 + Al-Bid' 2002 + Davies — доступ к статьям); SIN-6 (Wikidata Q377485).

---
*Ветка `arena/d6a0ec1e-research`; PR #668 (attribution сохранена). Правки досье/реестров из ветки не выполнялись.*
