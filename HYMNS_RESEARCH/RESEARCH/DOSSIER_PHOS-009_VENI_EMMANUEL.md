# PHOS-009 — *Veni, veni, Emmanuel* («Приди, приди, Эммануил»): досье

**Кандидат:** латинский рождественско-адвентский гимн, чей текст сложился как стихотворное
переложение великих «O»-антифонов, но чья печатная история начинается только в Новое время,
а знаменитый напев — вообще не адвентский, а заупокойный троп. Случай, где почти каждый
привычный тезис при проверке распадается на две части: древнее — у антифонов, позднее — у гимна.

**Состояние карточки:** `RESEARCH_ONLY` — исследование, не пение. Трека, стилей, обложки и
генераций у карточки нет; в `data/track-catalog-v1.json` она **не** заведена, потому что
язык, объём (5 или 7 строф) и допуск добавленных строф — решение владельца. Тезисы статьи
цикла hymnsforgod проверены и частью уточнены; публикационного разрешения это не даёт
(Research closure ≠ publication approval).

**Номер карточки.** `PHOS-009` — первый свободный после `PHOS-008` (*Veni redemptor gentium*).
Проверено по фактическим файлам (`RESEARCH/`: 001, 002, 003, 004, 005, 007, 008 — файла
`PHOS-006` нет) и по реестрам (`data/source-registry-v1.json`, `data/claim-ledger-v1.json`:
максимальный ключ — `…-VRG-…`, т. е. PHOS-008). `PHOS-006` — не дыра, а **снятый кандидат**:
это были латинские переложения «Φῶς ἱλαρόν», снятые с очереди серии
(`CLM-PHOS-LATIN-MODERN`: «Кандидат PHOS-006 снят из очереди серии»); по правилу исследователь-
ского раздела сняты и `PHOS-005` (Te Deum), и `PHOS-006` (`CLM-SERIES-RESEARCH-LANE`). Значит
номер 006 задним числом не занимается: он закрыт решением, а не пропущен.

**По плану 2026-10-28 номер брать нельзя:** там значится «PHOS-008 Ефрем Сирин; PHOS-009
Амвросий; PHOS-010 кондак и канон», а фактически PHOS-008 — это уже Амвросий (*Veni redemptor*),
Ефрема в серии нет, кондак не заведён. План в этой части отстал от файлов; карточка занимает
009 по фактическому состоянию корпуса, а не по плану.

---

## 1. Кейс / объект

**Латинский текст** (пять строф; так он напечатан у Даниэля, т. II, Appendix III — `SRC-PHOS-VE-DANIEL-1844-APPENDIX`):

```text
1 Veni, veni, Emmanuel,        captivum solve Israel,
  qui gemit in exilio,         privatus Dei Filio.
     Gaude, gaude! Emmanuel      nascetur pro te, Israel.

2 Veni, O Iesse virgula,       ex hostis tuos ungula,
  de specu tuos tartari        educ et antro barathri.

3 Veni, veni, O Oriens,        solare nos adveniens,
  noctis depelle nebulas,      dirasque noctis tenebras.

4 Veni, clavis Davidica,       regna reclude caelica,
  fac iter tutum superum,      et claude vias inferum.

5 Veni, veni, Adonai,          qui populo in Sinai
  legem dedisti vertice        in maiestate gloriae.
```

**Правка 2026-12-28: «Iesse virga» была ошибкой распознавания.** Страница перечитана и сверена
построчно; Даниэль (с. 386) печатает **«Iesse virgula»**, как и ходовой текст. Расхождения с ходовой
формой остаются два, и они другие: «**Educ, et** antro barathri» (с союзом et) и «Regna reclude
**coelica**» (через oe; ходовой текст — caelica). Припев у Даниэля — с *nascetur*.

**Три свидетеля построчно.** Слева — прочитанные печатные тексты 1693 и 1844 гг., справа — то, что
поётся в карточке. Распознавание 1693 г. идёт без пробелов (OCR склеивает слова), поэтому опорные
точки — припев, союз et, написание celica/coelica/caelica и порядок строк в строфе 4.

| Место | 1693, с. 244 (MDZ, OCR) | 1844, с. 386 (Даниэль) | Карточка (поётся) |
|---|---|---|---|
| Припев | «Gaude gaude Emmanuel, **Est natus** pro te Israel» | «Gaude, gaude, Emmanuel / **Nascetur** pro te, Israel» | «Gaude, gaude! Emmanuel / **nascetur** pro te, Israel» |
| Припев в строфах 2–5 | сокращён — «Gaude, gaude, &c.» | сокращён — «Gaude, gaude, Emmanuel etc.» | выписан полностью, 2 строки |
| Строфа 2, обращение | «Veni ô Jesse virgula» | «Veni o Iesse virgula!» | «Veni, O Iesse virgula» |
| Строфа 2, конец | «Educ antro Barathri» (союза et в OCR нет) | «Educ, **et** antro barathri» | «educ **et** antro barathri» |
| Строфа 3 | «Noctis depelle nebulas / Dirasque noctis tenebras» | то же | то же |
| Строфа 4 | «Veni clavis Davidica. / Regna reclude **celica**» | «Veni clavis Davidica! / Regna reclude **coelica**» | «Veni, clavis Davidica, / regna reclude **caelica**» |
| Строфа 4, конец | «Fac iter tutum Superûm / Et claude vias inferûm» | «Fac iter tutum superum / Et claude vias inferum» | то же |
| Строфа 5 | «In **majestate gloriæ**» | «In **Maiestate gloriae**» | «in maiestate gloriae» |

Что из таблицы следует для публикации: (1) поётся форма Даниэля/ходовая, а не 1693 г., и это надо
называть так — расхождение с первым печатным свидетелем есть, оно не косметическое (припев, союз,
написание); (2) написание `caelica` — третье в ряду (1693 `celica`, Даниэль `coelica`, ходовое
`caelica`), то есть единого типографского чтения у гимна нет вовсе; (3) в 1693 г. припев в строфах
2–5 не выписан, в карточке он выписан — это современная практика, а не цитата.

**Даниэль сам говорит, где кончается Средневековье (прочитано 2026-12-28).** В предисловии к тому II
он объясняет устройство приложения дословно: «Appendix denique continet tum corollarium carminum e
medio quod vocatur aevo oriundorum, quae utrum sacrum usum obtinuerint nec ne incertum est; tum
delectum carminum quae post restaurationem sacrorum in ecclesia Romana nata sunt». То есть приложение
делится надвое: сперва средневековые песни с неясным богослужебным употреблением, затем — гимны,
возникшие **после Реформации**. Наш гимн стоит третьим номером, в самом начале, то есть в **первой
части второго отдела**: для Даниэля это не средневековый текст, а песнь Нового времени. Это
напечатанная классификация, а не наша догадка, и она согласуется с датировкой «ранее 1693 г.
не засвидетельствован».

**И сразу отрицательный результат, который важнее положительного.** Там же Даниэль пишет: «Reliqui
libri qui mihi ad manum erant, uno excepto, commemorati sunt in Prolegomenis Tomo primo praemissis».
Пролегомены тома I (1841) прочитаны: перечень «Subsidia litteraria quae hymnos collectos et
explicatos continent» идёт номерами I–XVII и заканчивается «Lateinische Anthologie» Керлайна
(Франкфурт, 1840). Последний поздний сборник в этом перечне — Walraff, «Cantus hymnorum sacrorum»
(Кёльн, 1806), о котором Даниэль прямо говорит, что он полезен тем, «qui in hymnis, quos post
Lutheri aetatem protulit ecclesia, cognoscendis studia posuerunt», то есть именно для гимнов после
Реформации. **«Psalteriolum cantionum catholicarum» в перечне отсутствует.** Значит ходовая формула
«Даниэль перепечатал текст Псалтериолума 1710 г.» его собственным аппаратом **не поддержана**:
тексты совпадают, а передачи не засвидетельствовано. Писать надо: «тот же пятистрофный текст, что
известен по Псалтериолуму; Даниэль источника не называет».

**И заодно снят спор о странице (2026-12-28).** В записях было две версии: «с. 336» (по указателю Даниэля) и
«с. 386» (по колонцифре, прочитанной в OCR). Перечитанный разворот решает вопрос в пользу 336: перед
номером III колонцифра читается «886», а дальше в том же приложении идут номера IX–XVIII на с. 339–349
и номера XXVII–XXXIV на с. 381–389. При чтении 336 последовательность номеров и страниц монотонна; при
386 номера XXVII–XXXIV оказались бы раньше третьего, чего быть не может. Прежнее «на с. 336 стоят
секвенции» опиралось на номер CCLXXIV в тексте, то есть на нумерацию, а не на чтение колонцифры.
Локатор остаётся машинным: глазом по изображению страница не сверялась.

**Но одну подсказку о своём источнике Даниэль всё же даёт (прочитано 2026-12-28).** Над приложением
к тому II стоит примечание о звёздочках:

> «Carmina uno asterisco signata leguntur in Breviariis hodiernis, quae duobus in Missalibus ecclesiae
> Gallicanae recentioribus …»

То есть помеченные звёздочкой стихотворения стоят в тогдашних бревиариях, а прочие — в «двух
новейших миссалах Галликанской церкви». Наш гимн (номер III) **звёздочки не имеет** — в отличие от
номеров I и II. Значит Даниэль собственным аппаратом не относит его к бревиарным текстам и указывает
для незаименованных вещей класс источника: *recentiores Missales ecclesiae Gallicanae*. Это первый
ключ к вопросу «по какому источнику Даниэль напечатал текст», и идёт он от самого Даниэля.

Оговорки обязательны: фраза в OCR обрывается, «quae» может относиться и к незаименованным
стихотворениям, и ко всей подборке; самих миссалов Даниэль не называет, и мы их не отождествляли.
Гипотеза «текст взят из галликанского миссала» — именно гипотеза, и она **не** сливается с историей
напева: «French Missal, Lisbon» у Гелмора — отдельный вопрос, связь не установлена.

**1693 г. прочитан — 2026-12-28.** Мюнхенский центр оцифровки (MDZ) выложил экземпляр Баварской
государственной библиотеки (`bsb10261880`, шифр Asc. 1437) с постраничным OCR, отдаваемым через IIIF
(`https://api.digitale-sammlungen.de/ocr/bsb10261880/276` — с. 244). Гимн стоит там **№ 2 в разделе
«Cantiones Sacrae. Pro Adventu»** и занимает ровно одну страницу:

```text
Veni, veni Emmanuel. Captivum solve Israël,
Qui gemit in exilio Privatus Dei filio:
Gaude gaude Emmanuel, Est natus pro te Israel,
2. Veni ô Jesse virgula Ex hostis tuos ungula …
     Gaude gaude Emmanuel, &c.
3. Veni, veni ô Oriens …    4. Veni clavis Davidica …    5. Veni, veni Adonai …
```

Что это даёт по существу:

- **припев 1693 г. — «Est natus pro te Israel»**, то есть *est natus*, а не *nascetur*. Это первое
  печатное чтение, и оно совпадает с тем, что Феннер читает на воспроизведении 1710 г. (Fig. 4b);
- **пять строф** в порядке Emmanuel → Jesse → Oriens → Clavis David → Adonai; Sapientia и Rex gentium
  отсутствуют, то есть пятистрофная форма не «обрезанный семистрофный перевод», а исходная печатная;
- припев выписан целиком только в первой строфе, в строфах 2–5 стоит отсылка «Gaude, gaude, &c.»;
- **каждая строфа начинается словом «Veni»** — акростиха S-A-R-C-O-R-E в напечатанном гимне нет вовсе,
  и это уже не рассуждение о замысле, а вид страницы.

Оговорка, которую нельзя терять: прочитан **OCR**, а не глазная сверка с изображением. В той же строке
OCR ошибается на соседних словах («Jeffè» вместо «Jesse», «cludecelica» вместо «reclude caelica»),
поэтому «Est natus» — сильное, но всё же машинное чтение; оно подтверждается независимым
воспроизведением Феннера, и этого достаточно, чтобы назвать чтение *est natus* печатным чтением 1693 г.,
но не достаточно, чтобы закрыть `RIGHTS_HOLD` на перепечатку страницы (`SRC-PHOS-VE-MDZ-1693-OCR`).

**Красная команда по этой же находке (2026-12-28).** Что могло бы опрокинуть вывод — и что из этого
проверено:

- **Две независимые машинные передачи одного экземпляра.** Строка припева приходит из двух разных
  OCR-проходов MDZ: поисковый индекс отдаёт «Gaude gaude Emmanuel, Est natus pro te Ifrael,»
  (сниппет при запросе `q=Gaude`), постраничный hOCR — ту же строку. Это не независимые свидетели
  текста (скан один), но независимые проходы распознавания: одна и та же ошибка в обоих маловероятна.
- **Глазная сверка в песочнице невозможна** — не по лени: изображение с. 244 (IIIF) не загружается
  в рабочее пространство, а OCR — единственный текстовый канал. Поэтому шаг остаётся открытым и
  записан как открытый, а не как выполненный.
- **Дата и импринт — из каталога, не с титула.** Оба титульных листа гравированные: OCR читает
  «HOROLOGIVM JUVENTVTIS … Apud Joannem … Deierlein» и «Anno», но год распознаётся мусором
  («Anno2002», «Anno1692» на разных листах). Поиск «Westphaliae» по тексту книги не даёт ничего —
  выходных данных в наборе нет. Значит 1693 г. держится на каталоге BSB и Google, а не на
  прочитанном титуле; это надо помнить, если когда-нибудь появится «1692».
- **Другое издание того же сборника** (в литературе упоминаются два тиража 1693–95) в MDZ не
  найдено: поиск по «Triplex Horologium» даёт один объект, `bsb10261880`. Проверка второго тиража —
  не сделанное, а открытое.

