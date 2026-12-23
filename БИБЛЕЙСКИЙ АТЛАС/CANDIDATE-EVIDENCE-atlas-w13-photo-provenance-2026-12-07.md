# W13 · photo-provenance readback (current Product main)

## Статус одной строкой

**Прочитан актуальный Product main `7d98a58c11479c8e4a1f8c440b31a2ebb5bcc47f`, а не прежний `7d629da`.** PR #2570 уже влит; PR #2448 закрыт без merge. `W13` остаётся выбранной редакцией в `docs/atlas/avraam-edition.json` на main; live production я в этой проверке не перепроверял. Точный выбранный route blob — `94ff91e9b73f72c5ff4532588baaa11eafbe4389`, его SHA-256 `1d0708dfd4909c484d614896eaa6af0e335319ebafcc3edf3362190b6903c18e` совпадает с `integrity.json` на этом HEAD.

**Итог этой сессии — PARTIAL, не самостоятельная верификация прав:** локально подтверждены точный payload, как именно подпись `credit` доходит до видимого UI, охват проверок, 38 строк, 36 уникальных Commons filename-запросов, 2 внешних asset URL, 0/36 точных попаданий в 94-записный registry и три видимых расхождения с уже имеющимися alt. Оригинальные Commons/LOC/Ritmeyer pages и сами image bytes в этой сессии **не открывались**: разрешённый outbound — GitHub/API и пакетные хосты; Commons/LOC/Ritmeyer вне allowlist. Статус источников ниже оставлен `PARTIAL`/`NOT_TESTED`, не превращён в pass.

Вложенный машинный ledger и воспроизводитель: [`probes/w13-photo-payload-ledger.json`](probes/w13-photo-payload-ledger.json), [`probes/w13-photo-payload-audit.py`](probes/w13-photo-payload-audit.py). Скрипт read-only, без HTTP.

## Измеренная граница

| Вопрос | Результат на Product main |
|---|---|
| Выбранная редакция / asset | `W13`; `public/karty/avraam/atlas-w13/route-1d0708dfd4909c48.json`; blob `94ff91e9…` |
| Инвентарь | **38** карточек фото: **36** Commons `Special:FilePath` + **2** внешних source assets (Ritmeyer, LOC) |
| Дедупликация | 36/36 Commons requested titles уникальны; дубликатов нет |
| `src` ↔ `thumb` | **38/38** запрашивают один и тот же filename/URL identity; **не** сравнение полученных байтов |
| Pinned `commons-photo-registry.json` | 94 записи, `verifiedOn: 2026-12-06`; exact normalized matches для W13 Commons — **0/36**. Это coverage gap данного registry, не доказательство отсутствия файлов или нарушения прав |
| Текущий UI | W13 on-demand renderer пишет `ph.credit` в видимый `p`; `ph.alt` используется как заголовок/`img.alt`. Для трёх строк ниже различие — именно visible credit, а не только alt |
| Текущая приемка | `verify-avraam-edition.mjs` сверяет edition marker, asset hashes и общее число фото (L31–46), **не** creator/license/credit каждого record. `map-photo-integrity.js` запирает legacy `karty/avraam/route.json` (L20, 29); его контракт проверяет 10 свободных карт и прямо оставляет Avraam locked (L40–53). Выбранный versioned W13 route отдельной provenance-проверкой здесь не покрыт |

Важно: запись `Special:FilePath/<title>` даёт только **запрошенное имя**. Canonical post-redirect page title/pageid, действующий автор, лицензия, required credit и реальное совпадение оригинала с thumbnail по bytes в этой сессии не подтверждены.

## Ledger · все 38 записей

`Page candidate` — построенная из requested filename ссылка `File:`; она **не посещалась** и не доказывает canonical title/pageid. `Visible credit` — точная строка из выбранного W13 route. `Same identity` — совпадает requested filename/asset URL, не изображение по bytes. `Creator/license/required` остаются NOT_TESTED, кроме источниковых утверждений предыдущего W53 для трёх записей (помечены отдельно ниже). Следующий владелец каждого исходникового решения — **MAX ATLAS**.

