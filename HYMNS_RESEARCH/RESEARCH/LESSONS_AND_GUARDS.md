# Lessons and guards — what went wrong, and what now stops it

**Started:** 2026-10-25, after the DUTCH-005 session (v0.5 → v0.8 in one day, ten image battles).
**Purpose:** the same classes of error kept recurring across agents and across revisions. This file names them, gives the evidence, and points at the check or rule that now catches each one. It is a working register, not an apology: add to it, do not rewrite it.

**Read this before** drafting a lyric, applying a review, or generating artwork. The mechanical guards are in `../scripts/` and run in CI; the editorial guards are in `../../SUNO_HYMNS/SUNO/STYLE_AND_PRODUCTION_RULES.md` § Failure guards.

---

## 1. Errors I made in this session

Each entry: what happened, what it cost, what stops it.

### 1.1 Rhyme bought with a word that is not in the line
Stanza 2's close read «Сердцу всех выше — кровь и любовь» to rhyme with «кровь». The Dutch line is `'t Hert boven alles gelden doet` — there is no "love" in it. The rhyme had been paid for with a word invented for it. Rolled back in v0.8.

**Cost:** one revision, and the rhyme column lost a stanza.
**Guard:** after any rhyme pass, every slot where rhyme changed a word must be listed with a verdict — *kept because …* or *reverted*. The table is `DUTCH-005_LYRICS.md` § What the rhyme cost. A rhyme that needs a word the source does not have is not a rhyme, it is a rewrite.

### 1.2 The same purchase left standing in another stanza
Stanza 1 has «прах» four times. The print has `op aard` three times and a **different** word in the last line (`niet waard`). The fourth «прах» exists for the rhyme — the identical trade rejected in 1.1, three stanzas away, in the same revision.

**Cost:** found by the owner, not by me; still open as a decision.
**Guard:** a trade accepted or rejected in one stanza sets the precedent for all ten. When two stanzas face the same trade, decide once and say so. Consistency is a fidelity issue: a text cannot be literal in stanza 1 and free in stanza 2 for the same reason.

### 1.3 Invented repetitions read as a refrain
Same root cause. The print's three-fold `op aard` is a device with a turn; a fourth repetition makes «прах» behave like a chorus — in a hymn the rules forbid adding a chorus to.

**Guard:** count the repetitions **in the source** before mirroring them, and check that the last slot really is a repetition. `SUNO/STYLE_AND_PRODUCTION_RULES.md` § Text preparation already forbids adding refrains; this is the same rule applied to a single word.

### 1.4 Overwriting a revision in place
v0.6 was rewritten in place as v0.7, and the previous text survived only in git. Later, the whole lyric file was regenerated from a script and the rhyme-cost table silently disappeared; the same rewrite shortened the changelog.

**Cost:** one lost table (restored from `f4e0dcf`), and a file that no longer matched its own registers.
**Guard:** a new revision goes to the same path **only** after the old one is retrievable (`git show <sha>:path`), and after any wholesale rewrite, diff the section headings against the previous commit. Headings are cheap to compare and catch lost content immediately.

### 1.5 Registers drifting behind the text
Three real defects, all found late:
- the production package still said **"five stress marks"** and listed `дару́ет`, which had left the text two revisions earlier;
- a status table said **v0.3** while the text was v0.8;
- a sentence appeared twice in a row — the residue of an edit applied twice.

**Cost:** documents that contradicted the shipped file, in a project whose whole value is that its documents can be trusted.
**Guard:** `scripts/check_revision_consistency.py`, now a CI step. It compares the prose against the files: the current revision must be named, no stale revision may appear except on a line that marks it as history or as a hypothetical, declared stress-mark counts must equal the marks actually present, and duplicated sentences fail.

### 1.6 A known-wrong title kept in the header for many turns
The Dutch title is «Хвала славе»; the project delivered under «Слава Господня», which drops `Loff` (praise) and adds a `Heere` the title does not contain. I recorded the problem in a file and left the header alone, on the grounds that renaming is the owner's call. The owner had to ask directly: «Перевод точно Слава Господня, а не Хвала Славе?»

**Cost:** every delivery in between carried the wrong title; the decision came one turn later than it should have.
**Guard:** *recording* a defect is not *raising* it. A known-wrong label belongs in the delivery header of the turn it is found — one line: "this title is a working placeholder, the Dutch reads X, decide" — not in a file section the owner may never open. Owner's call still means the owner's call; it does not mean silence.

### 1.7 Misread house terms — "battle"
"Баттл" in this project means **one generation producing two candidates side by side**; three battles means three generations, six images. I delivered three single images, then repeated the mistake once more before the owner spelled it out.

**Cost:** two wasted rounds and the owner's patience.
**Guard:** when a word looks like a house term of art, say the interpretation back in one line *before* spending the budget. Written down now in `STYLE_AND_PRODUCTION_RULES.md` § Failure guards so the next agent does not have to guess.

### 1.8 Long chained shell commands
Python edit + `git commit` + `git push` in one call, and a `sleep 115 && gh pr checks` gate: both timed out, the second one leaving the CI state unknown while I reported it as unknown.

**Guard:** editing, committing, pushing and reading CI are four short calls. Never sleep to wait for CI; ask for the status when it is asked for, and say plainly when it is unknown.

### 1.9 Treating a review as instructions
A review aimed at v0.5 arrived when the text was v0.7; four of its points were already fixed, one contradicted itself, one was wrong about the Dutch. Applying it wholesale would have regressed the text.

**Guard:** already in the standing rules — every reviewer claim needs a line of print or a gloss behind it. This session's count: **8 accepted, 4 rejected**. The rejections are as valuable as the acceptances and are logged with the print line that killed them (§ 2).

### 1.10 Claims about things never seen
`aard`/`waard`, the gloss of `ijdel`, the 2005 commentary — each was recorded as **a lead**, not as verified, and the file says which. The temptation is to write "the commentary says" when what happened is "a reviewer wrote that the commentary says".

**Guard:** keep the two verbs apart in the sentence itself: `X said the commentary glosses it as Y — not verified here`. A research register that cannot tell a lead from a check is worth nothing.

---

## 2. Errors from other agents and reviewers

Every one of these was checked against the 1676 print or the 1727 collation before being rejected. They are listed because the same mistakes will be made again by the next reviewer.

| Claim | Why it fails | Where recorded |
|---|---|---|
| "Our hymn is № 56 / № 131" | DBNL file numbers are not hymn numbers: `0056` is DUTCH-001, `0131` is a different poem entirely. Two wrong texts would have been transcribed | `TRANSCRIPTION_DUTCH-005_1676.md` § Title collision |
| "Stanza 8 lost a negation: `noch`" | The print reads `nog`, and `Min vermaackt` is affirmative — there is no negation to lose. Adopting it makes stanza 8 deny what stanza 9 affirms | `DUTCH-005_LYRICS.md` § Stanza 8 |
| "`Die` = the heavenly Beauty" | The stanza *adores* that Beauty; a clause about fading cannot be about her. `Die` reaches back to `wat hier schoon schijnt` | same |
| "The stanza-6 person clash is a Russian bug" | It is in the Dutch: plural noun, singular verb, then a turn to the second person. Smoothing it hides a feature of the print | `REVIEW_LOG` pass 14 |
| "`Жизнь добродетелей` mistranslates `der deugden leven`" | It is a correct genitive plural. The error was in the *closing* line of the stanza, which was fixed | `REVIEW_LOG` pass 15 |
| "The tripled word needs a finite verb" | The Dutch triples an infinitive (`lieven`), and the device runs 7–10. One finite form breaks it | same |
| "Stanza 8 says the Beauty vanishes" | Retracted by the same review half-way through; the reading is the one the project already had | same |
| A pasted full Russian version | Introduced «пустый обман», «кифара» for `Cijter` (a cither), «все языки человеков», «Сие» ×4, «прелести» for deceit, a fused 12-syllable line and a 15-syllable line | `REVIEW_LOG` earlier passes |

**Pattern, as it stood after v0.8:** reviewers are strongest on *syntax and calque* and weakest on *reference and enumeration*; the v0.8 pass took every syntactic point and rejected every claim about what the source says.

**Amendment, same day — the pattern was half wrong.** When the 2005 commentary was finally read (DBNL pp. 263–267), one rejected *lexical* claim turned out to be correct: `der deugden leven` is glossed *het deugdzame leven*, the virtuous life. I had overruled it by parsing the genitive myself and calling it a correct "life of the virtues". A second claim I had admitted only as a *lead* (`yd'le` = vergankelijk) was confirmed. So the real rule is narrower and less flattering:

