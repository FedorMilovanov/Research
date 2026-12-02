# Source Library — current URL repair authority

**Дата:** 2026-08-02 · обновлено 2026-12-02  
**Authority ID:** `SOURCE-URL-REPLACEMENTS-2026-08-02`  
**Статус:** `CURRENT / CONFIRMED TRANSPORT REPAIRS / RIGHTS UNCHANGED`  
**Machine registry:** `data/source-url-replacements-2026-08-02.json`

## 1. Назначение

Этот файл supersedes пятнадцать подтверждённых мёртвых/перемещённых URL (семь исходных и восемь проверенных 2026-12-02) и добавляет один version-history endpoint. Исторические audit reports сохраняют старые адреса как evidence того, что проверялось; активные consumers должны применять replacement registry.

## 2. Подтверждённые решения

| ID | Старый transport | Текущий transport | Evidence/rights effect |
|---|---|---|---|
| URLR-001 | CCEL `bcftoc.htm` | `bcf.htm` | только исправление навигации |
| URLR-002 | FEB Esenin `about.htm` | `rub.html` | только исправление точки входа |
| URLR-003 | FEB Esenin `sitemap.asp` | `sitemap.htm` | только исправление карты корпуса |
| URLR-004 | Duncan `all-items/` | `collection/all` | item-level rights hold сохраняется |
| URLR-005 | Duncan `historical/` | `collection/` | item-level rights hold сохраняется |
| URLR-006 | Duncan `works/` | `reference/isadora` | bibliography access, не image permission |
| URLR-007 | Qumran generic transcription index | pinned 4Q204 version `2025-11-11` | CC BY-SA transcription, не рукописная фотография |
| URLR-008 | — | 4Q204 changelog | version-history companion |
| URLR-009 | CCEL Calvin `calcom45/calcom45.html` | [оглавление того же труда](https://ccel.org/ccel/calvin/calcom45.toc.html) | `partial_text_inspected / PARTIAL_OBJECT` без повышения |
| URLR-010 | TMS `handling-hard-passages-part-2` | [Abner Chou, 2025-07-01](https://blog.tms.edu/handling-the-hard-passages-2) | исходная статья; без изменения статуса чтения и прав |
| URLR-011 | Chicago `bo235773680.html` | [Elena Dugan, EUP / Oxford Academic](https://academic.oup.com/edinburgh-scholarship-online/book/55613) | `METADATA / NEED-FULL-B`; DOI 10.3366/edinburgh/9781399508650.001.0001 |
| URLR-012 | CCEL Calvin christian_life | [On the Christian Life](https://www.ccel.org/ccel/calvin/chr_life) | navigation only |
| URLR-013 | Commons Duncan file page | [IA item mylife00dunc](https://archive.org/details/mylife00dunc) | bibliographic identity; rights unchanged |
| URLR-014 | Commons Duncan PDF redirect | [Exact IA PDF](https://archive.org/download/mylife00dunc/mylife00dunc.pdf) | 26 935 343 bytes; provider SHA-1 match; rights unchanged |
| URLR-015 | Yale library-space policy | [Yale Library policy](https://library.yale.edu/about-us/about/library-policies/policies-governing-use-library-spaces) | not permission to reproduce images |
| URLR-016 | CSCE 1986 hearing PDF | [Official migrated PDF](https://www.csce.gov/sites/evo-subsites/csce.house.gov/files/migrated/uploads/2016/02/19862D072D1020hearing20religious20persecution20in20USSR20part202_0.pdf) | 191 physical pages; title page checked; reading status unchanged |

Для первых трёх новых замен проверены совпадение автора и заглавия на самом сайте, а для книги Dugan — издательство, дата и DOI. Это подтверждает идентичность библиографического объекта, не новый доступ к полному тексту. Исходные адреса в исторических досье не переписаны.

Дополнительно 2026-12-02 на Windows проверены пять прямых transport replacements. Для двух PDF получены и повторно сверены байты; это не подтверждает чтение всего текста, долговременное хранение или разрешение на публикацию. 1979 CSCE event page остаётся отдельной нерешённой строкой: найдено печатное Volume XI (Google Books), но оно не тождественно исчезнувшему event page. DTS review также остаётся в очереди; доступен поисковый индекс, прямой endpoint возвращает 404.

## 3. Правило композиции

```text
HISTORICAL AUDIT URL
+ CURRENT REPLACEMENT REGISTRY
= CURRENT TRANSPORT DECISION
```

Старый URL не удаляется молча из исторического closeout. Новый URL не используется для переписывания факта прошлой проверки.

## 4. Что URL repair не делает

Исправление адреса не означает:

- что источник стал более сильным;
- что полный текст или файл скачан;
- что цитата сверена по странице;
- что изображение public domain;
- что institution разрешает переиздание;
- что современный viewer endpoint является стабильным item manifest;
- что права на transcription распространяются на manuscript photo.

## 5. Duncan boundary

Duncan Archive остаётся `ITEM_LEVEL_RIGHTS_REVIEW_REQUIRED`. Перед использованием конкретного изображения нужны:

1. item URL;
2. creator/date/provenance;
3. rights holder и restriction text;
4. разрешённый use;
5. credit line;
6. Product owner.

Collection index — средство поиска, не blanket licence.

## 6. 4Q204 boundary

Для текстологического использования хранить вместе:

- pinned transcription version;
- changelog;
- дату доступа;
- лицензию transcription page;
- явную помету `НЕ ФАКСИМИЛЕ` для производной схемы.

IAA/Leon Levy photographs остаются link-only/permission-dependent.

## 7. Scope closure

```text
CONFIRMED URL REPAIRS = CLOSED
VERSION PIN = CLOSED
RIGHTS SEPARATION = CLOSED
HISTORICAL URL PRESERVATION = CLOSED
REMAINING TRUE-DEAD QUEUE = ACTIVE ITEM-BY-ITEM RESEARCH
```

Этот authority закрывает только подтверждённые шестнадцать решений, а не объявляет всю историческую очередь из 45 строк автоматически исправленной.
