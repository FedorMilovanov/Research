# Сертификация объединения: корпус SURVEYOR (волны 1–31) + MAIN (EMM-NOMOS #666)

**Дата:** 2026-12-23. ARENA-EMMAUS-SURVEYOR, ветка `arena/438b5ae5-research`.
**Цель (поручение владельца):** довести накопленные исследования до Research MAIN: проверить
MAIN и пересекающиеся PR, установить присутствие/отсутствие результатов, гарантировать
сохранность корпуса, актуализировать ветку, сертифицировать объединение, выполнить штатный
merge и доказать сохранность в удалённом MAIN.

---

## 1. Диспозиция до объединения (проверено командами + независимо через GitHub API)

| Параметр | Значение | Источник |
|---|---|---|
| MAIN до объединения | `281eac74550d973bf73c1222285f9439b37632b3` | `git ls-remote`, `gh api …/compare` |
| MAIN добавил с `78f2341f` | **58 коммитов, 15 файлов** (все ADD) | `git diff --name-status` + `gh api` compare: `total_commits: 58`, те же 15 имён — совпадение полное |
| Моя ветка до объединения | `1fa9527afb7ea62237ca321b0c9975e1d57ed710` (+2 коммита к базе `78f2341f`) | `git ls-remote` |
| Дельта моей ветки | **45 файлов** (31 «БИБЛЕЙСКИЙ АТЛАС», 9 scripts, 5 data) | `git diff --name-only 78f2341f 1fa9527a` |
| Пересечение путей | **∅** (0 общих файлов) | set-пересечение списков |
| PR #677 (COLLATOR, `arena/34baf8ea-research`) | другая ветка, интеграции моего корпуса не даёт | постановка задачи + `gh pr view 677` |
| Другие пересекающиеся PR | #659 (ТРУДНЫЕ ТЕКСТЫ, Cainan), #656 (GEO-DISCOVERY/GEO-DOSSIER, включая `GEO-DOSSIER-emmaus.md`), #663, #672 — **открыты, их владельцы**; пересечения путей с моим корпусом нет (единственный общий интерес — `GEO-DOSSIER-emmaus.md`, который правит #656 и который я НЕ трогаю) | `gh pr list`, `gh pr view --json files` |