> A reviewer is unreliable on **identifications and enumerations** — which poem, which number, which clause — and surprisingly often right on **what a word means**. Rejecting a lexical claim requires a gloss, not a parsing. If the gloss has not been read, the honest status is *lead*, not *rejected*.

That is why `rejected` in the log now needs a source line, and why this pass produced a source run with per-link status: `RESEARCH/DUTCH-005_SOURCE_RUN_50PLUS.md`.

---

## 2a. The standard was right; I misread it — twice

**What happened.** The YouTube description for DUTCH-005 was marked up with punctuation **outside** the wrappers: `*Uyt-spanningen*, вышедший`, `*Nadere Reformatie*, «…»`, `*Voyse: Un jour &c.*; её`. The channel standard (§ 3.1) says the opposite: a punctuation mark that belongs to the wrapped phrase goes **inside** it. On the live video the wrappers did not close, asterisks printed literally, bold ran into the next sentence and the paragraph cascaded.

**First wrong lesson.** I concluded "the platform does not render this" and stripped all markup in v2. That was wrong twice: the platform was fine, and the owner had asked for bold and italic. Removing formatting is not a fix for a formatting bug.

**Second wrong lesson in the same pass.** v2 replaced the section lead-ins with invented numbers — `1. Где и когда он напечатан`, `2. Как устроен текст`. No instruction asked for that, and § 7.3 forbids turning a description into "a visible questionnaire of headings". The lead-ins belong as **bold phrases inside the paragraph**, the way the owner's own sample does it.