Метр — четыре строки по восемь слогов (88.88) плюс двухстрочный припев 88; рифма парная.
Источник: *Psalteriolum Cantionum Catholicarum*, 7-е изд. (Кёльн, 1710), с. 269; текст
перепечатан Даниэлем (*Thesaurus Hymnologicus*, 1844) — оба издания в работе
**не открыты**, текст читается по воспроизведениям с точным локатором (`SRC-PHOS-VE-PSALTERIOLUM`,
`SRC-PHOS-VE-DANIEL-1844`). Семь строф — только с 1874/1878 у Йозефа Германа Мора
(`SRC-PHOS-VE-MOHR`).

**Предмет проверки — не текст, а цепочка тезисов** статьи цикла hymnsforgod
(`SRC-PHOS-VE-HYMNSFORGOD-ARTICLE`, файл 21 997 байт, прочитан целиком): датировка антифонов,
шифр рукописи, история *Psalteriolum*, появление строф Sapientia/Rex, раздельные даты
*Hymnal Noted*, переводы Неэла / Коффина / Нокса, «французский миссал в Лиссабоне»,
Берри 1966 и русский текст.

**Что здесь принципиально.** Гимн, который поют как «древний», древен только в своих
антифонах. Метрический латинский текст впервые виден в 1693 и 1710 годах; английский
перевод — 1851; полный семистрофный английский — 1939; напев — заупокойный троп XV в.,
найденный в 1966 году. Каждый шаг датируется отдельно, и ни один из них не является
«средневековым гимном целиком».

---

## 2. Проверяемый вопрос

1. Верно ли, что семь великих антифонов датируются (предположительно) VIII в., а древнейший
   полный список — BnF Latin 17436 (IX в.)? Каков шифр и датировка по каталогу BnF?
2. Верно ли, что *Triplex Horologium Juventutis Studiosae* (1693) — более ранний след, что
   первое издание *Psalteriolum* (Кёльн, 1633) утрачено, а 7-е издание (Кёльн, 1710) даёт пять
   строф без Sapientia и Rex; и что тезис «впервые издан в 1610» неверен?
3. Верно ли, что строфы Sapientia и Rex gentium вместе с припевом *Mox veniet Emmanuel* впервые
   появляются у Мора (*Cäcilia* 1874; повторено в *Cantiones Sacrae* 1878) и что в 1710 их нет?
4. Верно ли, что *Hymnal Noted*, часть II, имеет раздельные даты: слова 1855, музыка 1856 —
   и что текст там уже в редакции Неэла?
5. Верно ли, что Неэл в 1851 г. переводил по Даниэлю 1844 (страница не подтверждена) и что в 1851 стоит
   «Is born for thee», а в ревизии 1855 — «shall be born»?
6. Какова роль *Hymns Ancient & Modern* (1861); что именно принадлежит Коффину (1916); верна
   ли превосходная степень «Нокс, *Westminster Hymnal* 1939 — первый полный одноавторский
   семистрофный перевод»; и верен ли тезис «первый полный семистрофный английский перевод —
   1940»?
7. Существует ли «French Missal, Lisbon» — и что можно утверждать о напеве по письменным
   источникам (Берри 1966; BnF Latin 10581)?
8. Что именно говорит единственный первичный русский свидетель (baptist-volga.ru, 19.12.2018),
   где он ошибается, и в каком отношении HolyChords № 31471 и № 25380?
9. Есть ли в `RUSSIAN_BAPTISTS_ARCHIVE` более ранние свидетели русского евангельского пения
   этого текста?

---

## 3. Первичные источники и локаторы

### 3.1. Антифоны и рукопись

| Что | Локатор | Класс / доступ |
|---|---|---|
| Шифр и датировка BnF Latin 17436 | BnF, Archives et manuscrits, notice `ark:/12148/cc346914` | A1 / `CATALOG_ONLY` (`SRC-PHOS-VE-ANTIPHONS-BNF17436`) |
| Антифоны на л. 36, «Antiphonae majores in Evangelio» | Fenner, «O come, O come, Emmanuel», разд. I | B1 / `PARTIAL_OBJECT` (`SRC-PHOS-VE-HYMNOLOGY-ARCHIVE`) |
| Галлика-факсимиле кодекса | `gallica.bnf.fr/ark:/12148/btv1b8426787t` | ссылка, не открывалась |
| **История и число антифонов по церквам; первое печатное обсуждение акростиха** | Everard Green, «On the words “O Sapientia” in the Kalendar», *Archaeologia* 49 (1885), с. 217–225 | A1 / `PARTIAL_OBJECT`, **прочитано 2026-12-28** (`SRC-PHOS-VE-GREEN-1885`) |

**Что подтверждает каталог BnF дословно** (`ark:/12148/cc346914`):

> «Latin 17436 • Compiègne 53 (ancienne cote BN) • Graduale (1-30v) et antiphonarium
> (31v-107v) [Antiphonaire de Charles le Chauve]. … **860-877**. Bibliothèque nationale de
> France. France (Saint-Médard de Soissons?, école palatine) … 109 feuillets … Compiègne :
> Ex-libris "Monasterii Compendien. S. Mauri" … remis à la BnF en 1803.»

Три вывода, и все три важнее, чем просто «IX век»:

1. **Шифр подтверждён**: Latin 17436, антифонарий на л. 31v–107v, происхождение —
   Сен-Медар де Суассон, употребление — Сен-Корнель де Компьень.
2. **Датировка каталога точнее, чем «IX в.»**: 860–877, то есть вторая половина IX в.,
   с привязкой к дворцовой школе Карла Лысого. Писать «IX век» можно, но каталог даёт вилку,
   и она совпадает с датировкой добавленной секвенции к освящению дворцовой капеллы 5 мая 877 г.
3. **Каталог не называет кодекс «Liber Responsalis св. Григория»** — это формулировка
   гимнологической страницы. Псевдо-Григориев «Liber responsalis» — отдельный текст,
   и утверждать, что перед нами именно он, каталог не даёт.

Л. 36 с антифонами каталог BnF в прочитанной части описания не упоминает; фолиация и
заголовок «Antiphonae majores in Evangelio» держатся на описании Феннера и на блоге
Scola Metensis (`SRC-PHOS-VE-HYMNOLOGY-ARCHIVE`), то есть на B1. Факсимиле не открывалось:
`LOCATOR_HOLD` на фолиацию.

**Сколько антифонов в кодексе — расходятся сами описания.** Феннер: «The antiphons appear on
folio 36 in the traditional order, **plus two additional antiphons**, "O virgo virginum" …
and "Orietur sicut sol Salvator mundi"» — то есть девять. Scola Metensis: «On trouve aussi
**huit** antiphonae maiores dans … l'antiphonaire dit de Compiègne». Hartker, St. Gallen 390 —
двенадцать (по описанию Феннера; сам кодекс не открывался).

**И это не порча описаний, а история текста.** Число «семь» — не исконное, а римское:
в римском бревиарии поются семь антифонов с 17 по 23 декабря, а англосаксонская практика
добавляла восьмой, «O virgo virginum», и он есть в *Hymnal Noted*, ч. II. Общество гимнологов
(Покни, 1970) прямо пишет: «The original source of the text is a series of **eight** antiphons
sung before and after the Magnificat … in the second part of Advent» и далее: «In this Latin
metrical version there are only **five** verses with the refrain, whereas the original antiphons
are **eight** in number» (`SRC-PHOS-VE-HYMNSOCIETY-T34`). Отсюда три разных счёта, и все три
верны для своей традиции: 7 (римский бревиарий), 8 (с «O virgo virginum»), 9 (с «Orietur sicut
sol»).

Значит «древнейший полный список семи» — формулировка неточная, и неточна она дважды. Правильно:
**древнейший известный список полной серии великих антифонов — BnF Latin 17436 (860–877), где
к семи римским добавлены ещё антифоны**, и «семь» — это более поздняя римская нормализация
счёта, а не число, засвидетельствованное кодексом IX в.

**Акростих SARCORE → *ero cras*: свойство букв, а не документ о замысле (добавлено 2026-12-28).**
Начальные буквы семи обращений дают S-A-R-C-O-R-E (Sapientia, Adonai, Radix, Clavis, Oriens, Rex,
Emmanuel), а в обратном порядке, от 23 декабря к 17-му, — E-R-O C-R-A-S, «буду [там] завтра».
**Грин, 1885: первоисточник акростиха найден (прочитано 2026-12-28).** Эверард Грин прочёл свой
доклад в Обществе антиквариев 11 декабря 1884 г.; в печатном виде — *Archaeologia* 49 (1885),
с. 217–240. На с. 223, прим. a он печатает колонку букв и выводит из неё слово:

> «If the first letter after each O, of the Gregorian O's, is read in the inverse order, that is
> upwards, the words *Ero cras* are formed, which gives not a little colouring to the words “cras”
> and “crastina”, which occur eighteen times in the Breviary Services for the Vigil of Christmas
> in the Roman Breviary.»

Ниже — сама колонка: S (apientia), A (donai), R (adix), C (lavis), O (riens), R (ex), E (mmanuel) —
«Ero Cras». Это и есть то место, на которое ссылается Берджерт (1921, с. 63), и теперь оно
прочитано напрямую. Значит «первое печатное обсуждение акростиха» датируется 1884/85 г., а не
«началом XX в.».

**Оттуда же — числа и датировка, которые раньше шли по вторичным.** На с. 220–221 Грин перечисляет
бревиарии: **семь** (Рим, Лион, Тулон, Прага; бенедиктинцы, картузианцы, цистерцианцы, норбертинцы,
францисканцы, доминиканцы, кармелиты), **восемь** (Анжер, Лангр, Суассон, Труа, Безансон, Байё,
Реймс, Орлеан, Руан, Париж, Санта-Джустина в Падуе), **девять** (Сиена, Кутанс, Отён, Вьен, Тур,
Фрежюс, Лизьё, Ле-Ман, Амьен, Аррас, Авранш, Санс, Осер), **двенадцать** (Чивидале, Аквилея,
Бамберг, Фрайзинг, Аугсбург, Льеж, Констанц, Регенсбург, Зальцбург). Восьмой антифон, «O Virgo
Virginum», он возводит к Мецкому антифонарию у Амалария (до 820), отмечает, что Пий V его исключил,
а в 1725 г. он вернулся как антифон праздника Expectatio. Датировку он даёт не «конвенцией VIII в.»,
а двумя опорами: антифон «O Clavis David» упомянут в житии Алкуина (ум. 804) — значит до 804 г.; а
сведение о семи антифонах «Григорий положил в антифонарий» идёт от Одерика Сиенского (1213).

**Сверх семи: полный инвентарь Грина (с. 226–229).** Кроме семи григорианских и «O Virgo Virginum»
Грин описывает ещё одиннадцать великих «O», бытовавших в отдельных церквах: «O Gabriel» (антифон
Благовещения), «O Rex Pacifice», «O Jerusalem», «O Mundi Domina» (её пели в сочельник, у кельтских
народов ночь называлась «Night of Mary»; в Чивидале после «Liber Generationis» и перед *Te Deum*),
«O Thoma Didyme» (XIII в., праздник 21 декабря, в Солсбери — на обеих вечернях), «O Summe Artifex»
(Льеж, «двенадцатый великий O», пелся 23 декабря), «O Beata Infantia» (Бек, Лир, Клюни, Корби и
Кентербери при Ланфранке — вместо «O Mundi Domina»). Во французских бревиариях с 1680 г. —
ещё пять: «O Sancte Sanctorum», «O Pastor Israel», «O Bone Pastor, qui requiris», «O Bone Pastor,
visita», «O Domine, fac mirabilia» (Париж, Отён, Вьен, Тур, Фрежюс, Лизьё, Ле-Ман, Амьен, Аррас,
Суассон, Авранш). Итого восемнадцать текстов — то есть «великие антифоны» это не фиксированная
серия, а род, внутри которого серии разные.

**Кто запевал (с. 231–232).** Грин собирает уставные рубрики, и они куда конкретнее, чем
«антифоны пелись». Солсбери: «Septimo decimo Kalendas Januarii semper incipietur Antiphona O
Sapientia. Excellentior persona quæ in choro præsens fuerit incipiat Antiphonam», а следующие
антифоны запевались «gradatim per singulas personas descendendo» — от старшего к младшему. Флёри
(по Мартену): аббат, приор, огородник, келарь, казначей, препозит, библиотекарь, «magister operis».
Руан (Поммере, 1686): канцлер, декан, кантор, казначей, архидиакон Вексена, большой архидиакон
города, старший канон, архиепископ. Анжер (церемониал 1731): «maître-école», два архидиакона,
казначей, кантор, большой архидиакон, декан, епископ (ему — «O Bone Pastor»). Грин тут же
иронизирует: огороднику — «O Radix Jesse», казначею почти везде — «O Clavis David», а в Анжере
епископу достаётся «O Bone Pastor visita gregem».

**«O» как повод к трапезе (с. 233–234).** В статутах собора Св. Павла есть глава «De faciendo O»:
новый резидент обязан сам запевать свой «O» и после повечерия угощать весь хор, «et non cenantibus
species tripartitas ter ministrare, cum cervisia in principio … et igne bono per medium domus».
Сарумский статут 1224 г. переносит выпивку из частных домов каноников в общее место «in inceptione
antiphonarum … quæ incipiunt per O». В «Rites of Durham» — «a sollemne banquett of figs and
reysinges, aile and caikes … a scholasticall and moderat congratulacion». В Бери-Сент-Эдмундс
питансов было девять (день до и день после серии плюс семь «O»), и о должностном лице говорили
«facere suum O». В Париже, когда пели «O» при *Magnificat*, звонили в колокол.

Все эти подробности — из уставов XII–XV вв. и из литургистов XVII–XVIII вв., как их цитирует Грин;
это быт, а не происхождение текста, и в narration они годятся только как фон.

