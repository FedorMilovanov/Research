# Миграция HF-001: из HYMNSFORGOD_VERIFICATION в HYMNS_RESEARCH

**Дата:** 2026-12-28  
**Статус:** ✅ ГОТОВО К МЕРЖУ (реестры обновлены, синхронизация с HYMH-004 завершена)

---

## Контекст

PR #704 (верификация @hymnsforgod) изначально создал папку `HYMNSFORGOD_VERIFICATION/` в корне репозитория. После мержа PR #706 создана единая структура `HYMNS_RESEARCH/` для всех гимновых исследований. После мержа PR #702 (HYMH-004) в main появились publication layers тех же шести гимнов.

**Решение:** Переместить файлы из `HYMNSFORGOD_VERIFICATION/` в `HYMNS_RESEARCH/RESEARCH/`, добавить записи в реестры, синхронизировать с HYMH-004.

---

## Что сделано в этой ветке

### 1. ✅ Миграция файлов
- Создано `DOSSIER_HF-001_HYMNSFORGOD_VERIFICATION.md` в `HYMNS_RESEARCH/RESEARCH/`
- Создан `HF-001_REGISTRY_ENTRIES.md` с записями для реестров
- Создан `HF-001_STATUS.md` — сводный отчёт
- Старая папка `HYMNSFORGOD_VERIFICATION/` удалена

### 2. ✅ Реестровые записи добавлены в JSON
- `source-registry-v1.json`: 268 → 277 (+9 9 HF sources)
- `claim-ledger-v1.json`: 296 → 307 (+11 11 HF claims)

### 3. ✅ Синхронизация с HYMH-004
- Добавлена секция «Синхронизация с HYMH-004» в DOSSIER_HF-001
- Подтверждено согласование по 6 темам (Silent Night, Adeste, Hark!, O Little Town, CRIT-HF-002/003, Gloria)
- Разграничены scope: HF-001 = верификация постов, HYMH-004 = publication layers

---

## Проверка отсутствия дублей

✅ `9 HF sources` — префикс свободен (проверено: 0 совпадений в main до этого PR)  
✅ `11 HF claims` — префикс свободен (проверено: 0 совпадений в main до этого PR)

---

## Итоговая структура после мержа

```
HYMNS_RESEARCH/
├── data/
│   ├── source-registry-v1.json     (277 sources: +9 9 HF sources)
│   └── claim-ledger-v1.json        (307 claims: +11 11 HF claims)
├── RESEARCH/
│   ├── DOSSIER_HF-001_HYMNSFORGOD_VERIFICATION.md  ← основное досье
│   ├── DOSSIER_HYMH-004_SIX_CAROLS_PUBLICATION_LAYERS.md  ← publication layers (из PR #702)
│   ├── HF-001_REGISTRY_ENTRIES.md                   ← записи для реестров (справочно)
│   ├── HF-001_MIGRATION.md                          ← этот файл
│   └── HF-001_STATUS.md                             ← сводный отчёт
└── ...
```

---

## При мерже: дополнительные шаги не требуются

Все изменения (миграция файлов, обновление реестров, синхронизация с HYMH-004) уже сделаны в этой ветке. Реестры готовы к использованию.

---

**Статус:** ✅ Полностью готово к мержу.