| Record | Requested identity / source page candidate (unverified) | Visible credit from selected route | src/thumb | Registry | Source verdict | Next owner |
|---|---|---|---|---|---|---|
| ur#1 | [`Ancient ziggurat at Ali Air Base Iraq 2005.jpg`](https://commons.wikimedia.org/wiki/File:Ancient_ziggurat_at_Ali_Air_Base_Iraq_2005.jpg) | `Hardnfast · CC BY 3.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| ur#2 | [`The golden bull's head from the lyre, Ur excavations (1900).jpg`](https://commons.wikimedia.org/wiki/File:The_golden_bull%27s_head_from_the_lyre,_Ur_excavations_%281900%29.jpg) | `Woolley, Ur Excavations Vol. II (1934), Public Domain` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| urfa#1 | [`Balıklıgöl, Urfa 2015.jpg`](https://commons.wikimedia.org/wiki/File:Bal%C4%B1kl%C4%B1g%C3%B6l,_Urfa_2015.jpg) | `Hamdigumus · CC0 1.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| urfa#2 | [`Göbekli Tepe, Urfa.jpg`](https://commons.wikimedia.org/wiki/File:G%C3%B6bekli_Tepe,_Urfa.jpg) | `Teomancimit · CC BY-SA 3.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| harran#1 | [`Harran Beehive houses 195.jpg`](https://commons.wikimedia.org/wiki/File:Harran_Beehive_houses_195.jpg) | `Dosseman · CC BY-SA 4.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| harran#2 | [`Harran Beehive houses 194.jpg`](https://commons.wikimedia.org/wiki/File:Harran_Beehive_houses_194.jpg) | `Dosseman · CC BY-SA 4.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| harran#3 | [`Harran, Rakka Gate.jpg`](https://commons.wikimedia.org/wiki/File:Harran,_Rakka_Gate.jpg) | `Jona Lendering / Livius · CC0 1.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| damascus#1 | [`Syria, Panorama of Damascus city.jpg`](https://commons.wikimedia.org/wiki/File:Syria,_Panorama_of_Damascus_city.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| damascus#2 | [`Umayyad Mosque Damascus.jpg`](https://commons.wikimedia.org/wiki/File:Umayyad_Mosque_Damascus.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| bethel#1 | [`Bethel excavations LOC matpc.16401.jpg`](https://commons.wikimedia.org/wiki/File:Bethel_excavations_LOC_matpc.16401.jpg) | `G. Eric and Edith Matson Photograph Collection / Library of Congress · matpc.16401` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| bethel#2 | [`Bethel from the South (4879201735).jpg`](https://commons.wikimedia.org/wiki/File:Bethel_from_the_South_%284879201735%29.jpg) | `Oregon State University Special Collections & Archives · P217:set 013 023` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| egypt#1 | [`Nile River and delta from orbit.jpg`](https://commons.wikimedia.org/wiki/File:Nile_River_and_delta_from_orbit.jpg) | `Jacques Descloitres / MODIS Rapid Response Team / NASA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| egypt#2 | [`Giza pyramids and Khufu boat pit.jpg`](https://commons.wikimedia.org/wiki/File:Giza_pyramids_and_Khufu_boat_pit.jpg) | `kallerna · CC BY-SA 4.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hebron#1 | [`Hebron001.JPG`](https://commons.wikimedia.org/wiki/File:Hebron001.JPG) | `Eman · Public Domain` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hebron#2 | asset: `https://www.ritmeyer.com/wp-content/uploads/2020/04/il_mamre_d01_wm.jpg` | `Ritmeyer Archaeological Design (rit@ritmeyer.com) — educational use` | same requested filename/URL | n/a | NOT_TESTED — original page not fetched | MAX ATLAS |
| hebron#3 | [`Southern Palestine, Hebron, Beersheba and Gaza area. Ramet el-Khalil, Mamre excavations. Gen. 25-9 LOC matpc.22876.jpg`](https://commons.wikimedia.org/wiki/File:Southern_Palestine,_Hebron,_Beersheba_and_Gaza_area._Ramet_el-Khalil,_Mamre_excavations._Gen._25-9_LOC_matpc.22876.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| dan#1 | [`Abraham's Gate.jpg`](https://commons.wikimedia.org/wiki/File:Abraham%27s_Gate.jpg) | `Lajoya02 · CC BY-SA 4.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| dan#2 | [`DanRiver1.JPG`](https://commons.wikimedia.org/wiki/File:DanRiver1.JPG) | `Netanel h (netanel_h) · CC BY-SA 3.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hovah#1 | [`Syria, Panorama of Damascus at sunset.jpg`](https://commons.wikimedia.org/wiki/File:Syria,_Panorama_of_Damascus_at_sunset.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hovah#2 | [`Damascus, Syria, Panorama at sunset.jpg`](https://commons.wikimedia.org/wiki/File:Damascus,_Syria,_Panorama_at_sunset.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| salem#1 | [`Holy Land 2019 (2) P016 Jerusalem Dome of the Rock.jpg`](https://commons.wikimedia.org/wiki/File:Holy_Land_2019_%282%29_P016_Jerusalem_Dome_of_the_Rock.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| salem#2 | [`Wailing Wall and Dome of the Rock overview (Jerusalem, Palestine 2013) (8683269470).jpg`](https://commons.wikimedia.org/wiki/File:Wailing_Wall_and_Dome_of_the_Rock_overview_%28Jerusalem,_Palestine_2013%29_%288683269470%29.jpg) | `Wikimedia Commons / CC BY-SA 3.0` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| sodom#1 | [`Lot's wife and rock salt in mount Sodom.jpg`](https://commons.wikimedia.org/wiki/File:Lot%27s_wife_and_rock_salt_in_mount_Sodom.jpg) | `Wikimedia Commons / Shayshal2, CC BY-SA 4.0 (2020)` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| sodom#2 | [`Early Bronze Age IA shaft tombs disturbed by looters, Bab edh-Dhra cemetery.jpg`](https://commons.wikimedia.org/wiki/File:Early_Bronze_Age_IA_shaft_tombs_disturbed_by_looters,_Bab_edh-Dhra_cemetery.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hammam#1 | [`Tall el-Hammam Excavation-Jordan Valley.jpg`](https://commons.wikimedia.org/wiki/File:Tall_el-Hammam_Excavation-Jordan_Valley.jpg) | `Wikimedia Commons / CC BY-SA — спорная идентификация; Nature paper 2021 retracted 2025` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| hammam#2 | [`Dead Sea Jordan.JPG`](https://commons.wikimedia.org/wiki/File:Dead_Sea_Jordan.JPG) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| zoar#1 | [`Wild Jordan - Ghor Safi.jpg`](https://commons.wikimedia.org/wiki/File:Wild_Jordan_-_Ghor_Safi.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| gerar#1 | [`Gerar.jpg`](https://commons.wikimedia.org/wiki/File:Gerar.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| gerar#2 | [`תל הרור נוף.jpg`](https://commons.wikimedia.org/wiki/File:%D7%AA%D7%9C_%D7%94%D7%A8%D7%95%D7%A8_%D7%A0%D7%95%D7%A3.jpg) | `Wikimedia Commons / CC BY-SA / BiblePlaces Negev heritage` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| beersheba#1 | [`Tel Be'er Sheva Overview 2007041.JPG`](https://commons.wikimedia.org/wiki/File:Tel_Be%27er_Sheva_Overview_2007041.JPG) | `gugganij · CC BY-SA 2.5` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| beersheba#2 | [`Tel Be'er Sheva Altar 2007041.JPG`](https://commons.wikimedia.org/wiki/File:Tel_Be%27er_Sheva_Altar_2007041.JPG) | `gugganij · CC BY-SA 2.5` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| kadesh#1 | [`Ein Qedeis (997009157540605171.jpg`](https://commons.wikimedia.org/wiki/File:Ein_Qedeis_%28997009157540605171.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | PARTIAL — current route corroborates prior W53; no refetch | MAX ATLAS |
| kadesh#2 | [`Ein Qedeis (997009157540705171.jpg`](https://commons.wikimedia.org/wiki/File:Ein_Qedeis_%28997009157540705171.jpg) | `Wikimedia Commons / PD / LOC Matson Collection heritage` | same requested filename/URL | no match | PARTIAL — current route corroborates prior W53; no refetch | MAX ATLAS |
| shur#1 | [`Sinai desert.jpg`](https://commons.wikimedia.org/wiki/File:Sinai_desert.jpg) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| shur#2 | asset: `https://tile.loc.gov/storage-services/service/pnp/matpc/01900/01946v.jpg` | `LOC Matson / American Colony Photo Collection, ~1900-1920, Public Domain` | same requested filename/URL | n/a | NOT_TESTED — original page not fetched | MAX ATLAS |
| shur#3 | [`ISS035-E-007148 Nile - Sinai - Dead Sea - Wide Angle View.jpg`](https://commons.wikimedia.org/wiki/File:ISS035-E-007148_Nile_-_Sinai_-_Dead_Sea_-_Wide_Angle_View.jpg) | `Expedition 35 Crew / NASA Johnson Space Center · ISS035-E-007148 · обработка Julian Herzog` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| lahairoi#1 | [`Avdat IMG 8322.JPG`](https://commons.wikimedia.org/wiki/File:Avdat_IMG_8322.JPG) | `Wikimedia Commons / CC BY-SA` | same requested filename/URL | no match | NOT_TESTED — original page not fetched | MAX ATLAS |
| lahairoi#2 | [`Nubian Ibex in Negev.JPG`](https://commons.wikimedia.org/wiki/File:Nubian_Ibex_in_Negev.JPG) | `Wikimedia Commons / CC BY-SA / BiblePlaces Negev heritage` | same requested filename/URL | no match | PARTIAL — current route corroborates prior W53; no refetch | MAX ATLAS |

