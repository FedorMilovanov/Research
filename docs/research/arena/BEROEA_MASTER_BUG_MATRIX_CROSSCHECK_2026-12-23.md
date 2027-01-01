# BEROEA — сопоставление находок волн A9/A10/A11 с `MASTER_BUG_MATRIX.md` (AuditRepo)

**Дата:** 2026-12-23 · **Позывной:** `BEROEA` · **Роль:** research-side cross-check, `PROPOSAL_ONLY`
**Объект:** `AuditRepo/projects/gb-is-my-strength/verified/MASTER_BUG_MATRIX.md`, blob **`9e78135de294970d727455f324039655dbdd624a`**, **168 511** байт / **165 878** codepoints / **344** строки (строки очень длинные: в среднем ~482 cp на строку).
**Зачем:** закрыть HOLD §16.20(10)(б) журнала `BEROEA_ATLAS_REGNAL_ARITHMETIC_WLC_AUDIT_2026-12-08.md` — «`MASTER_BUG_MATRIX.md` не прочитан, поэтому новизну находок относительно этой матрицы я не утверждаю». Ниже — результат прочтения и сопоставления. AuditRepo **не изменялся**: только чтение через API, ни одного PUT/PATCH/POST в этот репозиторий.

> **Обновлено 2027-01-01 — частичное снятие.** Матрица AuditRepo с тех пор выросла: 168 511 → **408 585 B**, 344 → 553 строки, blob `9e78135de294…` → **`0eb1cdd59fcb…`**. Наблюдение **(D)** (расхождение учёта: L33 объявлял 39 активных строк при фактических 34) **УСТРАНЕНО другими и снимается**: сейчас `## Current state` L19, заголовки активных таблиц и `CLOSURE_LEDGER.md` L1083 согласованно дают **66 = 42 + 3 + 1 + 20**, а 75 ID-строк = 66 активных + 9 в dated closure-receipts. Наблюдение **(E)** (дрейф канонической модели ID: четыре объявленные семьи разделов дают 0 вхождений, `scripts/reconcile_current_matrix.py` = 404) **СОХРАНЯЕТСЯ** — `MATRIX_ID_AND_EVIDENCE_MODEL.md` не изменился (4 079 B). **Новизна моих находок относительно матрицы подтверждена на новом снимке**: токены `geometryLicense`, `sourceBoundary`, `zoar`, `Level A/B/C`, `GEO-DOSSIER`, `publicationState`, `evidenceClass` дают 0 вхождений; единственное `megiddo` — про столкновение маркеров на карте, то есть ложный друг. Подробности — `BEROEA_ATLAS_REVALIDATION_2027-01-01.md` §6. Исходный текст сохранён полностью.

## 1. Что матрица собой представляет (по факту, а не по ожиданию)

Активные таблицы и фактическое число ID-строк в каждой (подсчёт строк, начинающихся с `` | `ID` ``):

| Раздел (заголовок как в файле) | Заявлено в заголовке | ID-строк фактически | Строки |
|---|---|---|---|
| `## CURRENT DEFECTS — 9` | 9 | **9** | L175, 176, 177, 178, 179, 180, 186, 187, 190 |
| `## VERIFIED NECESSARY IMPROVEMENTS — 3` | 3 | **3** | L198, 199, 200 |
| `## NARROWED RESIDUALS — 1` | 1 | **1** | L206 |
| `## SYSTEM VERIFICATION LANES — 21` | 21 | **21** | L212–L233 (без L231) |
| `## OWNER DECISIONS — 0` | 0 | **0** | L242 |

Итого активных строк **34**. Прочие разделы — не таблицы находок: `## Current state` (L7), три раздела closure receipts (L235, L248, L258), `## Retired / absorbed by the 2026-08-20 consolidation` (L269), `## Closed bounded defects…` (L281), `## Negative/current boundaries preserved` (L298), `## Evidence authority` (L311), `## Terminal disposition` (L341).

**Содержательно матрица — реестр публикационной поверхности и системных полос** (читательские настройки Gill, шрифтовые матрицы, контраст, печать, тултипы, CSS-cascade, structured data, доступность), а **не** реестр слоя данных атласа. Это определяет весь результат сопоставления: отсутствие моей находки в матрице означает «не зарегистрировано в этом реестре», а не «незначимо».

