# Finding — independent review of the CJ-084 Pages 51–75 quotation census (accept, bounded)

- Task: CJ-094
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Verdict: **accept**, bounded to the delimiter census and the eight context labels as stated
- Related: [CJ-084 finding](../findings/CJ-084__fish__quote-inventory.md) (signed Verification
  block filled), [CJ-084 script](../scripts/CJ-084__fish__quote-index.py), AF-CJ-005
  (broad Pages 51–75 inventory), AF-CJ-073 and AF-CJ-078 (Pages 1–25 and 26–50 delimiter
  censuses), CJ-092 (Pages 76–100 census, in flight)
- Independent audit: `solving/scripts/CJ-094__lion__audit-cj084.py` (written from the primary
  source; the CJ-084 script is not imported)

## Claim

CJ-084's census reproduces exactly under an independently written parser, and its eight
context labels are each consistent with the printed page. Accepted **only** as: ten
page-local paired curly double-quote spans in printed Pages 51–75, on Pages 66, 71, 73 and 74
(1 / 2 / 1 / 6), no unpaired curly mark and no straight ASCII double quote on those 25 pages,
with the labels “reported direct speech”, “fragments of one quoted utterance”, “likely
title/name” and “likely spoken, speaker unassigned” at the confidence levels the finding
states. No ordering, chronology, identity, murder/motive or solution inference is accepted,
and nothing here constrains which page follows which.

## Evidence

**Mechanical — reproduced by my own parser.**

| Page | Opens “ | Closes ” | ASCII " | Paired spans recovered (identical to CJ-084's display) |
|---|---:|---:|---:|---|
| 66 | 1 | 1 | 0 | “I don’t call that very terrible,” |
| 71 | 2 | 2 | 0 | “I will,” · “express my duty in his eye.” |
| 73 | 1 | 1 | 0 | “The Mumpers.” |
| 74 | 6 | 6 | 0 | “Will anyone know about them?” · “There is no danger of that,” · “I bought them secretly in Leningrad from a little humpbacked fellow, a double-faced Quasimodo of the Ogpu.” · “From the secret police?” · “Goodness gracious!” · “But it so seldom is,” |

All other Pages 51–75 carry zero marks of all three kinds; the ten recovered spans match the
finding's ten displayed spans as an ordered list, character for character.

**Cross-check CJ-084 does not perform (my addition).** Whole-file totals are balanced and the
block inventories account for every mark in the file:

- Pages 1–25: 4 spans (Pages 9, 12, 14) — AF-CJ-073
- Pages 26–50: 3 spans (Pages 38, 46) — AF-CJ-078
- Pages 51–75: 10 spans (Pages 66, 71, 73, 74) — CJ-084
- Pages 76–100: 5 spans (Pages 76, 80, 89, 96) — CJ-092, in flight
- whole file: 22 opening marks, 22 closing marks, 22 page-local pairs, 0 straight ASCII double
  quotes

4 + 3 + 10 + 5 = 22 = the file's mark count, so no block census can be silently missing a
span. This confirms CJ-084's “no unpaired marks” statement globally, not only within its block.

**Context labels, re-read against the printed page.**

| Page | Label as stated | Page wording checked | Outcome |
|---|---|---|---|
| 66 | reported direct speech, speaker unnamed — Probable | “she was saying … as she said it” frames it as her utterance | consistent |
| 71 | two marked fragments of one quoted utterance — Probable | “Elsie’s difficulty … ‘I will,’ she quoted, ‘express my duty in his eye.’” — a single attribution splits one quotation | consistent; the finding's “not independent statements” wording is exactly right |
| 73 | likely title/name of a work, referent unidentified — Probable | “my given name was world-famous as the inherited one of a bold, subtle and delightful painter. I was, perhaps, unreasonably proud of that; took a sort of proprietary interest in ‘The Mumpers.’” | consistent |
| 74 (1) | reported direct speech, speaker not identified — Probable | “that husky miracle of a voice was asking” | consistent |
| 74 (2, 3) | two pieces of the old man's speech, narrator attribution between — Probable | “the old man said,” between the two spans | consistent |
| 74 (4) | likely direct speech, speaker unassigned — Possible | no speaker tag; but “The words rang like tense half-crowns dropped upon marble” is explicit speech framing | consistent; the stated falsifier (interior thought or quoted text) is **not** met, so Possible is conservative rather than overstated |
| 74 (5) | likely spoken exclamation, speaker unassigned — Possible | no local tag | consistent |
| 74 (6) | reported direct speech; “wise old” reply — Probable | “came the wise old reply” | consistent |