**Приложение F: тот самый гимн — и уже с указанием на Даниэля (с. 239–240).** Грин печатает наш текст
целиком в пятистрофной форме, с припевом «Gaude, gaude, Emmanuel / Nascetur pro te, Israel», и
сопровождает его замечанием:

> «Daniel, in his Thesaurus Hymnologicus (1855, tom. ii. p. 336) gives the following sequence or
> hymn, which is little more than a versification of five of the Great O's of the Roman Church.
> If two verses are wanting, viz., the O SAPIENTIA, and the O REX GENTIUM, is a question. At
> present, the history of this sequence or hymn seems to be unknown, but it has been ascribed to
> the thirteenth century.»

Это важная дата в нашей собственной истории вопроса. Пятистрофность и связка «текст → Даниэль,
т. II, с. 336» стоят в печати **в 1885 г.**, за тридцать шесть лет до Берджерта 1921 г.: не мы
впервые заметили недостачу двух строф и не мы впервые назвали печатного свидетеля. Формулировка
«приписывается XIII веку» тоже старше Берджерта — она проходит через весь XIX век. Грин ссылается
на издание 1855 г., но страница та же (336), то есть это тот же набор, а не другой гимн; строфа III
у него напечатана с чтением «Dirasque **noctis** tenebras».

**Английская линия до Неэла (с. 235–240).** Грин показывает, что английский стихотворный ряд из
великих «O» существовал задолго до 1851 г.:

- **Harleian MS 45** (приложение E): латинский текст восьми сарумских «O» с метрическим английским
  переводом каждого — «O Sapiencia of ye fader surmountyng all thyng, / Procedyng from his mowth his
  hestis to fulfill…»; есть и «O Virgo Virginum». Восемь отдельных антифонов, перевод анонимный.
- **Harleian MS 1706** (приложение D), метрический календарь, приписываемый Лидгейту: «XVII. Kl.
  Thy worthy swete songe O sapience».
- **Обри** (1686–7) о западном обычае: «O Sapientia (Decemb. 16) is a great day observed by the
  Schoole-boies».
- **Ньюмен**: *Loss and Gain* (1853) заканчивается цитатой четырёх великих «O»; в письме Пьюзи
  (1866, с. 123) — «the great Antiphons, the heralds of Christmas» (эту формулу Турстон в 1905 г.
  и вынесет в заглавие своей статьи).
- Лекции Чарльза Уэста (Lumleian Lectures, 1871) заканчивались двумя «O».

Отсюда практическое следствие для § «первый перевод»: «Неэл первым переложил антифоны английским
стихом» в общей форме неверно; верно — «первым сделал из них один гимн».

**Где великих «O» нет и где их отменили (с. 236).** Грин фиксирует границу обряда: «in the Mozarabic
Breviary and in the Ambrosian Breviary … no great O's are to be found». В бревиарии Киньонеса (1535)
антифонов нет вовсе, в позднейших изданиях осталось три (O Oriens на утрене, O Rex Gentium на
хвалитнах, O Emmanuel на вечерне) — и эту книгу Пий V отменил буллой «Quod a nobis postulat» 25 июня
1568 г. Там же — замечание о напевах: распев семи «O» в Ратисбонском весперале «probably the most
pure» и «differs but little» от Мехлинского, а Мехлинский английские антикварии знают по
«Musical Accompaniment to the Hymnal Noted» Гелмора. Это про распевы самих антифонов, не про
VENI EMMANUEL, — но показывает, как рано книгу Гелмора стали читать как источник распевов.

**Турстон, 1905: то самое место, на которое ссылается Берджерт — прочитано.** Статья, которую
Берджерт цитировал, найдена: **Herbert Thurston, S.J., «The Great Antiphons, Heralds of Christmas»,
*The Month*, vol. CVI, no. 498 (декабрь 1905)**, с. 625. Турстон разбирает акростих сам:

> «A curious point which occurs for discussion in connection with the “Great O's” is the acrostic,
> which, as various keen-eyed commentators have pointed out, is formed by the Roman set of seven
> antiphons taken in their inverse order … If we look at the initial letters which follow the O and
> read them upwards we obtain the words ERO CRAS, which may be translated: “I shall be (with you)
> to-morrow.” Was this acrostic intentional? … I am tempted to believe that the effect may very
> probably have been designed.»

Довод «за» у него не тот, что у Феннера: не «средневековые авторы любили акростихи» вообще, а
конкретно Эннодий и Седулий плюс рунические подписи самого Киневульфа (имя «Kynwulf» в четырёх
поэмах). То есть Берджерт в 1921 г. спорит именно с Турстоном, и теперь обе стороны прочитаны, а не
пересказаны через Феннера.

**Календарная заметка: почему 16 декабря (Турстон, с. 617–618).** Турстон открывает статью именно
с этого: «There is, in fact, nothing in the existing English Book of Common Prayer to throw any light
upon this mysterious phrase O Sapientia. It is really an accidental survival of an entry in the old
Sarum Calendar … The words O Sapientia are simply the initial words of the first antiphon of the
series». Число объясняет дату: Сарум и Йорк знали **восемь** антифонов и начинали 16 декабря; Рим
знает семь и начинает 17-го; в Аррасе, Отёне, Кёльне, Ле-Мане, Сансе, Сиене, Туре — девять, у
некоторых двенадцать. Это же место показывает, чего стоит наша опора на Грина: Турстон прямо
предупреждает, что сводку Грина надо сверять с Гротефендом (*Zeitrechnung*, i. 140, iii. 203) —
«The statements made by these authorities are not always in entire agreement».

**Что Турстон даёт сверх Грина по тексту и по составу.** Он печатает все семь антифонов в переводе
**кардинала Ньюмена** («O eternal Wisdom which proceedest from the mouth of the Most High…»), с его
же передачей «expectatio» как «the gatherer», и отделяет первичную серию от добавочных: семь —
те, «which … alone appear in the *Liber Responsalis* attributed to St. Gregory» и потому одни
остались в римском бревиарии, а «O Virgo Virginum» (антифонарий Амалария Мецкого, ок. 820),
«O Rex Pacifice», «O Jerusalem», «O Mundi Domina», «O Gabriel» — «apparently, subsequent imitations»,
но ранние, потому что их тоже использует Киневульф. Иллюстрация того, что значило пение антифонов:
рассказ Беды о Кеолфриде, который после мора велел петь псалмы без антифонов, неделю плакал и
вернул их.

**Откуда взялся довод о Киневульфе.** Он не Турстона: это открытие **A. E. Cook** (Yale), издание
«Христа» 1900 г. — «the first division or canto of the poem is seen to be founded almost exclusively
upon the text of the “Great O's”, which are simply paraphrased one after another». Турстон его
пересказывает и делает вывод о датировке.

**Издание Кука открыто (2026-12-28).** Прежде довод о Киневульфе стоял в досье как пересказ Турстона.
Теперь прочитано само издание: **Albert S. Cook (ed.), *The Christ of Cynewulf* (Boston: Ginn, 1900)**,
введение, с. lxxxi–xcvii, и таблица дат. Кук пишет прямо:

> «It is true that Part I, being based upon a series of Antiphons, is essentially lyrical in character,
> and the only unity demanded is that secured through the character of the Advent season to which the
> Antiphons belong.»

И о поэте: «we do know that the monastic life was the natural resort of the elect souls of that age, and
that the Antiphons which he loved bear traces of monastic influence»; «would, on the recurrence of each
Advent season, join in the chanting of the Antiphons which he so aptly paraphrased». Датировка жизни у
Кука — «750 (ca.)» рождение, «825 (ca.)» смерть, рядом стоят «735–804. Alcuin's life» и «804. Alcuin dies».

Честная граница: у Кука прочитано **введение**, а не текст поэмы и не примечания; отдельного раздела с
постраничным перечнем антифонов в прочитанном не встретилось — тезис о первой части как переложении
серии стоит в разделе о композиции. То есть цитату «founded almost exclusively upon the text of the
“Great O's”» мы теперь берём у Кука, а не из пересказа Турстона; но аргументацию Кука целиком не
воспроизводим.