## 2. Результат A: ни одна находка волн A9/A10/A11 в матрице не зарегистрирована

Метод — перебор 37 токенов, которыми обозначены объекты моих находок (§16.18–§16.20 журнала), по всему тексту матрицы; единица счёта — **вхождения** (не строки).

**27 токенов дали 0 вхождений:** `data/atlas`, `identifications`, `enrich`, `rank`, `geometryLicense`, `sourceBoundary`, `A/B/C`, `HOLD`, `Досье`, `pihahiroth`, `Пи-Гахироф`, `carchemish`, `Каркемиш`, `coordinate-spaces`, `OpenBible`, `evidenceClass`, `publicationState`, `accessState`, `rightsState`, `place.schema`, `atlas-data-check`, `verified_waypoints`, `scientific_variants`, `газетир`, `археолог`, `localization`, `локализац`.

**10 токенов дали ненулевой счёт, но только 3 указывают на атлас-объекты:**

| Токен | Вхождений | Куда указывает | Отношение к моим находкам |
|---|---|---|---|
| `Atlas` | 2 | L213 `SYS-COMPOSED-TREE-ACCEPTANCE` | **смежная полоса**, см. §3 |
| `atlas` | 2 | L73 «Genealogy-atlas resulting-main reconciliation» | UI-сверка генеалогического атласа, не слой данных |
| `route.json` | 4 | L219 `SYS-PUBLICATION-MIXED-SCRIPT-SURFACE-COVERAGE` | тот же файл `karty/*/route.json`, но свойство другое (гомоглифы), не паритет id |
| `archaeology` | 4 | L33, L103, L177 | публикационные «archaeology statements» и библиография, не `archaeology-source-registry.json` |
| `placements` | 1 | L55 «The two Евреям 6 placements» | **ложный друг**: редакционные размещения карт, не `placements` координатных семейств |
| `review-decisions` | 1 | L307 `data/editorial-metadata-review-decisions/` | **ложный друг**: не `data/atlas/review-decisions.json` |
| `dossier` | 4 | L41 `.dossier-nav`, L187, L223 | **ложный друг**: CSS-селектор и журнально-серийные досье, не `GEO-DOSSIER-*` |
| `promote` | 1 | L178 «build and promote jobs» | **ложный друг**: job Pages-выпуска, не `atlas-promote-places.js` |
| `level` | 5 | L143 «top-level», L145 «body-level», L178 «paragraph-level», L214 «route-level», L221 «rule-level» | **ложный друг**: ни одно не про `sources[].level` |
| `123` | 1 | L55, внутри номера job'а `123620198340` | **ложный друг**: не число карточек газетира |

Шесть из десяти nonzero-токенов — «ложные друзья»: совпадение строки при разных объектах. **Вывод:** мои находки слоя данных (`geometryLicense` 0/123, расхождение `level: A/B/C/HOLD` с политикой доказательств, замок Каркемиша, 31 запись вне паритета, `sourceBoundary`, три множества `publicationState`, `A1_A3_SYNTHESIS`, 32 пробела досье) в матрице **не зарегистрированы** — ни как дефекты, ни как улучшения, ни как полосы. Дублирования нет, поэтому регистрация не нарушит правило `## Terminal disposition`: «Admit only independent necessary work… Remove solved, stale, duplicate, absorbed and superseded rows».

## 3. Результат B: три зарегистрированные полосы — правильный адрес системной части моих находок

Мои находки не требуют новых строк там, где уже есть полоса того же причинного класса. Точные цитаты ячеек:

