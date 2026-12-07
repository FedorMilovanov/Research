# Эммаус (`emmaus`) — P2-досье

- **Владелец кейса:** этот файл.
- **Product read anchor:** `e522af445ec4b6ca684ed920853a364c346ada03` (только чтение; запись в Product не производилась).
- **Текущее состояние Product:** `data/atlas/places/emmaus.json` существует; `needsReview:false`, `rank:3`, `type:city`; `geo` указывает на Qalunya; единственная карта записи — `maccabim`; в `karty/yeshua/route.json` Эммауса нет.
- **Статус Research:** текстовая развилка расширена до 60 / 160 / 7 стадий; маршруты доступа к рукописям и Product placement проверены; Product handoff и owner review открыты; `PUBLICATION_HOLD` сохраняется.
- **Позиция сайта:** явление Воскресшего на пути в Эммаус (Лк 24:13–35) — историческое событие; спорны не событийная основа, а локализация селения и текстовая цифра расстояния.

## 🚩 Суть вопроса

В широко поддерживаемом чтении Лк 24:13 Эммаус назван селением (`κώμη`), отстоящим от Иерусалима на 60 стадий. Существенный вариант **160 стадий** засвидетельствован, в частности, официальной транскрипцией Codex Sinaiticus. Дополнительно Old Latin Codex Palatinus (`it-e`) сообщает **7 стадий**; этот путь проверен только на уровне каталога и исследовательского реферата, не по изображению соответствующего листа.

Поэтому география Эммауса не может быть выведена из одной цифры без текстологического оговорки. Одновременно необходимо разделять три разных вопроса:

1. **Текст:** какие чтения — 60, 160 или 7 стадий — и какие рукописи/версии их поддерживают;
2. **Топонимика:** к какому современному сайту относятся Флавий, раввинские источники, 1 Макк 3:40 и позднеантичная христианская традиция;
3. **Product:** какой кандидат уже выбран в реестре и на каких картах он реально присутствует.

Точное селение Лк 24:13 научно не установлено. Допустимый результат — несколько кандидатов с собственными сильными и слабыми сторонами, а не единственная «доказанная» точка.

## 🧭 Crosswalk #655–#661 и собственный вклад #662

Этот синтез **не является независимым открытием Эммауса после #655–#661**. PR #662 — редакторская и источниковедческая реконсиляция на фиксированном Product anchor, а не претензия на роль интегратора чужих кандидатов. Закрытые #655, #660 и #661 не возобновляются; активные #656, #657, #658 и #659 сохраняют собственные задачи и не считаются закрытыми или переписанными этим файлом.

