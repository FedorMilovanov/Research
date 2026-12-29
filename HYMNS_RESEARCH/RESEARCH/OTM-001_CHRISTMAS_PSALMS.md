# Кейс / объект

**Карточка:** `OTM-001` (отдел `SUNO_HYMNS`, направление `OTM-` — пение в Ветхом Завете и во Втором храме).  
**Дата среза:** 2026-12-27.  
**Граница scope:** верифицируются **только псалмовые утверждения рождественского цикла** (без открытия всего направления `OTM-` и без дублирования стыка с `SING-`).  
**Языковая оговорка отдела:** еврейские термины и надписания читаются **только с параллельным чтением переводов** (LXX, Вульгата, Синодальный, KJV/Chabad). Статус доступа по SELF_PLAN §4 фиксируется честно: `READ_EXCERPTS` / `CATALOG_ONLY`; текстологическая коллация древнееврейских рукописей **не заявляется**.

**Дисциплина САМОПЛАНА (текущий проход):**
- **Цель прохода:** верифицировать псалмовые атрибуции и нумерации в рождественских гимнах (`Joy to the World`, `Adeste Fideles`, `Hark! The Herald Angels Sing`, `Angels We Have Heard on High`) и дать проверяемую справку по музыкальным терминам Псалтири (`למנצח`, `עלמות`, `שגיון`, `שיר חדש`).
- **Критерий остановки:** получены проверяемые ссылки на первичные тексты/издания (через параллельные переводы и справочные архивы гимнологии) для каждого из 4 пунктов задания; при отсутствии однозначного консенсуса проставлен `EVIDENCE_HOLD`. После двух пустых адресных проходов — `STOP_DISCOVERY`.

---

## Проверяемый вопрос

1. **Joy to the World** = Исаак Уоттс (1719), парафраз Псалма 98 (англ.), часть 2, стихи 4–9; русская/LXX нумерация — Псалом 97. Какие стихи псалма реально вошли в гимн, что опущено/переставлено?
2. **Adeste Fideles** ← Псалом 95 (англ. 96) «Cantate Domino»: какие формулы псалма («O come, let us adore», «Sing to the LORD a new song») реально перешли в гимн?
3. **Hark! The Herald Angels Sing** и **Angels We Have Heard on High**: опираются ли ссылки на псалмы или на Лк 2:13–14? (Проверка точности ссылок без дублирования `SING-`.)
4. **Музыкальные термины и надписания Псалтири** (`למנצח`, `עלמות`, `שגיון`, «новая песнь» `שיר חדש` из Пс 96:1 / 98:1): что известно, что спорно, где стоит `EVIDENCE_HOLD`?

---

## Первичные источники и локаторы

| ID | Источник | Класс | accessState | locatorState | Примечание |
|---|---|---|---|---|---|
| `SRC-OTM-001-HYMNARY-JOY` | Hymnary.org: *Joy to the World* (Isaac Watts, *The Psalms of David Imitated*, 1719, Psalm 98, Part 2) | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Строфы 1–4, ссылка на *Psalter Hymnal Handbook*, отсылка к Быт 3:17–18 и Пс 96:11–12 |
| `SRC-OTM-001-HACC-JOY` | The Hymns and Carols of Christmas: *Joy To The World* (Original Version by Watts, 1719) | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Текст 4 строф по Уоттсу 1719 и заголовок «The Messiah's coming and kingdom» |
| `SRC-OTM-001-CAROLS-ADESTE` | carols.dbs.org: *Adeste Fideles* (John Francis Wade, 1751) | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Латинский текст строф I–IV, рефрен `Venite adoremus Dominum` (ср. Пс 95 / Вулг. 94) |
| `SRC-OTM-001-CHR-ADESTE` | Christian Pure: *O Come, All Ye Faithful* (цитирует *Dictionary of Hymnology*, 1907) | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Сравнение KJV Ps 95:6 и Douay-Rheims Ps 94:6; рукописный вариант `Venite adorate` (1740-е) |
| `SRC-OTM-001-BIBLEHUB-PS96-ST` | BibleHub: Псалтирь 96 (Синодальный перевод, 1876) с двойной нумерацией `96 (95:1–13)` | A1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Параллель MT/англ. 96 и LXX/Син. 95 |
| `SRC-OTM-001-VULGATE-PS90-106` | Classical Liberal Arts: Psalms 90–106 (Vulgate), Пс 94, 95, 97 | A1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Латинский текст `Cantate Domino canticum novum` (Пс 95:1 и 97:1) |
| `SRC-OTM-001-CHABAD-PS96` | Chabad.org: Tehillim / Psalms Chapter 96 (иврит + английский перевод) | A1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Параллельный текст `שִׁירוּ לַיהֹוָה שִׁיר חָדָשׁ` (96:1) и комментарий Раши |
| `SRC-OTM-001-UMC-CAROLS` | UMC.org: *Christmas carols: "Above all sing spiritually"* | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Ч. Уэсли *Hark! The Herald Angels Sing* (1739) ← Лк 2:14; *Angels We Have Heard on High* ← Лк 2:14 (`Gloria in excelsis Deo`) |
| `SRC-OTM-001-NEON-ANGELS` | Neon Music: *Angels We Have Heard on High Meaning* | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Различие `excelsis` (литургический гимн) vs `altissimis` (Вульгата Иеронима, Лк 2:14) |
| `SRC-OTM-001-COOK-TITLES` | Stephen Cook, *Titles of Psalms (6)* (Mikra: Biblical studies, 2015) | B1 | `READ_EXCERPTS` | `EXACT_LOCATOR_VERIFIED` | Утрата точного смысла терминов `למנצח`, `עלמות`, `שגיון` до LXX и Кумрана |