**Каброль, 1905: та сторона, с которой Турстон спорит — прочитана (2026-12-28).** Дом Каброль
изложил свой взгляд в том же 1905 г. в *Revue Bénédictine* («L'Avent liturgique», т. 22, с. 494–495):

> «Les grandes lignes liturgiques pour l'Avent étaient fixées dès le VIIe siècle, ou au plus tard au
> IXe. Les âges suivants ne firent que de légères additions, comme par exemple le chant des antiennes
> O, celui du Gregorius præsul ; ou de quelques hymnes ou proses.»

То есть для Каброля пение великих «O» — как раз одно из поздних «лёгких добавлений» к уже сложившемуся
Адвенту. Турстон в декабрьском номере *The Month* отвечает именно на эту фразу. Теперь датировка в
досье — не «конвенция», а спор двух текстов одного года, и оба прочитаны: Каброль (после VII–IX вв.) и
Турстон (Киневульф, Алкуин — до 800 г.). Ни одна сторона не опирается на литургический памятник,
современный событиям, поэтому наша формула остаётся «VII–IX вв., предположительно», но уже с обеими
цитатами, а не с пересказом одной.

**И у Турстона есть довод о датировке, которого нет у Грина.** Поэма Киневульфа «Христос»
развёртывает идеи четырёх великих «O» — Emmanuel, Clavis David, Oriens, Rex Gentium; отсюда: «the
Latin text of these “great O's” must have been familiar to the Anglo-Saxon poet, who probably wrote
before A.D. 800». С этим Турстон спорит с Домом Кабролем, который в *Revue Bénédictine* (октябрь
1905, с. 494) отнёс пение «O» к поздним добавлениям VII–IX вв.: «Every indication seems to me to show
that these antiphons are much older than the ninth century, and I know no valid reason for regarding
them as posterior to the rest of the Roman Antiphonary or to the time of Pope Gregory the Great
himself». Одерика Сиенского он при этом отводит как поздний авторитет: «we cannot put much trust in
so late an authority». Спор не закрыт и после 1905 г.

**Прочее у Турстона (с. 626–630), чего нет у Грина.** Вопрос, писать ли по-английски «great Oh's»,
и испанское имя праздника *Nuestra Señora de la O* (с объяснением через Толедский собор 656 г.,
перенёсший Благовещение на 18 декабря); в мозарабском обряде вместо антифонов — долгий возглас «O!»;
Гонорий Августодунский: «Septem O admirando potius quam vocando cantantur». Таблица запевания на три
церкви — Флёри, Руанский собор, Бери-Сент-Эдмундс (у Бери вместо «magister operis» —
«Guardians of the Shrine», и «Nine antiphons seem to have been sung at Bury St. Edmunds»). И счета
«за своё O» с суммами: Рамси — 5s. 2d. на пиво, рыбу, пряности и миндаль; Абингдон — 20s. за
O Radix Jesse и 30s. за O Rex Gentium; «Lignar» — 23s. 2d. за O Emmanuel; Сент-Суизин — 19s. на вино
и пряности; Вустер — доход с мельницы; Бери-Сент-Эдмундс — неопубликованное «De modo faciendi O»
(Harl. 1005, fol. 64b): 22 галлона пива в трапезной против двух в покоях приора, «smelt in pane»
третьим блюдом, общий расход £49 19s. 9d.

Феннер называет это «a clever acrostic device», но тут же фиксирует спор: довод «за» — привычка
средневековых авторов прятать акростихи (Киневульф заканчивал поэмы акростихом на своё имя),
довод «против» — формулировка Берджерта: «no ecclesiastical writer of that age [the early Middle
Ages] is known to have pointed out the acrostic in question» (Burgert 1921, p. 63 — цитируется
у Феннера; `SRC-PHOS-VE-HYMNOLOGY-ARCHIVE`, `SRC-PHOS-VE-BURGERT-1921`). Число и порядок антифонов
в рукописях разные (8–12, см. выше), и восьмой антифон ломает цепочку.

**Страница Берджерта прочитана (2026-12-28) — и цитата у Феннера стоит не там, где кажется.**
Интернет-архив (`dependenceofpart00burg`, с. 62–63), дословно: «some vigilant observers have pointed
out that the seven O's in the Gregorian order form an acrostic if taken inversely. That is, if the
initial letters of the titles following the word “O” are read upward, we obtain the words *Ero cras*».
Дальше Берджерт ссылается на Эверарда Грина (*Archaeologia*, xlix, 223, прим.) и на Турстона
(*The Month*, cvi, 625), который считает, что «the effect may very probably have been designed».
Только **после** этого идёт фраза о том, что никто из церковных писателей той эпохи акростиха не
отметил. То есть это не отрицание акростиха — он у Берджерта описан как факт, — а утверждение о
**молчании средневековых свидетелей**; современный спор о намеренности он не решает, а только
отодвигает. Довод же «против» из-за числа антифонов (8–12) принадлежит Феннеру, не Берджерту.

Отсюда две правки к прежней формулировке этого досье: (1) «Берджерт отрицает намеренность» —
неверная передача; правильно: «Берджерт отмечает, что акростих известен, но в раннем Средневековье
его никто не описал»; (2) первое печатное обсуждение «ero cras» теперь имеет имена и адреса —
Грин (1885/1886) и Турстон (нач. XX в.), оба читаются через Берджерта, но сами ещё не открыты.

Что из этого следует для публикации, дословно: писать «буквы складываются в *ero cras*; было ли
это замыслом — спорно и в источниках не решено», а не «антифоны содержат зашифрованное обещание
“Я приду завтра”». И второе, что важнее для этого досье: **в метрическом гимне акростиха нет** —
он отбрасывает Sapientia и Rex gentium, и цепочка рассыпается; Феннер так и пишет: «thus neglecting
the acrostic device and the series as a whole». Поэтому «ero cras» нельзя предъявлять как довод
о происхождении гимна: гимн его не сохраняет (`CLM-PHOS-VE-ACROSTIC-ERO-CRAS`).

### 3.2. *Psalteriolum* и «1610»

| Что | Локатор | Класс / доступ |
|---|---|---|
| Первое издание: Кёльн, 1633 | Southwell (Натаниэль Саутвелл), *Bibliotheca scriptorum Societatis Jesu* (Рим, 1676), с. 461, статья «Joannes Heringsdorf» — **цитируется** у Хамахера | A1 в цитате / `CATALOG_ONLY` (`SRC-PHOS-VE-HAMACHER-1960`) |
| 7-е изд., Кёльн, 1710, типография Фромарта | титул приведён у B. Duhr SJ, *Geschichte der Jesuiten in den Ländern deutscher Zunge*, 2 (1913), Anm. 1 — цитируется там же | A1 в цитате / `CATALOG_ONLY` |
| «старейшая из известных ныне копий — 1718, 8-е изд., Падерборн» | Hamacher, *Westfälische Zeitschrift* 110 (1960), 285 ff., прим. 33 | A2 / `PARTIAL_OBJECT` |
| Биография Херингсдорфа: р. 4 мая 1606; «Psalteriolum» 1633, «zahlreiche Neuauflagen bis 1868» | Deutsche Biographie (NDB 8, 1969, 620–621), GND 135923247 | A2 / `PARTIAL_OBJECT` (`SRC-PHOS-VE-DEUTSCHE-BIOGRAPHIE`) |
| «около 50 изданий»; список сочинений; отсылка к Хамахеру, Westfälische Zeitschrift 110 (1960), 285 ff. | там же + de.wikipedia (`SRC-PHOS-VE-DEWIKI-HERINGSDORF`) | A2 / C |

Саутвелл (1676), в передаче Хамахера:

> «*Collegit ex antiquis et novis etiam diversarum nationum melodiis ediditque Germanice et
> Latine, sub nomine omisso Psalteriolum Cantionum Catholicarum* **1633** *Coloniae et alibi
> saepius recusum*.»

Титул 1710 г. (Duhr, 1913):

> «*Psalteriolum cantionum catholicarum … Editio septima … Cui insuper in fine accessit nunc
> primum Novum et notabile Auctuarium Sirenum selectarum* (Coloniae, in officina Friessemiana
> Joannis Everhardi Fromart 1710).»

**Проверка «1610» — и она закрывается одним фактом.** Тезис «сборник впервые издан в 1610»
(так в старой редакции статьи; так до сих пор в англоязычной Википедии: «first assembled by
Jesuit hymnographer Johannes Heringsdorf **in 1610** and receiving numerous revised editions
through 1868») невозможен хронологически: **Херингсдорф родился 4 мая 1606 года**
(`SRC-PHOS-VE-DEUTSCHE-BIOGRAPHIE`: «* 4. Mai 1606 in Neuenkirchen (Melle); † 20. Februar 1665 in
Paderborn»). В 1610 ему было четыре года. Первое издание — 1633, в год, когда он был
учителем в Херсфельде. «1610» — испорченное «1633», а не дата.

**Но и «1710» требует оговорки, которой в статье нет.** Хамахер (1960) пишет, что старейшая
известная ему сохранившаяся копия — **8-е издание, 1718 г.** (Падерборн, Franz Mettemich,
24°). При этом Феннер воспроизводит страницы именно 7-го издания 1710 г. Вывод: 1710 существует
(есть воспроизведение), но утверждение «старейшая сохранившаяся копия — 1710» непроверяемо по
каталогам и противоречит Хамахеру. Правильно: «по 7-му изданию 1710 г. (перепечатано у Даниэля
1844); Гамахер в 1960 г. знал только экземпляр 1718 г.».

**Маршрут к самой книге закрыт — и это документировано.** Хамахер, который специально занимался
*Psalteriolum*, пишет о 7-м издании: «Das Büchlein selbst war nicht erreichbar» — книга была
недоступна и ему в 1960 г.; оцифровки 1710 г. в доступных каталогах нет. Поэтому 1710 г. остаётся
`ARCHIVE_HOLD` не по нашей небрежности, а по состоянию источника: `STOP_DISCOVERY` по этому
маршруту, пока не появится новый каталожный адрес.

**Новые каталожные адреса, 2026-12-28 (условие снятия `STOP_DISCOVERY` выполнено — и всё равно не чтение).**
Поиск по каталогам дал три записи, которых в досье не было; ни одна не является прочитанной страницей
1710 г., и подменять ими чтение нельзя:

| Запись | Что это | Состояние |
|---|---|---|
| **MDZ / Баварская государственная библиотека, `bsb10261880`** — экземпляр BSB (Asc. 1437), *Triplex Horologium Iuventutis studiosae* (Monasterii Westphaliae: Deierlein, 1693), 460 сканов, постраничный OCR через IIIF (`api.digitale-sammlungen.de/ocr/bsb10261880/276`) | **свидетель 1693 г., прочитанный**: с. 244 — гимн № 2 раздела «Cantiones Sacrae. Pro Adventu»; припев «Est natus pro te Israel», пять строф, акростиха нет | `PARTIAL_OBJECT` + `EXACT_LOCATOR_VERIFIED`: чтение машинное (hOCR), не глазное; шифр, год и издатель — из каталога BSB. `RIGHTS_HOLD` на перепечатку изображения сохраняется (`SRC-PHOS-VE-MDZ-1693-OCR`) |
| Google Books `bJI8AAAAcAAJ` — *Triplex Horologium Iuventutis studiosae* (Deierlein, 1693), 409 с., экземпляр Баварской государственной библиотеки, оцифровано 9 июля 2009, полный просмотр и скачивание | второй (гугловский) скан того же экземпляра: адрес на случай, если MDZ недоступен | `CATALOG_ONLY`: текстовый слой Google не отдаётся (`output=text` → HTTP 500), страница читалась по MDZ. Список частых слов этого скана содержит «eſt» — это **не** чтение припева (`SRC-PHOS-VE-TRIPLEX-1693-SCAN`) |
| Google Books `TxXvcQAACAAJ` — *Psalteriolum Cantionum Catholicarum* (Fromart, **1715**), 324 с., без просмотра | запись об издании 1715 г. — третья дата рядом с «1710» (Феннер, Duhr) и «1718» (Хамахер) | `CATALOG_ONLY`: ни титула, ни страницы; дата из метаданных каталога, а не с листа. Вопрос «какое издание видел Феннер» этим не решается (`SRC-PHOS-VE-PSALTERIOLUM-1715-GB`) |
| VD18 / Deutsche Digitale Bibliothek: *Sirenes, sive Hymnodia Sacra* (Майнц: Mayerus, 1715), 142 с., оцифровка SBB, Public Domain | это **приложение** «Auctuarium Sirenum selectarum», которое по титулу 1710 г. печаталось в конце Псалтериолума, а не сам гимн | записано, чтобы следующий агент не принял «Sirenes» за источник гимна (`SRC-PHOS-VE-SIRENES-1715-VD18`) |

Отсюда уточнение к `STOP_DISCOVERY`: маршрут «найти экземпляр **1710**» по-прежнему закрыт. Маршрут
«найти экземпляр **1693**» был открыт 2026-12-28 и в тот же день **пройден до страницы**: MDZ отдаёт
постраничный OCR, с. 244 прочитана (см. § 1). Поэтому `LOCATOR_HOLD` и `ARCHIVE_HOLD` по 1693 г. сняты,
а вопрос «`est natus` или `nascetur`» решён для 1693 г. в пользу *est natus*; открытым остаётся только
чтение страницы 1710 г. и глазная сверка OCR с изображением.

Независимое подтверждение пятистрофности и состава 1710 г. — Покни (Общество гимнологов,
Bulletin 118, 1970): «In this Latin metrical version there are only five verses with the refrain,
whereas the original antiphons are eight in number»; и там же: «Neale and Helmore had an
intermediate Latin metrical source … a Jesuit compilation made at Cologne in 1710 under the title
*Psalteriolum Cantionum Catholicarum* (Seventh edition, page 269)». Это важно для вопроса об
источнике Неэла: либо Даниэль 1844 (перепечатка того же текста), либо сам *Psalteriolum* —
в обоих случаях латинский текст один и тот же, и «перевод с Даниэля» и «перевод с *Psalteriolum*»
не противоречат друг другу, а уточняют путь.

**Припев: два чтения, и это не мелочь.** Феннер, воспроизводя страницу 1710 г. (Fig. 4b),
читает припев как «*Gaude, gaude, Emmanuel, **est natus** pro te, Israel*»; в обиходной форме,
у Неэла, у Гелмора и во всех позднейших перепечатках — «*Gaude, gaude! Emmanuel **nascetur**
pro te, Israel*». Разница смысловая: «родился» и «родится». **Проверено 2026-12-27:** латинский свидетель
XIX в. — Даниэль, т. II, Appendix III — даёт «**Nascetur** pro te, Israel», то есть форма «nascetur»
стоит не только в 1710 г. и не является позднейшей правкой Неэла.

**Проверено 2026-12-28, и это меняет расстановку.** В первом печатном свидетеле — 1693 г., с. 244 —
припев читается «**Est natus pro te Israel**». Значит картина такая:

| Свидетель | Чтение | Что это значит |
|---|---|---|
| *Triplex Horologium* 1693, с. 244 | *Est natus* | **первое печатное** чтение; прочитано (OCR) 2026-12-28 |
| *Psalteriolum* 1710, с. 269 (воспроизведение Феннера, Fig. 4b) | *Est natus* | согласуется с 1693 г.; сама страница не открыта |
| Неэл 1851, с. 119 | «Is born for thee» | перевод *est natus* — точен |
| Даниэль 1844, Appendix III | *Nascetur* | латинская правка XIX в.: будущее время вместо совершённого |
| *Hymnal Noted* 1855, *Hymns A&M* 1861 и далее | «Shall be born» / «shall come» | будущее время входит в гимническую традицию |

То есть *nascetur* — не «форма 1710 г.», а **редакторская форма XIX в.**, из которой выросла вся
позднейшая англоязычная и русская традиция. Отсюда выбор для поющей карточки перестаёт быть
спором равных опор и становится выбором позиции:

- **`est natus`** («родился») — чтение обоих латинских печатных свидетелей (1693, 1710) и перевода Неэла 1851 г.;
- **`nascetur`** («родится») — чтение Даниэля 1844 г. и всей гимнической традиции, включая русский текст,
  который восходит к английскому Нила/Гелмора.

Поющая карточка проекта сейчас использует «nascetur». Это защитимо как следование традиции, из которой
вышел русский текст, но не как «текст 1693/1710 г.»; если карточка хочет стоять на первом печатном
свидетеле, припев должен быть «*Gaude, gaude! Emmanuel est natus pro te, Israel*». Решение остаётся
за владельцем, но теперь оно документируется, а не гадается (`CLM-PHOS-VE-REFRAIN-VARIANT`, `CLM-PHOS-VE-1693-PAGE-TEXT`).

### 3.3. Мор: строфы Sapientia и Rex

| Что | Локатор | Класс / доступ |
|---|---|---|
| *Cäcilia* (1874) — первые две дополнительные строфы | Fenner, разд. IV; подтверждено Old Roman (2026) | B1 |
| *Cantiones Sacrae* (1878): семь строф в порядке антифонов, гимн № 36 «Veni, o Sapientia», с. 82–83; припев «Gaude, gaude, o Israel! Mox veniet Emmanuel» | **скан Internet Archive `CantionesSacrae`, текстовый слой прочитан 2026-12-27** | A1 (`SRC-PHOS-VE-MOHR-1878-SCAN`) |

**Скан 1878 г. открыт, импринт снят с титула.** Издание оцифровано (University of Virginia,
Internet Archive `CantionesSacrae`), и титул читается:

> «CANTIONES SACRAE … ARRANGED FOR FOUR MIXED VOICES … **RATISBON, NEW YORK & CINCINNATI,
> FREDERICK PUSTET, 1878**. London: BURNS & OATES, 17, Portman St. … Dublin: M. H. GILL & SON».

То есть «London 1878» в описаниях Феннера — строка **агентов**, а не место издания; спор
«London или Pustet» снят: печатал Pustet, Лондон и Дублин — продавцы. На обороте титула:
«Entered … in the year 1874, by Erwin Steinback, of the firm of Fr. Pustet» — след связи
с изданием 1874 г., но не доказательство первенства *Cäcilia*.

**Второй скан тех же страниц — 2026-12-28, MDZ.** Тот же сборник оцифрован Баварской библиотекой
(`bsb11374120`, шифр Liturg. 864 s#Beibd.1, 442 скана) с постраничным OCR. Гимн — **№ 36**, сканы
92–93 (печатные с. 82–83, номера в серии `[288.]`–`[289.]`), и он даёт то, чего не было видно
в тексте интернет-архива:

- на с. 82: строфы 1–4 — Sapientia («Quae hic dispónis ómnia, Viam prudéntiae…»), Adonai, Jesse virgula, Clavis Davidica;
- на с. 83: строфы 5–7 — Oriens, Rex gentium («Ut salves tuos fámulos Peccáti sibi conscios!»), Emmanuel;
- припев в нотации: «Gaude, gaude, o Israel! **Mox vé-niet Emmánuël**», с репризами 1–4 и 2–4;
- над заголовком стоит «**1625**» — и это **не дата Мора**: он умер в 1892, книга 1878 г.

Что такое «1625», из страницы не видно: в певческих сборниках число после заголовка обычно
обозначает источник напева или текста, а не год издания. Предисловия в книге нет — она начинается
сразу с нот. Пока это **открытый вопрос, а не датировка гимна**: если бы у Мора был печатный
источник 1625 г. с семью строфами, он стоял бы раньше 1693 г., но следов такого издания нет,
а Псалтериолум начинается с 1633 г. Вопрос записан, чтобы следующий агент не прочитал «1625»
ни как дату Мора, ни как дату гимна (`CLM-PHOS-VE-MOHR-SEVEN-STANZAS`).

*Проверено в тот же день, и это сужает вопрос.* «1625» стоит в книге **не только** над нашим гимном:
на с. 23, над «Adoro te devote III», — то же число. Значит это не заявление о нашем гимне, а
**книжная конвенция** (вероятно, год источника напева или гармонизации). В «Manuale cantorum»
(Регенсбург, 1878) — томе, к которому *Cantiones sacrae* служит четырёхголосным приложением, —
таких дат нет вовсе; предисловия с легендой нет ни там, ни здесь. Поэтому: `STOP_DISCOVERY` на
разгадку «1625» до появления экземпляра с легендой или справочника по немецким католическим
певческим сборникам — тратить проходы на это число больше не нужно.

**Что это за книга — читается в предисловии.** *Cantiones sacrae* — четырёхголосная (она же
органная) версия латинских песнопений из **четвёртой части «Manuale cantorum»** Мора; там же
сказано, что часть номеров гармонизовал семинарский преподаватель П. Пиль (они помечены звёздочкой).
«Manuale cantorum» (Регенсбург–Нью-Йорк–Цинциннати: Pustet) — выписка из официальных хоровых книг
Рима с собранием 170 латинских песнопений. Это объясняет и характер сборника, и то, почему в нём
нет ссылок на источники: это практическая книга для хора, а не учёное издание.

**Припев — закрыто сканом.** В гимне № 36 припев напечатан так:

> «Gaude, gaude, o Israel! **Mox veniet** Emmanuel».

Оба прежних описания были правы наполовину: Феннер верно назвал новый конец («Mox veniet
Emmanuel»), воспроизведение у hymnsandcarolsofchristmas.com сохранило старую первую половину
(«Gaude, gaude») и подставило старый конец («nascetur pro te, Israel»). Смысл правки Мора:
вместо «родится для тебя, Израиль» — «скоро придёт Эммануил», акцент с рождества сдвинут
на пришествие. Припев виден дважды — в нотации («gau-de, o I-sra-el! Mox …», затем
«2—4. gau-de, o I-sra-el! Mox …») и в подтекстовке строф («— Gaude, etc.»).

**Что скан добавляет к тексту.** Строфы 5–7 на с. 83 читаются полностью; видны две правки
Мора против формы 1710 г.:

- строфа об Oriens: «Dirasque **mortis** tenebras» вместо «dirasque **noctis** tenebras»
  (Мор правит текст последовательно, вместе с припевом и порядком строф);
- строфа о Rex gentium: «Veni, Redemptor **hominum**» — в перепечатках чаще «omnium».

Заголовок гимна в издании — **«Veni, o Sapientia»**, а не «Veni, veni, Emmanuel»: название дано
по первой строфе переставленного порядка. Йозеф Герман Мор (1834–1892) — немецкий католический
гимнограф; в этом издании он подписывает предисловие «J. Mohr, S. J.».

**Припев Мора — конфликт двух описаний, не факт.** Феннер говорит, что в семистрофной форме
припев иной и кончается «*Mox veniet Emmanuel*»; воспроизведение того же издания (Pustet, 1878,
с. 82–83) у hymnsandcarolsofchristmas.com даёт припев «*Gaude, gaude, Emmanuel nascetur pro te,
Israel*» — то есть прежний. Пока страницы не открыты, приписывать Мору замену припева нельзя:
можно лишь сказать, что припев в семистрофной форме чем-то отличается от пятистрофной
(`CLM-PHOS-VE-MOHR-REFRAIN-CONFLICT`, `EVIDENCE_HOLD`).

### 3.4. *Hymnal Noted*, часть II — две даты

| Что | Локатор | Класс / доступ |
|---|---|---|
| Слова — 1855; издание с напевами — 1856; текст уже в редакции Неэла | Fenner, разд. V–VI | B1 |
| Гимн «65 (or 30) Veni, veni Emmanuel», с. 131; подзаголовок «Advent. From a French Missal in the National Library, Lisbon»; пять строф | **скан `bub_gb_2E3Dya5ON5oC`, с. 131, прочитан 2026-12-27** | A1 (`SRC-PHOS-VE-HN-SCAN`) |
| Собственная помета Неэла: «Corrected from the first Edition for the *Hymnal Noted*; and thence copied, with alterations, in the *Hymns Ancient and Modern*, and elsewhere» | там же; повторена в изд. 1863 и 1867 *Mediaeval Hymns* | B1 |

**Сам гимн прочитан по скану (2026-12-27).** Совмещённое издание частей I и II
(`bub_gb_2E3Dya5ON5oC`), с. 131:

> «65 (or 30) **Veni, veni Emmanuel.** — Advent. **From a French Missal in the National Library,
> Lisbon.** — Matt. i., 23.
> Draw nigh, draw nigh, Emmanuel, And **ransom** captive Israel, / That mourns in lonely exile here,
> Until the Son of God appear. / Rejoice! Rejoice! Emmanuel / **Shall be born** for thee, O Israel!»

Пять строф: Emmanuel — Jesse's Rod — Orient — David's Key — «O Lord of Might». То есть подпись
про Лиссабон принадлежит самому изданию, а обе правки против 1851 г. (`loose` → `ransom`,
`Is born` → `Shall be born`) стоят уже здесь. Двойная нумерация «65 (or 30)» — след совмещения
частей I и II в одном томе.

Не прочитано по-прежнему: **титульные листы** словесного издания 1855 г. и издания с напевами
1856 г. Каталог IA датирует этот экземпляр 1851 г.; значит раздельные даты держатся на Феннере
и каталогах, а не на странице. `ARCHIVE_HOLD` + `LOCATOR_HOLD` — теперь только про даты. Что уже видно из
сопоставления описаний: **даты в литературе расходятся** — Феннер: слова 1855, музыка 1856;
hymnary.org: «Part II of his The Hymnal Noted (1854)»; Википедия (в разных местах): «1851»;
hymnsandcarolsofchristmas: «London: Novello, 1854, 1856». Писать одну дату нельзя не только
потому, что частей две, но и потому, что вторичные описания дают три разных года.

**В части II напечатаны два разных обработки антифонов, и их нельзя смешивать:**

1. **Гимн № 65 (с. 131)** — стихотворный перевод Неэла («Draw nigh, draw nigh…») с напевом
   VENI EMMANUEL и подписью «From a French Missal in the National Library, Lisbon». Это и есть
   гимн, о котором идёт речь.
2. **«The Greater Antiphons»** (словесное издание 1855 г., с. 113–114) — дословный перевод
   **Бересфорда Хоупа** (1846), принятый с небольшими правками, с добавлением восьмого
   антифона «O virgo virginum» из сарумской традиции. Напевы для этой серии Гелмор брал из
   *Antiphonale ad usum ecclesiae Sarum* (Лондон, 1519), а не из Лиссабона.

Отсюда типичная ошибка вторичной литературы: «Неэл перевёл все антифоны» и «Неэл взял напев
из Лиссабона» сливаются в одно утверждение, хотя это два разных места одной книги.

### 3.5. Английские переводы

**Неэл, 1851 — прочитано по скану (текстовый слой).** *Mediaeval Hymns and Sequences*
(London: Joseph Masters, MDCCCLI), с. 119–120; Internet Archive `mediaevalhymnsse00neal`,
`_djvu.txt`, фрагмент вокруг с. 119 (`SRC-PHOS-VE-NEALE-1851`):

> «This Advent Hymn is little more than a versification of some of the Christmas antiphons
> commonly called the O's.
> Draw nigh, draw nigh, Emmanuel, / And loose Thy captive Israel, / That mourns in lonely
> exile here, / Until the Son of God appear!
> **Rejoice! rejoice! Emmanuel / Is born for thee, O Israel!**»

Пять строф; в оглавлении — «*Veni, Veni, Emmanuel*», без номера страницы (в оглавлении строка
попала в блок «119»).

**Предисловие Неэла прочитано целиком (2026-12-28) — и оно создало главную путаницу с «Средневековьем».**
Во введении (с. vii–ix) Неэл делит западную гимнографию на три эпохи и пишет: «The following
translations are entirely from the mediaeval period of hymnology». Наш гимн, однако, — текст
**после Реформации** (так его классифицирует сам Даниэль, см. § 1; и раньше 1693 г. он не
засвидетельствован). То есть «средневековым» гимн стал не по происхождению, а по обложке книги:
Неэл поставил его в сборник средневековых переводов, и ярлык прилип.

**Даниэль у Неэла не назван.** В «Notice» (с. xi) Неэл благодарит Тренча (*Sacred Latin Poetry*) и
больше никого; ни в введении, ни в «Notice», ни в примечании к гимну, которое прочитано выше,
Даниэля нет. Значит «Неэл переводил по Даниэлю 1844» — утверждение Феннера, а не Неэла, и оно не
подтверждается ни одной из прочитанных страниц. Вместе с предыдущим результатом (Даниэль не
называет источника и Псалтериолума в его книгах нет) цепочка «Псалтериолум 1710 → Даниэль 1844 →
Неэл 1851» не документирована ни на одном из двух своих звеньев; документировано только
совпадение текстов.

**Ревизия 1855 г. — «shall be born».** Прямого скана части II нет; текст читается по
воспроизведению с указанием № 65, с. 131 (`SRC-PHOS-VE-HYMNS-AND-CAROLS`):

> «Draw nigh, draw nigh, Emmanuel, / And **ransom** captive Israel, / That mourns in lonely
> exile here, / Until the Son of God appear. / Rejoice! Rejoice! Emmanuel / **Shall be born**
> for thee, O Israel!»

То есть в ревизии меняются два места: `loose` → `ransom` и `Is born` → `Shall be born`.
Это подтверждает и Феннер («the familiar change in the second line, "and *ransom* captive
Israel … an awkward (though more accurate) change in the refrain, "shall be born for thee"»).

**Даниэль 1844 — найден: Appendix, статья III (прочитано 2026-12-27).**

Путь был такой: указатели Даниэля отсылали к с. 336, но на этой странице стоят секвенции о святых; в
указателе иниципов строка «`**` Veni veni Immanuel» помечена звёздочками — то есть текст в **приложении**,
у которого своя пагинация. Приложение открыто, и в нём, третьей статьёй после «Oratio ad Deum» и
«Oratio ad Regem», стоит:

> **III. Veni, veni, Emmanuel!**
> Captivum solve Israel,
> Qui gemit in exilio,
> Privatus Dei Filio.
> **Gaude, gaude, Emmanuel / Nascetur pro te, Israel.**
>
> 2. Veni, o Iesse virgula …   3. Veni, veni, o Oriens …   4. Veni, clavis Davidica …
> 5. Veni, veni, Adonai, / Qui populo in Sinai / Legem dedisti vertice, / In maiestate gloriae.

(OCR: «Teni», «Captivom», «lesse vir^la», «EfaTidici»; чтение восстановлено по смыслу и по другим
свидетелям.) `SRC-PHOS-VE-DANIEL-1844-APPENDIX`, **с. 386** — страница перечитана 2026-12-28, и «vir^la»
оказалось **virgula**, а не «virga»: прежняя запись исправлена, построчная сверка с 1693 г. — в § 1.

Что это даёт:

1. **Пять строф** — Emmanuel, Iesse virgula, Oriens, clavis Davidica, Adonai. Ни Sapientia, ни Rex gentium
   у Даниэля нет: пятистрофная форма — самостоятельная, а не обрезанный семистрофный перевод.
2. **«Nascetur pro te, Israel»** — припев с *nascetur*, а не с *est natus*. Это латинский свидетель XIX в.
   (не только 1710 г.), и он объясняет, откуда у *Hymnal Noted* взялось «Shall be born».
3. **«Noctis depelle nebulas, dirasque noctis tenebras»** — *noctis* дважды; вариант «mortis» в латинском
   тексте Даниэля не стоит.
4. Порядок строф совпадает с *Hymnal Noted* (Эммануил, Жезл, Ориент, Ключ, Адонай), но у Неэла/в HN
   добавлены Wisdom и Desire of Nations — это уже Коффин, 1916.

**Чего проверка не даёт (и уже не даст):** на прочитанном развороте **не указано**, по какому источнику
Даниэль напечатал текст. Это проверено с двух сторон и закрыто как отрицательный результат: к номеру III
сноски нет, а перечень книг, на который Даниэль сам отсылает читателя (пролегомены т. I), Псалтериолума
не содержит (см. § 1). Поэтому формула «Даниэль перепечатал Psalteriolum 1710 г.» из досье снята как
недокументированная: верно «тот же пятистрофный текст, источник не назван». Нумерация в указателе (336)
и в тексте (с. 386) расходятся — у приложения своя пагинация; это записано в границах источника.

**Hymns Ancient & Modern, 1861 — прочитано по скану (текстовый слой).**
Internet Archive `hymnsancientmode00unse`, раздел «Advent», гимн 36 (перед гимном 37,
«Great God, what do I see and hear?») (`SRC-PHOS-VE-AM1861`):

> «O COME, O come, Emmanuel, / And ransom captive Israel ; / That mourns in lonely exile here,
> Until the Son of Gid appear. / Rejoice! Rejoice! Emmanuel / **Shall come to thee**, O Israel!»

Пять строф: Emmanuel — Jesse — Day-Spring — Key of David — Lord of Might. То есть A&M 1861
(а) меняет зачин каждой строфы с «Draw nigh» на «O come, O come», (б) меняет припев
«Shall be born for thee» → «Shall come to thee», (в) закрепляет тот вид, который поют до сих
пор. Кому принадлежит правка — вопрос отдельный: Феннер «generally credited to Henry W. Baker»,
то есть атрибуция осторожная, и в самом гимннике 1861 г. имени нет.

**Коффин, 1916 — прочитано по скану (2026-12-27).** Гимнник открыт: *Hymns of the Kingdom of
God*, New York: A. S. Barnes, 1916 (Princeton Theological Seminary Library, Internet Archive
`kinghymns00coff`), гимн **№ 37 «VENI EMMANUEL, Six 8s, in Unison»** — **три строфы**, и подпись
под ними читается целиком:

> «Based on Ancient-Latin Antiphons: v. 1 tr. John M. Neale, 1851, vv. 2 and 3 tr. Henry S.
> Coffin, 1916.»

То есть принадлежат Коффину **две строфы** (`SRC-PHOS-VE-COFFIN-1916-SCAN`):

> «O come, Thou Wisdom from on high, / And order all things, far and nigh …»
> «O come, Desire of nations, bind / All peoples in one heart and mind …»

С подписью источника: «Based on Ancient-Latin Antiphons: v. 1 translated by John M. Neale,
1851, 71. vv. 2 and 3 translated by Henry S. Coffin, 1916» (`SRC-PHOS-VE-HYMNS-AND-CAROLS`).
Значит Коффин — автор **Sapientia и Rex gentium по-английски**, а не перевода гимна; первая
строфа остаётся неэловской, припев — «Shall come to Thee, O Israel!».

**Число строф закрыто: три.** Феннер пишет, что версия Коффина «only has four stanzas», но
первопечатный экземпляр 1916 г. даёт три (Неэл + две Коффина); «четыре» относится, судя по
набору, к редакции 1923 г., где Коффин текст переписал. `EVIDENCE_HOLD` снят; издание 1923 г.
по-прежнему не открывалось, и это записано в границах.

**Побочная находка — та самая ошибка в живом виде.** Над этим гимном в 1916 г. стоит подпись
напева: «**Ancient Plain Song, 13th Century**». То есть американский гимнник XX в. сам называет
мелодию «древним григорианским распевом XIII века» — за полвека до находки Берри. Именно эту
формулу досье и снимает; теперь у неё есть документированное происхождение, а не только
опровержение.

**Нокс, 1939 — превосходная степень проверена.** Тезис статьи: «Первым полным английским
семистрофным переводом всех антифонов, выполненным одним автором, стал перевод Рональда Нокса
в *Westminster Hymnal* (1939)». Он держится, **но только с уточнением «как один гимн»**, и
единственный серьёзный конкурент назван: **А. Дж. Бересфорд Хоуп**, *Sacred Hymns and Anthems*
(Leeds, 1846), с. 10–11, перевёл все семь антифонов — но как семь отдельных антифонов с датами
17–23 декабря, а не как один семистрофный гимн; в *Hymnal Noted*, ч. II, они вошли дословным
переводом с восьмым антифоном «O virgo virginum» (Феннер, разд. V: «adopted, with minor
revisions, into the *Hymnal Noted*, Part II»). Вторая, независимая формулировка: «A. J. Beresford Hope … translated all seven word
for word in 1846. **The first hymn to give all seven a verse, all by one writer, is Ronald
Knox's**, written for *The Westminster Hymnal* of 1939» (`SRC-PHOS-VE-CHRISTIAN-PURE-2026`).
Феннер: «the first complete, **hymnic**, seven-stanza translation by a single author is
"O come, thou Wisdom" by Ronald A. Knox … for *The Westminster Hymnal* (London, 1939)».

Проверены и отброшены как конкуренты: Лейси (1906, пять строф; расширен до семи только в
*New English Hymnal* 1986), Коффин (1916, две строфы), *Hymnal 1940* (составной: Неэл +
Коффин).

**Само издание 1939 г. подтверждено библиографически (2026-12-27).** Open Library держит две
записи: словесный выпуск «New, revised ed.» с предисловием Дэвида Мэтью (Burns & Oates, London,
1939; OL17200206M) и музыкальный выпуск «New & rev. ed.» — ISBN 0223302945, OCLC 233140422,
«authorised by the hierarchy of England and Wales» (OL14967099M) (`SRC-PHOS-VE-WESTMINSTER-1939-BIB`).
То есть книга существует ровно в том виде, в каком её называют Феннер и Christian Pure, и
«1939» — не опечатка.

**Чего проверка по-прежнему не даёт:** оцифрованного экземпляра нет ни в Internet Archive
(там только 1911–1935), ни в Open Library — у всех записей 1939 г. `ebook_access: no_ebook`.
Номер гимна и страница не установлены; hymnary.org даёт инстанции только с 1952 и 1958 гг. и
с опечаткой в имени автора («W. A. Knox»). Поэтому `ARCHIVE_HOLD` остаётся, но теперь означает
«издание известно, экземпляра нет», а не «издание не найдено»; `LOCATOR_HOLD` тоже остаётся —
номер гимна и страницу без экземпляра не установить.

**«1940» — опровергнуто.** Тезис «A full seven-verse English version officially appeared for
the first time in 1940, in the *Hymnal* of the Episcopal Church»
(`SRC-PHOS-VE-HYMNSTUDIES-2021`, повторено в Википедии) неверен в слове «first»: Нокс
опубликовал полный семистрофный перевод годом раньше, в 1939 г. Верным остаётся более узкое:
в 1940 г. полный семистрофный текст впервые появился **в американском епископальном гимнике**,
и он **составной** (строфа Неэла + строфы Коффина), а не одноавторский. Обе оговорки
обязательны, иначе дата «1940» противоречит дате «1939».

### 3.6. Мелодия

| Что | Локатор | Класс / доступ |
|---|---|---|
| «From a French Missal in the National Library, Lisbon» — подпись к напеву в *Hymnal Noted*, ч. II | воспроизведение, с. 131 | B1 |
| Миссалы проверены У. Хилтоном (Английский колледж, Лиссабон), напева в них нет | *The Music of the Church Hymnary*, ed. Cowen & Love (London, 1901), с. 156 | B1 в цитате (`SRC-PHOS-VE-MUSIC-CHURCH-HYMNARY-1901`) |
| «still not located» | *Historical Companion to Hymns Ancient & Modern* (1962), с. 155 | B1 в цитате Феннера |
| Находка 1966 г.: «Bone iesu dulcis cunctis», францисканский процессионал XV в., BnF | Mother Thomas More (Mary Berry), *The Musical Times*, 107/1483 (Sept. 1966), с. 772 | A2 в цитате (`SRC-PHOS-VE-BERRY-1966`) |
| Шифр, датировка, название: BnF Latin 10581, «Rituel à l'usage d'une abbaye de femmes», vers 1500, пергамен, 113 л., 140 × 100 мм | **нотис BnF** `ark:/12148/cc722971` — прочитан 2026-12-27 | A1 / `FULL_OBJECT_VERIFIED` (`SRC-PHOS-VE-BNF10581-NOTICE`) |
| Фолиация тропа: ff. 89v–101r | библиография нотиса → Guilloux, *Archivum franciscanum historicum* 105 (2012), 9–50, ex. 3 | A2 по отсылке каталога (`SRC-PHOS-VE-GUILLOUX-2012`) |
| Тип книги и нотация: процессионал с секвенциями и литаниями; квадратная нотация, с f. 104 — мензуральная | DIAMM, запись F-Pnm Latin 10581 (RISM B/IV³) | A2 / `PARTIAL_OBJECT` (`SRC-PHOS-VE-DIAMM-10581`) |
| Независимое музыковедческое издание того же тропа: «Bone Jesu dulcis cunctis 2v, MS Paris 10581», с. 99 | P. W. Christoffersen (ed.), *Songs for funerals and intercession … Amiens 162*, vol. 2 (2015) | A2 / `PARTIAL_OBJECT` (`SRC-PHOS-VE-CHRISTOFFERSEN-2015`) |

**Отрицательный результат по Лиссабону — с маршрутами.** Проверено: (1) подпись самого
издания 1856 г. (Лиссабон, Национальная библиотека) — воспроизведение; (2) проверка лиссабонских
миссалов У. Хилтоном и вывод 1901 г.: «These Missals have all been examined by the Rev. W.
Hilton of the English College, Lisbon, but **this melody is not to be found in them**»;
(3) повторное «still not located» в *Historical Companion* (1962), с. 155; (4) утверждение
Феннера, что «the original Lisbon source has never been found» и что при описанном Неэлом
состоянии фонда («so many duplicates … now in course of distribution and exchange») миссал
мог оказаться где угодно; (5) сводка 2026 г.: находка Берри «established the mediaeval existence
of the melody **without conclusively resolving** the question of the particular Lisbon manuscript».
**Чего не делалось:** прямой поиск в каталогах Лиссабона (PORBASE/BnP) не проводился — сетевой
маршрут к ним в этой сессии не открывался. Поэтому статус — `VERIFIED_NEGATIVE` **в границах
опубликованных проверок 1901–2026**, но не «проверено в Лиссабоне».

**Что можно утверждать о напеве, не слыша музыки.** Напев известен письменно: он стоит при
тексте «Bone Jesu dulcis cunctis» — тропе к заупокойному респонсорию «Libera me» — в
процессионале BnF Latin 10581, и Берри описывает его как двухголосный: мелодия на левых
страницах, контрамелодия на правых. Значит перед нами **не адвентская мелодия и не мелодия
XV в., написанная для этого гимна**: гимн получил её в 1856 г. от Гелмора, а Гелмор
(или Неэл, или Дженнер) взял её из заупокойного тропа. Ни один письменный источник не говорит,
что эту мелодию пели с латинским «Veni, veni, Emmanuel» до 1856 г. Слышимость, то есть
тождество мелодий, в этой работе не оценивалась — только письменные описания.

**Датировка и происхождение — закрыты нотисом BnF (2026-12-27).** Каталог называет кодекс
**«Rituel à l'usage d'une abbaye de femmes»** и датирует **«Vers 1500»**; пергамен, 113 л.,
140 × 100 мм, латинский; приобретён 15 мая 1830 г. у Армана-Алексиса Монтейля. Библиография
нотиса отсылает к статье Фабьена Гийу о четырёх процессионалах **cordelières de Saint-Marcel**
(Archivum franciscanum historicum 105, 2012, 9–50) и указывает изученные листы — **ff. 89v–101r**,
то есть ту же фолиацию, что у Феннера.

Отсюда три поправки к прежним вторичным версиям:

1. **«XV век» Берри и RISM/DIAMM** — старая датировка; каталог говорит «vers 1500». Пишем «ок. 1500».
2. **«Орден св. Клары в Mo»** — в каталожных свидетельствах не подтверждается; верно более общее:
   женский францисканский монастырь в Париже.
3. **«Монастырь кордельеров (мужской)»** в книготорговом описании — ошибка чтения: *cordelières*
   (монахини-францисканки) не *cordeliers* (монахи). Каталог прямо называет книгу женской.

Осталось неснятым: нотация и текст тропа по листам не читались (факсимиле Галлики не открывалось),
статья Гийу не читалась, а DIAMM даёт для тропа фолиацию **89v–93r** против **89v–101r** у BnF
и Феннера — расхождение названо, а не сглажено. `LOCATOR_HOLD`, `ARCHIVE_HOLD`.

**Что даёт описание Феннера по Берри (ред. 2025).** Песнопение строфическое: восемь строф,
мелодия на левых страницах, контрамелодия на правых, и в конце каждой строфы — фрагмент
«Libera me», указывающий, что там вставляется. По сводке Феннера все рукописи с этим напевом
францисканские (преимущественно кларисс) и, кроме одной, сделаны в Париже или вокруг него на
рубеже XVI в.; текст «Bone Jesu» восходит к 1450 г., а напев датируется концом XV — первым
десятилетием XVI в. Для подписи к треку это и есть проверяемая формула.

### 3.7. Русский текст

| Что | Локатор | Класс / доступ |
|---|---|---|
| Единственный первичный русский свидетель | М. Шевцов, «Классика рождественских гимнов–1. Приди, приди, Эммануил!», baptist-volga.ru, опубл. 19.12.2018 | B1 / `FULL_OBJECT` (`SRC-PHOS-VE-BAPTIST-VOLGA-2018`) |
| Тот же материал с тремя строфами в цитате | перепубликация статьи в Дзен-канале «Баптисты Нижней Волги», 19.12.2018 | C / `PARTIAL_OBJECT` (`SRC-PHOS-VE-BAPTIST-VOLGA-ZEN`) |
| № 31471: «автор перевода: RBC Music», «автор музыки: Veni Emmanuel» | holychords.pro/31471, 3 куплета + припев | B1 / `FULL_OBJECT` (`SRC-PHOS-VE-HOLYCHORDS-31471`) |
| № 25380: другой текст, без RBC | holychords.pro/25380, «Слово Благодати» | B1 / `FULL_OBJECT` (`SRC-PHOS-VE-HOLYCHORDS-25380`) |

**Два фактических утверждения Шевцова, и оба неверны:**

> «В **1861 году** священник англиканской церкви Джон Мэйсон Нил написал английскую версию»

— Неэл написал английскую версию в 1851 г. (*Mediaeval Hymns and Sequences*, с. 119; скан
прочитан), переработал для *Hymnal Noted*, ч. II (слова 1855). 1861 — это правка
*Hymns Ancient & Modern*, сделанная не Неэлом, и она меняет только зачин и припев. Дату 1861
нельзя называть датой создания перевода.

> «оригинальный текст на латыни был впервые **записан** в Германии в **1710** году»

— В 1710 г. в Кёльне вышло 7-е издание *Psalteriolum*; это **древнейшая сохранившаяся
печатная публикация**, а не запись и не датировка сочинения. Само сочинение старше: его
пятистрофная форма уже стоит в *Triplex Horologium Juventutis Studiosae* (Вестфалия, 1693).
Слово «впервые» неверно даже для печати.

Остальное в заметке (мелодия «появилась во Франции в 15-м веке»; «старинный текст частично
происходит от средневековой рождественской литургии») — приблизительно верно и повторяет
обиходные пересказы. **Вывод для публикации:** атрибуция возможна только как «по материалам
„Баптистов Нижней Волги“ (19.12.2018)», а два приведённых утверждения при цитировании
не переносятся как факт.

**RBC Music и Ясько — один свидетель, не два.** Текст HolyChords № 31471 пословно совпадает с
текстом, который статья 2018 г. приписывает Д. А. Ясько. Сличение (№ 31471 → заметка 2018 г.):

| № 31471 | Заметка 2018 (Ясько) | Совпадение |
|---|---|---|
| «Приди, приди, Эммануил, / Спаси от власти тёмных сил.» | «Приди, приди, Эммануил! Спаси от власти тёмных сил» | пословное |
| «В неволе страждущий народ, / Что терпит, молится и ждёт.» | «В неволе страждущий народ, / Что терпит, молится и ждёт.» | пословное |
| «Ликуй, ликуй, / Эммануил, / Придёт тебя, Израиль, спасти» | «Ликуй! Ликуй! Эммануил / Придёт тебя, Израиль, спасти!» | пословное (пунктуация иная) |
| «Приди, приди, Сын Божий, к нам, / От гордости, греха избавь сердца.» | то же | пословное |
| «Дай веры детской простоту / Принадлежать Тебе одному.» | то же | пословное |
| «Приди, Спаситель мира, к нам, / Обетованье данное Отцам.» | то же («отцам») | пословное |
| «Искорени людское зло, / Нам Царствие яви Твоё.» | то же | пословное |

Различий в словах нет — только пунктуация, заглавные и одно типографское «Отцам/отцам».
Следовательно «автор перевода: RBC Music» на HolyChords и «перевёл Ясько» в заметке — **две
атрибуции одного и того же текста**, а не два независимых свидетельства. Поле «author of
translation» на HolyChords — метаданные пользовательского сайта, не первичный источник.
**Что это меняет:** объединять «RBC» и «Ясько» в две опоры нельзя; для датировки перевода
у нас один свидетель — заметка 2018 г. со ссылкой на Ясько, и никакой даты перевода.

**№ 25380 — иной текст и иной случай.** «Приди, приди, Эммануил! Спаси людей от рабства
тёмных сил, / В неволе страждущий народ, / Что светлого явленья Сына ждёт…» — другой перевод
(«Слово Благодати»), с другими строфами 2–3 («Приди, приди, спасения Рассвет», «Приди, наш
Царь, свободу принеси»). Он не содержит ни RBC-атрибуции, ни совпадений с текстом № 31471,
кроме первого полустишия. Это отдельный русский вариант, а не копия.

**Строф Sapientia и Rex в русском тексте нет — и это не всё.** Русский текст (№ 31471 /
Ясько) состоит из трёх строф и припева. В нём нет не только Sapientia и Rex gentium, но и
Jesse, Oriens, Clavis David и Adonai: строфы 2–3 («Сын Божий», «Спаситель мира») **не имеют
соответствия ни в латинском пятистрофном тексте, ни в английском Неэла**. Совпадают с
прототипом только первая строфа и припев (по смыслу: «captivum solve Israel» → «спаси
страждущий народ»).

Отсюда — правка к формулировкам статьи. В статье сказано: «Русская версия … восходит к
английскому тексту Нила» и далее: «Русская песня переводилась не с латыни, а с английского …
— и уже в его поздней редакции: в припеве „придёт“ вместо „родится“. **Поэтому** строф
Sapientia и Rex gentium в русском варианте нет». Второе «поэтому» — логическая ошибка:
отсутствие Sapientia и Rex следует не из «придёт/родится», а из того, что в основе пять
(или три) строф, а не семь. Уточнённая формулировка:

> «Русский текст — три строфы с припевом. Первая строфа и припев восходят к английскому
> тексту Неэла в редакции *Hymns Ancient & Modern*, строфы 2–3 в латинском и английском
> прототипах соответствия не имеют. Строф Sapientia и Rex gentium, добавленных по-английски
> только Коффином в 1916 г., в русском тексте нет; поэтому русский текст **не** следует
> Коффину и не может быть описан как его перевод».

Тезис «русский текст следует Коффину 1916» в статье **не** высказан — проверены обе её
формулировки (с. «Русская версия…» и с. «Почему так вышло?»); высказано более слабое и
частично неверное утверждение о происхождении от Неэла. Если бы тезис о Коффине был высказан,
он был бы ложным: у Коффина две строфы (Wisdom, Desire of Nations), которых в русском тексте
нет вовсе.

### 3.8. Разведка в `RUSSIAN_BAPTISTS_ARCHIVE`

Проверено (чтение, не догадка): поиск по `RUSSIAN_BAPTISTS_ARCHIVE/` и `БАПТИСТЫ РОССИИ/` по
строкам «Эммануил», «Еммануил», «Эмануил», «Emmanuel», «Приди, приди» — **ни одного
вхождения**; ни в реестрах, ни в CSV-картах страниц «Братского листка», ни в handoff-файлах
гимн не упоминается. Архив 1906–1910 гг. индексирует выпуски периодики, а не песенники, и
поэтических текстов гимнов в нём не заведено.

**Честный отрицательный проход:** более раннего русского свидетеля этого текста в репозитории
нет. Оговорки на момент этого прохода: (1) Google Drive-каталог `MASTER ARCHIVE CATALOG` тогда не
запрашивался — он запрошен позже, 2026-12-28, и результат ниже; (2) частные
песенники русских баптистов (например, «Гусли», «Песни христианина») в корпусе не заведены,
и Ясько как переводчик в корпусе не документирован. Значит отсутствие находки — это отсутствие
в **репозитории**, а не доказательство, что более ранних свидетелей не существует. Маршрут
для будущего прохода назван: песенники 1910–1930-х гг. + Google Drive MASTER ARCHIVE CATALOG.

**Каталог Drive запрошен (2026-12-28) — и снова отрицательно, но с новыми границами.** Прежде этот
маршрут стоял в досье как «не запрашивался». Теперь он пройден через коннектор Google Drive, и вот что
видно на самом деле:

- **лист управления** архивного каталога «РУССКИЕ БАПТИСТЫ» перечисляет рабочие потоки: «NEW PDF»,
  «PERIODICALS», «PHOTO ARCHIVE / ARTICLE-READY», «Missing Downloads», «Article Dossiers», «Links»,
  «Official PDF Sources»; периодика в нём — «Баптист» 1907–1910, «Христианин» 1906–1910,
  «Утренняя звезда» 1910, «Братский вестник» 1945. **Песенного раздела в этом перечне нет**;
- **поиск по именам файлов** на «Гусли», «гусли», «песенник», «Песенник» — 0 совпадений;
- **поиск по полному тексту** на «Эммануил» — четыре файла, и все четыре оказались внутренними
  аудиторскими отчетами о статье цикла от 2026-12-27, то есть нашими же рабочими документами, а не
  свидетелями текста гимна.

**Границы названы, чтобы результат не читался шире, чем он есть.** Экспорт таблицы через коннектор
отдаёт только первую вкладку, поэтому остальные листы каталога не читались; архив собран из периодики
и фотографий, песенники в нём не заведены на уровне потоков. Отсюда: отрицательный результат теперь
стоит на двух опорах — репозиторий и Drive, — но означает по-прежнему «нет в этих двух собраниях», а
не «не существует». Печатные «Гусли» и «Песни христианина» 1910–1930-х гг. надо смотреть в
библиотеках; в Drive их нет по именам файлов.

---

## 4. Ответы, отрицания и альтернативные объяснения

**а) «Древний гимн VIII–XII вв.»** Неверно как утверждение о гимне. VIII в. — это антифоны
(и то «probably»), XII в. — фольклорная догадка, которую не поддерживает ни один печатный
свидетель. Печатная история текста начинается 1693/1710. Правильная формулировка: антифоны
древние, метрическое переложение — Нового времени, автор неизвестен.

**б) «Гимн впервые напечатан в 1610».** Опровергнуто хронологией: автор сборника родился в
1606 г.; первое издание — 1633.

