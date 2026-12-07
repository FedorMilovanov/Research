# Гора Блаженств (`mount-beatitudes`) — P2-досье

- **Владелец кейса:** этот файл.
- **Product read anchor:** `e522af445ec4b6ca684ed920853a364c346ada03` (только чтение; запись в Product не производилась).
- **Текущее состояние Product:** `data/atlas/places/mount-beatitudes.json`, blob `992513a43ed67521c244b8988928924aaa36a8ce`; `needsReview:false`, `rank:2`, `type:mountain`; `manualGeo=32.882,35.5556`; `placements.levant=(650,662)`; карта `yeshua`, `localId=mount_beatitudes`.
- **Review state:** в `data/atlas/review-decisions.json` уже есть `dossierConfirmed[mount-beatitudes]` и `typeOverrides[mount-beatitudes]=mountain`. Эта редакция досье не меняет Product data и не «закрывает» review повторно.
- **Статус Research:** точка остаётся `candidate/traditional`; Петр Диакон прочитан в MPL 173, Gamurrini 1887 и CSEL 39 с аппаратом, полный текст отчёта Багатти 1937 г. прочитан напрямую; Weber CCL 175, рукописное изображение, визуальная колляция планов Багатти и OCR-критические места остаются `EVIDENCE_HOLD` / `LOCATOR_HOLD`; `PUBLICATION_HOLD` сохраняется.
- **Позиция сайта:** Нагорная проповедь (Мф 5–7) произнесена исторически; Евангелия не называют гору по имени — вопрос не «какая из гор X», а «какую традицию показываем и как честно её подписываем».

## 🚩 Суть вопроса

Мф 5:1 говорит, что Иисус, увидев народ, «взошёл на гору»; Лк 6:17 говорит, что Он «стал на ровном месте». Топонима нет ни у одного евангелиста. Поэтому:

1. любая точка на карте — **традиция**, а не текстовый факт;
2. нужно отдельно показывать текстовую развилку «гора / ровное место»;
3. статус точки не может быть выше `candidate/traditional` без нового доказательства.

Современная Гора Блаженств над Табхой — практический картографический кандидат, но точный уступ внутри склона не установлен, а современный храм Барлуцци стоит выше древней византийской капеллы.

Доступные источники **не доказывают непрерывную память о точном месте с I в. до современности**. Петр Диакон передаёт позднеантичную традицию о гроте; археология и позднейшие паломнические/храмовые слои существуют, но между ними нет здесь непрерывного документального ряда, который позволял бы отождествить современный храм с местом проповеди. Поэтому статус — `candidate/traditional`, а не «непрерывно известное место».

## 📄 Кандидаты локализации

| Кандидат | Положение | Research-статус | «За» | «Против» |
|---|---|---|---|---|
| **Хребет над Табхой** (современная Гора Блаженств над Гептапегоном) | СЗ берег Галилейского моря, между Табхой и Капернаумом; Product `32.882,35.5556` | **`candidate`** (традиционное место; Product не хранит отдельный identification status) | позднеантичная письменная традиция о гроте у nearby mountain; византийская капелла на нижнем склоне; близость к капернаумскому контексту Мф 4:13–5:1 | Евангелия гору не называют; традиция письменно фиксируется только в IV в.; непрерывная память от I в. до современности не доказана; точный уступ не совпадает автоматически с современным храмом 1937–1938 гг.; датировка капеллы в публикациях различается |
| **Рога Хаттина** (Карней-Хиттин) | примерно 8 км З Тивериады | **`alternative`** | средневековая/крестоносная традиция `Mons Beatitudinum`; двугорбая гора доминирует над округой | дальше от капернаумского контекста Мф; традиция вторична и моложе табгской; нет раскопок, связывающих конкретный пункт с проповедью |
| **«Гора не локализуема»** | — | **`caveat`** (обязательная читательская оговорка, не координата) | строго по тексту топонима нет | отказ от точки обеднил бы карту; решается подписью `traditional`, а не утверждением точной локализации |