---

## Ответы, отрицания и альтернативные объяснения

### Таблица нумераций псалмов (MT / LXX / Вульгата / Синодальный / английская)

| Латинский инципит | MT (иврит) | Английская (KJV / NIV / ESV) | LXX (Септуагинта) | Вульгата (Климентина) | Синодальный (русск.) | Использование в рождественском цикле |
|---|---|---|---|---|---|---|
| *Venite, exsultemus Domino* | **Пс 95** | **Psalm 95** | **Пс 94** | **Ps 94** | **Пс 94** | Источник рефрена *Venite adoremus* в *Adeste Fideles* (ст. 6: MT/англ. 95:6 = LXX/Вулг./Син. 94:6) |
| *Cantate Domino canticum novum* | **Пс 96** | **Psalm 96** | **Пс 95** | **Ps 95** | **Пс 95** | Начинается формулой «новая песнь» (`שיר חדש`); ст. 11–12 перекликаются с *Joy to the World*, строфа 2 |
| *Cantate Domino canticum novum, quia mirabilia fecit* | **Пс 98** | **Psalm 98** | **Пс 97** | **Ps 97** | **Пс 97** | Основа *Joy to the World* (Уоттс, 1719, ч. 2, ст. 4–9) |

*Примечание по надписаниям:* в Вульгате (и LXX) Пс 95 (англ. 96) имеет надписание *Canticum ipsi David, quando domus aedificabatur post captivitatem*, а Пс 97 (англ. 98) — *Psalmus ipsi David*. В MT (и английских переводах) Пс 98 имеет только *מִזְמוֹר* (*A Psalm*).

---

### 1. *Joy to the World* — построчная сверка с Псалмом 98 (англ.) / 97 (рус.)

Уоттс опубликовал текст в сборнике *The Psalms of David Imitated in the Language of the New Testament* (1719) как **часть 2 Псалма 98** под заголовком **«The Messiah's coming and kingdom»** — христологический парафраз последних стихов псалма (ст. 4–9).

| Строфа *Joy to the World* (Уоттс, 1719) | Соответствие в Псалме 98 (MT/англ.) / 97 (LXX/Син.) | Что добавлено / переставлено / опущено |
|---|---|---|
| **Строфа 1:** *Joy to the world, the Lord is come! Let earth receive her King; Let every heart prepare Him room, And heaven and nature sing.* | **Ст. 4** (*Make a joyful noise unto the LORD, all the earth*) + **ст. 6** (*King, the LORD*) + христологическая вставка (*the Lord is come*) | Образ «царя» перенесён из ст. 6 в ст. 1; «всякое сердце» (*every heart*) — новозаветная/личная переработка Уоттса, отсутствующая в псалме. |
| **Строфа 2:** *Joy to the earth, the Savior reigns! Let men their songs employ; While fields and floods, rocks, hills and plains Repeat the sounding joy.* | **Ст. 4–5** (*songs/sing*) + **ст. 7–8** (*sea / floods / hills*) + **параллель с Пс 96:11–12** (*fields and plains*) | Музыкальные инструменты из **ст. 5–6** (*harp/cithara, trumpets, cornet*) **опущены**. «Поля и равнины» заимствованы из параллельного Пс 96 (рус. 95):11–12. |
| **Строфа 3:** *No more let sins and sorrows grow, Nor thorns infest the ground; He comes to make His blessings flow Far as the curse is found.* | **Отсутствует в Псалме 98 (97)** | **Не псалом, а аллюзия на Быт 3:17–18** (проклятие земли и терние) в контексте искупления. |
| **Строфа 4:** *He rules the world with truth and grace, And makes the nations prove The glories of His righteousness, And wonders of His love.* | **Ст. 9** (*he cometh to judge the earth: with righteousness shall he judge the world, and the people with equity*) + перекличка со **ст. 1–3** (*wonders / righteousness*) | Суд (*judge*) смягчён в правление «истиной и благодатью» (*truth and grace*); тема «чудес» (*wonders*, ст. 1) и «правды» (*righteousness*, ст. 2, 9) вынесена в финал. |

