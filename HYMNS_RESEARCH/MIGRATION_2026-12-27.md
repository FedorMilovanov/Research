# Запись о разделении, 2026-12-27: `SUNO_HYMNS` → `HYMNS_RESEARCH`

**Решение владельца:** исследование гимнов выделяется в отдельный департамент. Причина
сформулирована владельцем дословно: «Это же отдел для СУНО, а не для ИССЛЕДОВАНИЯ ГИМНОВ».

**Что сделано в один проход.** Перенос — только перемещение и правка путей; ни один текст
исследования не переписан по существу. Поэтому откат — один revert коммита миграции.

## 1. Перенесено (`git mv`, история файлов сохранена)

| Было | Стало | Объём |
|---|---|---|
| `SUNO_HYMNS/RESEARCH/` | `HYMNS_RESEARCH/RESEARCH/` | 74 файла (73 `.md`) на момент переезда; после переноса #703 там 76 `.md` (§5a) |
| `SUNO_HYMNS/data/` | `HYMNS_RESEARCH/data/` | 5 реестров (`source`, `claim`, `author`, `track`, `songbook`) |
| `SUNO_HYMNS/scripts/validate_project_registry.py` | `HYMNS_RESEARCH/scripts/…` | гейт реестров |
| `SUNO_HYMNS/scripts/audit_registry_consistency.py` | `HYMNS_RESEARCH/scripts/…` | аудит связей JSON ↔ Markdown |
| `SUNO_HYMNS/scripts/render_hold_ledger.py` | `HYMNS_RESEARCH/scripts/…` | пересборка `OPEN_HOLDS.md` |

Остались в `SUNO_HYMNS` по смыслу: `SUNO/` (производственные пакеты, копия, стили, ассеты),
`SING/` (богословие пения и текстовые листы), `scripts/` с копийными проверками
(`check_title_separator`, `check_youtube_markup`, `check_copy_lengths`, `check_ru_lyric`,
`check_revision_consistency`, `sync_copy_counts`, `render_telegram_html`,
`render_cover_typography`).

## 2. Удалено одно, с доказательством

`SUNO_HYMNS/SOURCE_REGISTER.md` (24 строки) — осиротевший фрагмент вида «Added 2026-10-26 —
transmission pass». **Все 16** упомянутых в нём `SRC-` идентификаторов уже присутствуют и в
каноническом `RESEARCH/SOURCE_REGISTER.md`, и в `data/source-registry-v1.json` (проверено
поштучно). То есть удалён дубль, а не запись. Если владелец считает иначе — файл
восстанавливается из истории Git одной командой.

## 3. Переписаны пути (29 файлов правлено на месте, 83 переехали)

- **Скрипты.** `validate_project_registry.py` получил `RESEARCH_ROOT` и резолвер `resolve()`:
  документы с префиксом `data/` и `RESEARCH/` читаются из `HYMNS_RESEARCH`, производственные
  (`SUNO/…`) — из `SUNO_HYMNS`. Так гейт продолжает сверять промпт трека с производственным
  пакетом, не переезжая сам. `audit_registry_consistency.py` — `DATA`/`RESEARCH` переведены на
  новый корень, область сканирования расширена на `HYMNS_RESEARCH/**/*.md` (было 136
  документов, стало 209 на момент переезда, сегодня 220 — §5b). `check_revision_consistency.py` читает `track-catalog` из нового
  места.
- **CI.** `.github/workflows/suno-hymns-registry.yml` — добавлен триггер `HYMNS_RESEARCH/**`,
  шаги указывают на новые пути. **Имя файла и имя job не изменены намеренно:** имя job —
  это контекст required-check на `main`.
- **Документы.** `SUNO_HYMNS/README.md` (карта каталога переписана: исследование вынесено,
  остался производственный указатель), `AGENT_PROMPT.md`, `HANDOFF_FOR_NEXT_AGENT.md`,
  `SING/*`, `SUNO/*`, `projects/WORKS_LEDGER.md`, `projects/lord-god-strength/RULES.md`,
  `TEEN_DOUBLE_LIFE/*`, `ИСКУПЛЕНИЕ/*`. Относительные ссылки из перенесённых файлов на
  производственные (`../SUNO/…`) переведены в `../../SUNO_HYMNS/SUNO/…`.

## 4. Намеренно НЕ переписано: датированные снимки

Эти файлы описывают состояние **до** переезда; правка в них была бы подделкой записи:

- `data/repository-holds-inventory-v1.json` (`snapshotDate` 2026-11-18), `rights-determination-matrix-2026-11-18.json`,
  `state-stamps-2026-11-18.json`, `internal-digests-verified-2026-11-18.json`,
  `document-twins-2026-11-18.json`, `drive-ledger-*.json`, `pinned-github-locators-verified-2026-11-18.json`,
  `register-claims-audit-2026-11-18.json`, `official-core-datasets-reproducibility-2026-11-18.json`,
  `relative-links-audit-2026-11-18.json`, `source-url-replacements-2026-08-02.json`;