**в) «1710 — древнейший свидетель».** Нет: 1693 г. (Вестфалия) старше. Но и сам 1693 г.
не «первое сочинение» — это первое **сохранившееся** печатное свидетельство; автор и дата
сочинения неизвестны.

**г) «Мелодия из французского миссала в Лиссабоне».** Атрибуция самого издания 1856 г.;
проверками 1901–1962 не подтверждена; в 1966 г. найдена другая, реальная рукопись с этим
напевом (BnF Latin 10581), и она не лиссабонская. Альтернативное объяснение —
напев собран Гелмором (Темперли, 1965: «established beyond reasonable doubt that he wrote it
himself, using fragments of plainsong») — тоже не доказано, но и не опровергнуто.

**д) «Напев — средневековая адвентская мелодия».** Неверно по функции: в рукописи напев
сопровождает заупокойный троп «Bone Jesu dulcis cunctis». Адвентским он стал в 1856 г.

**е) «Нокс — первый».** Верно с уточнением: первый **полный семистрофный перевод, составляющий
один гимн, у одного автора**. Бересфорд Хоуп (1846) перевёл все семь, но не как один гимн.
А английский стихотворный перевод всех восьми антифонов существовал и до Реформации — анонимный,
в Harley MS 45 (напечатан Грином в 1885 г., см. § 3.1). Поэтому слово «первый» без «одним автором
и как один гимн» не выдерживает и без Хоупа.

