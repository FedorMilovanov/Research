# Кандидатский чекпоинт: Синай/Хорив — ранние свидетельства IV–VI вв. и статус традиции (узел «молчание ранних источников»)

**Позывной:** `d6a0ec1e` (ветка `arena/d6a0ec1e-research`)
**Дата:** 2026-12-07
**Задание:** CONDITIONAL (комментарий MAX в PR #668, проверенный HEAD `39703cc2`) — историческая география горы Синай/Хорив: история и аргументация конкурирующих локализаций (не геометрия Atlas). **Attribution сохранена в PR #668** (один Draft PR на кандидата); новых веток/PR не создаётся.
**Статус:** CANDIDATE CHECKPOINT. Не канонический документ, не второе досье, не снимает HOLD, не меняет реестры. Правки `GEO-DOSSIER-mount-sinai.md` и Product — только как дельты владельцу. **Erratum §16 (08.12.2026):** снят сверхсильный вывод «только с 1919» по приёмке MAX (RETIRED); правка авторизована владельцем.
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
| HOLD-SIN-1 | СУЗИЛСЯ (волна 3): Wolf 1971 notes (tertullian.org `_03_notes.htm`) прочитаны — K./L.-локаторы Chōrēb/Madiam/Sin получены (§12.1); остаётся построчная сверка по Klostermann/de Lagarde | A1–A3 | Чтение строк K.172:9-12 / 173:15-16 и др. |
| HOLD-SIN-2 | СУЗИЛСЯ (волна 3): Wolf-заметка к Chōrēb прочитана — «Onomasticon separates this from Mt. Sinai but Jerome believes Sinai and Horeb are names for the same mountain», K.172:9; L.289:40 — тезис «две горы» подтверждён на уровне изданного комментария; суб-локаторы 172:12 / 173:15-16 — построчно не сверены | A1–A3 | Сверка строк по Klostermann |
| HOLD-SIN-3 | Египерия, Itinerarium — **закрыт**: текст прочитан (§8.2, два независимых рендера) | A3 | — |
| HOLD-SIN-4 | **закрыт (волна 3)**: «Antoninus Martyr» = Piacenza Pilgrim (аноним, c. 570; CSLA E00578) — cap.38 читан: идол сарацин «in parte montis» на Синае; Geyer CCL 175, 147-153 | A3 | — |
| HOLD-SIN-5 | **закрыт (волна 3)**: Cosmas Topographia **Book V, McCrindle pp. 159-160** прочитан дословно (§12.3) | A3 | — |
| HOLD-SIN-6 | **закрыт (волна 3)**: Q377485 = Mount Sinai, aliases Jebel Musa/Mount Horeb, P625 28.5384/33.9752, elev 2287 м; почти все statements — imported from Wikipedia | B1 | — |
| HOLD-SIN-7 | Josephus — **закрыт**: Ant. 2.12.1 + 3.5.1 прочитаны первично (§8.1, penelope/Whiston) | A2 | — |
| HOLD-SIN-8 | СУЗИЛСЯ (волна 3): Wolf-заметка к Sin — «On the Madaba map the desert of Sin is also: "the place of Manna and quails"» → пустыня Син на карте (B1); плита/публикация Доннера — не читана | A1–A3/B1 | Чтение публикации плиты |
| HOLD-SIN-9 | СУЗИЛСЯ (волна 4): выходные данные проверены у издателей/платформ — Charloux et al. 2021 (SecCl 14/1, 97-141, DOI; abstract читан, тело — paywalled), Hoffmeier 2005 (OUP, ch.6 pp.111-148; тело — paywalled), Anati 1993/2001 (Edizioni del Centro; описания читаны, книги — нет); критика Finkelstein — аттестована, точная публикация рецензии открыта | B1 | Тела публикаций (библиотека) |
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
- **Ключевое:** Егерией пик **не назван**; отождествление её вершины с Джебель-Муса = **C. W. Wilson, введение к переводу 1919 г.** (B1-lead, christianpure) → «IV в. → Джебель-Муса» — позднейший акт отождествления, не текст IV в. (о пике в научном обороте до 1919 — см. erratum §16: Lepsius/Robinson по данным приёмки MAX)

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

- **Egeria прочитана по существу** (§8.2): монахи ведут, вершинная церковь, соседний Хорив с церковью, пик не назван, приход «from Pharan». → H1 **подтверждается в форме «монастырская топография, а не независимый свидетель пика»**, с уточнением: её **маршрут** привязывает регион к Фаранской/Фейранской системе южного полуострова — «непрерывная традиция с IV в.» из досье выживает в **региональной** форме (Фейран), но НЕ в **пиковой** (пиковая привязка к текстам IV–VI вв. не выводится; обобщение «Джебель-Муса в научном обороте только с 1919» снято erratum'ом §16 — Wilson 1919 относится к отождествлению вершины, описанной Егерией).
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
3. «Егериа отождествила Джебель-Муса» → Егериа пик не называет; отождествление её вершины = Wilson 1919 — не первое упоминание пика в науке (§16).

**Готово Product-владельцу (без правок в Product):** пакет §8–11 для обновления GEO-DOSSIER-mount-sinai.md; квоты в mount-sinai.json (needsReview=false при pending owner-review; identifications все level B; sameAs Q377485 без проверки; parentId «sinai») — к обсуждению с владельцем.

**Оставшиеся HOLD (с путями закрытия):** SIN-1/2 (печатные локаторы Onomasticon — tertullian.org `_03_notes.htm` + `_02_trans.htm`); SIN-4/5 (первичные Antoninus Martyr + Cosmas — Loebska/PG-версия); SIN-8 (плита Madaba Map — публикация Kuhlmann–Donner/Данси); SIN-9 (Charloux 2021 + Al-Bid' 2002 + Davies — доступ к статьям); SIN-6 (Wikidata Q377485).

---
## 12. Волна 3 (та же сессия): закрытие HOLD — Wolf-заметки Onomasticon, первичные тексты VI в., Wikidata

### 12.1 Onomasticon — печатные локаторы (Wolf 1971, Notes pp. 76-252; tertullian.org `eusebius_onomasticon_03_notes.htm`, прочитано по чанкам; K. = Klostermann 1904, L. = de Lagarde)

- **Chōrēb (Deut 1:2), запись 949: K. 172:9; L. 289:40.** Заметка Wolf дословно: «**The Onomasticon separates this from Mt. Sinai but Jerome believes Sinai and Horeb are names for the same mountain.**» — изданное подтверждение тезиса researchgate (Евсевий — две горы; Иероним — «duplici nomine idem mons») с якорями издания. Суб-локаторы 172:12 / 173:15-16 (researchgate) — в диапазоне этой записи/после неё; построчная сверка по Klostermann остаётся A1 (SIN-1/2 сузились).
- **Madiam (Gen 25:2), запись 652: K. 124:8; L. 274:52.** Wolf: «**Text does not really locate this city.**» + Proc405A: «City Madiam extends beyond the Arabian desert, **formerly Pharan**, to the east of the Red Sea» + ссылка на Josephus II, 2, 1 («town of Madian situated by the Red Sea»). Второй город у Арнона — «perhaps el middin southeast of Kerak».
- **Sin (Ex 16:1), запись 820: K. 152:18; L. 283:93.** Wolf: «**Probably this extends from Red Sea to Sinai. On the Madaba map the desert of Sin is also: "the place of Manna and quails."**» — прямое свидетельство: **пустыня Син изображена на Мадабской карте** с этой легендой (B1) → SIN-8 сузился.
- Sour (Gen 16:7), запись 816: K. 152:6 — **греческий текст утрачен (Lacuna)** — честная оговорка для S-свидетельств.
- Структура заметок — по **греческой** алфавитной последовательности (A, B, G=Gamma, …, K, L, M, …, S, …, Ch=Chi, O=Omega); секция Chi объясняет латинские «Ch-» (Chebron, Choreb).

### 12.2 «Antoninus Martyr» = Piacenza Pilgrim — исправление атрибуции (SIN-4 закрыт)

- **CSLA (Oxford, Cult of Saints) E00578/E04972:** автор Itinerarium — **анонимный паломник из Плаценции, c. 570**; «Antoninus Martyr» — **ошибочная атрибуция** св. Антонину Плаценцийскому (†303). Датировка: после землетрясения 551 (Бейрут) и после смерти Юстиниана 565. Edition: Geyer, *Itineraria et alia geographica*, CCL 175, 129-174; transl. Wilkinson 2002; Stewart, PPTS 1887.
- **Первичное место, cap. 38 (лат. + transl. Aspinwall, Konstanz Transmed):** «**Et in ipso monte [Mons Sina] in parte montis habent idolum suum positum Saraceni marmoreum, candidum tamquam nivem**» = «On a part of this mountain [Mount Sinai] the Saracens have set up their marble idol, which is as white as snow» — **языческий (лунный) культ на Синае в VI в.** — датум «moon feasts» (Wikipedia) = этот пассаж.
- **cap. 39:** «**De monte Sina in Arabia** in ciuitatem quae uocatur Abila sunt mansiones octo» — VI в. латинский паломник: «From Mount Sinai **in Arabia** to the city called Abila it is eight days' journey».
- **E00508 (Geyer 1898, 185):** ораторий в Фаране («the city of Paran, where Moses did battle with Amalek»); по статье Transmed: Фара — **епископский город**, путь Синай → Фара → Египет; на Синае — монастырь + «Saracen stone sanctuary».
- → **Счёт свидетелей H1 исправлен: «Antoninus» и «Piacenza» = ОДИН свидетель (~570).** Зеркала H1: Егериа (IV в.), Piacenza (~570), Cosmas (~547-550).

### 12.3 Cosmas Indicopleustes (SIN-5 закрыт)

- **Topographia Christiana, Book V, McCrindle pp. 159-160** (tertullian.org `cosmas_05_book5.htm`, прочитано дословно; локатор найден по сношке 13 введения McCrindle):
> «Wherefore, **in that wilderness of Mount Sinai, one can see, at all their halting-places, all the stones, that have there been broken off from the mountains, inscribed with Hebrew letters, as I myself can testify, having travelled in these places.** Certain Jews, too, who had read these inscriptions informed me of their purport, which was as follows: *The departure of so and so of such and such a tribe, in such and such a year, in such and such a month* … filled a great multitude of stones with writing, so that all those places are full of Hebrew inscriptions, which, as I think, have been preserved to this day for the sake of unbelievers.»
- Свидетельство **личного путешествия** «в пустыне Синая» (~547-550), но **без ориентации и без имени пика** — согласуется с H1 (монастырская география, не независимый пик).
- Сопутствующее (введение McCrindle): друг Косьмы — **Менас, монах монастыря Рафифа/Райфы**; датировка Topographia ~547 (25 лет после экспедиции 522) / ~550 (затмения 547).

### 12.4 Wikidata Q377485 (SIN-6 закрыт)

- Label Mount Sinai; **aliases: Mount Horeb, Jebel Musa**; description «mountain in the Sinai Peninsula of Egypt».
- **P625 = 28°32'18.2"N, 33°58'30.7"E (28.5384, 33.9752) = Джебель-Муса**; P2044 = 2,287 м; P361 = Sinai Peninsula; P131 = South Sinai Governorate.
- Почти все statements — «imported from Wikipedia» (слабая источность): sameAs Product указывает на традиционный пик, но **независимой источности для «biblical identification» элемент не даёт**; асимметрия: в самом item нет ссылки на OpenBible.

### 12.5 Madaba (SIN-8 сузился)

- Через Wolf-заметку к Sin: **пустыня Син на Мадабской карте** с легендой «the place of Manna and quails» (B1). Полная плита/публикация Доннера (Kuhlmann–Donner) — не читана (A1).

### 12.6 Итог волны 3

- **Закрыты:** SIN-3, SIN-4, SIN-5, SIN-6, SIN-7 (SIN-7 — волна 2).
- **Сузились:** SIN-1/2 (K./L.-локаторы получены; построчная сверка Klostermann — A1), SIN-8 (пустыня Син на карте — B1; плита — A1).
- **Остаются:** SIN-9 (Charloux 2021 DOI / Al-Bid' 2002 / Davies — полные тексты не прочитаны, B1-цитаты в руках), SIN-10 (PEF-карты — по необходимости).
- **Новое знание:** точные K./L.-локаторы Chōrēb/Madiam/Sin; Wolf о «Text does not really locate this city»; исправление атрибуции «Antoninus Martyr» = Piacenza (~570); лат. cap.38/39 (идол на Синае; «in Arabia»); Cosmas Book V pp.159-160 (эйewitness-путешествие без пика); Madaba: пустыня Син; Q377485 =28.5384/33.9752.
- **Опровергнуто дополнительно:** счёт «два независимых VI-вековых свидетеля (Antoninus + Piacenza)» → один свидетель; «Antoninus Martyr — отдельный источник VI в.» → позднейшая ошибочная атрибуция.

---
## 13. Волна 4: сверка с досье GEO-DOSSIER-mount-sinai.md (claim-by-claim; handoff владельцу атласа)

Досье прочитано целиком заново (40 строк). Сверка утверждений с прочитанными в волнах 1–3 источниками:

| # | Утверждение досье | Что показывают прочитанные источники (локатор) | Вердикт |
|---|---|---|---|
| 1 | Муса: «непрерывная христианская традиция с IV в. (Египерия, монастырь)» | Егериа (§8.2): пик не назван, приход «from Pharan», вершинная церковь + соседний Хорив; Иулиан Саба 362–3 у «Holy Summit» (B1); Райфа/Фаран-слой IV–VI вв. (Ammonius/Nilus, Piacenza ~570); **Wilson 1919 = акт отождествления пика** | **УТОЧНЕНО:** непрерывность — региональная (Фейран–Фаран–монастырь), не пиковая; пиковая привязка к текстам IV–VI вв. не выводится (сверхсильное «только с 1919» снято — §16) |
| 2 | Муса: «его слабость — молчание ранних источников» | IV–VI вв. дают сплошной слой (§8.3, §12): Onomasticon, Егериа, Райфские мученики, Иулиан Саба, Piacenza, Косьма, Прокопий | **ОПРОВЕРГНУТО как сформулировано:** молчание — только о до-IV свидетельствах и о названии пика |
| 3 | Муса: источник «Египерия, Itinerarium (A-историч.)» как свидетельство традиции Мусы | Текст Егерией прочитан (§8.2): она фиксирует регион/монастырскую топографию, не пик; отождествление — Wilson 1919 | **УТОЧНЕНО:** класс A3 — для маршрута региона; НЕ свидетель конкретного пика |
| 4 | Лавз: «Мадиам — там пас Моисей»; академическая база слабая/C | **Charloux, Sahlah & Badaiwi 2021**, *Semitica et Classica* 14/1, **97–141**, DOI 10.1484/J.SEC.5.129522 (страница издателя + abstract прочитаны): al-Badʿ = Madyan «without much doubt», франко-саудовская миссия 2017–2021; Musil 1926; Kerkeslager 1998:197 (χώρα Мадиам) | **ПОДТВЕРЖДЕНО и усилено** (B1-публикация с DOI); тело статьи — paywalled HOLD |
| 5 | Лавз: критика «Hoffmeier, *Ancient Israel in Sinai* (B)» | Hoffmeier, OUP 2005, ISBN 9780195155464 (OUP/Google Books/Denver Journal прочитаны): **ch. 6 «The Mountain of God», pp. 111–148; ответ на сауд. кейс pp. 132–136** | **ПОДТВЕРЖДЕНО** (выходные данные + структура); тело — paywalled HOLD |
| 6 | Сербал/Сафсафе: «уступают Мусе и в традиции, и в топографии стана» | Denver Journal (B1, рецензия на Hoffmeier): **Hoffmeier считает Gebel Safsafa или Gebel Serbal вероятнее традиционного Gebel Musa** | **ОСЛОЖНЕНО:** B-автор ставит Сафсафе/Сербал выше Мусы для самого пика → в панели minor-кандидатов указать эту позицию |
| 7 | Хар-Карком: «Anati (B); критика Finkelstein (B)» | Anati, *Har Karkom in the Light of New Discoveries* (Studi Camuni 11, 1993) и *The Riddle of Mount Sinai* (Studi Camuni 21, 2001) — страница издателя ccsp.it прочитана; критика Finkelstein аттестована (it.wiki: «recensione devastante» — тип культа распространён, хронология, язык); точная публикация рецензии — HOLD | **ПОДТВЕРЖДЕНО + уточнено**; Egeria-чтение Анати (двойной пик по Егери) — C-lead, доктринально заинтересован (§9) |
| 8 | Вулканические: «(B/C)» безымянно | **Garstang → Эль-Бедр** (encyclopedia.com, B1-сводка; ранее §8.3) | **УСИЛЕНО:** именованный B1-якорь вместо безымянного B/C |
| 9 | Хронология: «IV в. — закрепление традиции (Елена, монастырь)» | Иулиан Саба 362–3; капелла Елены ~330 (B1-lead, сайт монастыря); Егериа 381–384; Юстиниан 548–565 + Прокопий; Piacenza ~570 | **ПОДТВЕРЖДЕНО** со сдвигом акцента: закрепление региональное (см. #1) |
| 10 | §5.1: бейдж «candidate/традиционная — НЕ consensus» | Product mount-sinai.json: identifications **все level B** (OpenBible), sameAs без проверки, needsReview=false при pending owner-review | **ПОДТВЕРЖДЕНО данными Product**; рекомендация владельцу: needsReview=true до owner-review |
| 11 | §2: «ни один кандидат не имеет археологии уровня A» | Charloux (B), Hoffmeier (B), Anati (B) — прочитанные выходные данные; A-уровня «здесь стоял Израиль» нет ни у кого | **ПОДТВЕРЖДЕНО** |

**Конкретный handoff владельцу (без правок с нашей стороны):** (а) пункты #1–#3 → правка формулировок строки Муса в досье («непрерывная традиция IV в.» → «региональная непрерывность IV–VI вв.; пиковая привязка к текстам IV–VI вв. не выводится (ошибка «только с 1919» снята — §16)»); (б) #6 → дополнить minor-строку позицией Hoffmeier; (в) #10 → привести needsReview реестра в соответствие с review-hold досье; (г) строки источников дополнить: Charloux 2021 (DOI), Hoffmeier 2005 (ISBN, ch.6), Anati 1993/2001, Garstang–Эль-Бедр, Musil 1926, Kerkeslager 1998; (д) в панель вариантов вынести контраргумент §9 против Wyatt-чтения Джозефуса.

## 14. Финальный вердикт H1 (все три зеркала прочитаны)

- **Зеркало 1 — Егериа (IV в., §8.2):** монастырская топография, пик не назван → H1 ✓.
- **Зеркало 2 — «Антонин» = Piacenza (~570, §12.2):** монастырь на Синае, сарацинский идол «in parte montis», Фара-ораторий — культовая/монастырская сцена, без пиковой привязки → H1 ✓ (атрибуция исправлена: это один свидетель, не два).
- **Зеркало 3 — Косьма (~547–550, §12.3):** личное путешествие «in that wilderness of Mount Sinai», без ориентации и имени пика; друг — монах Рафифа → H1 ✓.
- **ВЕРДИКТ: H1 ПОДТВЕРЖДЁН.** Все три независимых ранних свидетеля (IV в., ~547–550, ~570) фиксируют регион и монастырскую/культовую топографию, но ни одно не даёт независимой пиковой привязки; пиковая идентификация (Джебель-Муса) к текстам IV–VI вв. не привязана — институционально она закрепляется позднее (Юстиниан/монастырь), а в научном обороте пик присутствовал и до Wilson 1919 (Lepsius 1842–45, Robinson 1841 — по контрдоказательствам приёмки MAX, §16); Wilson 1919 = отождествление вершины, описанной Егерией.
- **Falsification-3:** чтение 1 (молчание) — опровергнуто; чтение 2 (IV в. = именно Муса) — опровергнуто; чтение 3 (маршрутная привязка к Фейрану) — подтверждено.
- **Границы честности:** H1 ≠ «tradition ложна»: традиция региональная и древняя (IV–VI вв.); переход к конкретному пику — поздний акт. Для досье: бейдж «традиционная (регион — IV–VI вв.; пик — позднее закрепление)».

## 15. Итог пакета (волны 1–4) и статус

- **Лично проверено (A2/A3, прямые чтения):** Josephus Ant. 2.12.1 + 3.5.1 (penelope); Egeria (два рендера); Onomasticon Иеронима S1–S7 (updatedworks) + Wolf-заметки с K./L.-локаторами Chōrēb/Madiam/Sin (tertullian); Cosmas Book V pp. 159–160 (tertullian); Piacenza/Antoninus cap. 38–39 (CSLA/Transmed, лат. + transl.); Wikidata Q377485; Product mount-sinai.json; досье целиком.
- **B1 (выходные/abstract/рецензии):** Charloux et al. 2021 (DOI, abstract), Hoffmeier 2005 (OUP + Denver Journal), Anati 1993/2001 (издатель), Madaba (Wolf-заметка), Kerkeslager, Musil, Garstang, Piacenza-цитаты из Sinai Palimpsests.
- **Опровергнуто (итог):** «молчание ранних источников» как полное; «Иосиф: highest near Madian» (Wyatt-чтение); «Егериа отождествила Муса»; «Antoninus + Piacenza = два свидетеля»; «непрерывная традиция IV в.» — без уточнения «регионально».
- **Остаётся под HOLD (библиотека, не веб):** тела Charloux/Hoffmeier/Anati; плита Madaba (Доннер); построчные строки Klostermann 172:9-12/173:15-16; PEF-карты (SIN-10); точная публикация рецензии Finkelstein; Davies/набатейские надписи (до-IV lead).
- **STOP_DISCOVERY:** исчерпан — дальнейший веб-поиск маргинален; закрытие остатков требует библиотечных доступов.

---

## 16. ERRATUM после приёмки MAX (правка авторизована владельцем, 2026-12-07)

**Приёмка** (комментарий `issuecomment-7496509967` в PR #668, 08.12.2026, проверенный HEAD `edc653ca`): **RETIRED** — профильное испытание (8.0–8.99) не пройдено. Сохранено как ценное: выписки Josephus/Egeria/Piacenza/Cosmas, исправление двойной атрибуции Antoninus/Piacenza, честные HOLD.

**Признанная ошибка (затронуты §8.2, §10, §13–14):** сверхсильный вывод «Джебель-Муса только с 1919 г. в научном обороте». Он выведен из корректного факта (Wilson 1919 отождествил вершину, описанную Егерией, с Джебель-Муса) и безосновательно обобщён на весь научный оборот пика.

**Контрдоказательства (приведены приёмкой MAX; лично НЕ читаны — без claim о readback):**

1. **Lepsius**, *Discoveries in Egypt, Ethiopia and the Peninsula of Sinai*, Letter XXXII (экспедиция 1842–45) — сообщает о традиционном отождествлении Gebel Musa и возражении Robinson: https://www.cyberlibrary.org/en/books/discoveries-in-egypt-ethiopia-and-the-peninsula-of-sinai-in-the-d79e8e80/chapters/59/
2. **Robinson**, *Biblical Researches*, 1841 — обсуждение вершин (по данным приёмки).
3. **EB Ninth Edition, vol. 22, p. 105**: https://en.wikisource.org/wiki/Page:Encyclop%C3%A6dia_Britannica,_Ninth_Edition,_v._22.djvu/105
4. **Egeria §§2–4** (CCEL, https://ccel.org/m/mcclure/etheria/etheria.htm) — центральная вершина Sinai с описанием восхождения, соседний Horeb, вершинная церковь; отсутствие современного арабского имени не опровергает идентификацию по топографии (по данным приёмки).

**Исправленный тезис:** современная локализация Джебель-Мусы не доказана, но не доказано и её позднее возникновение. К текстам IV–VI вв. пиковая привязка не выводится (выводится региональный уровень — §14 в этой части остаётся в силе). Формулировки «только с 1919» в §8.2/§10/§13–14 сняты.

**Что остаётся в силе (по приёмке):** региональный вердикт трёх зеркал (Егериа/Piacenza/Косьма не дают независимой пиковой привязки), все локаторы извлечений, HOLD-статусы и их типизация, §9 контраргументы, §13 сверка с досье (кроме строк, поправленных выше).

**Процедура:** erratum внесён в существующую ветку `arena/d6a0ec1e-research` одним push'ом по явному авторайзу владельца после директивы «новых push не делать»; новых исследований не выполнено (контрдоказательства приняты как данные приёмки). Ветка и HEAD сохранены; PR #668 остаётся CLOSED, статус приёмки не меняется.

---
## 17. Addendum (2026-12-09): Product реализовал handoff-пункт (в)/#10 — needsReview=true + review-hold

Read-only факт (сверено диффом фактических версий): коммит `40235e5d` (2026-12-08T22:58:50Z, «fix(atlas): resolve post-idRenames review-decisions keys in atlas-promote and restore P0 review…») в `main` Product изменил `data/atlas/places/mount-sinai.json` ровно в двух местах (версия `56fb3ea` → текущая):

- `needsReview`: `false` → **`true`** — ровно рекомендация §13 п. 10 / handoff (в) («needsReview=true до owner-review»);
- `notes`: добавлен фрагмент **«review-hold: P0-досье в Research (крупнейшая дискуссия локализации)»** — реестр явно ссылается на P0-досье; скрытое противоречие §1 («needsReview: false при открытом owner-review») снято.

Не менялось: `geo` (28.539722/33.973333, accuracyMeters 5000), `identifications` (все level B, первый — Jebel Musa), `placements`, `sameAs` Q377485 — наблюдения §6/§11 остаются точными со своим пином `56fb3ea`.

Следствие: паттерн «false при открытом review-hold» устранен upstream на обоих узлах пакета (Еммаус — §12 Emmaus-чекпойнта; Синай — здесь). Прочие handoff-пункты (а), (б), (г), (д) остаются за владельцем; PUBLICATION_HOLD не снят, правок Product/досье с моей стороны не было.

---

## 18. Addendum (2026-12-09): каноническое P0-досье переработано — пакет #668 принят как SIN-R01

Read-only факт: `БИБЛЕЙСКИЙ АТЛАС/GEO-DOSSIER-mount-sinai.md` на `main` `1deeceb` переработан (39 → 104 строк; compare `8933e68…1deeceb`; в окно вошли коммиты atlas-лейна `b021143d` (08.12 18:28Z), `a63aa10e`, `1ab1a5de` (09.12, co-authored arena-agent)). Что относится к моему пакету:

1. **Строка `SIN-R01`** в реестре источников досье: `[#668, acceptance 7496509967 и errata 7505716119]`, класс **C**, `PARTIAL_OBJECT / EXACT_LOCATOR_VERIFIED / RIGHTS_UNKNOWN / REFERENCE` — дословно: «Атрибутированная корректировка коллеги: снят сверхсильный вывод "Jebel Musa только с 1919 г."; принято различение региональной традиции и пиковой привязки. В этом пакете узкий тезис независимо проверен по SIN-H01; материалы исключённого агента не восстанавливаются».
2. **Пункт 7 обязательных формулировок досье:** «Ранее доставленная коррекция #668 сохранена. Нельзя утверждать, что Jebel Musa появился в научном обороте только в 1919 г. Современная локализация не доказана, но не доказано и её позднее возникновение. Прямое чтение `SIN-H01` подтверждает более узкий тезис: IV-в. автор уже привязывает культовую топографию к центральной вершине Синая».
3. **Их якорь чтения Product:** `b7f5ec74` (2026-12-08T15:44:57Z) — на 7 часов **раньше** фикса `40235e5d` (22:58:50Z), поэтому шапка досье «needsReview:false» верна для своего якоря и уже устарела относительно моего §17 (переход в `true`). Противоречия нет — разные срезы времени.
4. **STOP_DISCOVERY объявлен и в их пакете** (п.5 следующих действий: «дальнейший широкий поиск кандидатов без нового первичного материала не выполняется; следующий шаг — только конкретная колляция или получение `SIN-A01`») — согласуется с моим §15.
5. **Мой handoff-пункт (а) принят по существу:** новая редакция прямо запрещает «непрерывную паломническую историю с IV в.» и предписывает «христианская сакральная топография засвидетельствована с IV в.». Пункты (б), (г), (д) в новой редакции не отражены (у пакета собственный набор `SIN-H01`–`H06`) — остаются владельцу.

Границы честности: досье правил не я (единственный писатель — atlas-лейн/владелец); моя claim-by-claim сверка §13 выполнялась по версии досье **до** этой переработки; строки `SIN-*` — их чтения, не мои; цитаты выше — чтение файла на `1deeceb`. `PUBLICATION_HOLD` сохраняется.

---

## 19. Addendum: перепроверка хендов-пункта (д) на Product `7d98a58c` — не выполнен; (в) в силе

Read-only перепроверка (Product `gb-is-my-strength` main `7d98a58c`, 2026-12-16T11:33Z):

1. **(в) needsReview/review-hold — в силе:** `data/atlas/places/mount-sinai.json` — последний коммит файла `40235e5d` (08.12), `needsReview: true`, notes содержат `review-hold: P0-досье в Research` (§17-проверка воспроизведена на новом Product head).
2. **(д) «в панель вариантов вынести контраргумент §9 против Wyatt-чтения Джозефуса» — НЕ выполнен.** `karty/ishod/route.json` впервые с 28.11 изменён: `7de3dfaf` (2026-12-15, #2570 «Avraam W13», +135/−142) — дельта касается narrative Исхода (430 лет по Синодальному, Исх 12:37 «кроме детей», Аварис/Кантир), verses 80→1269, scientific_variants 12→11. Содержимое текущего файла: `wyatt` — **ровно одно вхождение** и только географически («Yam Suph … Wyatt / 1980s, спорная гипотеза»); `Джозефус`/`Josephus`/`Иосиф Флавий` — **0 вхождений**. Контраргумента §9 в данных маршрута нет → пункт (д) остаётся открытым upstream; утверждение §17/§19 о невыполненности (д) сохраняется, но опора «route.json не трогали с 28.11» **устарела** — теперь опора содержательная (отсутствие объекта в файле).
3. Прочие пункты (а) (принят по существу — §18), (б), (г) — без изменений (у досье собственный набор SIN-H01–H06).

Границы честности: чтение файлов через GitHub API; UI-панель вариантов не исчерпывающе обследовалась (проверен уровень `route.json`); Product/dossier — read-only; `PUBLICATION_HOLD` сохраняется.

---

*Ветка `arena/d6a0ec1e-research`; PR #668 (attribution сохранена; CLOSED, RETIRED). Erratum §16 внесён по авторайзу владельца; §17 — интеграция факта #40235e5d (2026-12-09); §18 — переработка P0-досье/SIN-R01 (2026-12-09); §19 — (д) не выполнен на Product `7d98a58c`, (в) в силе (2026-12-16). Правки досье/реестров из ветки не выполнялись.*