- `docs/research/PR621_SELECTIVE_INTEGRATION_CROSSWALK_2026-11-18.md`,
  `SOURCE_LIBRARY/SOURCE_URL_RESOLUTION_BATCH_2026-11-15.md`;
- `GLOBAL_AUDIT_AND_HYMNS_DEPARTMENT_PLAN_2026-10-28.md` — план, по которому отдел и создаётся;
  его нумерация карточек уже разошлась с файлами, и переписывать план задним числом нельзя.
- `ИСКУПЛЕНИЕ/18_SERIES_AUDIT_AND_ARCS_2026-10-26.md` (срез 26.10) и исторические поля
  `ИСКУПЛЕНИЕ/data/atonement-corpus-v1.json` (`чтоСталоУСоседей`, круг 88) — см. §5c: первый заход
  переезда их всё-таки тронул, и это было ошибкой, а не решением.

## 5. Проверки после переезда

```
HYMNS_RESEARCH registry validation passed: 175 sources, 6 authors, 8 tracks, 218 claims, 9 songbooks.
audit_registry_consistency: 0 расхождений, документов проверено 209
check_title_separator, check_copy_lengths, check_youtube_markup, check_revision_consistency, sync_copy_counts --check — OK
```

(Счёт в этом блоке — состояние на момент переезда; актуальные числа см. ниже и в самом валидаторе.)

## 5a. Перенос работы соседнего агента (PR #703, 2026-12-27)

Пока ветка с переездом не была влита, в `main` успел войти PR #703 (OTM-001/OTM-002) — он писал
в старые пути. При ребейзе его работа перенесена целиком, ничего не отброшено:

- `SUNO_HYMNS/RESEARCH/OTM-001_CHRISTMAS_PSALMS.md` → `HYMNS_RESEARCH/RESEARCH/OTM-001_CHRISTMAS_PSALMS.md`;
- `SUNO_HYMNS/RESEARCH/OTM-002_TEMPLE_SINGING_LEVITES.md` → `HYMNS_RESEARCH/RESEARCH/OTM-002_TEMPLE_SINGING_LEVITES.md`;
- 19 источников `SRC-OTM-*` и 6 тезисов `CLM-OTM-*` слиты в реестры объединением по `id`
  (не перезаписью файла): реестр источников 187 → 204, тезисов 224 → 230;
- блоки `## OTM-001` и `## OTM-002` в `SOURCE_REGISTER.md` и `CLAIM_LEDGER.md` добавлены в зеркала;
- `OPEN_HOLDS.md` пересобран генератором, а не правлен руками.

Правило на будущее: если ветка соседа писала в `SUNO_HYMNS/RESEARCH` до переезда — содержимое
переносится в `HYMNS_RESEARCH/RESEARCH` **и** сливается в реестры по `id`, а не копированием файла.

**Обновление 2026-12-28, после слияния #705 (CRIT-004); уточнено 2026-12-27 после слияния #727.** Числа ниже — срез на 27 декабря, они
оставлены как история переезда. Действующее состояние после объединения #702, #705 и #727: **313 источников /
372 тезиса**, 5 псевдонимов источников (**308** различных свидетелей), `asOf` 2026-12-28 во всех `data/*.json`, `OPEN_HOLDS`
ARCHIVE=62/83 LOCATOR=78/64 EVIDENCE=27/49 RIGHTS=246/86 (числа держателей
растут с каждым новым тезисом — сверять по `render_hold_ledger.py`, а не по этому абзацу). Появился новый файл
`data/source-aliases-v1.json` — «одна страница — один свидетель»; он проверяется `validate` и
считается в `audit`. Порядок сборки полос — `RESEARCH/MERGE_ORDER_HYMNS_DEPARTMENT.md`; `handoff/main-integration/` — дополнение к нему.

## 5b. Состояние после слияния

```
HYMNS_RESEARCH registry validation passed: 204 sources, 7 authors, 9 tracks, 230 claims, 9 songbooks.
audit_registry_consistency: 0 расхождений, документов проверено 220
hold ledger: ARCHIVE=31/38 LOCATOR=51/27 EVIDENCE=7/17 RIGHTS=187/48
check_title_separator, check_copy_lengths, check_youtube_markup, check_revision_consistency, sync_copy_counts --check, validate_research_root_authority — OK
```

## 6. Что теперь нельзя

- Держать второй экземпляр реестров или `OPEN_HOLDS.md` в `SUNO_HYMNS`.
- Класть досье, источник или тезис в производственный отдел: появился `DOSSIER_*` в
  `SUNO_HYMNS/` — значит файл лежит не в том отделе.

## 5c. Граница переезда: датированная запись против живой ссылки

