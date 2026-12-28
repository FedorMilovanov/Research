# Запись о разделении, 2026-12-27: `SUNO_HYMNS` → `HYMNS_RESEARCH`

**Решение владельца:** исследование гимнов выделяется в отдельный департамент. Причина
сформулирована владельцем дословно: «Это же отдел для СУНО, а не для ИССЛЕДОВАНИЯ ГИМНОВ».

**Что сделано в один проход.** Перенос — только перемещение и правка путей; ни один текст
исследования не переписан по существу. Поэтому откат — один revert коммита миграции.

## 1. Перенесено (`git mv`, история файлов сохранена)

| Было | Стало | Объём |
|---|---|---|
| `SUNO_HYMNS/RESEARCH/` | `HYMNS_RESEARCH/RESEARCH/` | 74 файла (73 `.md`) |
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

## 3. Переписаны пути (38 файлов)

- **Скрипты.** `validate_project_registry.py` получил `RESEARCH_ROOT` и резолвер `resolve()`:
  документы с префиксом `data/` и `RESEARCH/` читаются из `HYMNS_RESEARCH`, производственные
  (`SUNO/…`) — из `SUNO_HYMNS`. Так гейт продолжает сверять промпт трека с производственным
  пакетом, не переезжая сам. `audit_registry_consistency.py` — `DATA`/`RESEARCH` переведены на
  новый корень, область сканирования расширена на `HYMNS_RESEARCH/**/*.md` (было 136
  документов, стало 209). `check_revision_consistency.py` читает `track-catalog` из нового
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

## 5. Проверки после переезда

```
HYMNS_RESEARCH registry validation passed: 175 sources, 6 authors, 8 tracks, 218 claims, 9 songbooks.
audit_registry_consistency: 0 расхождений, документов проверено 209
check_title_separator, check_copy_lengths, check_youtube_markup, check_revision_consistency, sync_copy_counts --check — OK
```

## 6. Что теперь нельзя

- Держать второй экземпляр реестров или `OPEN_HOLDS.md` в `SUNO_HYMNS`.
- Класть досье, источник или тезис в производственный отдел: появился `DOSSIER_*` в
  `SUNO_HYMNS/` — значит файл лежит не в том отделе.
