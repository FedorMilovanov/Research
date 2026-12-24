# SUNO prompt and version register

## Non-negotiable rule

The exact prompt must be stored verbatim from the submitted prompt text or recovered from the owner's authoritative record. A style description reconstructed from memory is not the original prompt. When the exact text is not available, state NOT CAPTURED.

## Required version fields

- work ID and version ID;
- historical source ID and lyric revision ID;
- exact prompt text and prompt revision/hash;
- generation date/time when known;
- model / mode only when the owner records it;
- vocal assignment, section tags and pronunciation notes;
- output filename, format, duration and file hash after actual readback;
- cover ID and approval state;
- export settings and metadata readback;
- QA state, open defects and release URL/receipt.

## Current capture

| Version | Audio export reported | Exact prompt | Exact lyric revision | Actual file metadata readback | Public URL |
|---|---|---|---|---|---|
| DUTCH-001-V1 | Yes, local WAV/MP4/MP3 paths reported | NOT CAPTURED | NOT IN REPOSITORY | Prior properties reported; re-read actual files before relying on them | NOT VERIFIED |
| DUTCH-002-V1 | Yes, local WAV/MP4/MP3 paths reported | NOT CAPTURED | NOT IN REPOSITORY | Prior properties reported; re-read actual files before relying on them | NOT VERIFIED |
| DUTCH-002-V2 | Yes, local WAV/MP4/MP3 paths reported | NOT CAPTURED | NOT IN REPOSITORY | Prior properties reported; re-read actual files before relying on them | NOT VERIFIED |
| DUTCH-003-V1-REPORTED | MP3 filename reported; QA incomplete | NOT CAPTURED | NOT IN REPOSITORY | ID3 tag readback and cover state unconfirmed | NOT VERIFIED |
| DUTCH-004-RU-DRAFT-v0.1 | **None — nothing generated** | `PROMPT-DUTCH-004-V1`, authored in this repository, never submitted | v0.1 draft in the production package | NOT APPLICABLE | NONE |
| DUTCH-005-RU-v0.10 | **Owner reports a finished upload; no file, duration or settings held here** | five directions `STYLE-DUTCH-005-A`…`E` in `DUTCH-005_STYLE.md`; **which one was sent is not recorded** — `NOT_CAPTURED` until the owner supplies the exact text | v0.10 in `DUTCH-005_LYRICS.md` (replaces v0.9: stanza 3.2); tagged copy in `DUTCH-005_LYRICS_SUNO.md`; **which stanza-3 line is in the audio is unconfirmed** | NOT APPLICABLE | NONE RECORDED |
| PHOS-001-RU-v0.5 | Draft arrangement, distinct from recovered takes | Authored A–E; exact submission of revised prompts unverified | Draft in `PHOS-001_LYRICS.md` and `PHOS-001_LYRICS_SUNO.md` | See W36 | NOT VERIFIED |
| PHOS-001-RECOVERED-T1 | MP3 and MP4 verified locally; full signal correspondence W37 | Recovered platform style P1 below | Platform lyric metadata + medium-confidence automated structure check; exact transcription open | ffprobe + SHA-256 + UTF-8 tags + signal QA W36–W37 | [YouTube work publication](https://www.youtube.com/watch?v=OIe6sNb79Vc); exact T1 public rendition not verified |

## Authored versus recovered prompts

Two different objects are recorded here and must not be confused:

- **Recovered prompt** — the exact text that was actually submitted to SUNO in an earlier session. For DUTCH-001, DUTCH-002 and DUTCH-003 no such text is held: `NOT_CAPTURED`. It must be recovered from the owner, never reconstructed.
- **Authored prompt** — a prompt written in this repository for a work that has not been generated. DUTCH-004's `PROMPT-DUTCH-004-V1` and DUTCH-005's `PROMPT-DUTCH-005-V1` are of this kind and carries `promptState: AUTHORED_NOT_YET_SUBMITTED`. The validator requires its `promptText` to appear byte-identically in the production package **or in a document named by `promptDocuments`** — for DUTCH-004/005 the style file — so the registry and the document cannot drift while the artifacts stay separate.

## Style selection

Choose style from the text's literary type and rhetorical arc. The owner's general preference is a restrained, dark, acoustic sacred sound; strings, cello and contrabass may fit. Avoid harsh or “smoker-like” bass. These preferences are not a replacement for a per-track prompt, nor evidence that the historical poet used those instruments.

For a text with a verified tune instruction, the prompt may explicitly say “modern setting inspired by the source's devotional context”; do not claim historical authenticity unless separately proven.

## PHOS-001 — W36 recovered platform metadata (2026-12-17)

Read directly from authenticated Suno library search and individual audio retrieval. Labels T1–T5 are local evidence labels, not platform IDs. All five are complete/private. Private identifiers, account handle and URLs are not copied to Git. Dates are UTC. Duration and textual metadata are not audio QA.

| Take | Created UTC | Seconds | Style | Lyric metadata | Evidence |
|---|---|---:|---|---|---|
| T1 | 2026-10-25T23:33:54.723Z | 98.8458125 | P1 | nominative address, refrain, first-line fragment outro | liked; downloaded/exported |
| T2 | 2026-10-25T23:12:37.187Z | 95.01827083333333 | P1 | nominative address, refrain, first-line fragment outro | not selected |
| T3 | 2026-10-25T23:01:47.235Z | 109.56 | P1 | nominative address, refrain, first-line fragment outro | not selected |
| T4 | 2026-10-25T22:57:04.582Z | 148 | P2 | vocatives; additional repetitions and elongated Бог | not selected |
| T5 | 2026-10-25T22:50:40.655Z | 88.8 | P3 | vocatives; six lines without written refrain | not selected |

### Exact metadata.style (P1; T1–T3)

```text
ancient Greek Orthodox lamp-lighting hymn, through-composed, a cappella, one male cantor singing a clear modal melody in a Byzantine-flavoured mode on E, a male choir holding a soft ison drone on the tonic beneath him, the drone entering only after the first two lines, strictly syllabic declamation, one syllable per note, no melisma, no vocal runs, no vibrato, natural diction, narrow range, a firm slow pulse rather than free drifting rubato, short two-bar breath of silence as the introduction, the whole six-line Russian text sung once from beginning to end with no repeats and no chorus, then a short held final chord and silence, large but clean stone-church acoustic with an intelligible forward cantor, no percussion, no organ, no strings, no synthesizers
```

### Exact metadata.style (P2; T4)

```text
Hymn, low dark male cantor in a half-spoken, clear narrow-range delivery; firm slow pulse; soft male choir joining with a tonic ison drone after two lines, a cappella in a Byzantine-flavoured mode on E, strictly syllabic; two-bar silent opening, through-composed single pass, held final chord; large clean stone-church acoustic, cantor forward and intelligible.
```

### Exact metadata.style (P3; T5)

```text
Greek Orthodox hymn, ancient through-composed chant; firm slow pulse; large, clean stone-church resonance with a dry, close, forward cantor; two bars of silence before the chant, then an E-centered Byzantine-flavoured melody with a male ison drone entering after the first two lines, held final chord and silence; one male cantor, hushed and intimate, clear narrow-range syllabic delivery, with a soft male choir drone beneath.
```

These are verbatim returned style fields, not proof of exact raw request parameters. T1–T3 style P1 says no repeats/chorus, but metadata.lyrics contains two written refrains and a fragment of line 1 in the outro. Preserve the difference from authored R1 (line 6 outro). T4 includes vocatives and extra words/repetitions in its lyric field; T5 includes vocatives and no written refrain. Exact audio transcription and final take approval remain open. No new generations performed.

W37 listening evidence: automated Suno analysis of T1 reported initial words before Christ's address (~19 s), three Trinitarian refrains and reprise of opening text (~84–94 s), layered male a cappella choir. Medium confidence only; exact word count, pronunciation and owner approval remain open. The contradictory written style/lyric metadata are preserved, not silently rewritten. [Evidence checkpoint](https://github.com/FedorMilovanov/Research/pull/680#issuecomment-7819128726).

W39: YouTube publication of the work verified by exact-ID catalog lookup (https://www.youtube.com/watch?v=OIe6sNb79Vc); the exact public audio-to-T1 association is not certified. Telegram remains unverified. No new generation.
