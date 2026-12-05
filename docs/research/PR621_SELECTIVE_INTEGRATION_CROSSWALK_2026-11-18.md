# #621 → #584: карта выборочной интеграции, без wholesale merge

**Дата проверки:** 2026-11-18  
**Целевое дерево:** `main @ 8d2bc9709531743be905aaabbb70b3ead54dc683` после слияния `#584`
**Источник:** `#621 @ 1bb893a95b499237afe5e086c016e3ef9da64b8d`  
**Редакционный владелец пересечений SUNO:** `#585 @ 35260487d767c38c9709656d343ccf474713128a`  
**Роль документа:** интеграционная карта. Она не создаёт второй HOLD-реестр, не снимает HOLD, не разрешает публикацию и не разрешает целиком сливать #621.

## 1. Короткий вывод

GitHub API для точного head #621 перечисляет 50 путей: 32 новых и 18 изменённых. Все 32 новых пути отсутствуют в целевом дереве. В scratch-дереве «актуальный `main` после #584 + только 32 новых пути» все девять новых Python-скриптов компилируются, но общий раннер проходит лишь четыре гейта из семи. Падают:

1. `render_hold_inventory.py --check`: оба производных файла инвентаря уже не описывают текущее дерево;
2. `check_hold_doc_numbers.py`: 13 из 54 утверждений не воспроизводятся (часть чисел устарела, часть источников существует только вместе с изменёнными файлами #621);
3. `check_drive_mirror_pairs.py --cross`: 12 из 13 пар расходятся с актуальными корпусом или индексом.

Полное scratch-слияние #621 в актуальный `main` после #584 не является даже текстово бесконфликтным: ровно два конфликта — `ИСКУПЛЕНИЕ/data/atonement-corpus-v1.json` и `ИСКУПЛЕНИЕ/nt/data/nt-corpus-v1.json`. После сохранения актуальных версий этих двух производных JSON и пересъёма командой `atonement_reshoot_state.py --write` проверка `--check` и 230 тестов `test_atonement_sync.py` проходят. Это доказывает способ механического разрешения, но не принимает спорную исходную прозу #621.

**Актуальное решение:** три узких среза приняты отдельными closures: STEPBible subdataset terms (`HCR-2026-11-18-32`), точная official-core квитанция вместе с независимо написанным полным гейтом (`HCR-2026-11-18-33`) и исправленный shallow-clone runbook с fresh-clone fixture (`HCR-2026-11-18-34`). Actions-custody пакет получил окончательный disposition `REJECTED / SUPERSEDED` в `HCR-2026-11-18-36`: ни один из трёх путей не импортирован. Из двух исходных official-core prose blobs ни один не принят verbatim: узкий carrier-view независимо пересобран из валидированной receipt, а смешанная gap-note отклонена (`HCR-2026-11-18-39`). Rights matrix принята только после отделения от inventory и boundary-ремонта (`HCR-2026-11-18-38`); пять прочих пакетов остаются `HOLD`. Wholesale merge #621 по-прежнему запрещён.

## 2. Пакеты 32 новых путей

| Пакет | Путей | Зависимости и проверка на актуальном дереве | Владелец | Решение |
|---|---:|---|---|---|
| STEPBible subdataset terms | 2 | Только stdlib и закреплённый ZIP. `--check` = 0; ZIP заново скачан по pinned commit, размер и SHA-256 совпали; генерация дала JSON, структурно равный закоммиченному | #584, read-only rights evidence | **ADMIT выполнен в HCR-32**; rights/publication HOLD сохранены |
| Actions artifact custody | 3 | Снимок #621 устарел и не подтверждает байтовый readback. Актуальный main уже содержит bounded assessment 38 G3 items, отдельную квитанцию private readback 8/8 и канонический durable manifest; `validate_g3_durable_custody.py` = PASS | G3 custody owner | **REJECTED / SUPERSEDED в HCR-36**; 0 путей импортировано, полный archive остаётся HOLD |
| Corpus/Drive custody и пары зеркал | 8 | Датированный Drive-снимок, текущие corpus/index JSON и изменённые валидаторы #621. `--cross` на актуальном дереве: 12/13 расходятся | custody owner + владельцы корпусов | **HOLD** |
| Official-core reproducibility | 3 | Точная data-квитанция принята; независимо добавлен полный offline/`--archive`/`--fetch` гейт. Все три ZIP повторно скачаны по полным commit SHA, размеры и SHA-256 совпали. Оба prose blobs разобраны отдельно: carrier-view пересобран из receipt, mixed gap-note отклонена | #584, read-only evidence | **PARTIAL ADMIT выполнен в HCR-33 и HCR-39:** data receipt + новый локальный gate + generated carrier-view; 0 prose paths импортировано verbatim, mixed gap-note остаётся **HOLD** |
| Rights proposal | 3 | HCR-38: exact 22-ID set повторно совпал с current corpus records; checker переписан без зависимости от `render_hold_inventory.py`, contradictory network boundary исправлена, prose пересобрана | #584 | **ADMIT после ремонта как `PROPOSAL_NOT_AUTHORITY`**; ни один rights/publication HOLD не снят |
| HOLD inventory / triage / orchestration | 9 | Производные снимки и документы уже stale; общий раннер падает на inventory, numbers и mirror cross | #584 | **HOLD** |
| Russian Baptists Drive custody note | 1 | Зависит от четырёх изменённых RBA-файлов и датированных Drive identifiers/readback | RBA custody owner | **HOLD** |
| SUNO DBNL slug map | 1 | Сам по себе не обновляет реестр; требуются пять пересекающихся путей, принадлежащих #585, и разрешение по record IDs | #585 | **HOLD** |
| Shallow-clone recovery note | 1 | Ошибочная связка заменена явным `refs/heads/$branch:refs/remotes/origin/$branch`; добавлены безопасные backup/precondition границы. Offline fixture воспроизводит fresh depth-1 single-branch clone и сохранение локальной правки после `reset --mixed` | #584 tooling | **ADMIT выполнен в HCR-34** |
| Pusey II locator note | 1 | Независимая перепроверка подтвердила OCR, но нашла неверную пару p.295 ↔ leaf 306, пропущенный аппарат и границу фрагмента; визуальный C-25 остаётся OPEN | atonement source owner | **HOLD** |

### 2.1. Принятые узкие срезы

```text
scripts/stepbible_subdataset_terms.py
  git blob ba56572a98a3f96b159392b5c91ff492dff26617
data/stepbible-subdataset-terms-2026-11-18.json
  git blob 038b2cca840d71fc525c9414550611c50658364a
```

Проверенный вход:

```text
repository  STEPBible/STEPBible-Data
commit      b86d26cdb1f51729e73b5b4eb7f7ccadc5dfba39
bytes       100920275
sha256      6845fa9660c62301a0eec38c009ca34ef82647a9737529d8c56ac45d35182df0
```

Проверка:

```bash
curl -L --fail -o /tmp/stepbible.zip \
  https://codeload.github.com/STEPBible/STEPBible-Data/zip/b86d26cdb1f51729e73b5b4eb7f7ccadc5dfba39
python3 -B scripts/stepbible_subdataset_terms.py --zip /tmp/stepbible.zip > /tmp/built.json
python3 -B scripts/stepbible_subdataset_terms.py --check
```

`/tmp/built.json` после JSON-разбора равен source JSON. Скрипт ничего не меняет в HOLD/rights state и прямо ограничивает вывод: лицензия в имени файла — утверждение распространителя, а не разрешение на публикацию.

Official-core срез закрыт отдельно как HCR-33. Из #621 принят только точный data blob; checker и негативные тесты написаны независимо в текущей ветке:

```text
data/official-core-datasets-reproducibility-2026-11-18.json
  source git blob 2c1bdecf91f6c05f5cf7ec3187eb86e19bbc905c
scripts/check_official_core_reproducibility.py
scripts/test_check_official_core_reproducibility.py
```

Проверка `--fetch` повторно получила все три ZIP и сверила суммарно `123205547` байт; offline-check и негативные тесты включены в CI. Это закрывает только зависимость от истекающего Actions artifact. Независимая Drive-custody, чтение содержимого, научная приёмка, права, публикация и `PROMOTE=0` не изменены.

HCR-39 закрыл отдельный вопрос о двух official-core prose blobs. Исходный reproducibility-документ `7f6bc0a9…` не принят verbatim: вместо него `check_official_core_reproducibility.py --write` собирает узкий human view только из принятой machine receipt, а `--check` требует точного совпадения Markdown, исходной даты и всех границ. Смешанная gap-note `7145b0a8…` отклонена: её Drive/artifact наблюдения и предложения назначить HOLD в чужих corpus SSOT не выводятся из carrier receipt. Ни одно owner-only решение не принято.

Shallow-clone note принят после исправления, а не как исходный blob. Канонический документ называет source blob, использует явный refspec и не объявляет runbook authority над корпусом:

```text
docs/research/arena/SANDBOX_SHALLOW_CLONE_RECOVERY_2026-11-18.md
  source git blob aaef9274f73c258d22bad189d23eacc0b460b411
scripts/test_sandbox_shallow_clone_recovery.py
```

Fresh local fixture не использует сеть и не меняет рабочий repository; он проверяется в holds CI. Закрыта ошибка инструкции, а не какой-либо corpus/evidence/rights HOLD.

### 2.2. Точные пути остальных пакетов

**Actions artifact custody (3):**

- `scripts/audit_artifact_custody.py`
- `data/artifact-custody-snapshot-2026-11-18.json`
- `docs/research/holds/ARTIFACT_CUSTODY_SNAPSHOT_2026-11-18.md`

**Окончательный disposition (HCR-36): `REJECTED / SUPERSEDED`; `sourcePathsImported=0`.** Быстро меняющиеся totals и expiry старого snapshot не принимаются как current authority и параллельный SSOT не создаётся. Актуальная замена в main разделяет exact bounded cohort: `G3_HISTORY/G3_ACTIONS_2026-11-24_EXPIRY_COHORT_ASSESSMENT_2026-11-21.md` отмечает 8 сохранённых объектов и 30 объектов, не сохранённых этой квитанцией. Только 8 перечисленных original ZIP (`2 807 235` bytes) покрыты canonical source manifest, private Drive raw-readback receipt и `DURABLE_CUSTODY_MANIFEST.json`; `G3_ACTIONS_PRESERVATION_CUSTODY_RECEIPT_2026-11-21.json` имеет статус `ACQUIRED_DURABLE_8_OF_8_PRIVATE_DRIVE_READBACK_VERIFIED`.

`validate_g3_durable_custody.py` офлайн проверяет exact IDs, source/destination bytes и SHA-256, original-ZIP/no-repack boundary, canonical links и обязательные `PUBLICATION_HOLD`, `RIGHTS_HOLD`, `EVIDENCE_HOLD`. Это не свежий сетевой readback и не доказательство для остальных 30 объектов, полного Actions archive, title, rights или publication authority; `PROMOTE=0` не меняется.

**Corpus/Drive custody и пары зеркал (8):**

- `data/corpus-custody-receipts-2026-11-18.json`
- `docs/research/data/drive-mirror-pairs.json`
- `docs/research/holds/CORPUS_CUSTODY_RECEIPTS_2026-11-18.md`
- `docs/research/holds/DRIVE_SHA256_READBACK_CROSSCHECK_2026-11-18.md`
- `scripts/check_drive_mirror_pairs.py`
- `ИСКУПЛЕНИЕ/evidence/DOC_MIRRORS_EXPORT_TAILS_2026-11-18.md`
- `ИСКУПЛЕНИЕ/evidence/DRIVE_INDEX_BYTES_FIELD_2026-11-18.md`
- `ИСКУПЛЕНИЕ/evidence/RIGHTS_MIRROR_07_STOP_POINT_2026-11-18.md`

**Official-core source paths (data receipt принят в HCR-33; prose disposition закрыт в HCR-39):**

- `data/official-core-datasets-reproducibility-2026-11-18.json` — принят точный blob;
- `docs/research/holds/OFFICIAL_CORE_DATASETS_REPRODUCIBILITY_2026-11-18.md` — source blob не импортирован verbatim; путь занят independently generated carrier-view из принятой receipt;
- `docs/research/holds/OFFICIAL_CORE_59_AND_LEDGER_GAPS_2026-11-18.md` — отклонён и не переносился: carrier receipt не подтверждает его Drive/artifact и owner-only corpus conclusions.

**Rights proposal (3):**

- `data/rights-determination-matrix-2026-11-18.json`
- `docs/research/holds/RIGHTS_DETERMINATION_MATRIX_2026-11-18.md`
- `scripts/render_rights_matrix.py`

**Disposition HCR-38: ADMIT только после ремонта.** Data сохраняет роль `PROPOSAL_NOT_AUTHORITY` и исходные даты. Противоречивая граница «только api.github.com» исправлена: зафиксированные archive.org metadata названы датированными наблюдениями, а не текущим сетевым ответом. Source script не принят verbatim: dependency на отклонённый `render_hold_inventory.py` удалена; новый checker напрямую выводит exact 22-ID set из current corpus JSON, сверяет source path / `recordedRightsState` / `recordedHolds`, запрещает поля с правовым или публикационным эффектом и защищён негативными тестами. Markdown пересобран из repaired data. Ни один corpus record, `rightsState`, `RIGHTS_HOLD`, `PUBLICATION_HOLD` или `PROMOTE=0` не изменён.

**HOLD inventory / triage / orchestration (9):**

- `docs/research/holds/HOLD_INVENTORY.json`
- `docs/research/holds/HOLD_INVENTORY.md`
- `docs/research/holds/README.md`
- `docs/research/holds/UNDER_ACQUIRED_WITHOUT_HOLD_TRIAGE_2026-11-18.md`
- `scripts/audit_hold_coverage_gaps.py`
- `scripts/audit_prose_holds.py`
- `scripts/check_hold_doc_numbers.py`
- `scripts/render_hold_inventory.py`
- `scripts/run_research_gates.py`

**Оставшиеся одиночные пакеты (по одному):**

- RBA: `RUSSIAN_BAPTISTS_ARCHIVE/DRIVE_CUSTODY_VS_LEDGER_2026-11-18.md`
- SUNO: `SUNO_HYMNS/data/dbnl-slug-map-1676.json`
- Pusey: `ИСКУПЛЕНИЕ/evidence/PUSEY_II_294_296_OCR_LOCATOR_2026-11-18.md`

## 3. Все 18 изменённых путей: владелец и disposition

| Путь | Семантическая дельта #621 | Текущий владелец / способ сведения | Решение |
|---|---|---|---|
| `00_RUSSIAN_BAPTISTS_ARCHIVE.md` | ссылка на новую custody note | RBA owner; только после принятия самого evidence-пакета | HOLD |
| `1_PETER_BOT/data/source-ledger-v1.json` | четыре замены в датированном ledger | 1_PETER_BOT owner; по record ID, не whole file | HOLD |
| `README.md` | ссылки/числа нового HOLD-кластера | root owner; производные числа уже stale | HOLD |
| `RUSSIAN_BAPTISTS_ARCHIVE/DRIVE_SNAPSHOT_MANIFEST_2026-07-31.md` | custody/readback дополнение | RBA custody owner | HOLD |
| `RUSSIAN_BAPTISTS_ARCHIVE/NEXT_ACTIONS.md` | новые действия по custody | RBA owner | HOLD |
| `RUSSIAN_BAPTISTS_ARCHIVE/README.md` | ссылка на новый документ | RBA owner | HOLD |
| `SUNO_HYMNS/RESEARCH/CLAIM_LEDGER.md` | секция `CLM-DBNL-SLUG-TRAP` | #585; merge секции по claim ID | HOLD |
| `SUNO_HYMNS/RESEARCH/OPEN_HOLDS.md` | только новый generated snapshot/date | #585; не переносить, пересобрать renderer после решения | HOLD |
| `SUNO_HYMNS/RESEARCH/SOURCE_REGISTER.md` | секция `SRC-L-1676` | #585; зеркало сводить после JSON record | HOLD |
| `SUNO_HYMNS/data/source-registry-v1.json` | `sources[id=SRC-L-1676].limits` | #585; добавить только один limits-item после source review | HOLD |
| `SUNO_HYMNS/scripts/render_hold_ledger.py` | изменение renderer | SUNO owner; отдельный code review, не часть data merge | HOLD |
| `scripts/run_atonement_mutation_battery.py` | новые mutation cases | atonement gate owner; актуальная main-версия новее | HOLD |
| `scripts/validate_atonement_corpus_integrity.py` | новые custody/corpus проверки | atonement gate owner; нужен scoped перенос с тестами | HOLD |
| `ИСКУПЛЕНИЕ/data/atonement-corpus-v1.json` | производные totals для нового NT-раздела | main/#584; значения не переносить, переснять генератором | HOLD |
| `ИСКУПЛЕНИЕ/data/atonement-library-index.json` | Drive mirror/index measurements | atonement owner; файл пересобирается round-close tooling | HOLD |
| `ИСКУПЛЕНИЕ/evidence/AGENT7_DRIVE_LIBRARY_RIGHTS_LOCATORS_AND_ACQUISITION_AUDIT_2026-11-16.md` | новая custody-проза | atonement custody owner | HOLD |
| `ИСКУПЛЕНИЕ/nt/15_JOHN_11_52_SCATTERED_CHILDREN_EXEGESIS_2026-10-23.md` | новый §11 про Pusey/archive.org | atonement source owner; зависит от исправления Pusey review | HOLD |
| `ИСКУПЛЕНИЕ/nt/data/nt-corpus-v1.json` | производный `claimRegister20261026`, новая строка `11@…` | main/#584; переснять после принятия первичной прозы | HOLD |

## 4. Разрешение двух пересечений #584 × #621 по полям

### 4.1. `ИСКУПЛЕНИЕ/data/atonement-corpus-v1.json`

#621 меняет только производный блок `integrityGate.scopeOfMeasurementRules.claimsPerRegistry`: счёт NT, общие totals, классы и timestamp. Это следствие нового §11 в NT-прозе, не самостоятельное evidence. Текущая ветка одновременно имеет более поздние изменения других ланов, поэтому ни `ours`, ни `theirs` целиком не является разрешением.

**Правило сведения:** сначала принять или отклонить исправленную первичную NT-прозу; затем выполнить `python3 -B scripts/atonement_reshoot_state.py --write` на combined tree и проверить `--check`. Ручные числа из #621 не переносить.

### 4.2. `ИСКУПЛЕНИЕ/nt/data/nt-corpus-v1.json`

#621 добавляет в `claimRegister20261026` производную строку `11@15_JOHN_11_52_SCATTERED_CHILDREN_EXEGESIS_2026-10-23`, три новых токена и пересчитанные totals. В source review остаются замечания к связанному Pusey-пакету, поэтому generated row нельзя принять раньше текста.

**Правило сведения:** после source-owner review переснять `claimRegister20261026`; не копировать объект и counters вручную. Scratch-проверка этого способа: два конфликтных JSON оставлены из актуального #584, затем `atonement_reshoot_state.py --write`, `--check` и `scripts/test_atonement_sync.py` — 230 тестов OK.

## 5. Разрешение пяти пересечений #585 × #621

| Путь | Ключ сведения | Решение |
|---|---|---|
| `SUNO_HYMNS/data/source-registry-v1.json` | `sources[id=SRC-L-1676].limits` | #585 сохраняется целиком; отдельно рассмотреть добавление одного limits-item #621 |
| `SUNO_HYMNS/RESEARCH/SOURCE_REGISTER.md` | секция `SRC-L-1676` | обновлять после JSON; не выбирать whole-file #621 |
| `SUNO_HYMNS/RESEARCH/CLAIM_LEDGER.md` | `CLM-DBNL-SLUG-TRAP` | перенести только список Source IDs и две оговорки после проверки DBNL map |
| `SUNO_HYMNS/RESEARCH/OPEN_HOLDS.md` | generated output | не переносить; пересобрать из принятого #585 registry |
| `ИСКУПЛЕНИЕ/data/atonement-corpus-v1.json` | `claimsPerRegistry` | не переносить из обеих веток; переснять после окончательного текстового дерева |

#585 содержит больше поздних source/claim records, поэтому wholesale-версия #621 потеряла бы редакционную работу. В обратную сторону wholesale-версия #585 потеряла бы узкую DBNL находку. Единственная безопасная операция — field/section merge после проверки `dbnl-slug-map-1676.json` владельцем #585.

## 6. Scratch-протокол и воспроизводимость

```bash
# source refs
git fetch origin refs/pull/621/head:refs/remotes/origin/pr-621
git fetch origin refs/pull/585/head:refs/remotes/origin/pr-585

# added-only combined tree
git worktree add --detach /tmp/pr621-combined 8d2bc9709531743be905aaabbb70b3ead54dc683
cd /tmp/pr621-combined
base=$(git merge-base HEAD refs/remotes/origin/pr-621)
git diff --name-only --diff-filter=A -z "$base" refs/remotes/origin/pr-621 \
  | xargs -0 git checkout refs/remotes/origin/pr-621 --
python3 -B scripts/run_research_gates.py --verbose

# full scratch merge: не коммитить и не переносить как merge
git worktree add --detach /tmp/pr621-full-combined 8d2bc9709531743be905aaabbb70b3ead54dc683
git -C /tmp/pr621-full-combined merge --no-commit --no-ff refs/remotes/origin/pr-621
```

Фактический full scratch merge остановился ровно на двух JSON из §4. После разрешения их через актуальное дерево и пересъём:

```bash
python3 -B scripts/atonement_reshoot_state.py --write
python3 -B scripts/atonement_reshoot_state.py --check
python3 -B scripts/test_atonement_sync.py -q
# Ran 230 tests ... OK
```

Оставшиеся три красных research gate — не конфликты Git и не основание ослаблять тесты. Они доказывают, что HOLD inventory, numbers и mirror-pairs нельзя переносить как законченный слой.

## 7. Что остаётся непроверенным

- Текущие байты private/expiring Actions artifacts не скачивались и не выдаются за сохранённые.
- Drive snapshot #621 не перечитывался как сегодняшний ответ Drive; наличие ID не равно destination readback.
- Pusey II page images не открывались визуально; OCR и page-number index не закрывают C-25.
- DBNL slug map не принят редакционным владельцем #585.
- HCR-32, HCR-33 и HCR-34 уже выполняют три выборочных переноса; HCR-39 допускает только independently generated view принятой HCR-33 receipt и отклоняет mixed gap-note. HCR-32/HCR-33/HCR-39 не являются решением о правах, независимой custody, научной приёмке или публикации; HCR-34 закрывает только дефект tooling-документа.


## 8. Повторный ограниченный readback 2026-12-05 (W29)

Срез §7 от 18 ноября сохраняется как исторический. Для одного пакета из §2.2 выполнена новая сверка напрямую через Drive API в режиме чтения: исходный донор `#621 @ 1dd9dbcddd15696c02bad412584f4402953c4677`, `data/corpus-custody-receipts-2026-11-18.json` (Git blob `40f0f7dc9550293d97a8ffc32aa48dd355d74a8f`), база проверки `main @ 2e036dc44f1b4e2190a2ca112aac0592709ca6a4`. Сверены идентификаторы объектов, серверные размеры и доступные SHA-256, а не только названия папок.

| Корпус | Проверка | Байт | Итог |
|---|---|---:|---|
| COMMONS STRICT 40 | 9 ZIP, размер и серверный SHA-256 каждого против donor receipt | 610192501 | 9/9 размер, 9/9 SHA-256 |
| APPROVED CORE POET PORTRAITS 45 | 3 ZIP, размер, SHA-256 и parent | 15606930 | 3/3 |
| APPROVED EPHEMERA 63 | 4 ZIP оригиналов + 1 ZIP review/candidates, размер, SHA-256 и parent | 133208395 | 5/5 |
| SECOND EDITORIAL 40 | 4 папки, по 10 PDF, без продолжения страницы списка и посторонних объектов; сумма серверных размеров по каждой папке | 1250680919 | 4/4 суммы, 40/40 объектов; индивидуальные SHA-256 не сверены в этом проходе |

Всего 17 ZIP, 759007826 байт, все серверные размеры и суммы совпали с датированным донором. Четыре суммы для SECOND EDITORIAL 40: 351290078, 200155682, 360460618, 338774541 байт; итог совпал с прежним снимком. Сумма размеров не доказывает тождество каждого PDF. Суммы архивных контейнеров не доказывают содержимое вложений. Разница 9058 байт между суммой COMMONS ZIP и заявленными размерами PDF не устанавливает причину сама по себе; объяснение её ZIP-overhead в доноре остаётся гипотезой до распаковки и сравнения манифеста. В EPHEMERA пятый ZIP является review/candidates, не 63-м оригиналом и не дополнительным доказанным оригиналом.

**Disposition:** свежая проверка метаданных подтверждает сохранность названных контейнеров относительно донорской квитанции и наличие 40 PDF с совпавшими суммами размеров по папкам. Не выполнялись скачивание, распаковка, независимый пересчёт SHA-256 самих байтов, сверка исходного манифеста с содержимым, проверка всех остальных объектов и прав или обновление Drive. Это ограниченное corroboration, не новая durable receipt по `data/artifact-custody-policy-v2.json`; прежние архивные, доказательные, лицензионные и публикационные ограничения остаются действующими. Пакет из восьми путей §2.2 целиком не импортируется; сведения о зеркалах и иных объектах требуют отдельной сверки. Новая параллельная система учёта не вводится.


## 9. Пофайловая сверка SECOND EDITORIAL 40 (2026-12-05, W30)

Ограничение §8 для SECOND EDITORIAL 40 уточнено новым проходом, прежний результат сохранён как исторический. Получен оригинальный контрольный ZIP `SECOND EDITORIAL 40 — MANIFEST RIGHTS SHA256.zip` (Drive ID `1bHbwp7AoS2F645_BZhNVNTjWfKYoHm4g`), 25419 байт. Его локально вычисленный SHA-256 совпал с серверной суммой и донорской квитанцией:

```text
ZIP                 f363ec567be8a40cd5828d251e288572270c4368f5940602c0b29548b4a7e547
manifest.json       965d428aef258f997868b63ea73717818cbf0c790d10f9980dbc6ca182550bf4
SHA256SUMS.txt      41ff8d437b41247f7d47c800971ef77d39578f15eff35b0b1ba9c4e4661d7484
```

ZIP прочитан без извлечения файлов на диск; CRC-проверка всех пяти членов прошла. Внутренний manifest датирован `2026-07-30T01:57:26Z`. Сопоставлены три множества ключей: `archive_number` записей DOWNLOADED, числовой префикс имён в SHA256SUMS и числовой префикс файлов Drive. Все три множества строго равны номерам 01–40. У каждого объекта отдельно запрошены серверные размер и SHA-256, проверено нахождение в соответствующей папке; некоторые названия на Drive сокращены, поэтому равенство полных имён оригинала не заявлено. Python-проверка сопоставила размеры и полные хеши по номеру, причём оба исходных манифеста согласованы.

| Шард | Размеры | SHA-256 (оба манифеста) | Родительская папка |
|---|---:|---:|---:|
| 01–10 | 10/10 | 10/10 | 10/10 |
| 11–20 | 10/10 | 10/10 | 10/10 |
| 21–30 | 10/10 | 10/10 | 10/10 |
| 31–40 | 10/10 | 10/10 | 10/10 |
| Всего | 40/40 | 40/40 | 40/40 |

Итого 1250680919 байт, ноль расхождений. Для воспроизведения: прочитать тот же ZIP, проверить три указанные суммы, перечислить четыре папки из донорской квитанции, получить metadata каждого PDF и сравнить пары (downloaded_bytes, sha256) из manifest.json с ответом Drive и SHA256SUMS.txt. Контрольные PDF-байты не скачивались и локально не хешировались. Это подтверждает серверное соответствие исходному контрольному манифесту для всех сорока объектов; не подтверждает текущую лицензию, научную пригодность каждого PDF, полноту остальных коллекций или соответствие всем полям обязательной durable receipt (в частности, отдельно не установлен sourceWorkflowRun). Восьмифайловый донорский пакет не импортируется, никакие HOLD или публикационные права не меняются.

### Уточнение происхождения SECOND EDITORIAL 40 (W31, 2026-12-05)

Исторический [PR #51](https://github.com/FedorMilovanov/Research/pull/51#issuecomment-5144644666) и заменивший его [PR #55](https://github.com/FedorMilovanov/Research/pull/55) независимо от текущей карты прямо называют первоначальный успешный 40-PDF gate run `30507012578`; код принят коммитом `5078e642fe71526a24b744d59ddcc95f2ab734c2`. Прямое чтение [run](https://github.com/FedorMilovanov/Research/actions/runs/30507012578) через jobs API подтвердило job `90758866510` (`Collect and verify second balanced 40-PDF corpus`, `success`). API artifacts вернул пустой список; запрос исходных job logs вернул HTTP 410. Workflow задаёт retention-days: 7 для пяти архивных частей (четыре PDF-шарда и manifest package).

Таким образом, идентифицирован исходный успешный запуск реализации, но не установлено байтовое соответствие его недоступного артефакта конкретному Drive ZIP из §9: нельзя заполнить `sourceWorkflowRun` формальной durable receipt одним лишь совпадением названия или успешным CI. Результат §9 о 40/40 серверных суммах сохраняется; архивный, научный, лицензионный и публикационный статусы не повышаются. Оригинальный artifact digest либо историческая проверяемая квитанция переноса остаются необходимыми для этого отдельного provenance claim. Никаких повторных скачиваний PDF, новых архивов или реестров в W31.

## 10. COMMONS STRICT 40 — полный байтовый readback (W32, 2026-12-05)

Ограничение §8 для COMMONS STRICT закрыто в отношении идентичности содержимого девяти ZIP исходному контрольному манифесту. Получен оригинальный контрольный ZIP (Drive ID `1qdpO--2fZim1Ui4suCm0hoxppCEhl0kM`, 27136 B); локальный SHA-256 совпал с текущим серверным `92b0e34ac37d7abe72c91dde3708f79936ffacbd86abef08bac288b84877fd36`, CRC всех пяти членов прошёл. Внутренний manifest от `2026-07-29T23:51:03Z`, SHA-256 `bb2a0dc4c4f07a14e45d3d3b3d0497d6b4c5d1054c72d5775cabab0f51bd0985`; `SHA256SUMS.txt` — `96eeac0df94310a29fc30091adc3ab01980576331783958347959f534659ff70`. Ровно 40 DOWNLOADED из 41 записи; все 40 имён и хешей согласуются между манифестами, 40 уникальных SHA-256; 12434 страниц **по манифесту**, 610183443 B.

Все девять исходных ZIP из донорской квитанции получены напрямую с Drive в изолированную облачную среду. SHA-256 самих скачанных контейнеров вычислен локально и совпал с текущими серверными суммами и §8/донором для 9/9. Каждый член прочитан потоково через Python `zipfile.open` до EOF (с CRC), SHA-256 вычислен по фактическому несжатому содержимому; проверены точное имя, размер, отсутствие повторных archive_number и равенство множества номеров 01–40. Ни один PDF не извлекался отдельным файлом на диск.

| ZIP (диапазон/часть) | Номера PDF | PDF байт | ZIP байт | ZIP overhead |
|---|---|---:|---:|---:|
| 01–10 A | 01–03 | 93418717 | 93419267 | 550 |
| 01–10 B | 04–10 | 35558890 | 35560492 | 1602 |
| 11–20 A | 11–16 | 90798281 | 90799683 | 1402 |
| 11–20 B | 17–20 | 22298042 | 22299138 | 1096 |
| 21–30 A | 21–26 | 89989646 | 89990950 | 1304 |
| 21–30 B | 27–30 | 62751421 | 62752353 | 932 |
| 31–40 A | 31–34 | 84276169 | 84277081 | 912 |
| 31–40 B | 35–37 | 87105564 | 87106112 | 548 |
| 31–40 C | 38–40 | 43986713 | 43987425 | 712 |
| Всего | 40/40 | 610183443 | 610192501 | 9058 |

**Доказанное объяснение разницы 9058 B:** у всех 40 членов `compress_type=ZIP_STORED (0)` и `compress_size=file_size`; сумма `ZIP size − sum(member.compress_size)` равна 9058. Компрессионная дельта нулевая. Поэтому прежняя гипотеза §8 о структурных накладных расходах подтверждена измерением, а не только сравнением общих объёмов.

**Disposition:** 40/40 фактических PDF SHA-256 и размеров против исходного манифеста; 9/9 полных локальных SHA-256 контейнеров. Текст и изображения PDF научно не читались, число страниц и исторические 39 PD + 1 CC BY-SA 4.0 не переоценивались. Формальная новая durable receipt не объявляется: исходный workflow/artifact binding для COMMONS отдельно не установлен. Не изменены Drive, corpus SSOT, rights/publication/HOLD, исходный донор; не вводятся новые реестры. Проверка не распространяется на портреты, эфемериды или прочие объекты.

## 11. PORTRAITS 45 и EPHEMERA 63 — физический readback (W33, 2026-12-05)

Сверены текущие размеры и серверные SHA-256 восьми ZIP из донорской квитанции, затем все восемь скачаны в облачную среду и локальные SHA-256 совпали 8/8. Два оригинальных контрольных ZIP также скачаны; локальные SHA-256 совпали с текущими серверными, CRC всех четырёх членов каждого прошёл. В каждом контрольном ZIP `manifest.json` и `SHA256SUMS.txt` согласованы по полным именам и хешам; число уникальных имён и SHA-256 — 45 и 63 соответственно.

| Контроль | PORTRAITS | EPHEMERA |
|---|---|---|
| ZIP SHA-256 | `23c0b4badc58d168ad12a8aa9c99ef50da4dfbee3db2399f52284abb1776d375` | `1adbb3669becc7145e282298d70073e491149a4b0e3a47a716aa1309c07d6aea` |
| manifest.json SHA-256 | `902a9d562faeaaf765e9b0876595cf10f7c475d2a9f829d6139c239fcda8b9c4` | `7112b6e08fd3df2ddd5b2174d2d2ee709e887591de25bdba97c7beb26b67ba96` |
| SHA256SUMS.txt SHA-256 | `5de29320349228da64deef7cbe6567c6d739559249ca2a05cad4cbb55372eba2` | `6be3ede28a28bf15da43be03f82e0fbcc0ee97ebb30687c0676cc294d84f73b3` |
| Дата manifest UTC | 2026-07-30T02:06:04Z | 2026-07-30T01:37:46Z |

Python `zipfile` прочитал все члены с CRC. Для портретов три внешних ZIP содержат девять вложенных ZIP по пяти изображениям; при сопоставлении снят только фактически подтверждённый префикс `approved-core-poet-portraits-45/`, с проверкой соответствия внутреннего имени ZIP папке поэта. Для эфемерид имена совпадают напрямую. Проверены точное множество путей, отсутствие повторов, фактические несжатые размеры и SHA-256 каждого изображения. Pillow `Image.open`, `size` и `verify()` — 108/108, размерности совпадают с манифестами; это не визуальная идентификация сюжета или полный декод всех кадров.

| Группа | Оригиналы SHA-256/размер | Оригинальные байты | Внешний ZIP байт |
|---|---:|---:|---:|
| PORTRAITS 01 | 15/15 | 5829029 | 5693954 |
| PORTRAITS 02 | 15/15 | 4339378 | 4297804 |
| PORTRAITS 03 | 15/15 | 5711139 | 5615172 |
| PORTRAITS total | 45/45 | 15879546 | 15606930 |
| EPHEMERA 01–16 | 16/16 | 3938211 | 3942853 |
| EPHEMERA 17–32 | 16/16 | 30329546 | 30333112 |
| EPHEMERA 33–48 | 16/16 | 60671113 | 60674985 |
| EPHEMERA 49–63 | 15/15 | 11567291 | 11570623 |
| EPHEMERA originals total | 63/63 | 106506161 | 106521573 |

EPHEMERA оригиналы не сжаты: сумма compressed_size равна исходным байтам; накладные расходы четырёх ZIP составляют 15412 B. PORTRAITS сумма compressed_size девяти внутренних архивов по членам составляет 15591642 B (не размер внешних ZIP); разница с исходными байтами обусловлена сжатием плюс структура двух уровней архивирования. Это объясняет различия исходных файлов и текущих контейнеров, но не устанавливает причину различий с агрегатами старых Actions runs.

Отдельный пятый EPHEMERA ZIP (review/candidates, 26686822 B) локально совпал с донорским SHA-256, CRC 104/104 членов: 96 thumbnails, пять contact sheets, три служебных файла; JSON содержит 983 candidate records. Ни один из них не засчитан дополнительным одобренным оригиналом. Форматы Pillow: portraits 44 JPEG + 1 PNG; ephemera 58 JPEG + 4 PNG + 1 MPO. Исторические лицензии, авторство, визуальная идентичность, право публикации и sourceWorkflowRun binding не переоценены. Нет новой формальной durable receipt; нет изменения Drive, corpus SSOT, HOLD или publication state. Новых файлов в репозитории нет.