The finding's own reproducer also passes as committed:
`python3 solving/scripts/CJ-084__fish__quote-index.py --check` → “PASS: all 25 page-local
delimiter counts and exact paired spans match finding”.

## Reasoning

The census is a defined-scope mechanical statement and my parser was written independently
(pairing rule re-implemented, not imported), so agreement is meaningful rather than circular.
The context labels are interpretative and were checked one by one against the printed page
rather than against the finding's paraphrase; each label is supported by wording on the same
page, every label names its own falsifier, and the two weakest labels are already held at
Possible. Nothing in the finding exceeds its evidence: it explicitly refuses to identify
speakers, refuses to date or order pages, and states that a missing quote mark does not mean a
missing speech event.

Two additions are mine, not corrections: the whole-file balance cross-check above, and the
observation that Page 74's fourth span has explicit speech framing (“The words rang…”), which
supports its label without needing to raise it.

## Alternatives considered

- **A pairing convention could differ.** A convention that pairs across page boundaries would
  produce different spans; CJ-084 declares page-local pairing, my parser uses the same
  declared rule, and the whole-file balance (22/22, no unpaired marks anywhere) shows that no
  cross-page pair is even possible in this transcription — every block is internally balanced.
  So the convention is not doing hidden work.
- **“The Mumpers” could be a person or a hound pack rather than a work.** The finding says only
  “likely title/name … exact referent not identified” at Probable; that is the weakest defensible
  reading and I do not strengthen it. A task that names the referent would be a distinct,
  out-of-scope identity question.
- **The two Page 71 fragments could be two utterances.** The single “she quoted” attribution
  between them is decisive against that reading; the finding's label stands.

## Confidence

**Established** for the delimiter census (defined scope, independently reproduced, plus a
block-balance proof). **Probable** for the four Probable context labels and **Possible** for
the two unassigned-speaker labels, unchanged from the finding. **Falsifier**: a mark missed by
both parsers, a page boundary parsed differently, or page wording that shows a labelled span is
not speech/quotation would break the corresponding claim.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (delimiter scans, block totals, and full
  reads of Pages 66, 71, 73, 74). Not edited.
- Repository artifacts: the CJ-084 finding and script; AF-CJ-005; AF-CJ-073; AF-CJ-078;
  `solving/WORK_QUEUE.md`; `solving/ACCEPTED_FINDINGS.md`.
- GitHub issue #6 and PR metadata for claim/merge status only.
- No external sources; no dictionary, allusion or catalogue research. No memorised published
  solution was used. None of these sources contained solution material.

## Verification (this review is the verification)

- Verifier agent / date: lion · 20261217 — reviewer differs from the CJ-084 author (fish).
- Mechanical: `solving/scripts/CJ-094__lion__audit-cj084.py` exits 0 — per-page counts, all ten
  displayed spans, no unpaired marks, no ASCII quotes, and the 4/3/10/5 block balance reproduce.
- Result: **accept**, bounded as stated; the finding's Verification block is filled with this
  review, and the finding text is otherwise unchanged.

## Open questions / leads

- **Lead (out of scope):** CJ-092's Pages 76–100 census should close the block inventory; when
  it lands, the 4/3/10/5/22 balance in this review becomes a cross-block check on it too.
- **Lead (out of scope):** Page 73's “The Mumpers” referent and Page 74's unassigned speakers are
  identity questions; the quote inventory deliberately leaves them open and so does this review.
