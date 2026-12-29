# Research

Исследовательский backend и база знаний для доказательной работы по материалам проекта `gb-is-my-strength` и связанным корпусам.

## Читать сначала

**Для coding-агентов:** сначала [AGENTS.md](AGENTS.md) — короткий автоматически обнаруживаемый маршрутизатор к настоящим правилам, а не второй root authority.

1. [`CURRENT_AUTHORITY.md`](CURRENT_AUTHORITY.md) — стабильная точка входа в текущую межкорпусную authority.
2. [`AGENT_RULES.md`](AGENT_RULES.md) — обязательные правила агентов.
3. [`data/research-authority-registry-v1.json`](data/research-authority-registry-v1.json) — машинный SSOT корневой authority и её зависимостей.
4. [`data/repository-evidence-policy-v2.json`](data/repository-evidence-policy-v2.json) — каноническая evidence-policy.
5. [`00_RESEARCH_CONTROL_PLANE_AUTHORITY_2026-08-02.md`](00_RESEARCH_CONTROL_PLANE_AUTHORITY_2026-08-02.md) — control-plane authority.

Нельзя выбирать «самый свежий по имени» датированный `00_RESEARCH_CURRENT_AUTHORITY_*.md`. Корневой current owner определяется только machine registry и проверяемым stable entrypoint.

**Исследовательские САМОПЛАНЫ:** [динамический протокол](docs/research/SELF_PLAN_PROTOCOL.md), [шаблон серии](docs/research/templates/SELF_PLAN_SERIES.md), [шаблон статьи](docs/research/templates/SELF_PLAN_ARTICLE.md). Работа с книгами, видео и Drive имеет ограниченный маршрут и критерии прекращения поиска. Протокол подчинён AGENT_RULES и evidence-policy; он не новый root authority.

## Evidence model

Глобальные классы источников: `A1`, `A2`, `A3`, `B1`, `C`, `D`. `HOLD` не является классом источника. Независимо фиксируются:

- `evidenceClass`;
- `accessState`;
- `locatorState`;
- `rightsState`;
- `publicationState`;
- типизированные HOLD-флаги.

Research presence, Drive presence, URL reachability и bibliographic record сами по себе не доказывают соответственно publication approval, rights, content verification или наличие полного объекта.

## Связь с Product