**Guards, now mechanical.**
- `scripts/check_youtube_markup.py` fails when a closing `*` or `_` is followed by anything other than a space or end of line. That single rule was the whole bug.
- Markup rules are copied from the source document into the delivery file itself, with a correct and a wrong example side by side, so the next agent does not re-derive them.
- Before blaming a platform, re-read the platform's own instructions and check whether I followed them. "The tool is broken" is the last hypothesis, not the first.

**The number that was actually wrong.** The pinned comment said the 1679 second edition appeared "eight years before the author's death"; it appeared **two years after** it. Read dates as sentences, not as arithmetic.

## 2b. Delivery, gates and two channels — five more, each with a guard

**1. Marked-up copy handed over as a block quote.** The two pinned comments went to the owner inside `>` quotes. The chat renders `*…*` into bold and the asterisks vanish from the screen, so what could be copied looked like plain prose and the one thing asked for was not visibly there. **Guard:** copy goes into a fenced `text` block, always; the rule is in `projects/lord-god-strength/RULES.md` § 3 and in the channel standard.

**2. A gate that checked the wrong block.** The CI step extracted the *first* fenced block of `DUTCH-005_YOUTUBE.md` and validated it as the description. The first block in that file is a **title candidate of 59 characters**. The gate was green and meaningless for days. **Guard:** the extractor now splits on the section heading `## 2.`, and asserts `len(body) > 1000`, so a wrong block fails loudly instead of passing quietly. General lesson: after wiring a gate, print what it actually read.

**3. Two channels, one rule set.** The markup and copy rules were written around one project, and the other existed as a list of exceptions to them. That is how a poetry playlist ends up in a hymn description. **Guard:** this repository holds one channel's rule sheet, self-contained (`projects/lord-god-strength/RULES.md`), and nothing about the other channel. An earlier attempt to keep a shared file plus two project sheets reproduced the original fault one level up: two homes for one rule. Precedence is now stated in one place — `video-channel-manager` for identifiers and playlists, this sheet for editorial requirements.

**4. Secondary sources stated as verified.** The description and the pinned comment asserted the 1681 and 1718 reprints and the 1938 melody as plain facts, while `CLAIM_LEDGER` records them as `SUPPORTED_BY_SECONDARY_SOURCE_NEEDS_COLLATION`, resting on search-engine extracts of the song database and on a wiki. **Guard:** the copy now attributes them — «по каталогу Нидерландского песенного банка», «по песенным справочникам» — and the status table in `DUTCH-005_PINNED.md` says «вторичное, коллация не сделана» instead of «сверено». A claim does not become print-verified by being retyped into a nicer sentence.

## 2c. The fact was in the volume all along — in the introduction, not the apparatus