**Итог по Пс 98 (97):** стихи **1–3** (часть 1 у Уоттса) в *Joy to the World* не входят как самостоятельный блок (лишь отдалённое эхо `wonders`/`righteousness` в строфе 4); **ст. 5–6** (инструменты) опущены; **строфа 3** — целиком не из Псалтири (Быт 3:17–18).

---

### 2. *Adeste Fideles* — проверка связи с Псалмом 95 (англ. 96) «Cantate Domino»

- **Распространённая ошибка / смешение:** *Adeste Fideles* часто приписывают Псалму 95 (англ. 96) *Cantate Domino canticum novum* («Sing to the LORD a new song»).
- **Факт по тексту гимна (Wade, 1751, и *Dictionary of Hymnology*, 1907):**
  - Формула **«Sing to the LORD a new song»** (`Cantate Domino canticum novum`, Пс 96:1 англ. / 95:1 рус. и Вулг.) в тексте *Adeste Fideles* **отсутствует**.
  - Рефрен **«Venite adoremus Dominum»** («O come, let us adore the Lord») восходит не к Псалму 96 (95), а к **Псалму 95:6 (MT/англ.) / 94:6 (LXX/Вульгата/Синодальный)** — *Venite, adoremus et procidamus* (входной псалом утрени — *Invitatory / Venite*). В ранней рукописи Уэйда 1740-х годов встречается вариант `Venite adorate`.
  - В строфе III есть глагол `Cantet` (*Cantet nunc hymnos chorus angelorum*), но это не формула *Cantate Domino canticum novum*, а отсылка к ангельскому пению **Лк 2:14** (`Gloria in excelsis Deo`).

---

### 3. *Hark! The Herald Angels Sing* и *Angels We Have Heard on High*

- Оба гимна опираются **не на Псалтирь**, а на евангельское повествование **Лк 2:13–14**.
- **Hark! The Herald Angels Sing** (Чарльз Уэсли, 1739, *Hymns and Sacred Poems*): первая строфа — парафраз Лк 2:14 с богословской интерпретацией Уэсли (*«God and sinners reconciled»*).
- **Angels We Have Heard on High** (перевод Дж. Чедвика, 1860/1862, с французского *Les Anges dans nos campagnes*): рефрен `Gloria in excelsis Deo` воспроизводит латинскую формулу **литургического гимна *Gloria*** (Лк 2:14). **Текстологический нюанс:** в Вульгате Иеронима в Лк 2:14 стоит `in altissimis Deo`, а не `in excelsis Deo`.
- Стык с направлением `SING-` (богословие пения и новозаветные свидетельства) здесь **не дублируется**.

---

### 4. Справка по музыкальным терминам и надписаниям Псалтири

*(Статус: `READ_EXCERPTS` по параллельным переводам и вторичным обзорам; коллация иврита не заявляется.)*