**Вывод по кандидатам:** сохранить хребет над Табхой как `candidate/traditional`; Рога Хаттина показывать только как `alternative`; текстовую неопределённость — как обязательную `caveat`. Не повышать традиционную точку до `primary` и не называть её «местом, указанным в Евангелии».

## 📜 Источники, локаторы и evidence classes

`HOLD` — не evidence class. `publicationState` указан отдельно; общий `PUBLICATION_HOLD` распространяется на досье и любой Product transfer.

| ID | Источник и проверенный локатор | evidenceClass | accessState | locatorState | rightsState | publicationState | HOLD / назначение |
|---|---|---|---|---|---|---|---|
| MB-P01 | Product `data/atlas/places/mount-beatitudes.json` @ `e522af4`, blob `992513a43ed67521c244b8988928924aaa36a8ce` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Текущее состояние Product, не историческое доказательство |
| MB-P02 | Product `data/atlas/review-decisions.json` @ `e522af4`, blob `8d2346a477aedfda17ba2366efc006b5b589f040` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | `dossierConfirmed` и `typeOverrides` уже существуют |
| MB-P03 | Product `karty/yeshua/route.json` @ `e522af4`, blob `abbed9f16db64f91c2cd6bcee6e5a38c85b3d8ec`; place `mount_beatitudes`, `(650,662)` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Место действительно присутствует на маршруте yeshua |
| MB-T01 | [SBLGNT Matthew](https://github.com/Faithlife/SBLGNT/blob/1c804c41b98a92f4d3be04260d2e03e4cf7654fc/data/sblgnt/text/Matt.txt), commit `1c804c41…`, Matt 5:1; SHA-256 `4fa718540cbc6330591b233c99c68bbf52b85afc90016e4188efe5cd9719eeb0` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | CC BY 4.0; `ἀνέβη εἰς τὸ ὄρος`; не witness-аппарат |
| MB-T02 | [SBLGNT Luke](https://github.com/Faithlife/SBLGNT/blob/1c804c41b98a92f4d3be04260d2e03e4cf7654fc/data/sblgnt/text/Luke.txt), тот же commit, Luke 6:17; SHA-256 `102d65ec7a91271777115d1a605688776adfda6a1188680ccf593e27e3e876d6` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | CC BY 4.0; `ἐπὶ τόπου πεδινοῦ`; не witness-аппарат |
| MB-H01 | [Custodia di Terra Santa, “Tabgha”](https://www.custodia.org/en/sanctuaries/tabgha/), раздел Christian tradition | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PERMISSION_REQUIRED | REFERENCE | `RIGHTS_HOLD` для повторного использования; традиция о гроте у горы; современное и древнее святилища различаются |
| MB-H02 | M. Luca, [“Il monte delle Beatitudini”](https://sbf.custodia.org/sites/default/files/2024-11/Luca%20-%20Tabgha%20Beatitudini%202024.pdf), Studium Biblicum Franciscanum (2024), pp. 1–3 | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PERMISSION_REQUIRED | REFERENCE | `RIGHTS_HOLD` для повторного использования; даты раскопок/капеллы и отношение грота, капеллы и современного храма |
| MB-H03 | [Hebrew University CORPS monastery database, Heptapegon](https://dig.corps-cmhl.huji.ac.il/Monasteries/heptapegon-en-hashiva-et-tabgha-sermon-mount), Location / General description / Architectural evolution | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Размеры комплекса; датировка Bagatti IV в. против Ovadia VI в.; раннеисламская керамика |
| MB-H04 | B. Bagatti, “La cappella sul Monte delle Beatitudini. Scavo della Custodia di Terra Santa”, *Rivista di Archeologia Cristiana* 14 (1937), 43–91; [MaNDA record 619177](https://mandadb.hu/tetel/619177/La_Cappella_sul_monte_delle_Beatitudini), [PDF 965647](https://mandadb.hu/dokumentum/965647/lacappellasulmontedellebeatitudini.pdf), 55 pp. | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | Полный текст прочитан; MaNDA указывает CC BY 4.0. `EVIDENCE_HOLD` / `LOCATOR_HOLD` только для визуальной колляции Tav. I–III и OCR-критических мест; `ARCHIVE_HOLD` и `RIGHTS_HOLD` сняты для цифровой копии |
| MB-H05 | B. Cobbey Crisler, “The Acoustics and Crowd Capacity of Natural Theaters in Palestine”, *Biblical Archaeologist* 39/4 (1976), 128–141 | B1 | PARTIAL_OBJECT | COARSE_LOCATOR_ONLY | PERMISSION_REQUIRED | REFERENCE | `LOCATOR_HOLD`, `EVIDENCE_HOLD`: полный текст не читался; исследовалась Cove of the Sower, не точный пункт горы Блаженств |
| MB-H06 | [BiblePlaces, Cove of the Sower](https://www.bibleplaces.com/coveofsower/), описание исследования Crisler и полевых наблюдений | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Вторичная сводка: 5–7 тыс. слушателей в районе бухты; не доказательство локализации проповеди |
| MB-H07 | Peter the Deacon / фрагмент Эгерии, воспроизведённый Custodia и SBF | B1 | PARTIAL_OBJECT | COARSE_LOCATOR_ONLY | PERMISSION_REQUIRED | REFERENCE | `LOCATOR_HOLD`, `RIGHTS_HOLD`: вторичный маршрут цитаты; первичная сверка — MB-H08/MB-H10, аппарат CSEL — MB-H11; Weber MB-H09 не получен |
| MB-H08 | Petrus Diaconus, *Liber de locis sanctis*, [Migne, *Patrologia Latina* 173](http://www.documentacatholicaomnia.eu/04z/z_1107-1140__Petrus_Diaconus__Liber_De_Locis_Sanctis__MLT.pdf.html), cols. 1115–1134B; Galilee itinerary, Capernaum/Tabgha paragraph, фраза `inde in montem, qui juxta est, est spelunca…` | A2 | FULL_OBJECT_VERIFIED | COARSE_LOCATOR_ONLY | PERMISSION_REQUIRED | REFERENCE | Печатный латинский текст прочитан напрямую. `RIGHTS_HOLD`, `PUBLICATION_HOLD`; `LOCATOR_HOLD` на точную колонку/страницу. Это старое печатное издание, не автограф и не критический аппарат |
| MB-H09 | R. Weber (ed.), Petrus Diaconus, *Liber de locis sanctis*, in *Itineraria et alia geographica*, CCL 175 (Turnhout, 1965), pp. 93–103 | A2 | CATALOG_ONLY | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | `EVIDENCE_HOLD`, `ARCHIVE_HOLD`: критическое издание идентифицировано, но не получено; его рукописная колляция, редакторские знаки и происхождение фрагмента не проверены |
| MB-H10 | G. F. Gamurrini (ed.), *S. Hilarii Tractatus de mysteriis et hymni et S. Silviae Aquitanae Peregrinatio ad loca sancta. Accedit Petri Diaconi Liber de locis sanctis* (Romae, 1887), pp. 111–143, spec. p. 132; [Internet Archive](https://archive.org/details/shilariitractat01petrgoog), [full text](https://archive.org/download/shilariitractat01petrgoog/shilariitractat01petrgoog_djvu.txt) | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | Public-domain издание; прямо прочитана фраза `Inde in montem, qui iuxta est, est spelunca…`; точная страница p. 132. Не критический аппарат |
| MB-H11 | P. Geyer (ed.), *Itinera hierosolymitana saeculi IIII–VIII*, CSEL 39 (Vindobonae, 1898), Petri Diaconi pp. 106–143, spec. p. 113 и apparatus; [Corpus Corporum id 14900](https://mlat.uzh.ch/browser/14900:11), [scan record](https://archive.org/details/itinerahierosol00geyegoog), [OCR](https://archive.org/download/itinerahierosol00geyegoog/itinerahierosol00geyegoog_djvu.txt) | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Текст и аппарат прочитаны; OCR скана подтверждает `specula` и `spelunca C specula ipse conieci`. `specula` — конъектура Гейера, а не чтение рукописи; изображение страницы не осмотрено. Год `2014` в метаданных CC не принят как дата издания: библиография и скан указывают 1898. Не заменяет Weber CCL 175 и визуальную колляцию |

## 🔬 Анализ и отрицательные данные

### 1. Текст: «гора» и «ровное место» не называют топоним

SBLGNT Мф 5:1 читает `ἀνέβη εἰς τὸ ὄρος` — «взошёл на гору»; SBLGNT Лк 6:17 читает `ἐπὶ τόπου πεδινοῦ` — «на ровном месте». Ни один отрывок не даёт имени горы. Редакционный текст не решает вопрос о том, одна ли это проповедь или две, и не указывает координату.

Терраса на склоне — правдоподобная географическая модель, а не текстовый факт. Вариант «две проповеди» должен оставаться допустимой экзегетической альтернативой, если он подаётся как интерпретация, а не как установленный consensus.

### 2. Петр Диакон / Эгерия: проверенная печатная формулировка и точный HOLD

Прямо прочитан латинский текст Петра Диакона в Migne, *Patrologia Latina* 173, cols. 1115–1134B, в Galilee-разделе, в абзаце о Капернауме, Семи источниках и nearby mountain (`MB-H08`). Напечатано:

> Juxta cujus ecclesia paricetes via publica transit, ubi Mattbæus apostolus teloneum habuit ; inde in montem, qui juxta est, est spelunca, in qua ascendens beatitudines dixit Salvator.

Два дополнительных печатных маршрута прочитаны напрямую:

- **Gamurrini 1887, p. 132** (`MB-H10`): `Iuxta cuius ecclesiae parietes via publica transit, ubi Mattheus apostolus theloneum habuit. Inde in montem, qui iuxta est, est spelunca, in qua ascendens beatitudines dixit Salvator.` Это типографически независимая от Migne публикация, а не новый рукописный свидетель; здесь есть точный страничный локатор. Орфография отличается от MPL (`parietes` / `paricetes`, `Mattheus` / `Mattbæus`, `theloneum` / `teloneum`), но ключевое чтение — `spelunca`.
- **Geyer, CSEL 39, p. 113 и apparatus** (`MB-H11`): текст печатает `Inde in montem, qui iuxta est, est specula, in qua ascendens beatitudines dixit Saluator.` Однако аппарат прямо говорит: **`spelunca C specula ipse conieci`**. Следовательно, `specula` — **конъектура Гейера**, а не рукописное чтение и не независимый свидетель; кодекс `C` даёт `spelunca`. OCR Google-скана также содержит и `specula` в тексте, и эту аппаратную формулу; само изображение страницы ещё не осмотрено.

Багатти в первичном отчёте 1937 г., pp. 39–40, приводит тот же фрагмент по изданию Гамуррини и обсуждает `spelunca` / `specula`: он предпочитает чтение кодекса `spelunca`, поскольку оно согласуется с найденной гротой. Теперь это соотносится с аппаратом CSEL 39: Гейер также знал чтение `C` как `spelunca`, но сам предложил конъектуру `specula`. Это не отменяет археологического аргумента Багатти и не делает `specula` древним свидетельством.

Извлечение PDF сохраняет типографические неровности староиздания (`paricetes`, `Mattbæus`); они не исправляются молча. Для настоящего досье существенна вторая часть: **«далее есть гора, которая рядом, есть грот, в который, поднявшись, Спаситель сказал блаженства»**. Это подтверждает печатную латинскую традицию о гроте у nearby mountain, но не устанавливает современный храм Барлуцци и не доказывает непрерывную память о точном уступе.

Границы проверки точные:

- оригинальный Galilee-раздел *Itinerarium Egeriae* не сохранился; текст доходит через более поздний сборник Петра Диакона;
- проверены **MPL 173, Gamurrini 1887 и CSEL 39 с аппаратом**, но не автограф и не визуальная рукописная колляция;
- точная страница Gamurrini (p. 132) и страница CSEL с аппаратом (p. 113) зафиксированы; точная колонка MPL внутри cols. 1115–1134B в извлечении не установлена — остаточный `LOCATOR_HOLD` только для MPL;
- критическое издание R. Weber, CCL 175 (1965), pp. 93–103, идентифицировано, но не получено — `EVIDENCE_HOLD`, `ARCHIVE_HOLD`; его текст и аппарат не могут считаться проверенными по CSEL;
- Custodia и SBF остаются вторичными маршрутами (`MB-H01`, `MB-H02`, `MB-H07`), а не заменой первичной сверки.

Поэтому корректная формулировка — «позднеантичная традиция, сохранённая через Петра Диакона; MPL 173, Gamurrini 1887 и CSEL 39 прочитаны, причём `specula` в CSEL — редакторская конъектура», а не «Эгерия точно указала нынешнюю точку» или «критический текст Weber полностью проверен».

### 3. Археология: первичный отчёт Багатти прочитан

Полный текст отчёта Bellarmino Bagatti, “La cappella sul Monte delle Beatitudini. Scavo della Custodia di Terra Santa”, *Rivista di Archeologia Cristiana* 14 (1937), pp. 43–91, получен из MaNDA (55-страничный оттиск, document 965647) и прочитан (`MB-H04`). Цифровая копия опубликована с лицензией CC BY 4.0. Прямо проверены:

- **pp. 1–2:** раскопки назначены в 1935 г.; начаты **20 мая**, возобновлены **13 декабря** и продолжались до конца месяца. Следовательно, первичный отчёт датирует начало работ 1935 г.; указание Custodia на 1936 г. — вторичное расхождение.
- **pp. 11–13, Tav. I–II:** капелла в один неф имела внутри **7,20 × 4,48 м**, глубину апсиды **2,80 м** и длину атриума **2,65 м**. Под капеллой находилась естественная грота приблизительно **4,20 × 2,20 × 3,50 м**, с южным входом и перепадом **2,50 м**.
- **pp. 12–13:** обнаружены два разных мозаичных пола. Более поздний мозаик `b` следует линии штукатурки, перекрывающей первоначальный мозаик `a`; различие подтверждается также техникой, размером тессер и палитрой. Это фиксирует как минимум две строительные/ремонтные фазы.
- **pp. 31–32:** Багатти интерпретирует гроту как возможную крипту и объясняет выбор крутого склона существовавшим священным воспоминанием. Это аргумент автора, а не доказательство точного места проповеди.
- **pp. 37–38:** датированных предметов не найдено; хронология построена на сравнении плана, кладки, мозаиков и керамики. Вывод сформулирован осторожно: памятник возник, **«forse verso la fine del IV secolo»**, затем был восстановлен в более поздний византийский период и использовался в ранний арабский период.
- **pp. 47–49:** в заключении Багатти называет святилище памятником позднеантичной традиции и делает более сильный вывод о его подлинности. Однако там же он признаёт, что после разрушения память о месте **оставалась неопределённой** и что в XV–XVIII вв. была **частичная прерывистость** традиции. Это прямо не поддерживает тезис о непрерывной памяти.

Современный храм Барлуцци, по Luca 2024, построен в 1937 г. **выше** на том же склоне, а не на месте древней капеллы. Датировка капеллы концом IV в. остаётся сравнительным выводом Багатти, а не датированной надписью; HUJI также фиксирует альтернативную датировку Ovadia — VI в.

**Остаточные HOLD:** `ARCHIVE_HOLD` и `RIGHTS_HOLD` для цифровой копии сняты; сохраняются `EVIDENCE_HOLD` / `LOCATOR_HOLD` для визуальной колляции Tav. I–III, проверки OCR-критических строк и привязки отдельных находок к плану. Общий `PUBLICATION_HOLD` досье остаётся.

### 4. Акустика: региональный аргумент, не локализационное доказательство

Исследование Crisler (1976) относилось к **Cove of the Sower** между Капернаумом и Табхой, а не к точно указанному уступу современной Горы Блаженств. BiblePlaces приводит оценку 5–7 тыс. слушателей для области ниже дороги, но полный оригинал статьи здесь не читался.

Поэтому акустика может поддерживать общую правдоподобность галилейского склона как места публичного обучения, но не доказывает:

- что проповедь состоялась именно на этом склоне;
- что современный храм стоит на точке проповеди;
- что толпа была именно такого размера.

Прежняя формулировка «акустические замеры склона подтверждают слышимость на тысячи слушателей» должна быть заменена на «исследование соседней бухты дает региональный аргумент правдоподобия».

### 5. Product: точка и review state

Product хранит традиционный `manualGeo` и placement на `yeshua`; `needsReview:false` уже обеспечен строкой `dossierConfirmed`. Это не означает, что Research доказал точную локализацию. Для интерфейса достаточно:

- подпись «Гора Блаженств (традиционное место)»;
- бейдж `candidate/traditional`;
- читательская оговорка «Евангелия гору не называют»;
- source drawer с традицией, археологией и границей доказательства.

## 🗺 Решение для Атласа

1. Точка остаётся на традиционном хребте над Табхой, статус **`candidate/traditional`**, подпись: «Гора Блаженств (традиционное место)».
2. Панель вариантов: Рога Хаттина (`alternative`, средневековая традиция) + обязательная оговорка «Евангелия гору не называют» (`caveat`).
3. Тултип: Мф 5:1 и Лк 6:17 рядом; справка о «ровном месте» как модели, а не как доказанном точном уступе.
4. Не использовать современный храм 1937–1938 гг. как археологический маркер I века; в source drawer отдельно указывать древнюю капеллу на нижнем склоне.
5. Не повышать статус до `primary` и не утверждать, что Эгерия или акустика установили точное место.
6. Product data в этом research patch не меняется; существующий `dossierConfirmed` остаётся основанием текущего `needsReview:false`, если owner не решит иначе.

## ⏳ Хронология вопроса

- **I в. н. э.** — Мф 5:1: «гора»; Лк 6:17: «ровное место»; топонима нет.
- **Около 381–384 гг.** — Эгерия посещает Святые места; Galilee-фрагмент её itinerarium утрачен, традиция о гроте сохраняется через Петра Диакона.
- **IV–VI вв.** — византийская капелла и связанный комплекс на склоне над Табхой; датировка основания капеллы дискуссионна (Bagatti: возможно конец IV в.; Ovadia: VI в.).
- **Средневековье** — крестоносная традиция `Mons Beatitudinum`; в более поздней традиции локализация связывается также с Рогами Хаттина.
- **1935** — раскопки Багатти древнего святилища: первичный отчёт датирует начало 20 мая и возобновление 13 декабря; 1936 г. в Custodia — вторичное расхождение.
- **1937–1938** — строительство современного храма Барлуцци выше древней капеллы.
- **1976** — публикация акустического исследования Cove of the Sower.
- **2026-12-07 (UTC)** — проверены Product record, SBLGNT, Custodia/SBF, HUJI, вторичный акустический маршрут, Петр Диакон в MPL 173, Gamurrini 1887 и CSEL 39 с аппаратом, а также полный текст отчёта Багатти 1937 г. из MaNDA; Weber CCL 175, рукописная передача Петра и визуальная колляция планов Багатти остаются `EVIDENCE_HOLD` / `LOCATOR_HOLD`.

## 🧾 Supersession прежних формулировок

Эта редакция заменяет следующие утверждения предыдущей версии:

- **«Level A / Level B / Level C»** → `SUPERSEDED`: используются только `A1/A2/A3/B1/C/D` и независимые оси состояния.
- **«Эгерия описывает гору, где Господь учил блаженствам»** → `SUPERSEDED`: печатный Петр Диакон говорит о гроте у nearby mountain; MPL 173 и Gamurrini 1887 дают `spelunca`, CSEL 39 печатает `specula` как конъектуру Гейера. Точный маркер современного храма не указан, Weber не проверен.
- **«непрерывная память паломников»** → `SUPERSEDED`: доступные источники дают позднеантичную традицию и более поздние слои, но не непрерывный документальный ряд от I в. до современности.
- **«акустические замеры склона подтверждают тысячи слушателей»** → `SUPERSEDED`: исследование касалось Cove of the Sower; это региональный аргумент, не доказательство локализации.
- **«досье закрывает review»** → `SUPERSEDED`: на Product anchor review уже закрыт строкой `dossierConfirmed`; эта редакция только уточняет доказательную границу.
- **«византийская капелла IV–VI вв.» как единогласие** → `SUPERSEDED`: датировка основания различается; комплекс и его фазы нужно описывать отдельно.
- **«отчёт Багатти не читался»** → `SUPERSEDED`: полный текст получен из MaNDA и прочитан; остаются только HOLD по планам и OCR-критическим местам.
- **«1935/1936» как неразрешённое расхождение** → `SUPERSEDED`: первичный отчёт Багатти датирует начало работ 1935 г.; 1936 г. остаётся вторичным указанием Custodia.

## 🔒 Rights / publication boundary

- Досье имеет `publicationState:REFERENCE`; **`PUBLICATION_HOLD`** до отдельного Product/owner approval.
- SBLGNT распространяется по **CC BY 4.0**; короткие текстологические локаторы допустимы с атрибуцией.
- Страницы Custodia/SBF заявляют права владельца; текст и изображения не копировались в Product и требуют разрешения для повторного использования (`RIGHTS_HOLD`).
- PDF MPL 173 на Documenta Catholica Omnia прочитан для проверки, но его страница заявляет права Cooperatorum Veritatis Societas; воспроизведение сканов/существенных фрагментов не разрешено (`RIGHTS_HOLD`, `PUBLICATION_HOLD`). Короткая цитата приведена только как исследовательский locator.
- Изображения HUJI, BiblePlaces и сканы публикаций не воспроизводились; ссылки оставлены как research leads.
- Отчёт Багатти получен из MaNDA под CC BY 4.0; полный текст прочитан, но планы и OCR-критические места ещё не коллированы визуально. Полный текст Crisler не читался. Для Петра проверены печатные MPL 173, Gamurrini 1887 (public domain) и CSEL 39 с аппаратом; права скана/цитирования CSEL требуют отдельного подтверждения. Weber CCL 175 и рукописная передача остаются под HOLD.

## ➡️ Следующее проверяемое действие

1. Получить критический текст Петра Диакона R. Weber, CCL 175 (1965), pp. 93–103, и сверить фрагмент Эгерии, редакторские знаки, рукописную основу и точную колонку/страницу; MPL 173, Gamurrini 1887 и CSEL 39 с аппаратом уже прочитаны, но не заменяют Weber для снятия `EVIDENCE_HOLD`.
2. Визуально коллировать Tav. I–III отчёта Багатти и OCR-критические строки pp. 1–2, 11–13, 37–40 и 47–49; полный текст уже прочитан, но планы и отдельные находки ещё не проверены по изображениям.
3. Сверить датировку капеллы и монастыря по керамике и позднейшим публикациям, не растворяя IV–VI вв. в одну дату.
4. Если акустический аргумент нужен Product, получить полный Crisler 1976 и проверить, какие именно участки бухты измерялись; не переносить оценку на точку горы Блаженств.
5. Product owner решает, нужна ли отдельная альтернативная точка Хаттина в интерфейсе или достаточно source-drawer записи.