**Ответ на вопрос 2 (что в MAIN уже есть):** из результатов моих 31 волны в MAIN не было
**ничего** — ни одного из 45 файлов. Всё предыдущее жило только в закрытой ветке
`arena/cedce2be-research` (remote-тип `5c1f511d`) и в текущей ветке. В MAIN при этом уже стоял
**чужой самостоятельный корпус** — 15 файлов EMM-NOMOS (PR #666, влит 2026-12-22): три
кандидатских пакета (`CANDIDATE-EVIDENCE-emmaus-hermeneia`, `-atlas-grid-audit`,
`-promotion-semantics`, `-atlas-w13-photo-provenance`, `PACKET-STATUS-promotion-semantics`),
патчи (4), пробы (5), hermeneia-артефакты (`scripts/atlas_emmaus_hermeneia.py`,
`data/atlas-emmaus-hermeneia-2026-12-07.json`).

## 2. Актуализация и объединение

1. **Восстановление после сброса среды (#25):** `/tmp/prod` и локальная ветка были стёрты.
   Рабочее дерево восстановлено байт-в-байт (сверка чистого статуса после `git reset`
   (mixed, без потери файлов) на `1fa9527a`), Product переклонирован `--depth 1`
   (`c0200e456a509fc445cf3243c86ef641698e2123`, только чтение — тот же тип, что и в волне 31).
2. **Merge:** `dc2822b` — `git merge origin/main`, стратегия `ort`, **0 конфликтов**.
   Причина: стороны не меняли ни одного общого пути (main — 15 ADD, я — 45 файлов своих).
   Ничего чужого не перезаписано; 15 файлов EMM-NOMOS вошли как есть (9 950 строк).
3. **Без дублей:** пересечение имён и содержательных тем проверено (п. 4 ниже) — корпуса
   дополняют друг друга и не дублируются; канонические досье (`GEO-DOSSIER-*`) не изменялись.

## 3. Сертификация объединённого дерева

**Самопроверки скриптов (10 из 10 приложимы):**

| Скрипт | Результат |
|---|---|
| `scripts/atlas_geo_placement_check.py` (self-test) | **PASS** |
| `scripts/atlas_distance_parameter_check.py` | **«Все проверки пройдены»** |
| `scripts/atlas_emmaus_geometry.py` | вычислительный; отрабатывает, печатает caveat о дорожной длине |
| `scripts/validate_atlas_emmaus_evidence.py` | **PASS** (schema, policy axes, subordination guard, geometry) |
| `scripts/atlas_generator_domain_scope.py` | отрабатывает на `/tmp/prod` (сводка по типам) |
| `scripts/atlas_identification_consistency.py` | отрабатывает (nearest-идентификации) |
| `scripts/atlas_registry_consistency_audit.py` | отрабатывает (парные расстояния) |
| `scripts/atlas_placement_robustness.py` | **VERDICT**: пространство — единый масштаб до 3.1% (3 030 пар, 0.9316, IQR 0.921–0.95); kmPerUnit пригоден как линейка |
| `scripts/atlas_placement_similarity_fit.py` | отрабатывает (top-отклонения) |
| `scripts/atlas_emmaus_hermeneia.py` (EMM-NOMOS, чужой) | отрабатывает (`product_audit=NOT_CHECKED` — его штатный режим) |

**JSON-артефакты: 7/7 валидны** (5 моих, hermeneia, probes/w13-photo-payload-ledger).

**Воспроизведение ключевых чисел** (Product `c0200e456a50`, места не менялись с `e86fac109c7d`):
123 карточки; 88 с geo+placements; 18 без geo; **21 без placements.levant (17 с geo + 4 без
обоих)**; полосы отклонений **59 / 14 / 15** (≤2 / 2–10 / >10 ед.); контроли на месте
(Эммаус 0.12 ед. проходит; Калуния 17.42 ловится). Числа волн 25–31 воспроизведены.

**Сохранность корпуса (вопрос 3):** все 45 файлов после merge не изменены относительно
`1fa9527a` (merge их не трогал — проверено отсутствием их в diff merge-коммита); контрольные
отпечатки sha256 — Приложение A. Дерево merge-коммита: `f9ae911f694ca21b6635531ecbe22f2c5bddb0dd`
(сверяется `git rev-parse HEAD^{tree}`).

## 4. Сверка с корпусом EMM-NOMOS — фактическая истина по параметрам сторон

Расхождения классификации устраняются не голосованием, а сверкой измеренных величин
(каждая сторона — по её собственным объявленным параметрам):

1. **Сетка проекции.** Формула `x = 623 + (lng−35.22)·100`, `y = 800 − (lat−31.78)·120` —
   вывод EMM-NOMOS (генератор Product `a885934f`), мною принята и подтверждена, COLLATOR
   признал в C.7 (#677). Оба корпуса на одной сетке — расхождений нет.
2. **Выбросы.** EMM-NOMOS (grid-audit, их критерий «соседи точны, место смещено»): 5
   изолированных выбросов — `aaron-mount`, `hammam`, `plains-moab`, `kishon`, `emmaus`.
   Я (критерий «маркер ↔ проекция geo» + семантика): 4 аномалии-кандидата — `hammam`,
   `aaron-mount`, `hovah`, `kishon`, плюс серая полоса (волна 31).
   - **Общий фундамент:** `hammam` и `aaron-mount` — сходятся у обеих сторон как сильнейшие
     кандидаты дефекта данных (смещения 23–56 км). Это устойчивый результат.
   - **`kishon` (река):** EMM-NOMOS — дефект данных (править `placements.levant` по geo);
     я — «представительная точка законна» (волна 27). Факты совпадают (21 км), интерпретация
     различается: для линейного объекта точка может быть репрезентативной. **Не утверждено
     ни то, ни другое — вопрос к владельцу; обе позиции записаны.**
   - **`plains-moab` (стан):** EMM-NOMOS — изолированный выброс (соседи точны); у меня в
     волне 27/31 — ×5-округление «схема маршрута Исхода». Оба факта верны
     (×5-точка; локальная изоляция). Классификация «схема vs дефект» — **открытый вопрос**,
     проверяется следующей дельтой.
   - **`emmaus`:** расхождений нет — измеряются разные величины. EMM-NOMOS: точка ложится не
     на `identifications[0]`, а на иного кандидата (единственный такой случай из 84). Я:
     маркер ↔ `geo` = 0.12 ед. (проходит). Оба верны одновременно: маркер согласован с `geo`,
     но `geo`/маркер не согласованы с `identifications[0]` — это и есть внутреннее
     противоречие Product, доказанное EMM-NOMOS арифметикой.
   - **`hovah` (регион):** у EMM-NOMOS нет в выбросах (их критерий — другая выборка); у меня —
     аномалия «точка/маркер в разных ролях» (волна 27, PHAROS подтверждал). Статус прежний —
     кандидат.
3. **`accuracyMeters` (их §46, `CANDIDATE-EVIDENCE-promotion-semantics-2026-12-07.md`).**
   Независимая проверка подтверждает их перечень: 8 карточек с `geo.accuracyMeters` — те же
   восемь, что в моей волне 31, включая `carmel`. Их вывод: поле теряется конвейером
   (~96%), искажается ×5 в 24 случаях и **никем не читается** (в `atlas-enrich-places.js` —
   есть, в маппинге вывода — нет). Следствие для моей F2 (волна 31): критерий «маркер ⊆
   accuracyMeters» — **наблюдение на уровне данных**, не регламент; раз поле никем не
   читается, его согласованность — вопрос владельца. **`carmel` остаётся документированным
   исследовательским кандидатом** (6.30 км против заявленных 5 км) и **не объявляется
   дефектом** — до решения владельца о смысле и судьбе поля.

## 5. HOLD и границы (сохранены)

- `Amassa` — `EVIDENCE_HOLD`; `it^e` (L108) — HOLD/STOP_DISCOVERY; метрология (60/160,
  К1/К2/К3) — без изменений; статусы кандидатов Эммауса, §9.8, A.14 — не тронуты.
- Product **read-only** (`/tmp/prod`, `c0200e456a50`): географические данные не изменялись,
   решения за владельца не принимались (`placementMode`, единица, плейсхолдер-политика).
- Канонические досье `GEO-DOSSIER-*` не изменялись; чужие PR (#677, #659, #656, #663, #672,
  #680 и др.) не трогались; параллельных реестров и веток не создано.

## 6. Что дальше (исследования продолжаются)

Открытые дельты атласа (в порядке приоритета): классификация `plains-moab` («схема vs
изолированный дефект» — снять противоречие с grid-audit по изоляции соседей); `kishon` —
статус репрезентативной точки по критерию линейного объекта; `places-draft.json` emmaus
(615,795); карточки без `geo`/`placements` (21) — политика плейсхолдеров (за владельцем).
Завершённые проверки не повторяются без изменения исходных данных Product.

## 7. Эрратум к §3 (2026-12-23, тот же день — найден самопроверкой при доказательстве сохранности)

**Утверждение «ничего чужого не перезаписано» в §2.3 было неверно.** Мой сертификационный
прогон скрипта EMM-NOMOS `scripts/atlas_emmaus_hermeneia.py` (п. 3, строка «отрабатывает»)
выполнился в режиме записи и **перегенерировал чужой артефакт**
`data/atlas-emmaus-hermeneia-2026-12-07.json` в рабочем дереве; последующий `git add -A`
закоммитил перегенерированную копию (коммит `ca15042`) и merge #686 пронёс её в MAIN.
Потеряно содержимое секции `grid_outlier_audit` (1 258 строк → 11): канонический блоб
`1c12b1d0f9c7afdf39768632a06346db375dc2f4` заменён на `975dfbdc9ca953f6109ddc44ac5ea0c5282f5ece`.

**Исправление:** каноническая версия восстановлена из `281eac74` (блоб `1c12b1d0…` подтверждён
`git hash-object`), фиксируется отдельным коммитом и повторным PR в MAIN. Сверка после
исправления — в отчёте merge-коммита. Правило зафиксировано: **чужой скрипт запускать только
после проверки, пишет ли он файлы; выход генератора не коммитить без сверки с владельцем
артефакта** (семья «смотри, кто пишет» — теперь и про файлы, не только про числа).
Что снимает эрратум: блоб `1c12b1d0…` в удалённом MAIN для этого пути (сверка
`git rev-parse origin/main:<path>`), полная таблица сверки 45 + 17 файлов в отчёте.

## Приложение A. Инвентарь и sha256 (git blob-отпечаток дерева: `git rev-parse HEAD^{tree}` в шапке коммита)

| sha256 | файл (мой корпус, 45) |
|---|---|
| `639ca5df15f704dd` | `data/atlas-emmaus-evidence-2026-12-07.json` |
| `445074eb7bc4ba74` | `data/atlas-generator-domain-scope-2026-12-07.json` |
| `9185cbb2fb50eb51` | `data/atlas-identification-consistency-2026-12-07.json` |
| `82022d72b9a56954` | `data/atlas-marker-placement-2026-12-07.json` |
| `81d6512c2769ee8b` | `data/atlas-registry-consistency-audit-2026-12-07.json` |
| `f900050b37163300` | `scripts/atlas_distance_parameter_check.py` |
| `9157e772c57485d5` | `scripts/atlas_emmaus_geometry.py` |
| `9debb2de1df602db` | `scripts/atlas_generator_domain_scope.py` |
| `36c217d0bd8c13f3` | `scripts/atlas_geo_placement_check.py` |
| `e3da993f6c40864e` | `scripts/atlas_identification_consistency.py` |
| `96d4669873ef9c06` | `scripts/atlas_placement_robustness.py` |
| `3880fd8a1bdabc0e` | `scripts/atlas_placement_similarity_fit.py` |
| `4c175085f68871f9` | `scripts/atlas_registry_consistency_audit.py` |
| `ea4874c62351cbf5` | `scripts/validate_atlas_emmaus_evidence.py` |
| `88d174d2072b2999` | `БИБЛЕЙСКИЙ АТЛАС/ARENA_REVISION_CHECKPOINT_cedce2be_2026-12-09.md` |
| `7d463ccf954c0d46` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_CONCORDANCE_INTENT_DEFECT_HOLD_2026-12-07.md` |
| `845319a45a8d770c` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_DISTANCE_PARAMETER_CHECK_2026-12-09.md` |
| `e25f03fadbd68feb` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_FOUR_ANOMALY_CARDS_2026-12-17.md` |
| `2601eb652b03e6ec` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_GENERATOR_DOMAIN_SCOPE_2026-12-07.md` |
| `70f0a54d9461a144` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_GEO_PLACEMENT_CONSISTENCY_2026-12-17.md` |
| `54776dbcb706a1b8` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_GRAY_BAND_2026-12-20.md` |
| `6b6333b0a4d31b48` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_IDENTIFICATION_CONSISTENCY_2026-12-07.md` |
| `838112a55187a5e1` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_MARKER_PLACEMENT_PACKET_2026-12-07.md` |
| `e81e55e1583eee9e` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_PIN_COLLISIONS_2026-12-17.md` |
| `33253c71882eb1ae` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_REGION_CORRIDOR_REPRESENTATION_2026-12-07.md` |
| `46740006f569976c` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_REGISTRY_CONSISTENCY_AUDIT_2026-12-07.md` |
| `65c4386d43e3c95d` | `БИБЛЕЙСКИЙ АТЛАС/ATLAS_STACKING_VS_LABEL_PIPELINE_2026-12-17.md` |
| `5a08d2abf0576ed1` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_9_7_CONVERGENCE_2026-12-17.md` |
| `afe679f3a2da75fe` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_9_8_CRITERION_TEST_2026-12-09.md` |
| `724314103f008fef` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_AMASSA_ETYMOLOGY_HOLD_2026-12-16.md` |
| `83c62089beae8b1b` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_CANDIDATE_EVIDENCE_PACKET_2026-12-07.md` |
| `0719d0a36c8e6de9` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_HASH_AND_README_CORRECTIONS_2026-12-17.md` |
| `da6b3018135cba3a` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_KOME_OBJECTION_2026-12-09.md` |
| `0cfb7f991eb9bfa7` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_NEAR_CANDIDATES_INDETERMINATE_2026-12-09.md` |
| `06431351be48829c` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_SCORE_IS_OPENBIBLE_WEIGHT_2026-12-11.md` |
| `bee63e2fa80bb98c` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_SECTION_9_7_LIVE_RECHECK_2026-12-17.md` |
| `4f5a37810acd433b` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_STADION_UNIT_TEST_2026-12-09.md` |
| `930435e90db570ef` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_THIRTY_STADIA_RESOLVED_2026-12-09.md` |
| `5e67aa9fe32d399f` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_TWO_READINGS_TWO_PLACES_2026-12-09.md` |
| `ab88fdeee9bc60d1` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_UNIT_DETERMINED_2026-12-09.md` |
| `bc2c30d5bf732f8e` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_UNIT_INTERNAL_CONSTANTS_2026-12-16.md` |
| `b6b8391b57255b5c` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_UNIT_VS_PRODUCT_REJECT_2026-12-11.md` |
| `b0583afc2d245775` | `БИБЛЕЙСКИЙ АТЛАС/EMMAUS_WINNER_MATRIX_2026-12-16.md` |
| `96659fcec2c5f235` | `БИБЛЕЙСКИЙ АТЛАС/HANDOFF_ARENA-EMMAUS-SURVEYOR_2026-12-07.md` |
| `e923b9e59e18e1c0` | `БИБЛЕЙСКИЙ АТЛАС/README.md` |

| sha256 | файл (main, EMM-NOMOS #666, 15) |
|---|---|
| `8c6f5a1dee7ca534` | `data/atlas-emmaus-hermeneia-2026-12-07.json` |
| `9a3b861d873e9280` | `scripts/atlas_emmaus_hermeneia.py` |
| `97f94c717251ddc9` | `БИБЛЕЙСКИЙ АТЛАС/CANDIDATE-EVIDENCE-atlas-grid-audit-2026-12-07.md` |
| `ed5f8cf6b2123483` | `БИБЛЕЙСКИЙ АТЛАС/CANDIDATE-EVIDENCE-atlas-w13-photo-provenance-2026-12-07.md` |
| `f43b1db604d31c65` | `БИБЛЕЙСКИЙ АТЛАС/CANDIDATE-EVIDENCE-emmaus-hermeneia-2026-12-07.md` |
| `30ca3bafa3f20e9e` | `БИБЛЕЙСКИЙ АТЛАС/CANDIDATE-EVIDENCE-promotion-semantics-2026-12-07.md` |
| `e97de9adbae70a36` | `БИБЛЕЙСКИЙ АТЛАС/PACKET-STATUS-promotion-semantics-2026-12-09.md` |
| `3ec8826a0f30b3c5` | `БИБЛЕЙСКИЙ АТЛАС/patches/atlas-data-check-schema-enforcement.patch` |
| `8aee994e5d0c4ed4` | `БИБЛЕЙСКИЙ АТЛАС/patches/atlas-extract-he-gr-split.patch` |
| `839e408875af5703` | `БИБЛЕЙСКИЙ АТЛАС/patches/atlas-inputs-minimal.patch` |
| `14bea770ca64b8e7` | `БИБЛЕЙСКИЙ АТЛАС/patches/w13-photo-credit-overrides-candidate.patch` |
| `e2ab864a4a8a47a4` | `БИБЛЕЙСКИЙ АТЛАС/probes/curatedconfirm-order-probe.js` |
| `ad17e84545b06847` | `БИБЛЕЙСКИЙ АТЛАС/probes/schema-strictness-probe.js` |
| `e7350d90ef7dbda9` | `БИБЛЕЙСКИЙ АТЛАС/probes/w13-photo-payload-audit.py` |
| `fe19a8962ffcb972` | `БИБЛЕЙСКИЙ АТЛАС/probes/w13-photo-payload-ledger.json` |