**ж) «Первый полный семистрофный английский перевод — 1940».** Неверно: 1939 (Нокс); 1940 —
первый в американском епископальном гимнике и составной.

**з) «Русский текст — перевод Неэла».** Только первая строфа и припев. Строфы 2–3 —
свободная композиция, соответствий в прототипе нет.

---

## 5. Анализ и границы допустимой формулировки

**Что можно писать без оговорок (проверено по сканам/каталогу):**

- семь великих антифонов существуют к IX в.; древнейший известный список полной серии —
  BnF Latin 17436, **860–877 гг.** (каталог BnF, `ark:/12148/cc346914`), антифонарий на
  л. 31v–107v, к семи антифонам добавлены ещё;
- Неэл, *Mediaeval Hymns and Sequences* (1851), с. 119: «Draw nigh, draw nigh, Emmanuel …
  **Is born for thee**, O Israel»; пять строф;
- *Hymns Ancient & Modern* (1861), гимн 36: «**O come, O come**, Emmanuel … **Shall come to
  thee**, O Israel»; пять строф; именно эта редакция стала обиходной;
- «1610» как дата первого издания *Psalteriolum* неверна: 1633;
- «French Missal, Lisbon» не найден; проверки 1901, 1909, 1962, 1966;
- находка Берри 1966 г.: BnF Latin 10581, напев при заупокойном тропе «Bone Jesu dulcis cunctis»;
- русский текст (№ 31471 = текст, приписанный Ясько): три строфы + припев, без Sapientia и Rex.

