# Рецепт слияния после переезда #706 (проверен на симуляции 2026-12-28)

**Зачем этот файл.** PR #706 переносит гимновое дерево из `SUNO_HYMNS/` в `HYMNS_RESEARCH/`.
Эта ветка (`CRIT-004`) держит в старом дереве 17 коммитов и четыре новых файла. Порядок слияния
только один: **#706 первым, эта ветка второй**. Ниже — точный рецепт, полученный не рассуждением,
а прогоном: слияние было выполнено в отдельном клоне и доведено до зелёных гейтов.

## Что происходит при слиянии (факт, не прогноз)

```
CONFLICT (content): HYMNS_RESEARCH/RESEARCH/{SOURCE_REGISTER,OPEN_HOLDS}.md
CONFLICT (content): HYMNS_RESEARCH/data/{source-registry,claim-ledger,track-catalog}-v1.json
CONFLICT (content): HYMNS_RESEARCH/scripts/audit_registry_consistency.py
CONFLICT (content): SUNO_HYMNS/README.md
CONFLICT (modify/delete): SUNO_HYMNS/data/{author-registry,songbook-registry}-v1.json
```

Досье `DOSSIER_CRIT-004_…md` и `data/foreign-ids-v1.json` git переносит сам по обнаружению
переименования каталога — они всплывают как «added in a renamed directory» и встают на новые пути.
`handoff/hymnsforgod-crit004/` остаётся на старом месте и переносится вручную.

## Шаги

1. `git merge origin/arena/dc1f236c-research` (или main после мержа #706).
2. **Два JSON, удалённых в #706:** `git rm SUNO_HYMNS/data/{author-registry,songbook-registry}-v1.json`
   — их содержимое уже живёт в `HYMNS_RESEARCH/data/`; моя правка там была только `asOf`.
3. **Объединение реестров по ID** (не выбор стороны): взять версию #706 (`:2:`), добавить записи
   этой ветви, которых в ней нет (`:3:`), выставить `asOf` одинаковым во **всех** пяти JSON.
   Причина: `validate_project_registry.py` падает, если `asOf` расходится между реестрами.
4. **Зеркала** `SOURCE_REGISTER.md` / `CLAIM_LEDGER.md`: обе стороны дописывают секции в конец
   файла, поэтому конфликт снимается конкатенацией (сначала секции #706, затем `# CRIT-004 …`).
   Маркеры в этих файлах содержат пути (`<<<<<<< HEAD:HYMNS_RESEARCH/...`), парсить их надо
   регуляркой, а не по строке `<<<<<<< HEAD`.
5. **Гейт-скрипт** `audit_registry_consistency.py`: у #706 только переписаны пути, у этой ветви —
   логика (внешние ID, близкие промахи в числах). Берём версию этой ветви и меняем
   `SUNO_HYMNS/{data,RESEARCH}` → `HYMNS_RESEARCH/{data,RESEARCH}`.
6. `git mv SUNO_HYMNS/handoff/hymnsforgod-crit004 HYMNS_RESEARCH/handoff/` и поправить путь досье
   в `README.md` этого каталога.
7. `python3 HYMNS_RESEARCH/scripts/validate_project_registry.py && python3 …/render_hold_ledger.py
   && python3 …/audit_registry_consistency.py`.

## Ожидаемый результат (получен на симуляции)

| | значение |
|---|---|
| источники | **220** (163 из main + 41 из #706 + 16 из CRIT-004) |
| тезисы | **276** (198 + 32 из #706 + 46 из CRIT-004) |
| авторы / дорожки / сборники | 7 / 9 / 9 |
| OPEN_HOLDS | ARCHIVE=38/55 LOCATOR=55/36 EVIDENCE=9/26 RIGHTS=192/54 |
| гейты | validate PASS, audit «ПРОБЛЕМ НЕТ» |

Числа не «на глаз»: они сложились из фактического объединения по ID в клоне
`/tmp/probe` 2026-12-28, и гейты после этого прошли.

## Ловушки, на которых легко потерять работу

- **Выбор стороны вместо объединения** в реестрах молча удаляет либо 46 тезисов CRIT-004, либо
  32 тезиса #706. Обе стороны правили один и тот же конец списка.
- **`asOf`**: даже при верном объединении валидатор падает, пока во всех реестрах не стоит одна дата.
- **Пути в гейтах**: если оставить `SUNO_HYMNS/...`, все три скрипта падают на отсутствующих файлах —
  это выглядит как «переезд сломал гейты», хотя дело в трёх строках.
- **`foreign-ids-v1.json`** после слияния больше не нужен (все объявленные ID вошли в реестр);
  записи снимаются, сам механизм остаётся.