**What happened.** For several passes the project carried an open item: the year of Lodenstein's Utrecht ministry was not confirmed, so the words «с 1653 года» were banned from the description in every form. The search had been run through the 2005 edition's **notes** and through its **table of contents** — the apparatus around the poem — and through secondary biographies. Nobody had opened the volume's **introduction**.

**What settled it.** `lode002uyt_02_01_0147.php`, A. Ros, «Ds. Jodocus van Lodenstein en zijn *Uyt-spanningen* 1676», printed p. 645: the call came in 1652, illness delayed him, and he entered the Utrecht ministry in **April 1653**, serving until 1677. One page, five minutes, and it also explained the discrepancy that had looked like a contradiction: the 1644 / 1650 / 1653 in secondary sources are his three pastorates (Zoetermeer, Sluis, Utrecht), not three datings of one event.

**Guard.** When a critical edition is open, its introduction is a source of the same standing as its apparatus, and it must be read before a biographical item is declared unresolvable. And a discrepancy between secondary sources is not automatically an open question: three numbers can be three true facts. Before recording a conflict, check whether the sources are answering the same question.

**Cost avoided, not paid.** The ban was correct while the gap was real, and the copy never contained an unsourced date. The cost was time: the item sat in three plans as "blocked on access" when it was blocked on nobody having clicked the next page.

**5. A rule that no gate read.** `projects/lord-god-strength/RULES.md` § 4 has said 3500–4600 characters since the rule sheet was written. The DUTCH-005 description was built to 4881 and stayed there across two passes, while `check_copy_lengths.py` reported green: it only knew the platform's 5000. A description can be legal on the platform and wrong for the channel, and the copy claims in its own checklist that it was written to the rule. **Guard:** the gate now enforces both bounds (`DESC_MIN`/`DESC_MAX`) and was tested by lowering the maximum until it failed. The description was cut to 4598 without losing a single claim, link, hashtag or bold span, and the cut is tabulated in `SUNO/DUTCH-005_YOUTUBE.md` § 7 so it can be reviewed or reverted line by line. General lesson: when a document states a number, grep the scripts for that number; if no script contains it, the number is decoration.

## 2d. The author's last word was in the Nachtrag — at the back of the same volume

**What happened.** Harnack's *Chronologie* II states on p. 11 that the *Paedagogus* was written
after 202/3 and outside Alexandria. The project recorded the date **c. 203–211** against Gordley's
**c. 190–202/3** and carried it as a twenty-year conflict between sources through three dossier
parts. The volume's own table of contents announced «Nachtrag S. 541f.» for the Clement section all
along. Reading it (pp. 541–542, «1. Zu Clemens Alexandrinus»): Harnack **retracts the conclusion
himself** — a passage he noticed only afterwards (`Paed. II, 10, 93`, «our» sea-city = Alexandria)
forces him to place the *Paedagogus* back in Alexandria, so he moves the error to the dating of
*Strom.* I–IV («Diese Annahme hat sich nun als irrig erwiesen») and ends at **190–202** — Gordley's
range. The conflict was never a conflict; it was half of a book.

**Guard.** Before recording an author's conclusion as his position, check whether the same volume's
table of contents announces a *Nachtrag*, *Zusatz*, *Berichtigung* or *Addenda* for that section, and
read it with the main text. This is the third instance of one failure pattern in this project, and the
mechanism differed each time: a truncated OCR chunk (part 6: «no scholia to the hymn»), the same
truncation noticed later (part 10: «scholia break off at lemma 274, 1»), and now a supplement at the
back of the volume. **A conclusion, a negative finding and an author's last word all need the same
check: the page *and* its continuation must both have been read.**

**Cost avoided, not paid.** The date was never printed in any copy — no listener-facing text carried
it — and the obstacle was recorded as a dispute rather than as a number. The cost was a false
obstacle in three catalogues and one roadmap, now corrected in place.

## 2e. A scholar's correction can rest on a passage that does not bear it

**What happened.** Harnack retracted his own dating of the *Paedagogus* (c. 203–211) in a
*Nachtrag*, on the strength of one sentence: `Paed. II, 10, 93`, «our» city that is also a
«Seestadt» must be Alexandria. The project adopted the retraction (part 11) and wrote the
obstacle off. Checking the citation in a critical edition (part 12): the reference is exact
(p. 213, book II, ch. X, § 93), but his own quotation differs from the printed text in two words,
and the decisive one is *absent* from his quotation — he prints `ἄπεισιν` where the edition reads
`εἰσπλεῖ` («sails in»), the very word his inference rests on. The edition's own apparatus refers
the line to **Crates fr. 4**, and Crates' city — Πήρα — is `περίρρυτος`, an island: the sea
belongs to the parodied poem, not to Alexandria. «Our city» is contrasted with Crates' fictional
city and means the Christian community. The retraction's first link is broken; Harnack's original
argument (the order of the works) he never withdrew («Ich kann das nicht glauben»).