| Полоса матрицы | Формулировка в матрице | Какие мои находки в неё входят |
|---|---|---|
| `SYS-DELIVERY-EVIDENCE-AUTHORITY` (L212) | «verified-source 5209f7cb. Проверка выпуска может подтвердить собственный неполный вход либо файлы checkout вместо dist.» | `sourceBoundary` = SHA коммита PR #230, **не достижимого из `main`**, при страже, сверяющем только равенство двух объявленных значений (§16.20(1)(а)); контраст охраны реестрового workflow и слоя мест (§16.19(6)); gitignore-статус `reports/` как условие честности шага read-only (§16.20(1)(б)) |
| `SYS-COMPOSED-TREE-ACCEPTANCE` (L213) | «Чистое объединение Atlas-данных и resolver даёт несовместимый контракт… Приёмка на окончательной композиции с регенерацией производных и проверкой происхождения опубликованного артефакта.» | замок Каркемиша как **двойное** условие: перенос из `verified_waypoints` в `places` **плюс** `placements.levant`, плюс запрет «сиротских» placement'ов (§16.20(3)); 31 запись вне паритета при обходе стражами только `route.places` (§16.19(2)); четыре пространства id |
| `SYS-DOCUMENT-AUTHORITY-ORDER-CONTRADICTION` (L217) | «Four current normative operational documents disagree on precedence after direct owner instruction… an agent can obey one current authority and violate another.» | четыре документа (три Product + один Research) объявляют `Level A/B/C/HOLD` непригодным, а схема и страж продолжают его требовать (§16.20(4)); одно имя `publicationState` — три непересекающихся множества (§16.20(7)) |

Это не «поглощение» моих находок: полосы описывают причинный класс, а мои измерения дают его **конкретные экземпляры с числами и локаторами**. Практическая форма передачи — дополнение ячеек этих полос ссылками на разделы журнала, а не новые строки.

## 4. Результат C: независимое подтверждение `К-56`(а) со стороны AuditRepo