**Что можно писать только с оговоркой:**

- «антифоны VIII в.» — «предположительно, по общему мнению» (B1);
- «пять строф в 1710» — с примечанием, что скан не открыт, а Хамахер в 1960 г. знал только
  экземпляр 1718 г.;
- «слова 1855, музыка 1856» — обе даты вместе, никогда одной;
- «Коффин, 1916» — «две строфы (Wisdom и Desire of Nations) из трёх в № 37, а не перевод гимна»;
- «Нокс, 1939 — первый полный одноавторский» — с добавлением «как один гимн»; иначе
  Бересфорд Хоуп 1846 г. немедленно опровергает фразу, а Harley MS 45 (английский стихотворный
  перевод всех восьми антифонов, напечатан Грином в 1885 г.) опровергает её и без Хоупа;
- «напев XV в.» — только как «рукопись ок. 1500 г.; Берри датировала XV в.».

**Что писать нельзя:**

- «древний гимн VIII/XII века» без разграничения антифонов и переложения — **и особенно**
  «Ancient Plain Song, 13th Century», как подписан напев в самом *Hymns of the Kingdom of God*
  (1916): эта подпись и есть источник формулы, а не свидетельство;
- «впервые издан в 1610»;
- «впервые напечатан в 1710» без «сохранившийся» — есть 1693;
- «написан в 1861» о переводе Неэла;
- «первый полный семистрофный перевод — 1940»;
- «русский текст — перевод Неэла» или «следует Коффину 1916»;
- «слова и музыка 1851» о *Hymnal Noted*;
- «мелодия найдена в Лиссабоне».

**Правило серии, которое здесь срабатывает иначе, чем в PHOS-008.** У *Veni redemptor* пение
в собрании засвидетельствовано современниками, а мелодия утрачена. Здесь наоборот: звучащая
мелодия есть (с 1856 г.), но пения этого латинского текста в богослужении до Нового времени
нет ни одного свидетельства — есть только антифоны, из которых текст сделан. Для правила
Смита это значит: **карточка держится не на свидетельстве пения гимна, а на свидетельстве
антифонов**, и подменять одно другим нельзя.

---

## 6. Хронология