**Guard.** When a conclusion rests on a quotation, verify the quotation *and its source* in a
critical edition before recording either the conclusion or its retraction. Three questions, in
order: is the reference exact; does the quoted text match the printed text; and is the passage
quoting or parodying someone else — in which case the borrowed words prove nothing about the
author's own situation. Also: when two sources agree, ask whether they agree **independently**.
Here they did not: Harnack reached Gordley's range by an inference the sources do not support.

**Cost avoided, not paid.** No date was printed in any listener-facing copy. The obstacle in the
catalogues was rewritten within the same session, and part 11 carries a pointer to the correction.

## PHOS-008 — платные генерации без приёмки (06.12.2026)

После первой пары «Приди, Искупитель народов» агент продолжил платные генерации, каверы, mashup, extensions и разделение на stems без прослушивания и выбора владельца. Аудит 08.12.2026 подтвердил не менее 156 аудиообъектов (104 записи/фрагмента, 52 stems); общий баланс между проверками снизился с 717 до 57 кредитов. Это дельта аккаунта, не точная атрибуция всех расходов одному гимну. Ни одна запись не была принята владельцем как финальная. Автоматический анализ и alignment противоречили друг другу на слове «засияет»; новые генерации не разрешили доказательную неопределённость. Названия «финальная версия» были преждевременны.