В `MATRIX_ID_ALIASES.json` псевдоним **`DEP-BLOCK-MAPS-VALIDATE`** (status `retired`) содержит: «Historical deploy blocker no longer active: exact `maps:validate` passes all **11 route files**; detailed current map findings remain canonical separately». Это третье независимое подтверждение числа **11** (после моего перебора трёх 404 и сообщения COLLATOR'а `34baf8ea`) и оно старше обоих. Та же ячейка утверждает, что **«detailed current map findings remain canonical separately»**, то есть у находок по картам есть отдельное каноническое место; **где именно — не установлено** (см. §7, HOLD).

## 5. Результат D: расхождение в собственной бухгалтерии матрицы (проверяемое, разрешено ledger'ом)

Ячейка `## Current state` L33 объявляет: «Current arithmetic **9 direct + 6 improvements + 1 residual + 23 systems = 39**. See closure ledger. **Older arithmetic below is historical.**» Фактические таблицы дают **9 + 3 + 1 + 21 = 34**. Расхождение разрешается по `CLOSURE_LEDGER.md` (212 980 байт, 984 строки):

- L890 (более ранняя транзакция): «Arithmetic: improvements 7→6, total **40→39**; 9 direct, 1 residual, 23 systems unchanged» — в точности состояние, объявленное в L33;
- L975 (последняя транзакция с арифметикой): «Active arithmetic **8 direct + 3 improvements + 1 residual + 21 systems = 33 → 9 + 3 + 1 + 21 = 34**. No row retired, so nothing leaves MASTER in this wave.»

⇒ Таблицы матрицы согласованы с последней транзакцией ledger'а, а прозаическая помета L33 **устарела** и при этом объявляет устаревшим то, что ниже и новее: расхождение составляет improvements 6→3 и systems 23→21. Это дефект учёта governance-артефакта, а не Product; регистрировать его как продуктовую находку нельзя, но передать владельцу матрицы стоит — помета вводит читателя в заблуждение относительно объёма активных строк.

## 6. Результат E: дрейф канонической модели ID относительно самой матрицы

`MATRIX_ID_AND_EVIDENCE_MODEL.md` (4 079 байт, «Status: canonical governance contract for `MASTER_BUG_MATRIX.md`, `scripts/check_matrix_coverage.py`, `scripts/matrix_coverage_contexts.py` and reviewed transactions in `scripts/reconcile_current_matrix.py`») объявляет: «A canonical finding is a stable ID in the first column of one of the active matrix tables: `✅ ЗАКРЫТО`; `P0/P1/P2/P3 — ОТКРЫТО`; `РЕФАКТОРИНГ`; `AUDITREPO`». Проверка по тексту матрицы: **все четыре имени и все четыре приоритетные метки дают 0 вхождений** (`ЗАКРЫТО` 0, `ОТКРЫТО` 0, `РЕФАКТОРИНГ` 0, `AUDITREPO` 0, `P0`/`P1`/`P2`/`P3` по 0). Фактические активные таблицы названы иначе (§1). Из трёх объявленных скриптов два существуют (`check_matrix_coverage.py` — 185-байтный compatibility-CLI, делегирующий в `matrix_coverage_lib.py`, 26 201 байт, то есть **не заглушка по существу**; `matrix_coverage_contexts.py` — 4 036 байт), а **`reconcile_current_matrix.py` отсутствует**: 404 по трём проверенным путям и его нет в перечне `scripts/` (20 записей). Кандидатом на преемника может быть `retire_reviewed_refs.py` (22 843 байт), но это **не установлено** и как утверждение не подаётся.

**Два правила модели, которые применимы к моему собственному корпусу и которые я принимаю:**
1. «Historical auditor/session tables are evidence logs, not a second canonical registry. IDs repeated there do not create duplicate canonical rows.» ⇒ мой реестр `К-44`…`К-56` — **журнал свидетельств, а не канонический реестр**; претендовать на роль второго реестра он не должен, и цитировать его ID как канонические нельзя.
2. «The matrix row itself is not independent evidence» + «An open finding must have at least one traceable witness» ⇒ совпадает с моей практикой (blob-SHA, номера строк, единица счёта и область); расхождений нет.

**Прецедент регистрации Research-меток** уже есть и он отрицательный по форме строки: `RIGHT-4Q204-OPEN-SCHEMATIC` и `RIGHT-P72-TEXT-LINK-ONLY` (оба status `informational`) — «Research rights-policy evidence label …; **it is not a product defect and does not belong in the active matrix**». Значит для исследовательских меток предусмотрен режим `informational`-псевдонима, а не строки матрицы. Состав `MATRIX_ID_ALIASES.json`: **100** псевдонимов (81 `retired`, 9 `informational`, 5 `false-positive`, 5 `alias`), `ignoredTokens` пуст.

## 7. Границы и HOLD

**(а)** Утверждение «не зарегистрировано» ограничено тремя прочитанными артефактами: `MASTER_BUG_MATRIX.md` (полный текст, 344 строки), `MATRIX_ID_ALIASES.json` (полностью) и арифметические строки `CLOSURE_LEDGER.md` (grep по 14 строкам из 984; целиком ledger **не прочитан**). Каталоги `reverify/`, `incoming/`, `verification/`, а также `SYSTEM_THEMES.md`, `PROGRAM_CLOSURE_MATRIX.md`, `WORK_QUEUE.md`, `DOC_MAP.md`, `NEXT_AGENT_PROMPT.md` **не читались** — в них могут быть отдельные atlas-находки.
**(б)** HOLD: каноническое место «detailed current map findings» (формулировка из `DEP-BLOCK-MAPS-VALIDATE`) **не найдено**; до его нахождения нельзя утверждать, что мои находки слоя данных не зарегистрированы нигде в AuditRepo.
**(в)** Ячейки матрицы прочитаны выборочно: полный перебор токенов выполнен по всему тексту, но сплошное чтение каждой ячейки (средняя длина ~482 cp) не выполнялось — поэтому содержательные совпадения, выраженные словами, которых нет в моём списке токенов, могли быть пропущены. Список токенов объявлен выше полностью, что позволяет воспроизвести перебор.
**(г)** Аудит не изменял AuditRepo и Product; Product остаётся read-only. Все запросы — чтение через API.
**(д)** Выводы §5 и §6 относятся к governance-артефактам AuditRepo и не являются утверждениями о Product или о качестве его данных.

## 8. Что следует из сопоставления для следующих шагов

1. Не заводить новых строк матрицы для находок, входящих в три полосы §3; передавать их как дополнения ячеек полос со ссылкой на разделы журнала.
2. Для Research-меток (права, publication-состояния, классы доказательств) использовать режим `informational`-псевдонима по прецеденту §6, а не строку матрицы.
3. Перед любым утверждением о новизне проверять не только матрицу, но и `CLOSURE_LEDGER.md` целиком плюс каталог `reverify/` — текущий HOLD §7(а)/(б).
4. Расхождения учёта (§5) и дрейф модели (§6) передать владельцу AuditRepo как отдельные наблюдения; в продуктовые дефекты не переводить.
