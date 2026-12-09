# Ур Халдейский (`ur`) — образцовое гео-досье

**Реестр:** `gb-is-my-strength/data/atlas/places-draft.json` → id `ur` · **sameAs:** OpenBible `ur-1`, Wikidata `Q5373099` · **Карты:** avraam (`ur`) · **Статус досье:** образец формата, факты сверены с данными OpenBible (снапшот 2021-11) и общедоступной академической литературой; перед публикацией панели вариантов — добить источники Level A по каждому кандидату.

## 🚩 Суть вопроса

«Ур Халдейский» (אוּר כַּשְׂדִּים, Быт 11:28, 31; 15:7; Неем 9:7) — родина Авраама. Две конкурирующие традиции локализации, разнесённые на ~1000 км: южная Месопотамия (шумерский Ур) против северной Месопотамии (район Харрана/Урфы). Выбор влияет на ВСЮ геометрию первого этапа маршрута Авраама (Ур → Харран): южная теория даёт путь ~1000+ км вверх по Евфрату, северная делает Ур и Харран соседями.

## 📄 Кандидаты локализации

| Кандидат | Статус (наш словарь) | OpenBible score | Ключевые аргументы «за» | Ключевые «против» | Источники (уровень) |
|---|---|---|---|---|---|
| **Tell el-Muqayyar** (южный Ирак, шумерский Ур) | `primary` | 703 | раскопки Вулли 1922–34 (царские гробницы, зиккурат Ур-Намму); главный Ур клинописных источников; отождествление доминирует в академических атласах (Carta, Anchor, Tübingen) | «Халдеи» фиксируются в южной Месопотамии лишь с нач. I тыс. до н.э. (анахронизм редактора или поздняя точная глосса); большой крюк маршрута к Харрану | Woolley, *Ur Excavations* (A); UPenn/British Museum отчёты (A); сводка идентификаций OpenBible ur-1 (B) |
| **Урфа/Шанлыурфа** (юго-восток Турции) | `minor` (по OpenBible 53; в нашей карте показывается как кандидат северной теории) | 53 | местная традиция «Урфа = Ур» (исламская и сирийская); близость к Харрану согласуется с семейной географией Фарры (Быт 11:31 — «пошли из Ура в Харран»); Кир Гордон и ряд учёных за северный Ур (Ura?) | нет археологического отождествления с «Ur Kasdim»; традиция поздняя; клинописный Ур — южный | Gordon, «Abraham and the Merchants of Ura», *JNES* 17 (1958) (B); традиция Урфы (C) |
| Bayburt / «северные Уры» прочие | `minor` | 22 | отдельные северные гипотезы (хеттские/хурритские Ura) | слабое текстуальное и нулевое археологическое основание | сводка OpenBible (B) |
| Urartu-регион | `rejected` для карты (в данных OpenBible score 12) | 12 | созвучие | анахронизм и география против | (B) |

## 🔍 Анализ и верификация

### Scientific-source delta: Sr baseline and diagenesis at Tell el-Muqayyar (2025 online / 2026 issue)

Iorga, Twiss, Göhring, Wright, Rasbury & Wooton, “Strontium Isotope Analysis and the Southern Mesopotamian City: Intraurban 87Sr/86Sr Variation and Diagenesis at Ur (Iraq),” *Environmental Archaeology* 31(4) (2026), 441–452, DOI [10.1080/14614103.2025.2484168](https://doi.org/10.1080/14614103.2025.2484168), is a new site-specific scientific source for the southern candidate. The publisher abstract reports that the authors recovered biogenic strontium isotope values in faunal bone from Tell al-Muqayyar, showing that bone can be suitable in at least some southern Mesopotamian contexts, and reports intra-urban soil ^87Sr/^86Sr values of 0.70799–0.70821. The abstract lists several possible causes (former watercourses, diachronic sediment variation, anthropogenic inputs, and modern water-table effects) and says further work is needed. This supports a caution about using animal remains for mobility/provenance, not an individual migration claim, and has no bearing on identifying biblical Ur or Abraham’s presence.

**Access/rights boundary:** publisher abstract and bibliographic metadata checked; full text (pp. 441–452), tables, and supplement remain behind access control and were not read. The publisher offers institutional access or purchase and the article PDF was listed at USD 56 when checked. Copyright is attributed to the Association for Environmental Archaeology; cite/link and paraphrase only, do not reproduce tables/figures/text. Exact sample IDs, designs, uncertainties, and bone pretreatment remain `HOLD`. See the claim-scoped [discovery package](GEO-DISCOVERY-PACKAGE-ur-iorka-et-al-2025.md) for source/access log and HOLDs. Research note only; no Product change or publication approval.

- **Level A:** раскопки Вулли надёжно дают шумерский Ур в Tell el-Muqayyar — но они доказывают идентификацию ГОРОДА Ур, а не тождество «Ур Халдейский = этот Ур» (это шаг интерпретации текста).
- **Level B:** консенсус современных академических атласов — южный Ур; при этом добросовестные справочники (Anchor Yale Bible Dictionary, статья «Ur») фиксируют северную гипотезу как живое меньшинство. Декадная модель OpenBible: 703 vs 53 — устойчивый перевес юга во всех декадах после 1969.
- **Эпитет «Халдейский»:** обе стороны используют его в свою пользу; честная подача — пояснить в панели, что эпитет датируется позже эпохи патриархов независимо от локализации.
- **Вывод по уровням:** южная локализация = `primary` (не `consensus`: меньшинство реально существует и опирается на текстуальную географию Быт 11:31), северная = именованный `candidate`-на-грани-`minor`; в UI показываем обе.

## 🗺 Решение для Атласа

1. Точка `ur` рисуется в Tell el-Muqayyar (30.962, 46.104) со статусом `primary` (бейдж «основная локализация»).
2. Панель «Варианты локализации»: Урфа как северная гипотеза с аргументами и указанием, что это меньшинство (текущие данные карты avraam уже содержат отдельную точку `urfa` — при миграции на реестр она становится не самостоятельным местом, а элементом identifications[] Ура; на карте остаётся как полупрозрачный кандидат-маркер со связью).
3. Маршрут Ур→Харран рисуется по южной теории (вдоль Евфрата через Мари), участок помечается `conjectured` (стиль пунктира по правилам уверенности маршрутов).
4. Текст панели не утверждает «точно известно» — формулировка: «основная научная локализация … существует северная гипотеза».

## ⏳ Хронология вопроса (кратко)

Средневековая традиция Урфы → XIX в. поиски → 1922–34 раскопки Вулли закрепляют юг → 1958+ Гордон и северная школа → совр. консенсус: юг основной, север — обсуждаемое меньшинство (декадные веса OpenBible стабильны).
