# DEPARTMENTS — карта верхнего уровня main

> Сгенерировано `scripts/validate_department_layout.py --write` из
> `data/research-departments-registry-v1.json` (срез 2026-12-28). Руками не править:
> `--check` сверяет этот файл с реестром и падает на расхождении.

Правило одно: **каталог верхнего уровня без записи в реестре — ошибка**, а не «ещё один отдел».
Корневые файлы (акты власти, README, AGENTS) живут по своему реестру —
`data/research-authority-registry-v1.json`.

Каталогов объявлено: **36**. Видов: `department` — 22, `production` — 1, `infrastructure` — 8, `intake` — 2, `archive` — 1, `authority` — 1, `presentation` — 1.

## Отделы и слои

| Каталог | Вид | Состояние | Назначение | Источник назначения |
|---|---|---|---|---|
| `1_PETER_BOT` | department | active | Корпус исследования 1 Петра и связанного материала. | `1_PETER_BOT/README.md` |
| `1_КОРИНФЯНАМ_11` | department | active | 1 Коринфянам 11:2–16 — мастер-досье и архитектура исследовательской серии. | `1_КОРИНФЯНАМ_11/00_1COR11_MASTER_AUTHORITY_INDEX_AND_SERIES_ARCHITECTURE.md` |
| `1КОРИНФЯНАМ_11_ПОКРЫВАЛО` | department | legacy-pointer | Легаси-указатель текущей власти по 1 Кор 11:2–16 (сам называет себя legacy). | `1КОРИНФЯНАМ_11_ПОКРЫВАЛО/00ZZZZZZZZZZZZZZZZZZZZZ_CURRENT_AUTHORITY_POINTER_2026-08-10.md` |
| `APOSTASY` | department | active | Отступничество: библейско-богословское досье, три файла. | `APOSTASY/00_APOSTASY_BIBLICAL_THEOLOGY_DOSSIER.md` |
| `G3_HISTORY` | department | active | Досье Tom Buck: постатейный реестр аудита. | `G3_HISTORY/BUCK_ITEMS/README.md` |
| `HYMNS_RESEARCH` | department | active | Отдел исследования гимнов: досье, каталоги, реестры источников и тезисов, HOLD-ы, гейт. | `HYMNS_RESEARCH/README.md` |
| `LE_CANON_SUCRE` | department | active | Исследование Le Canon Sacré: текущий акт власти и материалы. | `LE_CANON_SUCRE/00_CURRENT_AUTHORITY.md` |
| `RUSSIAN_BAPTISTS_ARCHIVE` | department | active | Приобретение, классы источников и доказательные стадии по русскому баптизму; публикационная готовность не заявляется. | `RUSSIAN_BAPTISTS_ARCHIVE/00_CURRENT_AUTHORITY_2026-08-02.md` |
| `STEVEN_LAWSON_2024_2026` | department | active | Steven Lawson 2024–2026: историческое исследовательское досье (6 файлов). | `STEVEN_LAWSON_2024_2026/README.md` |
| `STEVE_LAWSON` | department | active | Steven J. Lawson: исследовательский корпус (103 файла). | `STEVE_LAWSON/README.md` |
| `TEEN_DOUBLE_LIFE` | department | active | Корпус исследования «двойная жизнь подростка». | `TEEN_DOUBLE_LIFE/README.md` |
| `apostasy` | department | active | Отступничество/стойкость: канонический индекс исследования (172 файла) — сам называет себя canonical authority index. | `apostasy/README.md` |
| `БАПТИСТЫ РОССИИ` | department | active | Баптисты России: сохранённый книжный Research (283 файла). | `БАПТИСТЫ РОССИИ/BOOK_RESEARCH/README.md` |
| `БИБЛЕЙСКИЙ АТЛАС` | department | active | Гео-досье библейского атласа. | `БИБЛЕЙСКИЙ АТЛАС/README.md` |
| `БИОГРАФИИ` | department | active | Биографические корпуса (в т.ч. Стивен Чарнок). | `БИОГРАФИИ/Стивен Чарнок/reader-preview/README.md` |
| `ИСКУПЛЕНИЕ` | department | active | Доктрина искупления: корпус, под-ланы, леджер конфликтов, свои гейты и пересъёмщик. | `ИСКУПЛЕНИЕ/00_README_AND_NAVIGATION.md` |
| `ОБРАТНАЯ СТОРОНА КАФЕДРЫ СЕРИЯ` | department | active | Серия «Тёмная сторона кафедры»: финальный исследовательский пакет. | `ОБРАТНАЯ СТОРОНА КАФЕДРЫ СЕРИЯ/osk_update_h/obratnaya_storona_kafedry_FINAL_PACKAGE/00_START_HERE/README_START_HERE.md` |
| `ОТСТУПНИЧЕСТВО` | department | active | Отступничество: точка входа в корпус (24 файла). | `ОТСТУПНИЧЕСТВО/README.md` |
| `СЕРИЯ 1 КОРИНФЯНАМ 11` | department | active | Серия по 1 Кор 11:9 файлов рабочего корпуса серии. | `СЕРИЯ 1 КОРИНФЯНАМ 11/00_README_AND_MASTER_AUTHORITY_INDEX.md` |
| `СЕРИЯ ЖЕНЩИНЫ В СЛУЖЕНИИ` | department | active | Планируемая серия «роль женщины в церкви»: мастер-индекс. | `СЕРИЯ ЖЕНЩИНЫ В СЛУЖЕНИИ/00_MASTER_INDEX_AND_SERIES_STRUCTURE.md` |
| `СЕРИЯ СЕРДЦЕ` | department | active | Серия «Сердце»: текущий акт власти и корпус. | `СЕРИЯ СЕРДЦЕ/00_CURRENT_AUTHORITY_2026-08-01.md` |
| `ТРУДНЫЕ ТЕКСТЫ` | department | active | Трудные тексты: крупнейший корпус (332 файла), включая архив PR #25. | `ТРУДНЫЕ ТЕКСТЫ/АРХИВ/PR25_10_8_15_8_12/README.md` |
| `SUNO_HYMNS` | production | active | Производство гимнов: поющие тексты, стили, копия каналов, ассеты, метаданные. | `SUNO_HYMNS/README.md` |
| `.github` | infrastructure | active | CI: workflow-файлы репозитория (63 файла), включая гейты отделов. | `.github/workflows/repository-authority-integrity.yml` |
| `SOURCE_LIBRARY` | infrastructure | active | Единая точка входа в межпроектную библиотеку источников, книг, изображений, рукописей и правовых решений. | `SOURCE_LIBRARY/README.md` |
| `data` | infrastructure | active | Машинные акты и политики репозитория: реестр корневой власти, политики доказательств и хранения. | `data/research-authority-registry-v1.json` |
| `docs` | infrastructure | active | Общее дерево исследовательских документов: ланы, шаблоны, протокол самоплана; часть ланов перекрывается отделами. | `docs/research/SELF_PLAN_PROTOCOL.md` |
| `history` | infrastructure | active | Индекс исторического корпуса (один файл). | `history/README_CORPUS_INDEX_2026-08-17.md` |
| `projects` | infrastructure | active | Правила и учёт продуктовых проектов (WORKS_LEDGER и др.). | `projects/README.md` |
| `requirements` | infrastructure | active | Зафиксированное окружение аудита/приобретения источников. | `requirements/source-audit.lock` |
| `scripts` | infrastructure | active | Корневые скрипты и гейты репозитория. | `scripts/validate_research_root_authority.py` |
| `JOURNAL_RESEARCH` | intake | active | Новостной лан: один файл MAX_AGENT.md. | `JOURNAL_RESEARCH/NEWS/MAX_AGENT.md` |
| `incoming` | intake | active | Приём чужих снимков без переписывания ссылок. | `incoming/arena-auditor/2026-07-09/pr2-lossless-snapshots/README_SNAPSHOT_FIDELITY.md` |
| `archive-ledgers` | archive | active | Реестры выведенных из работы ветвей. | `archive-ledgers/README.md` |
| `BIBLE_CORPUS` | authority | active | Права и происхождение библейских корпусов (один акт власти). | `BIBLE_CORPUS/00_BIBLE_CORPUS_RIGHTS_PROVENANCE_AUTHORITY_2026-08-06.md` |
| `PORTFOLIO` | presentation | active | Личный презентационный слой (не исследование и не публикация). | `PORTFOLIO/README.md` |