Первый заход переписал пути не только в живых файлах, но и в двух датированных записях
`ИСКУПЛЕНИЕ/` — в аудите `18_SERIES_AUDIT_AND_ARCS_2026-10-26.md` (ячейка 3.11 и пересказ «чужой рост»)
и в полях корпуса `data/atonement-corpus-v1.json` (`чтоСталоУСоседи` круга 88). Формально это те же
`SUNO_HYMNS/RESEARCH/…`, что и везде, но по смыслу — цитата о том, какой путь был **тогда**. Переписав
цитату, переезд подделал бы измерение: число 33 / 49 в этой ячейке снято над старым путём.

Цена измерена, а не предположена. С переписанным корпусом `scripts/atonement_round_close.py --selfcheck`
(шаг CI «Close-round order is inert and refuses the appending writers») даёт
`САМОПРОВЕРКА КРУГА: РАСХОЖДЕНИЕ — пересъёмщик --check`: `atonement_reshoot_state.py --check` сверяет
корпус с деревом по правилам 20/28, и подменённое историческое поле разводит их. После отката обоих
файлов самопроверка круга зелёная целиком, включая отказ писателям без подтверждения круга (код 2).

Правило, которое отсюда следует и которое шире этого репозитория: **переезд правит указатели, а не
показания.** Файл, имя которого содержит дату или номер круга, — показание. Если хочется, чтобы старый
путь в нём «не висел», это делается оговоркой рядом (как в §4), а не заменой строки.

## 5d. Пересчёт чисел этой записи (2026-12-28, самопроверка)

Числа выше сперва были написаны по ходу работы, а не сняты с готового дерева. Пересчёт по
`git diff -M --name-status origin/main HEAD` на коммите `7ce90c89` даёт другую раскладку, и запись
приведена к измеренной:

| Что | Снято с дерева | Было в записи |
|---|---|---|
| перенесено с распознаванием переименования (`R`) | 81 | «74 файла» в `RESEARCH` + 8 реестров и скриптов отдельной строкой |
| переехало, но как «удалить + добавить» (содержимое изменилось) | 2 (`author-registry-v1.json`, `songbook-registry-v1.json`) | не было сказано |
| переехало всего | **83**, из них 64 байт-в-байт (`R100`), у 17 правились ссылки | не было сказано |
| добавлено новых файлов | 6: `README.md` отдела, `DEPARTMENT_CHARTER.md`, эта запись, два досье PHOS-009, `SUNO_HYMNS/SUNO/PHOS-009_PRODUCTION_PACKAGE.md` | не было сказано |
| правилось на месте (`M`) | 29, из них 28 теперь указывают на новый отдел | «38 файлов» |
| удалено | 1 — дубль `SOURCE_REGISTER.md` (§2) | «удалено одно» ✔ |
| файлов в `HYMNS_RESEARCH/RESEARCH` | 77 (76 `.md`) | «74 (73 `.md`)» — верно на момент переезда, устарело после #703 |

Отсюда правило для этой записи и для соседей: **число в записи живёт до первого чужого мержа.**
Строка «38 файлов» была оценкой объёма, а не съёмом — и через сутки разошлась с деревом на девять
файлов. Съём на момент переезда помечен «на момент переезда», текущие числа — в §5b, и обе версии
названы, а не подменены одна другой.

## 5e. Проверка ссылок после переезда (2026-12-28)

Переезд каталога ломает ссылки молча, поэтому проверено обходом, а не на глаз:

- **Markdown-ссылки** в `HYMNS_RESEARCH/**/*.md`: 21 штука, разрешаются все (`файл + относительный путь`
  от своего каталога), висящих 0.
- **Ссылки на производство в теле документов**: 18 упоминаний `../SUNO/…` остались в десяти файлах
  (`ANCIENT_HYMNS_CATALOG`, `DUTCH_HYMNS_CATALOG`, `DUTCH_HYMN_BACKLOG`,
  `CANDIDATE_DUTCH-CAND-021…`, `DOSSIER_DUTCH-002_TEXT_HISTORY`, `DOSSIER_PHOS-001_TRANSLATION_DECISIONS`,
  `DOSSIER_PHOS-003_TRANSLATION_LITERAL_DRAFT`, `DUTCH-005_SOURCE_RUN_50PLUS`, `LESSONS_AND_GUARDS`,
  `REVIEW_LOG_2026-10-25`). У части из них **цель** ссылки уже была правильной
  (`](../../SUNO_HYMNS/SUNO/…)`), а **подпись** показывала старый путь; у остальных это был путь в
  обратных кавычках, который после переезда не разрешается. Все 18 переписаны в
  `../../SUNO_HYMNS/SUNO/…`.
- **Почему журнал 2026-10-25 правится, а корпус круга 88 — нет.** Журнал держит **указатель** на место,
  где лежит файл сейчас; корпус держит **показание** — счёт, снятый над старым путём (§5c). Правим
  указатели, показания не трогаем. Это же правило уже применено к `../../SUNO_HYMNS/…` внутри журнала
  прошлым коммитом переезда, так что запись остаётся внутренне согласованной.