| Термин (иврит) | Транслитерация | Где встречается (примеры) | Что известно | Что спорно / `EVIDENCE_HOLD` |
|---|---|---|---|---|
| **לַמְנַצֵּחַ** | *lamnatseach* | 55 псалмов (преим. книги I–III MT; отсутствует в Пс 95, 96, 98) | В переводах обычно «начальнику хора» / *to the choirmaster / chief musician* (от корня `נצח` — «руководить, преобладать»; ср. 2 Пар 2:1 / 1 Пар 15:21). LXX передаёт как `εἰς τὸ τέλος` («до конца / впредь»). | **EVIDENCE_HOLD:** точная культовая функция была утрачена уже ко времени перевода LXX и кумранских рукописей. Неясно, относится ли термин к конкретному должностному лицу, способу исполнения или литургической пометке. |
| **עַל־עֲלָמוֹת** | *al-alamot* | Пс 46:1 (рус. 45:1); 1 Пар 15:20 | Традиционно связывается либо со словом «девы / высокие голоса» (*alamot*), либо с названием мелодии/строя/инструмента (`בנבלים על עלמות`). | **EVIDENCE_HOLD:** LXX понимает как `ὑπὲρ τῶν κρυφίων` («о тайном / сокровенном»). Нет консенсуса, означает ли это женские голоса, высокий регистр или название утерянного напева. |
| **שִׁגָּיוֹן** | *shiggaion* | Пс 7:1 (ср. Авв 3:1 `שִׁגְיֹנוֹת`) | Редкий жанровый/музыкальный термин. Обычные гипотезы: (1) «плач / элегия» или «восторженная, бурная песнь» (от аккад. *shigu* или евр. `שגה` «блуждать/колебаться»). | **EVIDENCE_HOLD:** этимология и музыкальная форма (ритм/лад) остаются дискуссионными; в переводах часто оставляется без перевода (*Shiggaion*). |
| **שִׁיר חָדָשׁ** | *shir chadash* («новая песнь») | Пс 96:1 (95:1), 98:1 (97:1), 33:3, 40:4, 144:9, 149:1 | Устойчивая литургическая формула в «псалмах Царства Яхве» (Пс 93–100 MT). Передаётся в LXX как `ᾆσμα καινόν`, в Вульгате как `canticum novum`, в Синодальном как «песнь новая». В иудейской экзегезе (напр., Раши к Пс 96:1) часто толкуется эсхатологически — как песнь о будущем избавлении. | Нет спора о переводе; **богословское** прочтение (новая по времени vs новая по качеству/объекту хвалы — эсхатологическая/мессианская) зависит от комментаторской традиции. |

---

## Анализ и границы допустимой формулировки

- **Допустимо утверждать:**
  - *Joy to the World* (1719) — христологический парафраз Исаака Уоттса второй части Псалма 98 (англ.) / 97 (рус., LXX), ст. 4–9, с привлечением Пс 96:11–12 (строфа 2) и Быт 3:17–18 (строфа 3).
  - Рефрен *Adeste Fideles* (`Venite adoremus Dominum`) перекликается с **Псалмом 95:6 (англ.) / 94:6 (рус., LXX, Вульгата)**, а не с Псалмом 96 (англ.) / 95 (рус.) *Cantate Domino*.
  - *Hark! The Herald Angels Sing* и *Angels We Have Heard on High* основаны на **Лк 2:13–14**, а не на Псалтири; при этом `Gloria in excelsis Deo` отражает литургическую версию, отличную от вульгатовского `altissimis`.
- **Недопустимо утверждать:**
  - Что *Joy to the World* является «дословным переложением всего Псалма 98 (97)».
  - Что *Adeste Fideles* прямо цитирует формулу «Sing to the LORD a new song» (`Cantate Domino canticum novum`).
  - Что значения терминов `למנצח`, `עלמות`, `שגיון` точно и окончательно восстановлены современной наукой.

---

## Хронология

- **1719:** Исаак Уоттс публикует *The Psalms of David Imitated* (Псалом 98, часть 2 = *Joy to the World*).
- **1739:** Чарльз Уэсли публикует *Hark! The Herald Angels Sing* (*Hymns and Sacred Poems*).
- **1740-е / 1751:** ранние рукописные копии *Adeste Fideles* (Джон Фрэнсис Уэйд; вариант `Venite adorate` → `Venite adoremus`).
- **1805 / 1842:** первые печатные фиксации французской колядки *Les Anges dans nos campagnes*.
- **1860/1862:** английский перевод Дж. Чедвика (*Angels We Have Heard on High*).
- **1907:** *Dictionary of Hymnology* фиксирует латинский текст *Adeste Fideles*.
- **2026-12-27:** верификация псалмовой основы и терминов в карточке `OTM-001`.

---

## Права, архив и публикационные HOLD

- `EVIDENCE_HOLD`: точное музыкально-исполнительское значение надписаний `למנצח`, `עלמות`, `שגיון`.
- `LOCATOR_HOLD`: прямая сверка с печатными факсимиле издания Уоттса 1719 г. и рукописью Уэйда 1751 г. не проводилась (чтение по вторичным сводкам и электронным публикациям — `READ_EXCERPTS`).
- `PUBLICATION_HOLD`: любые утверждения о «точном» переводе древних музыкальных терминов Псалтири до снятия `EVIDENCE_HOLD`.

---

## Следующее проверяемое действие

1. При подготовке публичных материалов рождественского цикла использовать таблицу нумераций MT / LXX / Синодальный / английская из этой карточки.
2. По желанию владельца — запросить сканы/факсимиле Уоттса 1719 г. (Пс 98, ч. 2) и рукописей Уэйда 1740–1751 гг. для снятия `LOCATOR_HOLD`.
3. `STOP_DISCOVERY` для текущего прохода зафиксирован: предметная цель по всем 4 пунктам задания закрыта.