## Объявленные перекрытия: 5 (долг, а не решение)

Одна тема в двух-трёх каталогах — это не «дубль файлов», а расходящиеся написания одного
предмета. Число групп зафиксировано в реестре (`overlapsAcknowledged`): новая группа
требует новой записи, а не тихого появления. Слияние каталогов — решение владельца.

### apostasy

- каталоги: `apostasy`, `APOSTASY`, `ОТСТУПНИЧЕСТВО`
- состояние: `unresolved`
- основание: Три каталога одной темы: `apostasy/README.md` — «canonical research authority index» (172 файла); `ОТСТУПНИЧЕСТВО/README.md` — «research corpus entrypoint» (24 файла); `APOSTASY/00_…DOSSIER.md` — досье из 3 файлов.
- следующий шаг: Владелец называет канонический каталог; остальные получают status legacy-pointer и ссылку на канон (переезд файлов — отдельным PR).

### 1-corinthians-11

- каталоги: `1_КОРИНФЯНАМ_11`, `1КОРИНФЯНАМ_11_ПОКРЫВАЛО`, `СЕРИЯ 1 КОРИНФЯНАМ 11`
- состояние: `unresolved`
- основание: Одна тема в трёх написаниях: мастер-досье (74 файла), самопровозглашённый «legacy current-authority pointer» (156 файлов), рабочая серия (9 файлов).
- следующий шаг: Свести к мастер-досье + рабочая серия; legacy-указатель объявить legacy-pointer с ссылкой.

### steven-lawson

- каталоги: `STEVE_LAWSON`, `STEVEN_LAWSON_2024_2026`
- состояние: `unresolved`
- основание: `STEVE_LAWSON` — «research corpus» (103 файла); `STEVEN_LAWSON_2024_2026` — досье 2024–2026 (6 файлов).
- следующий шаг: Досье 2024–2026 либо входит под-ланом в корпус, либо остаётся отдельным с явной ссылкой взаимного подчинения.

### russian-baptists

- каталоги: `RUSSIAN_BAPTISTS_ARCHIVE`, `БАПТИСТЫ РОССИИ`
- состояние: `unresolved`
- основание: `БАПТИСТЫ РОССИИ` — сохранённый книжный Research (283 файла); `RUSSIAN_BAPTISTS_ARCHIVE` — архив первоисточников и снимков (34 файла).
- следующий шаг: Похоже на два разных слоя одного отдела (книги / архив); нужно решение: один отдел с двумя под-ланами или два отдела с объявленной границей.

### atonement

- каталоги: `ИСКУПЛЕНИЕ`, `docs`
- состояние: `unresolved`
- основание: `ИСКУПЛЕНИЕ` — корпус с гейтами (201 файл); `docs/research/atonement/README.md` — лан той же темы внутри общего дерева `docs` и сам ссылается на `ИСКУПЛЕНИЕ/synthesis/…`.
- следующий шаг: Лан `docs/research/atonement` объявить указателем на корпус либо перенести его содержимое в корпус.