| Дата | Событие | Состояние |
|---|---|---|
| до 800 | семь великих «O»-антифонов уже известны: Киневульф, «Христос», парафразирует четыре из них; житие Алкуина (ум. 804) даёт «O Clavis David» | A1 в передаче Турстона 1905 (`CLM-PHOS-VE-CYNEWULF-WITNESS`); спор с Кабролем не закрыт |
| 860–877 | BnF Latin 17436: семь антифонов + добавки, л. 36 | каталог подтверждает шифр и даты |
| ок. 1500 | BnF Latin 10581, «Rituel à l'usage d'une abbaye de femmes»: троп «Bone Jesu dulcis cunctis», ff. 89v–101r, с будущим напевом VENI EMMANUEL | **каталог BnF прочитан 2026-12-27** |
| 1633 | *Psalteriolum Cantionum Catholicarum*, 1-е изд., Кёльн (утрачено) | A1 в цитате Саутвелла 1676 |
| 1693 | *Triplex Horologium Juventutis Studiosae* (Monasterii Westphaliae: Deierlein), разд. «Cantiones Sacrae. Pro Adventu», № 2, с. 244: пять строф, припев «Est natus pro te Israel» | **страница прочитана 2026-12-28** (MDZ `bsb10261880`, OCR через IIIF, `EXACT_LOCATOR_VERIFIED`); глазная сверка с изображением — нет (`SRC-PHOS-VE-MDZ-1693-OCR`, `CLM-PHOS-VE-1693-PAGE-TEXT`) |
| 1710 | *Psalteriolum*, 7-е изд., Кёльн, с. 269: пять строф; припев — «*nascetur*» в обиходной форме, «*est natus*» в воспроизведении страницы 1710 г. | B1, `EVIDENCE_HOLD`; оцифровки 1710 г. нет, запись Google Books об издании **1715** г. — `CATALOG_ONLY` (`SRC-PHOS-VE-PSALTERIOLUM-1715-GB`) |
| 1718 | 8-е изд., Падерборн — старейшая копия, известная Хамахеру (1960) | A2 |
| 1844 | Даниэль, *Thesaurus Hymnologicus* II, Appendix III: пять строф, припев «Nascetur pro te, Israel» | **скан прочитан 2026-12-27** |
| 1846 | Бересфорд Хоуп: все семь антифонов по-английски (не один гимн) | B1 |
| 1851 | Неэл, *Mediaeval Hymns and Sequences*, с. 119: «Is born for thee» | **скан прочитан** |
| 1855 / 1856 | *Hymnal Noted*, ч. II: гимн № 65 (или 30), с. 131, «ransom», «Shall be born», подпись «From a French Missal in the National Library, Lisbon» | **страница прочитана 2026-12-27; титульный лист прочитан 2026-12-28 и дат не даёт** — на нём «PARTS I. & II. … 1851», но импринт «NOVELLO, EWER AND CO.» относится к фирменному имени, появившемуся позже 1851 г., то есть титул — позднейший cancellans. Раздельные даты «слова 1855 / напевы 1856» остаются по каталогам (`CLM-PHOS-VE-HN-DATES`) |
| 1861 | *Hymns Ancient & Modern*, гимн 36: «O come, O come», «shall come to thee» | **скан прочитан** |
| 1874 | Мор, *Cäcilia*: строфы Sapientia и Rex | B1 — **проверено 2026-12-28**: том *Cäcilia* 13.1874 оцифрован (MDZ `bsb11179857`), но в нём 122 скана, и ни «Emmanuel», ни «Sapientia» не находятся; гимн в оцифрованную часть не попал (`SRC-PHOS-VE-CAECILIA-1874-MDZ`) |
| 1878 | Мор, *Cantiones Sacrae* (Pustet, Ratisbon–NY–Cincinnati), гимн № 36 «Veni, o Sapientia», с. 82–83: семь строф в порядке антифонов, припев «Gaude, gaude, o Israel! Mox veniet Emmanuel» | **два скана: интернет-архив 2026-12-27 и MDZ `bsb11374120` 2026-12-28** (второй даёт построчное чтение строф 5–7 и «1625» над заголовком) |
| 1901 | Хилтон проверил лиссабонские миссалы: напева в них нет | B1 в цитате |
| 1906 | Лейси, *The English Hymnal*: пять строф | B1 |
| 1916 | Коффин, *Hymns of the Kingdom of God*, № 37 «Veni Emmanuel»: три строфы (Неэл + две Коффина); напев подписан «Ancient Plain Song, 13th Century» | **скан прочитан 2026-12-27** |
| 1939 | Нокс, *The Westminster Hymnal*: полный семистрофный перевод одного автора | B1, с. 1939 не открыта |
| 1959 | Рейнбоу, «The mystery of Veni Emmanuel», *The Musical Times* 100/1401: проблема ещё не решена | `CATALOG_ONLY` |
| 1962 | *Historical Companion to Hymns A&M*, с. 155: лиссабонский источник «still not located» | B1 в цитате |
| 1940 | *Hymnal* (Episcopal): первый полный семистрофный в американском гимнике, составной | B1 |
| 1966 | Берри, *The Musical Times* 107/1483, с. 772: находка BnF Latin 10581 | A2 в цитате |
| 19.12.2018 | Шевцов, baptist-volga.ru: русский текст, атрибуция Ясько, две ошибки | **прочитано** |

---

## 7. Права, архив и публикационные HOLD

- `RIGHTS_HOLD` на всех сканах Internet Archive и Галлики: PD-статус изданий 1851/1861
  несомненен, права на конкретный скан/текстовый слой в работе не проверялись.
- `ARCHIVE_HOLD`: *Psalteriolum* 1710; *Cäcilia* 1874 (том оцифрован частично — 122 скана,
  гимна в нём нет); *Hymns of the Kingdom of God*
  (1916); *Westminster Hymnal* (1939); Даниэль 1844; Berry 1966; Fenner, *The Hymn* 65/1 (2014);
  Rainbow, *Musical Times* 100/1401 (1959); каталог BnF Latin 10581 **прочитан**, нотация — нет.
- `LOCATOR_HOLD`: фолиация BnF Latin 17436 (л. 36) — по B1; № гимна в *Westminster Hymnal*
  1939; номер страницы 1939 г. (у Коффина число строф снято сканом).
- **`Hymnal Noted`: страница прочитана, титул — нет 2026-12-28.** Текст гимна № 65 (он же № 30),
  с. 131: пять строф, припев «**Shall be born** for thee, O Israel», подпись «Advent. From a French
  Missal in the National Library, Lisbon». Титульный лист того же скана читается «HYMNAL NOTED,
  PARTS I. & II., … LONDON & NEW YORK, NOVELLO, EWER AND CO., … 1851», но фирменное имя
  «Novello, Ewer and Co.» появилось после 1851 г., значит титул — позднейший cancellans и **дат
  частей не даёт**. `ARCHIVE_HOLD` по странице снят, по раздельным датам — остаётся.
- **`ARCHIVE_HOLD`/`LOCATOR_HOLD` по *Triplex Horologium* 1693 сняты 2026-12-28**: экземпляр
  Баварской библиотеки (Asc. 1437) оцифрован в MDZ дважды (Google и MDZ), OCR отдаётся постранично,
  гимн найден на с. 244 — «№ 2» раздела «Cantiones Sacrae. Pro Adventu». Осталось `RIGHTS_HOLD`:
  права на перепечатку изображения страницы в работе не проверялись, и чтение сделано по OCR,
  а не по изображению (`SRC-PHOS-VE-MDZ-1693-OCR`).

- `EVIDENCE_HOLD` по Коффину **снят 2026-12-27**: гимн № 37 в *Hymns of the Kingdom of God* (1916) — три строфы.
- `EVIDENCE_HOLD`: наличие и дата копии 1710 г. (против «1718» у Хамахера) — **единственная
  оставшаяся часть**: чтение припева в 1693 г. снято 2026-12-28 (с. 244, «Est natus»), и вариант
  `nascetur` оказался редакторской формой Даниэля 1844 г., а не чтением 1693/1710 гг.; число строф
  у Коффина в 1916 г. **закрыто сканом — три**. Припев Мора 1878 г.
  **закрыт сканом** (2026-12-27): «Gaude, gaude, o Israel! Mox veniet Emmanuel». Конфликт по
  BnF Latin 10581 **закрыт 2026-12-27** нотисом каталога: «Rituel à l'usage d'une abbaye de femmes»,
  «vers 1500», женский францисканский монастырь в Париже, троп на ff. 89v–101r.
- `PUBLICATION_HOLD`: **всё**. Досье — исследование; оно не является разрешением на публикацию
  ни в статье, ни в описании трека. Русский текст и перевод Ясько — предмет изучения, а не
  рекомендация к пению; права на русский текст (переводчик † ?) не выяснены.
- Заметка Шевцова и страницы HolyChords — внешние тексты; цитировать можно с атрибуцией
  «по материалам…», но не переносить их утверждения как факты.

---

## 8. Следующее проверяемое действие

Приоритет по цене результата:

0. ~~Открыть скан 1693 г., с. 244~~ — **сделано 2026-12-28**: MDZ (`bsb10261880`) отдаёт постраничный
   OCR через IIIF, с. 244 прочитана. Припев — «Est natus pro te Israel», пять строф, акростиха нет.
   Остаток шага, дешёвый и полезный: **сверить OCR с изображением** (IIIF-картинка с. 244) и записать
   разночтения OCR — это переведёт `CLM-PHOS-VE-1693-PAGE-TEXT` из «машинного чтения» в «страница
   прочитана глазами».
1. **Открыть *Psalteriolum*, 7-е изд. (Кёльн, 1710), с. 269** — единственный документ,
   который снимет сразу три holds: пять строф без Sapientia/Rex, отсутствие Sapientia/Rex
   (прямая проверка), существование копии 1710 (против Хамахера). Маршрут: копия, с которой
   работал Феннер (уточнить у него фонд), или любой экземпляр по VD17/каталогам Кёльна.
   **Проверено 2026-12-28:** в Google Books есть запись только об издании 1715 г. (без просмотра),
   оцифровки 1710 г. нет; «Sirenes» (Майнц, 1715, VD18) — приложение, а не гимн.
2. ~~Открыть *Hymnal Noted*, ч. II, № 65, с. 131~~ — **сделано 2026-12-27**: гимн, пять строф,
   «ransom», «Shall be born» и подпись про Лиссабон прочитаны по скану. Осталось: титульные листы
   1855 и 1856 гг. — только они подтвердят раздельные даты.
3. **Открыть экземпляр *The Westminster Hymnal* (1939)** (библиография установлена, оцифровки нет) — единственная опора
   превосходной степени, кроме Феннера; заодно проверить, есть ли у Нокса семь строф или
   восемь (антифон «O virgo virginum» в англиканской традиции).
4. ~~Каталог BnF по Latin 10581~~ — **сделано 2026-12-27**: нотис `cc722971` прочитан, датировка
   «vers 1500», книга женского монастыря, троп на ff. 89v–101r. Осталось: статья Гийу 2012
   (имя монастыря) и факсимиле нотации; у DIAMM фолиация 89v–93r — сверить по изображению.
5. **Даниэль 1844: найти, по какому источнику он напечатал текст.** Сама статья III прочитана (Appendix, пять строф, «Nascetur»); неизвестна сноска о происхождении — вероятно Psalteriolum, но не подтверждено
   (1841) и указатель иниципов; находка снимет `LOCATOR_HOLD` и даст чтение припева второй
   независимой перепечаткой.
6. ~~Мор, *Cantiones Sacrae* 1878, с. 82–83~~ — **сделано 2026-12-27**: скан прочитан, припев
   «Gaude, gaude, o Israel! Mox veniet Emmanuel», импринт Pustet. Осталось: изображение страницы
   (OCR сбивает диакритику) и строфы 1–4 целиком; и *Cäcilia* 1874 — не найдена.
7. **Русский лейн:** ~~Google Drive `MASTER ARCHIVE CATALOG`~~ — **обойдён 2026-12-28**, отрицательно
   в своих границах (лист управления: периодика, фото, PDF-библиотека, досье статей; песенного раздела
   нет; поиск по именам на «Гусли»/«песенник» — 0; по полному тексту на «Эммануил» — только наши же
   аудиторские файлы). Остался единственный непройденный маршрут: **печатные песенники русских
   баптистов 1910–1930-х гг. в библиотеках**. Без находки отрицательный результат остаётся
   отрицательным **в границах репозитория и Drive**.

Два пустых адресных прохода по каждому пункту — `STOP_DISCOVERY` и honest hold; дальше —
один точный запрос владельцу (издание, страницы, архив).

---

## Приложение. Что именно изменилось в статье после этой проверки

| Место статьи | Было/есть | Проверено | Правка |
|---|---|---|---|
| «первое издание — Кёльн, 1633, утрачено» | верно | A1 в цитате Саутвелла 1676 | оставить; добавить, что Саутвелл — источник атрибуции сборника Херингсдорфу |
| «7-е изд. — Кёльн, 1710» | верно | Duhr 1913 (титул) | добавить оговорку о копии 1718 у Хамахера |
| «переиздания до 1868» | верно | de.wiki/NDB, musicalion | — |
| «находка Феннера (след 1693)» | неточно | 1693 г. независимо приводят Old Roman (2026) | писать «по Феннеру указан след 1693 г.», а не «находка» |
| «припев в 1693 г. — *nascetur*» | **неверно** | MDZ, с. 244 (OCR, 2026-12-28): «Est natus pro te Israel» | припев давать как *est natus* для 1693/1710, *nascetur* называть формой Даниэля 1844 и гимнической традиции |
| «пятистрофная форма — позднейшее сокращение семи» | **неверно** | MDZ, с. 244: пять строф уже в 1693 г. | писать «пятистрофная форма — печатная с 1693 г.; семь строф добавлены Мором 1874/1878» |
| «слова 1855, музыка 1856» | верно | Fenner + воспроизведение | сохранить обе даты |
| «Коффин в 1916 перевёл Sapientia и Rex» | верно | № 37, 1916 | добавить: две строфы, не перевод гимна |
| «Нокс, 1939 — первый полный одноавторский» | верно с уточнением | Fenner + Christian Pure | «первый **как один гимн**»; назвать Хоупа 1846 как отведённого конкурента |
| «русская версия восходит к английскому тексту Нила» | частично | сличение строф | только строфа 1 и припев; строфы 2–3 без соответствий |
| «…поэтому строф Sapientia и Rex нет» | логическая ошибка | — | причину заменить: пять/три строфы в основе, а не «придёт/родится» |
| Ясько, «первая половина XX века» | одна публикация 2018 г. | сличение RBC/Ясько | «по материалам baptist-volga.ru (2018)», без даты перевода |