| PR | Состояние и head на 2026-12-07 | Полезный вклад, сохранённый с атрибуцией | Как использован в #662 / граница |
|---|---|---|---|
| [#655](https://github.com/FedorMilovanov/Research/pull/655) | CLOSED/retired; `fa2af2865509c7781df6ca7c9958457cc99bb02d` | подход реестра источников; GreekNewTestament и Teca/BL как поисковые локаторы; различение греческого Иосифа и перевода Уистона; Laney как вторичный обзор | закрыт владельцем; ни один вывод не принят на доверие. Полезные строки сохранены как `EM-T14`, `EM-H05`, `EM-H06` со статусом поискового маршрута с `EVIDENCE_HOLD`, а не как собственная проверка #662 |
| [#656](https://github.com/FedorMilovanov/Research/pull/656) | OPEN/active; `a41dde64edaccdba96245a8aa61eb9df12eb1235` | IAA 2021 и Greenhut 2009; Иероним *Ep.* 108.8; Laney; Product anchor только для чтения и структурный риск соседнего Product PR #2466 | #662 самостоятельно перечитал IAA 2021 (`EM-A01`) и Greenhut 2009 (`EM-A02`) и зафиксировал Product anchor. Иероним остаётся вторичным свидетельством (`EM-H04`); активная работа #656 не присваивается |
| [#657](https://github.com/FedorMilovanov/Research/pull/657) | OPEN/conditional; `b89f277d042dded2a12079745a12fdf00a3a694b` | source-attribution correction; осторожность с witness-аппаратом; точный Product-locator; отдельная ономастика Клеопы/Клопы | #662 сохраняет исправление локатора и запрет выдавать вторичную реконструкцию аппарата за колляцию. Причинные версии о происхождении 160 и ономастика не импортированы; последующая задача остаётся за #657 |
| [#658](https://github.com/FedorMilovanov/Research/pull/658) | OPEN/active; `1d6a2f63cbf16d0b44df1e7a7345aeefe19b6164` | кандидатский доказательный пакет; текстуально-географические поправки; аудит реестра и reflected-y similarity fit | fit используется ниже только как **атрибутированная диагностика #658**, не как самостоятельное открытие или доказательство геодезии. Кандидатский пакет и аудит не становятся корпусным authority |
| [#659](https://github.com/FedorMilovanov/Research/pull/659) | OPEN/active; `22ec0ae453829f6b2bc99fe562e30eb6abba1ab1` | прямое чтение SBLGNT и Niese/Perseus; различение 30 у Низе и 60 в примечании Уистона; Product readback | #662 независимо перечитал SBLGNT (`EM-T01`) и греческий Niese/Perseus (`EM-H01`). Уистон сохранён как `EM-H05`; вопрос аппарата остаётся `EVIDENCE_HOLD`. Активная задача #659 не закрывается |
| [#660](https://github.com/FedorMilovanov/Research/pull/660) | CLOSED/retired; `0e9b3192e6028411bc0e057bb3295fd661269f90` | широкий source ledger (Thiede, Fischer–Isaac–Roll, Vincent–Abel, Gichon/Sussman); модель пешеходного дня; пакет о учениках | закрыт владельцем. Полезные книжные/раскопочные строки сохранены как `EM-A09`–`EM-A12` только на уровне каталожных/ссылочных маршрутов; «ведущий кандидат», причинная гармонизация 160 и модель дней не приняты. Пакет о учениках вне географического охвата #662 |
| [#661](https://github.com/FedorMilovanov/Research/pull/661) | CLOSED/retired; `2ad57d5b721be58648a22f52812e4681c93cc35a` | третье чтение 7 стадий в Old Latin; текстуально-географическая дельта и Product observations | #662 сохраняет 7 стадий как каталожно-реферативное свидетельство (`EM-T10`, `EM-T11`) с точным `EVIDENCE_HOLD`. Кандидатский JSON, валидатор и Product-дельты #661 не импортируются |

**Собственный вклад #662:** независимое read-only чтение Product на `e522af4`; прямая проверка SBLGNT, официальной транскрипции Синайского кодекса, греческого Niese/Perseus, перевода Евсевия и IAA/Greenhut; исправление конфляции маккавейского, иосифова и луканова Эммаусов; явное разведение текста, топонимики и Product placement; редакторское сведение source states и HOLD. Это не новая идентификация и не интеграция активных PR. В отдельном досье `mount-beatitudes` собственный вклад — прямое чтение печатного Петра Диакона в MPL 173 и полного текста отчёта Багатти 1937 г. с сужением HOLD до планов и OCR-критических мест.

**Полезные чужие source rows сохранены без повышения статуса:** GreekNewTestament (`EM-T14`), Уистон/Perseus (`EM-H05`), Laney (`EM-H06`), Vincent–Abel, Thiede, Fischer–Isaac–Roll и Gichon/Sussman (`EM-A09`–`EM-A12`). Их `accessState` отражает доступность именно в #662; полное чтение в другом PR не объявляется полным чтением здесь.

## 📄 Кандидаты локализации

Расстояния ниже — **расчёт по прямым координатам Product**, а не измерение древней дороги. Исходная точка — Product `jerusalem` (`31.776667, 35.234167`); для пересчета использован обычный римский стадий 185 м. Эти цифры являются проверкой масштаба, но не воспроизводят маршрутную дистанцию.

| Кандидат | Координаты Product | Прямое расстояние / стадии при 185 м | Статус Product @ anchor | Research-оценка | Сильная сторона | Слабая сторона |
|---|---|---:|---|---|---|---|
| **Qalunya / Моца / Колония** | `31.79289, 35.16419` | 6,86 км / ≈37,1 | `candidate`, score 338; `geo` записи | **`candidate`** | римское поселение с колоннадной улицей и перистильным двором, использовавшимися до IV в.; византийская церковь; раввинские источники знают Моцу ниже Иерусалима; отчёт IAA 2021 г. склоняется к Emmaus/Colonia | нет надписи, прямо отождествляющей сайт с Эммаусом Луки; 30 стадий у Флавия не равны 60/160; раскопки нижней Qaluniya не выявили римской колонии, поэтому локализация внутри района остаётся открытой; сама римская колония не доказывает лукановскую идентичность |
| **Эммаус-Никополь / Имвас** | `31.8393, 34.989458` | 24,15 км / ≈130,5 | `alternative`, score 240 | **`alternative`** | сильнейшая позднеантичная христианская традиция; Евсевий и Иероним связывают Никополь с Эммаусом и домом Клеопы | прямое расстояние ближе к 130, чем к 160 стадиям; дорожная оценка может приближаться к 160, но маршрут здесь не измерен; не согласуется с чтением 60; культовая традиция не является географическим доказательством современником событий |
| **Эль-Кубейбе** | `31.839933, 35.13685` | 11,58 км / ≈62,6 | `minor`, score 60 | **`minor`** | очень близко к 60 стадиям; римский слой и крестоносная церковь; Багатти сообщает о римской керамике | идентификация как Emmaus впервые сообщается только в 1290 г.; римский слой сам по себе не доказывает имя; древнего имени «Эммаус» не засвидетельствовано |
| **Абу-Гош / Кириаф-Иарим** | `31.80742, 35.107541` | 12,45 км / ≈67,3 | `rejected`, score −21 | **`rejected`** | расстояние примерно совместимо с 60 стадиями; крестоносная церковь | нет надёжного отождествления с Эммаусом Луки; прежняя ссылка на ветеранскую колонию Флавия была ошибочной: BJ 7.216–218 даёт 30 стадий и обычно связывается с Моцей/Колонией, не с Абу-Гош |
| **Артас** | `31.689167, 35.186111` | 10,74 км / ≈58,0 | `rejected`, score −17 | **`rejected`** | расстояние само по себе близко к 60 стадиям | Product отвергает кандидата; новых A-class опор в этом проходе не получено; совпадение дистанции не создаёт идентификации |
| **Хирбет-Хамаса** | `31.70639, 35.10816` | 14,25 км / ≈77,0 | `rejected`, score −17 | **`rejected`** | — | Product отвергает кандидата; новых A-class опор не получено; расстояние не согласуется ни с 60, ни с 160 стадиями |

**Вывод по кандидатам:** Qalunya остаётся текущим картографическим кандидатом Product и имеет серьёзную археологическую базу, но не получает статус `primary`. Никополь — сильнейшая традиционная альтернатива, а не безусловный default. Эль-Кубейбе остаётся `minor` до появления более ранней идентификации. Абу-Гош не должен показываться как живой кандидат на основании прежней конфляции с Флавием.

## 🔎 Текстовая развилка 60 / 160 / 7

### Проверено

- **60 стадий** имеет широкую и раннюю поддержку. Аппарат STEP перечисляет среди свидетелей `P75`, `A`, `B`, `D`, `L`, `W` и версии. Это перечень по вторичному аппарату, а не независимая колляция каждого свидетеля в этом досье.
- **SBLGNT**, commit `1c804c41b98a92f4d3be04260d2e03e4cf7654fc`, файл `data/sblgnt/text/Luke.txt`, строка Luke 24:13, читает `σταδίους ἑξήκοντα`; SHA-256 файла — `102d65ec7a91271777115d1a605688776adfda6a1188680ccf593e27e3e876d6`. Это проверка редакционного текста, не полного witness-аппарата.
- **160 стадий** — существенный вариант, а не «незначительное меньшинство». Официальная транскрипция Codex Sinaiticus читает `σταδιους εκατον εξηκοντα`.
- Точный локатор Синайского кодекса: repository `itsee-birmingham/codex-sinaiticus`, commit `af1633b5102cbe6200e79053cc618ac447e1bb16`, файл `sinaiticus_full_v195.xml`, SHA-256 `b676767c4511ff71393ade69cc6049e2731c235c1a08e7e106f45f00a6dd7233`; verse node `V-B35K24V13-35-LUKE`; quire/folio/column `Q79-7r-3`; строки 28–30.
- Каталожное structural mapping даёт цепочку `Q79-5r = BL f.244r`, `Q79-7v = BL f.246v`; следовательно, `Q79-7r` указывает на **BL Add MS 43725, f. 246r**, canvas `man_10000000.0x000492`. Это точный locator lead для изображения, но **не визуальное прочтение**; сам mapping имеет статус `C` до проверки по первичному изображению.
- **7 стадий** сообщаются для Old Latin Codex Palatinus (`it-e`). Vetus Latina register идентифицирует его как VL 2/e, V в.; статья S. Reece, “Seven Stades to Emmaus”, *NTS* 48/2 (2002), 262–266, доступна здесь только по метаданным/реферату. Прямое изображение нужного листа и полный текст статьи не получены.

### Маргиналия «Ориген»: конфликт маршрутов

- Специализированный текстологический блог сообщает о заметке в минускуле 34, связывающей чтение 160 с «Ωρ.», и о сходной заметке в минускуле 194 на f.188v.
- FAQ Emmaus-Nicopolis утверждает обратное распределение атрибуции: минускул 194 называет Оригена, а минускул 34 имеет сходную заметку без него.
- Современный Teca record для Laurenziana Plut.6.33 (минускул 194) найден: item `340941`, identifier `IT:FI0100_Plutei_06.33`; лист f.188v соответствует item `340772`, filename `340773.jp2`. IIIF `info.json` для `plutei:340772` работает (3575 × 4094), но image body, thumbnail и download возвращают HTTP 500.
- Следовательно, атрибуция «Ориген читал 160» остаётся **`EVIDENCE_HOLD`**. Допустимо только: «позднейшая маргинальная традиция связывает чтение 160 с Оригеном; первичная сверка не выполнена».

### Codex Sinaiticus, Coislin 195 и минускул 194: состояние доступа

| Объект | Проверенный маршрут | Что подтверждено | Что не подтверждено |
|---|---|---|---|
| **Codex Sinaiticus / Add MS 43725** | официальный XML; BL IIIF manifest; canvas `man_10000000.0x000492` для f.246r | чтение 160 в транскрипции; каталожная привязка folio | изображение f.246r не получено; визуальное чтение не выполнено |
| **Coislin 195 / GA 34** | Gallica manifest `ark:/12148/btv1b110001383`; 496 canvases; Luke ff.241–348 | public-domain статус; общекаталожная датировка X в.; image-service metadata | точный лист Лк 24:13 не установлен; попытки получения изображений ff.338–348 завершились `SSL_ERROR_SYSCALL` / HTTP 500; OCR f.340 пуст |
| **Laurenziana Plut.6.33 / GA 194** | Teca item `340941`; f.188v → item `340772` / `340773.jp2` | метаданные: *Evangelia cum expositione incerti auctoris*, 1001–1100, пергамен, 235 × 300 мм, 263 листа; права CC BY-NC-SA | изображение f.188v не получено; заметка и её атрибуция не прочитаны визуально |

### Границы

- Официальная XML-транскрипция подтверждает чтение проекта «Codex Sinaiticus», но не заменяет независимую визуальную сверку рукописи.
- Направление текстологической порчи (60→160 или 160→60) в этом досье не решается. Возможны как гаплография/омиссия, так и гармонизация с географической традицией; география не должна подменять текстологию.
- Нельзя утверждать, что Евсевий создал чтение 160 или что Ватиканский кодекс в первоначальном виде содержал 160: эти утверждения не проверены по первичным изображениям и критическому аппарату.

## 📜 Первичные источники, локаторы и evidence classes

`HOLD` — не evidence class. `publicationState` указан отдельно для каждой строки; общий `PUBLICATION_HOLD` распространяется на досье и любой Product transfer.

| ID | Источник и проверенный локатор | evidenceClass | accessState | locatorState | rightsState | publicationState | HOLD / назначение |
|---|---|---|---|---|---|---|---|
| EM-P01 | Product `data/atlas/places/emmaus.json` @ `e522af4`, blob `f67e76e56f1fd753aeb15041373648a7ca79b8d4` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Только текущее состояние Product, не историческое доказательство |
| EM-P02 | Product `data/atlas/places-draft.json` @ `e522af4`, blob `1f9a6c9cff8e566db61987593ee43769ada4fd63` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Draft-состояние того же place ID |
| EM-P03 | Product `karty/yeshua/route.json` @ `e522af4`, blob `abbed9f16db64f91c2cd6bcee6e5a38c85b3d8ec`; profile `data/route-profiles/karty-yeshua.json`, blob `9804491dcc38f76a29254af67273412b9c1d4655` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | В маршруте 15 мест; Emmaus отсутствует |
| EM-P04 | Product `data/atlas/review-decisions.json` @ `e522af4`, blob `8d2346a477aedfda17ba2366efc006b5b589f040` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Нет строки `emmaus`; auto-confirm сработал по однокарточному правилу |
| EM-T01 | [SBLGNT Luke](https://github.com/Faithlife/SBLGNT/blob/1c804c41b98a92f4d3be04260d2e03e4cf7654fc/data/sblgnt/text/Luke.txt), commit и SHA выше | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | CC BY 4.0; подтверждает `ἑξήκοντα` в редакционном тексте |
| EM-T02 | [Codex Sinaiticus Project transcription](https://github.com/itsee-birmingham/codex-sinaiticus), commit и XML locator выше | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | STORAGE_ONLY | REFERENCE | `RIGHTS_HOLD`, `PUBLICATION_HOLD`: CC BY-NC-SA 3.0; повторное использование в Product не очищено |
| EM-T03 | [British Library IIIF manifest Add MS 43725](https://bl.digirati.io/iiif/ark:/81055/man_10000000.0x000001), metadata `Usage terms`; canvas f.246r | A2 | PARTIAL_OBJECT | COARSE_LOCATOR_ONLY | PUBLICATION_ELIGIBLE | REFERENCE | Manifest говорит: public domain in most countries other than the UK; территориальный Product review обязателен |
| EM-T04 | BL Add MS 43725, f.246r, canvas `man_10000000.0x000492`; [image URL](https://bl.digirati.io/images/ark:/81055/81055/man_10000000.0x000492/full/1019,1024/0/default.jpg) | A1 | NOT_ACQUIRED | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | BLOCKED | `EVIDENCE_HOLD`, `LOCATOR_HOLD`, `ARCHIVE_HOLD`, `RIGHTS_HOLD`, `PUBLICATION_HOLD`: изображение не получено/не прочитано |
| EM-T05 | [STEP Variant Apparatus, Luk.24](https://www.stepbible.org/?q=version%3DVarApp%40reference%3DLuk.24) | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Перечень свидетелей 60/160; не первичная рукопись |
| EM-T06 | [Gallica Coislin 195 manifest](https://gallica.bnf.fr/iiif/ark:/12148/btv1b110001383/manifest.json), `ark:/12148/btv1b110001383` | A2 | PARTIAL_OBJECT | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | Public domain; 496 canvases; Luke ff.241–348; точный лист Лк 24:13 не установлен |
| EM-T07 | Coislin 195, image-service metadata и попытки изображений ff.338–348 | A1 | NOT_ACQUIRED | COARSE_LOCATOR_ONLY | PUBLICATION_ELIGIBLE | BLOCKED | `EVIDENCE_HOLD`, `LOCATOR_HOLD`, `ARCHIVE_HOLD`, `PUBLICATION_HOLD`: image body не получен; OCR f.340 пуст |
| EM-T08 | [Teca Plutei, Plut.6.33](https://tecabml.contentdm.oclc.org/digital/api/singleitem/collection/plutei/id/340941), item `340941`, `IT:FI0100_Plutei_06.33` | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | STORAGE_ONLY | REFERENCE | CC BY-NC-SA; метаданные рукописи, не изображение |
| EM-T09 | Teca f.188v: item `340772`, filename `340773.jp2`; IIIF `/iiif/2/plutei:340772/info.json` | A1 | PARTIAL_OBJECT | EXACT_LOCATOR_VERIFIED | STORAGE_ONLY | BLOCKED | `EVIDENCE_HOLD`, `LOCATOR_HOLD`, `ARCHIVE_HOLD`, `RIGHTS_HOLD`, `PUBLICATION_HOLD`: info.json работает; image/thumbnail/download — HTTP 500 |
| EM-T10 | S. Reece, [“Seven Stades to Emmaus”](https://www.cambridge.org/core/journals/new-testament-studies/article/abs/seven-stades-to-emmaus/A80A34928505C35AE27021BE7FD456D9), *NTS* 48/2 (2002), 262–266 | B1 | PARTIAL_OBJECT | COARSE_LOCATOR_ONLY | PERMISSION_REQUIRED | REFERENCE | `LOCATOR_HOLD`, `EVIDENCE_HOLD`: полный текст не читался |
| EM-T11 | [Vetus Latina Gospel MS register](https://itseeweb.cal.bham.ac.uk/vetuslatina/GospelMSS/), VL 2/e / Codex Palatinus | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Идентификация рукописи; онлайн доступен только другой лист BL Add MS 40107 |
| EM-T12 | [The Text of the Gospels, Luke 24:13](https://www.thetextofthegospels.com/2018/08/luke-2413-do-you-know-way-to-emmaus.html) | B1 | PARTIAL_OBJECT | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | `EVIDENCE_HOLD`: источник перечня свидетелей, заметок 34/194 и утверждений о 017/022; единственный доступный маршрут |
| EM-T13 | Emmaus-Nicopolis, [FAQ 6](https://www.emmaus-nicopolis.org/english/frequently-asked-questions/question6) | C | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | `EVIDENCE_HOLD`: заинтересованная сторона; атрибуция Оригена конфликтует с EM-T12 |
| EM-T14 | [GreekNewTestament, Luke 24:13](https://greeknewtestament.net/lk24-13), строки транскрипций א / B / A / D | B1 | LINK_ONLY | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Полезная source row #655/#657/#659; в #662 страница не перепроверялась. `EVIDENCE_HOLD`: веб-транскрипция не заменяет facsimile и критический аппарат |
| EM-H01 | [Josephus, *Bellum Judaicum* 7.216–218](https://github.com/PerseusDL/canonical-greekLit/blob/cc8a039fd0cecbf2d03738b8bf013f0335595303/data/tlg0526/tlg004/tlg0526.tlg004.perseus-grc2.xml), PerseusDL Greek XML | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | `Ἀμμαοῦς`, `χωρίον`, `σταδίους τριάκοντα`, 800 ветеранов; цифра 30 в греческом тексте Низе |
| EM-H02 | Josephus, *Bellum Judaicum* 3.54–56, тот же XML | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | `Ἀμμαοῦς` в перечне топархий Иудеи; не доказательство тождества с селением Луки |
| EM-H03 | [Eusebius, *Onomasticon*, Wolf translation](https://www.tertullian.org/fathers/eusebius_onomasticon_02_trans.htm), Section E, Gospels, entry 457 | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Дом Клеопы; «ныне Nicopolis»; **расстояния нет** |
| EM-H04 | Oxford Cult of Saints, [E06491, Jerome Letter 108.8](http://csla.history.ox.ac.uk/record.php?recid=E06491) | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Nicopolis прежде называлась Emmaus; дом Клеопы освящён как церковь; археология — только V–VI вв. |
| EM-H05 | Josephus, *Jewish War*, перевод Уистона / [Perseus TEI](https://github.com/PerseusDL/canonical-greekLit/blob/cc8a039fd0cecbf2d03738b8bf013f0335595303/data/tlg0526/tlg004/tlg0526.tlg004.perseus-eng2.xml#L2397), 7.6.6; CTS 7.216 | B1 | LINK_ONLY | EXACT_LOCATOR_VERIFIED | PUBLICATION_ELIGIBLE | REFERENCE | Source row #659: «threescore furlongs» и редакторское примечание о Greek/Latin copies; в #662 не перечитывалось. `EVIDENCE_HOLD`: не аппарат Низе и не колляция рукописей |
| EM-H06 | J. Carl Laney, [*Selective Geographical Problems in the Life of Christ*](https://www.bibleplaces.com/Identification_of_Emmaus,_by_J_Carl_Laney.pdf), Dallas Theological Seminary dissertation (1977), Emmaus pp. 165–181 | B1 | LINK_ONLY | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | Source row #655/#656/#657; доступный Emmaus-раздел читался в #656, но не независимо в #662. `EVIDENCE_HOLD`: вторичный обзор, не consensus и не critical apparatus |
| EM-A01 | Uzi ‘Ad and Anna Eirikh-Rose, [“Moza, Highway 1”](https://hadashot.iaa.org.il/Report_Detail_Eng.aspx?id=25953), *Hadashot Arkheologiyot* 133 (2021), Areas G/G1 and Summary | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Римская улица и перистильное здание, византийская церковь; синтез склоняется к Emmaus/Colonia без идентифицирующей надписи |
| EM-A02 | Zvi Greenhut, [“Introduction”, *Salvage Excavations at Tel Moza*](https://publications.iaa.org.il/cgi/viewcontent.cgi?article=1037&context=iaareports&filename=1&type=additional), IAA Reports 38 (2009), ch. 1, “Identification of the Site” | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | В нижней Qaluniya римская colonia не выявлена; рассматриваются Horbat Ha-Moza, ‘En Ha-Mevasser и долина Сорек |
| EM-A03 | Biblical Archaeology Society, [“Another Contender for the Honor: Emmaus-Qubeibeh”](https://library.biblicalarchaeology.org/sidebar/another-contender-for-the-honor-emmaus-qubeibeh/) | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Совпадение с 60 стадиями; первое сообщение об Emmaus-идентификации — 1290; данные Багатти |
| EM-A04 | [Sefaria, Mishnah Sukkah 4:5](https://www.sefaria.org/Mishnah_Sukkah.4.5?lang=bi) | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Моца ниже Иерусалима; не доказательство идентичности с Лукой |
| EM-A05 | [Sefaria, Babylonian Talmud Sukkah 45a:2–4](https://www.sefaria.org/Sukkah.45a.2?lang=bi&with=Commentary&lang2=bi) | A2 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Барайта называет Моцу римской военной колонией; этимология — интерпретация, не топографическое доказательство |
| EM-A06 | [1 Макк 3:40, 3:57 и примечание USCCB](https://bible.usccb.org/bible/1maccabees/3) | B1 | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | Стратегический Emmaus к западу от Иерусалима; примечание USCCB: probably not the village of Lk 24:13 |
| EM-A07 | Emmaus-Nicopolis, [FAQ 3](https://www.emmaus-nicopolis.org/english/frequently-asked-questions/question3) | C | FULL_OBJECT_VERIFIED | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | `EVIDENCE_HOLD`: контраргумент заинтересованной стороны (`Amassa/Amassada`); не нейтральное доказательство |
| EM-A08 | Thiede, [“Die Wiederentdeckung von Emmaus bei Jerusalem”](https://www.degruyterbrill.com/document/doi/10.1515/zach.2005.8.3.593/html?lang=en), *ZAC* 8/3 (2004), 593–599 | B1 | CATALOG_ONLY | EXACT_LOCATOR_VERIFIED | RIGHTS_UNKNOWN | REFERENCE | `EVIDENCE_HOLD`: получен только реферат; полный текст не читался |
| EM-A09 | L.-H. Vincent and F.-M. Abel, *Emmaüs* (Paris, 1932) | A2 | CATALOG_ONLY | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | Полезная source row закрытого #660; в #662 монография не получена. `ARCHIVE_HOLD`, `EVIDENCE_HOLD`: нет постраничной проверки находок и планов |
| EM-A10 | C. P. Thiede, *The Emmaus Mystery* (2005) и сообщения о раскопках Моцы 2001–2005 | B1 | CATALOG_ONLY | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | Полезная source row закрытого #660; в #662 отчёт не читался. `ARCHIVE_HOLD`, `EVIDENCE_HOLD`: стратиграфия и инвентарные номера не проверены |
| EM-A11 | I. Fischer, B. Isaac and I. Roll, *Roman Roads in Judaea II* (1996), обсуждение Qalunya/Colonia | A2 | CATALOG_ONLY | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | Полезная source row закрытого #660; в #662 надпись/страница не проверялись. `ARCHIVE_HOLD`, `EVIDENCE_HOLD`: топонимическая связь остаётся lead |
| EM-A12 | M. Gichon / V. Sussman, раскопки Имваса/Никополя 1970-х гг. | A2 | CATALOG_ONLY | COARSE_LOCATOR_ONLY | RIGHTS_UNKNOWN | REFERENCE | Полезная source row закрытого #660; первичные отчёты в #662 не получены. `ARCHIVE_HOLD`, `EVIDENCE_HOLD`: бассейн/надпись не повышены до допустимых для дословного цитирования |

## 🔬 Анализ и отрицательные данные

### 1. Флавий: 30 стадий и `χωρίον` не являются лукановым расстоянием

BJ 7.217 сообщает о месте для 800 уволенных военных, называемом в греческом тексте `Ἀμμαοῦς`, на расстоянии **30 стадий** от Иерусалима; поселение обозначено как `χωρίον`. BJ 3.55 включает `Ἀμμαοῦς` в перечень топархий Иудеи. Это близко к Qalunya/Моце по распространённой реконструкции, но не к 60 или 160 стадиям Луки.

Прежняя формулировка, привязывавшая ветеранскую колонию Флавия к **Абу-Гош**, была конфляцией и снята. Спор о латинских формах `Amassa/Amassada` и о рукописной традиции 30/60 остаётся отдельным вопросом: аппарат Низе в этом проходе не читался, поэтому 30 фиксируется как чтение проверенного греческого издания, а не как окончательное решение всей текстовой истории.

### 2. Qalunya / Моца: сильная археология, непрямая идентичность

Отчёт IAA 2021 г. документирует:

- Area G — колоннадную улицу и сопутствующие постройки;
- Area G1 — перистильное здание примерно 30 × 30 м, позднеримский этап и использование с модификациями до IV в.;
- византийскую церковь, гончарные печи и винодельческий комплекс;
- в Summary — осторожный синтез: сайт, по-видимому, следует отождествить с Emmaus/Colonia, основанной Веспасианом и заселённой 800 ветеранами.

Это делает Qalunya серьёзным кандидатом, но **не даёт идентифицирующей надписи** и не доказывает, что именно здесь происходило событие Лк 24. Раввинские источники подтверждают существование и характер Моцы ниже Иерусалима, однако не называют её Эммаусом Луки.

**Контраргумент Greenhut (2009):** археологическая Моца отождествляется с Qaluniya, но раскопки нижней части Qaluniya **не выявили римскую colonia Ammaus**; глава рассматривает также Horbat Ha-Moza (Kh. Beit Mizzah), ‘En Ha-Mevasser и долину Сорек. Поэтому корректная формулировка — «район Моца/Qalunya является кандидатом», а не «IAA подтвердил точное место римской колонии и лукановского селения».

### 3. Никополь: сильнейшая традиция, но не безусловный default

Евсевий, *Onomasticon*, entry 457, называет Emmaous домом Клеопы и «ныне Nicopolis, знаменитый город Палестины». **Эта запись не содержит расстояния в стадиях.** Иероним, Letter 108.8, называет Nicopolis местом, «которое прежде называлось Emmaus», и говорит о доме Клеопы, освящённом как церковь. Oxford record уточняет: это первое упоминание церкви там, тогда как археология может доказать церковь только V–VI вв.

Никополь географически правдоподобен при чтении **160**, но прямое расстояние по координатам Product — около 24,15 км (≈130,5 стадия); дорожное расстояние не должно подменяться прямым. Возможность трудного перехода туда и обратно за один день не является решающим опровержением: аргументы о времени пути обратимы и зависят от допущений. Традиция сильная, но её нельзя превращать в непосредственное доказательство I века.

### 4. Эль-Кубейбе: совпадение дистанции, поздняя идентификация

Прямое расстояние ≈11,58 км (≈62,6 стадия) хорошо согласуется с 60. BAS сообщает о римской керамике и крестоносной церкви, но также указывает, что первое сообщение об идентификации сайта как Emmaus относится к **1290 г.** Это делает Эль-Кубейбе полезным `minor` кандидатом, но не основанием для повышения до `candidate` без новой ранней опоры.

### 5. Абу-Гош и отвергнутые кандидаты

Абу-Гош географически примерно совместим с 60 стадиями, но Product отвергает его, а надёжной древней Emmaus-идентификации нет. Артас и Хирбет-Хамаса также остаются `rejected`: совпадение или близость дистанции сами по себе не создают топонимического доказательства.

### 6. 1 Макк 3:40 не решает лукановскую локализацию

1 Макк 3:40 и 3:57 подтверждают существование стратегического Emmaus к западу от Иерусалима. Примечание USCCB к 3:40 прямо говорит, что это, вероятно, **не** селение из Лк 24:13. Этот текст не должен использоваться как автоматическое отождествление с Никополем или другим кандидатом.

### 7. Product: фактические расхождения и placement audit

1. **Default расходится:** Product хранит `geo` = Qalunya и `candidate`/338; прежнее досье выбирало Никополь. Research не должен молча перезаписывать Product другим кандидатом.
2. **Карта yeshua указана ошибочно:** запись Emmaus есть только на `maccabim`; в `karty/yeshua/route.json` его нет. Предложенная линия Иерусалим→Эммаус на yeshua не существует.
3. **`needsReview:false` соответствует правилу, но недостаточен:** запись живёт на одной карте и имеет точный OpenBible ID, поэтому autoConfirmRule Product снимает review. Это не нарушение правила; для спорного географического кейса тем не менее нужен отдельный owner review, а строки `emmaus` в `review-decisions.json` нет.
4. **Legacy `level:\"B\"`:** источники Product не переводятся автоматически в `A1/A2/A3/B1/C/D`; scores 338/240/60/−17/−21 — не evidence classes и не научные веса.
5. **`type:city`** — классификация Product, а не буквальное `κώμη` Луки; это надо сохранять как отдельную ось.
6. **`placements.levant`** относится к `legacy-artistic` с `kmPerUnit:0.92`; обратного x/y→lat/lng mapping контракт не определяет. Поэтому арифметика `24.0416 units × 0.92 ≈ 22.12 km` не является геодезическим измерением.

**Диагностическая сверка similarity fit по 84 местам Product** (воспроизведённая диагностика активного PR #658, а не самостоятельное открытие #662):

| Модель | scale | rotation | median residual | sigma | Emmaus residual |
|---|---:|---:|---:|---:|---:|
| direct | 0.4087026 | 57.1962° | 82.8710 km | 84.7840 km | 13.8038 km |
| reflected-y | 0.9405703 | −0.230624° | 2.0317 km | 1.7812 km | 17.3460 км (`z=9.7385`) |

При reflected-y fit без Эммауса residual составляет 17.5579 km; trimmed fit по 68 местам даёт median 0.9810 km и sigma 0.6238 km. Обратный диагностический fit переводит published `(600,793)` в 24.1996 км диагностической модели от Иерусалима, draft `(615,795)` — в 10.1584 км диагностической модели. Это **не геодезическими координатами Product** и не доказательство ошибки координат; вывод ограничен: placement Эммауса представляет риск несогласованности и требует отдельного owner/audit решения до использования маркера как расстояния.

## 🗺 Решение для Атласа

1. **Не менять default молча.** Текущий Product candidate — **Qalunya**; Research подтверждает его как `candidate`, но не повышает до `primary`.
2. Если интерфейс допускает одну точку, показывать Qalunya с бейджем **«локализация спорна»** и обязательной панелью альтернатив.
3. В панели вариантов оставить **Qalunya**, **Эммаус-Никополь** (`alternative`) и **Эль-Кубейбе** (`minor`). Абу-Гош, Артас и Хирбет-Хамаса показывать только как `rejected` в source drawer, не как равноправных кандидатов.
4. Текстовая справка: **60 имеет широкую раннюю поддержку; 160 — существенный вариант, подтверждённый официальной транскрипцией Синайского кодекса; 7 стадий известны по Old Latin, но здесь проверены только на уровне каталога/реферата**. Не писать «меньшинство рукописей» без перечисления свидетелей.
5. Не утверждать, что Эммаус уже находится на карте `yeshua`. Добавление туда — отдельное Product решение и отдельная реализация.
6. Если Product всё-таки добавит Emmaus в `yeshua`, линия Иерусалим→Эммаус должна быть `hypothetical` и не должна выдавать один кандидат за установленный.

## 🤝 Product handoff

**Anchor:** `e522af445ec4b6ca684ed920853a364c346ada03`. Product не изменялся.

| Файл | Blob SHA | Проверенное состояние |
|---|---|---|
| `data/atlas/places/emmaus.json` | `f67e76e56f1fd753aeb15041373648a7ca79b8d4` | Qalunya `candidate`/338 и `geo`; Nicopolis `alternative`/240; El Qubeibeh `minor`/60; Abu Ghosh/Artas/Khirbet Khamasa `rejected`; `needsReview:false`; карта только `maccabim` |
| `data/atlas/places-draft.json` | `1f9a6c9cff8e566db61987593ee43769ada4fd63` | тот же набор identifications; `needsReview:true`; `type:other` |
| `data/atlas/review-decisions.json` | `8d2346a477aedfda17ba2366efc006b5b589f040` | нет строки `emmaus`; auto-confirm по однокарточному правилу |
| `karty/yeshua/route.json` | `abbed9f16db64f91c2cd6bcee6e5a38c85b3d8ec` | 15 мест; Emmaus отсутствует |
| `data/route-profiles/karty-yeshua.json` | `9804491dcc38f76a29254af67273412b9c1d4655` | `production-dist`, но `publication.status=temporary-placeholder`, `indexable:false` |
| `data/atlas/places/jerusalem.json` | `26c3b25323091066577e6c0f13fa40e5d26643ca` | `geo=31.776667,35.234167` для расчёта расстояний |

**Предлагаемая Product-дельта (не применена):**

- вернуть `emmaus` в ручной review до owner решения; после принятия — добавить `dossierConfirmed` со ссылкой на это досье;
- сохранить Qalunya как отображаемый `candidate`, не переводить его в `primary`;
- зафиксировать в Product decision, что статусы Эль-Кубейбе (`minor`) и Абу-Гош (`rejected`) уже совпадают с Research; не возвращать Абу-Гош в число живых кандидатов;
- заменить legacy `level:\"B\"` на records с `evidenceClass`, `accessState`, `locatorState`, `rightsState`, `publicationState` и точными локаторами;
- добавить читательское примечание о 60/160/7 без текстологического преувеличения;
- отдельно проверить `placements.levant` до любого использования маркера как расстояния;
- не добавлять Emmaus в `yeshua` в этом research patch; при последующем добавлении использовать стиль маршрута `hypothetical`.

## ⏳ Хронология вопроса

- **II в. до н. э.** — 1 Макк 3:40, 3:57: стратегический Emmaus к западу от Иерусалима; не обязательно селение Луки.
- **I в. н. э.** — раввинские источники знают Моцу ниже Иерусалима; поздняя барайта называет её римской военной колонией.
- **70–80-е гг. н. э.** — Иосиф Флавий, BJ 3.55 и 7.216–218: топархия `Ἀμμαοῦς`; место для 800 ветеранов, 30 стадий от Иерусалима.
- **IV в.** — Евсевий, *Onomasticon* 457: Emmaous — дом Клеопы, ныне Nicopolis; расстояния нет. Иероним, Letter 108.8 (404 г.), вслед за Евсевием: Nicopolis прежде называлась Emmaus.
- **1290** — первое сообщение об Emmaus-идентификации Эль-Кубейбе.
- **1940-е** — раскопки Багатти в Эль-Кубейбе; римский слой, но ранней Emmaus-идентификации нет.
- **2009** — Greenhut: нижняя Qaluniya не дала римской colonia; локализация остаётся открытой.
- **2019–2020 / 2021** — спасательные раскопки IAA в Moza; римская и византийская инфраструктура.
- **2026-12-07 (UTC)** — проверены SBLGNT, официальная транскрипция Синайского кодекса, Josephus 3.55/7.217, Eusebius 457, Teca record Plut.6.33 и Product placement; первичные изображения Sinaiticus/Coislin/Teca остаются `EVIDENCE_HOLD`. Добавлен crosswalk #655–#661; similarity fit атрибутирован #658.

## 🧾 Supersession прежних формулировок

Это досье заменяет следующие утверждения предыдущей редакции:

- **«Карты: yeshua»** → `SUPERSEDED`: в текущем Product запись Emmaus есть только на `maccabim`.
- **«Точка на yeshua — Эммаус-Никополь»** → `SUPERSEDED`: Product default — Qalunya; Никополь остаётся `alternative`.
- **«Абу-Гош — ветеранская колония Флавия»** → `SUPERSEDED`: BJ 7.216–218 даёт 30 стадий и связывается прежде всего с Qalunya/Моцей/Колонией.
- **«160 — меньшинство рукописей»** → `SUPERSEDED`: это существенный вариант с официально проверенной транскрипцией Синайского кодекса и вторичным перечнем свидетелей; полный критический аппарат остаётся `EVIDENCE_HOLD`.
- **«Четыре живых кандидата»** → `SUPERSEDED`: Product и Research сохраняют три значимых кандидата/альтернативы; Абу-Гош отвергнут, а Artas/Khirbet Khamasa не возобновляются без новых опор.
- **«Никополь хорошо согласуется с 160»** → `SUPERSEDED`: прямое расстояние ≈130,5 стадия; дорожное расстояние не измерено; корректная формулировка — «географически правдоподобен при 160, но не доказан».
- **«needsReview:false — нарушение autoConfirmRule»** → `SUPERSEDED`: правило разрешает снятие review для `singleMap && sameAs.openbible === id`; проблема — отсутствие отдельного owner review для спорной географии.
- **«Эгерия/акустика доказывают точное место»** — не относится к Эммаусу; аналогичная завышенная формулировка исправлена в досье `mount-beatitudes`.

## 🔒 Rights / publication boundary

- Досье имеет `publicationState:REFERENCE`; **`PUBLICATION_HOLD`** до отдельного Product/owner approval.
- Codex Sinaiticus Project XML распространяется по **CC BY-NC-SA 3.0**; хранение и исследовательское чтение допустимы, но использование в Product требует проверки лицензии (`RIGHTS_HOLD`).
- BL manifest заявляет **Public Domain in most countries other than the UK**. Это не является автоматическим глобальным разрешением на изображение Product; проверка для UK и других территорий остаётся (`RIGHTS_HOLD` для изображения).
- Первичное изображение BL f.246r не получено и не архивировано (`ARCHIVE_HOLD`); визуальное чтение не заявляется (`EVIDENCE_HOLD`).
- Coislin 195 имеет public-domain статус, но нужный лист не установлен и изображение не получено (`LOCATOR_HOLD`, `ARCHIVE_HOLD`, `EVIDENCE_HOLD`).
- Teca Plut.6.33 распространяется по **CC BY-NC-SA**; metadata доступны, но изображение f.188v не получено (`RIGHTS_HOLD`, `ARCHIVE_HOLD`, `EVIDENCE_HOLD`).
- DigiVatLib разрешает изображения для личного изучения; публикационное использование требует отдельного разрешения (`PRIVATE_STUDY_ONLY`, `RIGHTS_HOLD`, `PUBLICATION_HOLD`).
- Отчёты IAA, BAS, Sefaria, USCCB и сторонние сайты использованы как исследовательские ссылки; воспроизведение их изображений не разрешено этим досье.

## ➡️ Следующее проверяемое действие

1. Получить BL Add MS 43725 **f.246r** (`man_10000000.0x000492`) через IIIF, визуально проверить `εκατον εξηκοντα`, вычислить SHA-256 и только затем снять `EVIDENCE_HOLD` на уровне изображения.
2. Получить изображение Teca Plut.6.33 **f.188v** (`plutei:340772`, filename `340773.jp2`) и прочитать маргиналию; установить, назван ли в ней Ориген. До этого атрибуция остаётся `EVIDENCE_HOLD`.
3. Установить точный лист Coislin 195 для Лк 24:13 и получить его изображение; текущий f.340 не привязан к стиху.
4. Сверить список свидетелей 60/160/7 с NA28/UBS5 или ECM Lucam, а BJ 7.217 — с аппаратом Низе по вопросу `Ἀμμαοῦς` / `Amassa` / `Amassada` и 30/60.
5. Передать Product owner решение: оставить Qalunya отображаемым `candidate` и вернуть запись в ручной review либо обосновать иной default; отдельно проверить placement.
6. Если требуется карта `yeshua`, открыть отдельную Product-задачу на реализацию места и маршрута; Research сам по себе не создаёт маршрутную линию.