## Три уже сообщённых source-to-visible conflicts: статус точный, не завышенный

Предыдущий W53 report на PR #2570 (`3af87ddb…`; [comment 7737454524](https://github.com/FedorMilovanov/gb-is-my-strength/pull/2570#issuecomment-7737454524)) говорит, что эти **три** оригинальные Commons pages были открыты и проверены. Текущий W13 route — **тот же blob** `94ff91e9…`, поэтому их record-level контекст сохраняется. Я повторно сверил route/renderer и alt↔visible-credit, но не открывал первоисточники заново; поэтому ниже `PARTIAL`, не «independent VERIFIED».

| Record | Alt в W13 payload (локально подтверждён) | Visible credit (локально подтверждён) | Prior W53 source-page result (не повторён здесь) |
|---|---|---|---|
| `kadesh#1` | Benno Rothenberg; Meitar / National Library of Israel / Pritzker; `CC BY 4.0` | `Wikimedia Commons / CC BY-SA` | Prior report: Benno Rothenberg / Meitar–NLI–Pritzker, `CC BY 4.0`; видимый credit расходится |
| `kadesh#2` | тот же архив/автор; январь 1954; `CC BY 4.0` | `Wikimedia Commons / PD / LOC Matson Collection heritage` | Prior report: тот же Benno Rothenberg / Meitar–NLI–Pritzker, `CC BY 4.0`; attribution к LOC/PD неверна по тому отчёту |
| `lahairoi#2` | Little Savage; собственная работа; общественное достояние | `Wikimedia Commons / CC BY-SA / BiblePlaces Negev heritage` | Prior report: Little Savage, own work, public domain; видимый credit расходится |