Публичный продукт: [FedorMilovanov/gb-is-my-strength](https://github.com/FedorMilovanov/gb-is-my-strength).

`Research closure != Product write != publication approval != deployed/live evidence`.

Перенос в Product требует явного claim/source handoff и отдельной Product-проверки на текущем source anchor.

## Основные текущие corpus entrypoints

### Бытие 6 / Иуда / 1–2 Петра

Genesis 6 имеет собственный machine-guarded authority graph. Его root-навигация обязана сохранять не только master index, но и три обязательных publication overlays:

- [`ТРУДНЫЕ ТЕКСТЫ/00_GENESIS6_MASTER_AUTHORITY_INDEX_AND_SUPERSESSION_MAP_XLII.md`](%D0%A2%D0%A0%D0%A3%D0%94%D0%9D%D0%AB%D0%95%20%D0%A2%D0%95%D0%9A%D0%A1%D0%A2%D0%AB/00_GENESIS6_MASTER_AUTHORITY_INDEX_AND_SUPERSESSION_MAP_XLII.md) — master authority/supersession map;
- [`ТРУДНЫЕ ТЕКСТЫ/00_ARTICLES_6_9_XLIX_PUBLICATION_CORRECTION_OVERLAY.md`](%D0%A2%D0%A0%D0%A3%D0%94%D0%9D%D0%AB%D0%95%20%D0%A2%D0%95%D0%9A%D0%A1%D0%A2%D0%AB/00_ARTICLES_6_9_XLIX_PUBLICATION_CORRECTION_OVERLAY.md) — textual/publication corrections;
- [`ТРУДНЫЕ ТЕКСТЫ/00_ARTICLES_6_9_L_RIGHTS_GATE_RESOLUTION_AND_PUBLICATION_DECISION.md`](%D0%A2%D0%A0%D0%A3%D0%94%D0%9D%D0%AB%D0%95%20%D0%A2%D0%95%D0%9A%D0%A1%D0%A2%D0%AB/00_ARTICLES_6_9_L_RIGHTS_GATE_RESOLUTION_AND_PUBLICATION_DECISION.md) — image-rights/open-alternative decisions;
- [`ТРУДНЫЕ ТЕКСТЫ/00_ARTICLES_6_9_LI_PRECISION_AUTHORITY_OVERLAY.md`](%D0%A2%D0%A0%D0%A3%D0%94%D0%9D%D0%AB%D0%95%20%D0%A2%D0%95%D0%9A%D0%A1%D0%A2%D0%AB/00_ARTICLES_6_9_LI_PRECISION_AUTHORITY_OVERLAY.md) — wording/confidence authority.

Эти ссылки являются corpus-specific publication inputs из `data/genesis6-authority-manifest.json`; они не конкурируют с корневым `CURRENT_AUTHORITY.md` за межкорпусную root-authority.

### Другие корпуса

- «Серия Сердце»: [`СЕРИЯ СЕРДЦЕ/00_CURRENT_AUTHORITY_2026-08-02.md`](%D0%A1%D0%95%D0%A0%D0%98%D0%AF%20%D0%A1%D0%95%D0%A0%D0%94%D0%A6%D0%95/00_CURRENT_AUTHORITY_2026-08-02.md).
- Искупление (ограниченное/всеобщее, кальвинизм, термины): [`ИСКУПЛЕНИЕ/00_CURRENT_AUTHORITY_2026-10-07.md`](%D0%98%D0%A1%D0%9A%D0%A3%D0%9F%D0%9B%D0%95%D0%9D%D0%98%D0%95/00_CURRENT_AUTHORITY_2026-10-07.md). Corpus-specific; не меняет корневой root.
- Библейский атлас: [`БИБЛЕЙСКИЙ АТЛАС/00_CURRENT_AUTHORITY_2026-08-02.md`](%D0%91%D0%98%D0%91%D0%9B%D0%95%D0%99%D0%A1%D0%9A%D0%98%D0%99%20%D0%90%D0%A2%D0%9B%D0%90%D0%A1/00_CURRENT_AUTHORITY_2026-08-02.md).
- Баптистские архивы: [`RUSSIAN_BAPTISTS_ARCHIVE/SCAN_ACQUISITION_CURRENT_AUTHORITY_2026-08-02.md`](RUSSIAN_BAPTISTS_ARCHIVE/SCAN_ACQUISITION_CURRENT_AUTHORITY_2026-08-02.md).
- Биографии: [`БИОГРАФИИ/00_README_AND_NAVIGATION.md`](%D0%91%D0%98%D0%9E%D0%93%D0%A0%D0%90%D0%A4%D0%98%D0%98/00_README_AND_NAVIGATION.md) — отдел серии биографий (канонический дом).
- Джон Гилл: [`БИОГРАФИИ/Джон Гилл/75_CLOSED_BOOK_FAMILY_ACQUISITION_AUTHORITY_2026-08-02.md`](%D0%91%D0%98%D0%9E%D0%93%D0%A0%D0%90%D0%A4%D0%98%D0%98/%D0%94%D0%B6%D0%BE%D0%BD%20%D0%93%D0%B8%D0%BB%D0%BB/75_CLOSED_BOOK_FAMILY_ACQUISITION_AUTHORITY_2026-08-02.md).
- Стивен Чарнок: [`БИОГРАФИИ/Стивен Чарнок/00_README_AND_NAVIGATION.md`](%D0%91%D0%98%D0%9E%D0%93%D0%A0%D0%90%D0%A4%D0%98%D0%98/%D0%A1%D1%82%D0%B8%D0%B2%D0%B5%D0%BD%20%D0%A7%D0%B0%D1%80%D0%BD%D0%BE%D0%BA/00_README_AND_NAVIGATION.md) — сбор материалов для биографии (в работе).
- Source Library: [`SOURCE_LIBRARY/CURRENT_SOURCE_URL_AUTHORITY_2026-08-02.md`](SOURCE_LIBRARY/CURRENT_SOURCE_URL_AUTHORITY_2026-08-02.md).

Corpus-specific current authority остаётся владельцем своего evidence graph. Корневой registry определяет навигацию и stage boundary, но не переписывает corpus-specific evidence.

## Историческая навигация

Предыдущий большой README сохранён без потерь как [`history/README_CORPUS_INDEX_2026-08-17.md`](history/README_CORPUS_INDEX_2026-08-17.md). Это dated snapshot навигации и provenance; его внутренние слова «текущая authority» не переопределяют `CURRENT_AUTHORITY.md` или machine registry.

## Дополнительные проектные контуры

- **SUNO и историческое исследование нидерландских реформатских гимнов:** [SUNO_HYMNS/README.md](SUNO_HYMNS/README.md). Это отдельный ограниченный проектный контур с производственным реестром аудио, исследованием авторов и первичных текстов, каталогом подготовленных работ и очередью кандидатов. Он подчиняется действующим AGENT_RULES.md и evidence-policy и не является новой корневой authority.

### Рождество — самостоятельный межкорпусный исследовательский отдел

- [РОЖДЕСТВО/README.md](РОЖДЕСТВО/README.md) — постоянный корпус по библейской, исторической, богословской, литургической и музыкальной истории Рождества.
- [РОЖДЕСТВО/SELF_PLAN.md](РОЖДЕСТВО/SELF_PLAN.md) — единственный текущий план и редакционная очередь.
- [Карта тем и межкорпусных связей](РОЖДЕСТВО/03_EDITORIAL_CANDIDATES.md).

Корпус использует результаты Реформации, SUNO_HYMNS, Биографий, Искупления, Библейского атласа и архивов баптистов по точным ссылкам на исходные досье и реестры. Он не меняет root authority, не дублирует исходные source registries и не снимает HOLD.

## Проверка

```bash
python3 scripts/validate_research_root_authority.py
```

Validator read-only и fail-closed: проверяет единственный root owner, существование transitive authority paths и отсутствие прямых dated-root ссылок в operational entrypoints. Corpus validators дополнительно защищают свои обязательные root links и authority graphs.