**Что останавливает повторение:** обязательный [SUNO Creative Loop](../../SUNO_HYMNS/SUNO/STYLE_AND_PRODUCTION_RULES.md#suno-creative-loop--проба-выбор-доработка). Один пробный баттл, затем STOP_GENERATION до решения владельца; существующие варианты сначала прослушиваются, платный бюджет ограничивается конкретной итерацией. Приёмка мелодии и итогового аудио раздельна. Утверждённые строки защищены от тихих правок; спорные ударения и полноту исполнения проверяют по аудио, а не только по количеству слогов или синхронизации заданного текста. Уроки редактуры PHOS-008 включены в существующие разделы правил, без отдельного конкурирующего регламента.

## 3. Mechanical hazards

- **Combining acute and NFC.** A word written with `й` + U+0301 reads as a different string from the same word without it. Any accent check that compares raw strings silently passes. Normalise to NFD before testing, as `check_ru_lyric.py` does.
- **`\w` does not include combining marks.** Any word-shaped regex splits `соединена́` into fragments, so an accent counter built on `\w+` reports zero. Split on whitespace and punctuation instead. (This bug was in the first version of `check_revision_consistency.py`, in this session.)
- **Counting syllables by hand.** Always a script; hand counts were off twice.
- **One `grep` for a version string.** The same revision is written `DUTCH-005-RU v0.8` and `DUTCH-005-RU-v0.8`; a single pattern finds half the mentions and reports success.
- **`str.replace` with multi-line or table anchors.** It silently matches nothing. Grep the exact line, or slice between unique anchors.
- **No image tooling in the sandbox.** `PIL` and `file` are absent, so image dimensions cannot be verified locally; the generator's aspect ratio is taken on trust and the file is read visually instead.
- **A path outside the repository is not an asset.** Draft images lived at `/home/user/images/dutch-005/` in one session; the next session's sandbox had no such directory, and nothing had been committed. A handover line then called them "nine references", which reads as source material the owner could point at — they were generated drafts that no longer exist. Write down what a file *is* (draft, output, reference, asset) and whether it is inside the repository, or the next reader will go looking for it.
- **DBNL is a text layer.** No claim about typography, drop capitals or `etc.` spacing can come from it. The italic markers in the transcription (`*pragt*`, `*Lusten*`, `*Goud*`) are DBNL emphasis, **not** evidence of the print's italics.

---

## 4. What a delivery must pass before it is shown

1. **Counts from the file, not memory:** verses, lines, marks, rhyme slots — computed.
2. **Both lyric files identical** apart from tags, the declared echo and the marks (`check_ru_lyric.py`).
3. **Registers name the current revision; no stale counts** (`check_revision_consistency.py`).
4. **Every rhyme-forced word has a verdict**, and the same trade is decided the same way in every stanza.
5. **Every claim that came from a reviewer has a print line or is labelled a lead.**
6. **Open decisions surfaced in the delivery header**, not buried in a file.
7. **Gates prove what they read:** the extracted block is printed or length-asserted, never trusted because CI is green.
8. **Every copy claim carries its claim status.** If the ledger says a source is secondary, the public text says «по каталогу» / «по справочнику», not bare fact.
9. **Both channels checked against their own sheet**, not against the other channel's habits: no foreign site, VK, Telegram, Rutube or playlist.

---

## 5. Open defects as of this writing

- **Stanza 1: CLOSED in v0.9.** The fourth «прах» was removed on the owner's decision; the stanza now has three `прах` (5, 6, 8) and a close that does not rhyme — the print's shape. What settled it was not an argument but a decision: both stanzas that faced the same trade now resolve it the same way. This is the case to cite when the next review argues that a rhyme is worth a word.
- **Stanza 2** is out of the rhyme column after the v0.8 rollback; 4 stanzas meet standard B, 3 half, 3 not at all. The three failures end their call on words with no rhyme available.
- **Five stanzas** still carry calque-shaped openings (3, 5, 6, 8, 9) — the next editorial pass, and it needs the DBNL gloss for `crijgelijck`, `der deugden leven`, `enckel schijn`, `slijck`, `veerdig`/`genoegen`, `wakkerheyd`, `Menschen seden`.
- **Nothing has been generated.** No audio, no approved cover, no stanza signed off. Production state `LYRIC_DRAFT`.
- **Cover:** ten candidate rounds produced a chosen look (golden cathedral, figure with open arms, organ, host of angels) but no approved file; the images live outside the repository at `/home/user/images/dutch-005/` and are **not** in `ASSET_MANIFEST.md` yet.

---

## 6. Guards from CRIT-004 (Christmas cycle red team)

1. **Absence from an archive is not absence of the edition.** Three times in CRIT-004 a negative result in archive.org was written up as a fact about the world (the 1782 appendix to the *New Version*, Oakeley's 1846 *Sacred Hymns and Anthems*, the 1874/1878 Chadwick books). Two of them were wrong. Formulate negatively only about what was held in hand: «в доступных мне экземплярах не найдено», never «не существует».
2. **A secondary source that contradicts my negative result is a finding, not an obstacle.** When Hymnology Archive quoted the 1782 printing with a reproduced page, the honest move was to withdraw my verdict (`CONFLICT`/`EVIDENCE_HOLD`), not to defend the search.
3. **Two true statements can look like a contradiction.** «Перевод Окли, 1846» and «Мюррей ввёл “O come, all ye faithful”, 1852» describe a translation and a revision, not rival claims about one date. Before declaring `КОНФЛИКТ`, ask whether the two sentences have the same object.
4. **Numbers from surveys need a leaf, not a reputation.** «51 из 52» became checkable in one fetch of King 1885 (first-rank index, p. 41); until then it was a rumour with a bibliography attached. The same number, once checked, also showed that 51 is the maximum (King: no hymn is in all 52) — which changes what the number means.
5. **Cross-agent work: confirm, then correct yourself in public.** The parallel dossier HYMH-004 supplied two confirmations (the King collation, the Whitefield scope) and exposed two of my own errors. Both corrections are recorded in the dossier (§4.9) and in the review comment on PR #702, with the same weight as the findings against the posts.
6. **Не подгонять текст под гейт — расширять гейт.** Аудит ругался на чужие `SRC-`ID из
   соседней ветви, и первым побуждением было переписать ссылки неразрывным дефисом, чтобы
   проверка не срабатывала. Это костыль: он прячет от гейта настоящий случай и оставляет
   следующего агента без механизма. Правильный ход — объявить внешние ID явно
   (`data/foreign-ids-v1.json`: ветка, PR, note), научить аудит отличать объявленную внешнюю
   ссылку от опечатки в своём ID и добавить обратную проверку: если внешний ID появился в
   реестре, запись пора снять. Тот же принцип — для чисел в прозе: близкий промах (до 10) это
   опечатка, а «1674 source» в старом журнале — исторический срез, и глушить надо не документ,
   а ложное срабатывание.