Это не новые проверки прав. Три предыдущих source-page findings перенесены как **prior evidence**, а не выданы за работу этой сессии. Для каждого ещё требуется независимое повторное чтение оригинальной page по текущему поручению.

## Проверенная причинная точка в W13 source/export

- Product `docs/atlas/avraam-edition.json`: source pin `cf112e05c9540b740de8c0f9484746fd721fa773`; Product route input blob — `5f1abddb90f5781188eb0bfd6d30ac260f50fc23`, тот же blob, что текущий `karty/avraam/route.json` и запись `inputs` в edition manifest.
- W13 source `projects/gb-is-my-strength/prototype/atlas-avraam/readings.py` в AuditRepo: blob **`d6593c136a46afd7fb124860e423df4e0297bb5f`** на W13 source pin `cf112e05` и на текущем PR #759 head `32005e31` (одинаковые байты). Путь описан как source/export в Product `docs/atlas/avraam-release.md` L7–18.
- В `readings.py` L90–97 overlay добавляет уточнённый alt для `lahairoi` и двух `kadesh`. L104–122 — список из 16 explicit credit updates. В нём нет `kadesh#1`, `kadesh#2`, `lahairoi#2`; значит их alt обновлён, а `credit` наследуется без соответствующего override. Именно `credit` виден в W13 renderer (`66c6ad36…-map-engine.js` L3134–3147).
- Источник схемы/редакции не исправлял: Product, AuditRepo и их refs не изменялись. Подготовлен только HOLD-кандидат [`patches/w13-photo-credit-overrides-candidate.patch`](patches/w13-photo-credit-overrides-candidate.patch). `git apply --check` PASS на source pin `cf112e05` и PR #759 head `32005e31`; patch не применён, а предложенные строки не утверждаются финальными до page recheck.

## Границы и передача

- Прочитан актуальный Product `main` `7d98a58c`, #2570 merged; #2448 закрыт без merge. К старым `7d629da` / `a1acff22` вывод о текущем W13 не привязан.
- Оригинальные 36 Commons pages и два внешних rights/source records: **BLOCKED BY SESSION EGRESS POLICY**, запросы не отправлял. Бинарные оригиналы/thumbs, внешние HTTP-коды и окончательные pageids: **NOT_TESTED**.
- Для оставшихся 35 records не заполнял author/license из подписи JSON и не объявлял общий `Wikimedia Commons / CC BY-SA` фактом ошибки: нужны исходные страницы. В ledger каждый такой row `NOT_TESTED`.
- Предложенный следующий шаг для **MAX ATLAS**: выполнить независимый source-page readback с разрешённого сетевого инструмента; после него принять/отклонить трёхстрочный source patch, сверить остальные 35 + Ritmeyer/LOC отдельно, затем обновить только W13 source/export и его edition-aware acceptance. Пока это evidence handoff, не Product fix и не release approval.
- Не публиковал комментарий в AuditRepo #763: рабочий артефакт и handoff остаются в существующем Research PR #666; не создавал новую ветку/PR, не менял Product/AuditRepo.

### Reproduce locally

```bash
python3 "БИБЛЕЙСКИЙ АТЛАС/probes/w13-photo-payload-audit.py" /path/to/gb-is-my-strength > w13-photo-payload-ledger.json
```

Проверяет только локальные Git-байты; не делает HTTP и не может подтвердить original-page metadata.
