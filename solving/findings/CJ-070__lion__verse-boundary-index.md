# Finding — verse-boundary index and continuation screen

- Task: CJ-070
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Status: Proposed. Mechanical index self-accepted only through Step 5e path 1 (script);
  every candidate continuation below is **not retained** and needs independent review.
- Related: AF-CJ-010 (provisional continuity protocol); AF-CJ-056 (pilot edge/coverage
  register — the seams this index re-describes); AF-CJ-027 (12→13), AF-CJ-029 (23→87),
  AF-CJ-042 (41→93), AF-CJ-044 (49→50), AF-CJ-053 (65→90); rival pairs 23→24, 86→24,
  86→87 recorded in CJ-031/CJ-063.
- Reproduction: `python3 solving/scripts/CJ-070__lion__verse-boundary-index.py --write`
  (audit exits 0; dossier `solving/findings/CJ-070__lion__verse-boundary-index.txt`).

## Claim

The repository transcription marks verse quotations by indentation. Classifying all
100 printed pages by boundary form (script, mechanical) yields a small, exact structure:
**9 pages carry indented verse lines; 6 pages end mid-verse; 3 pages open mid-verse with a
de-indented first line; 3 pages open with a single leftover verse line followed by prose;
2 pages end mid-sentence in prose; 2 pages open with a lowercase word.** No other page
falls in any of these classes.

Two consequences follow, one descriptive and one a bounded candidate set:

1. **Descriptive (Established):** every ledger-accepted quoted-verse seam in the
   repository — Page 12 → 13 (AF-CJ-027), 23 → 87 (AF-CJ-029), 41 → 93 (AF-CJ-042),
   49 → 50 (AF-CJ-044) — joins one of the six mid-verse page ends to one of the six
   pages that open inside a verse quotation. No accepted seam joins a mid-verse page end
   to a page that opens in ordinary prose.
2. **Candidate set (Possible at most, nothing retained):** verse form alone generates
   6 × 6 = 36 candidate pairs. Only 7 of them are on record, so 29 mechanically
   class-matching pairs have never been assessed semantically. Two are worth naming:
   Page 92's mid-verse ending has **no** on-record continuation, and Page 86's is
   contested between 24 and 87.

Separately, the same method isolates a four-page mid-sentence prose cluster (tails 66,
73; heads 67, 74) whose pairings form a 2 × 2 with two globally coherent readings. It is
recorded here as a lead, not as an edge.

## Evidence

All quotes below are verified literally against their printed page by the committed
script (29 spans). Indentation is preserved in the representation as it appears in
`Cains_Jawbone_full_text.md`.

### Class V — mid-verse page ends (6 pages)

| Page | Last line(s) as printed | Why it is a boundary |
|---|---|---|
| 12 | “The golden one is gone from the banquets,” / “She, beloved of Atimetus,” | verse block opens on this page and the page ends on a comma |
| 23 | “But rum alone’s the tipple, and the heart’s delight” | verse line is the page's last line, no terminal punctuation, and the line is syntactically incomplete |
| 41 | “But M’Cullough ‘e wanted cabins with marble” … “Social Hall” | indented list continues to the page edge and stops |
| 49 | “Bring Palamabron, horned priest, skipping upon” … “And silent Elynittria, the silver-bowed queen,” | verse list ends on a comma |
| 86 | “But we have all bent low and low and kissed the” / “quiet feet” | verse block ends the page with no punctuation |
| 92 | “Yet now my heart leaps, O beloved!” … “living and blue” | verse block ends the page with no punctuation |

### Class V′ — pages that open inside a verse quotation (6 pages)

| Page | Opening as printed | Sub-class |
|---|---|---|
| 13 | “Rintrah, where has thou hid thy bride?” followed by indented “Weeps she in desert shades?” … “Ocalythron.” | de-indented first verse line + indented continuation |
| 42 | “Just broken to twine round they harp-strings, as if” followed by indented “no wild beat” … “as was meet…” | de-indented first verse line + indented continuation |
| 93 | “And pipes for closets all over, and cutting the frames” followed by indented “too light,” … “I’m dying to-night. . . .” | de-indented first verse line + indented continuation |
| 24 | “Of Cathleen, the daughter of Houlihan.” | single leftover verse line, then a blank line and prose |
| 50 | “The swallow, the bright Homonoea.” | single leftover verse line, then prose |
| 87 | “Of the old bold mate of Henry Morgan.” | single leftover verse line, then prose |

The nine pages that contain indented verse at all are exactly 12, 13, 23, 41, 42, 49,
86, 92, 93. Every one of them is either a mid-verse end or a mid-verse opening, or both
(13, 42, 93 open mid-verse and return to prose; 12, 23, 41, 49, 86, 92 close the page
mid-verse).

### Accepted seams re-expressed through the classes

| Accepted seam | Tail class | Head class | Ledger |
|---|---|---|---|
| 12 → 13 | mid-verse end | 13 opens mid-verse | AF-CJ-027, Possible |
| 23 → 87 | mid-verse end | 87 opens with leftover verse line | AF-CJ-029, Possible |
| 41 → 93 | mid-verse end | 93 opens mid-verse | AF-CJ-042, Possible |
| 49 → 50 | mid-verse end | 50 opens with leftover verse line | AF-CJ-044, Possible |

By contrast the two accepted/reviewed seams outside this class are prose seams: 52 → 53
(AF-CJ-051, an interview continuation) and 65 → 90 (AF-CJ-053, a repeated type-judgement
sentence). The index therefore does **not** claim that all true seams are verse seams —
only that every accepted verse seam lies in the class and that the class generates a
tractable candidate set.

### Class-generated candidate set (36 pairs; none retained here)

Disposition per tail, judged only on whether the head's opening can grammatically
continue the tail's unfinished construction. These are readings, not edges.

| Tail | Heads already on record | Other heads and why they do not complete the construction |
|---|---|---|
| 12 | 13 (accepted, Possible) | 42/93 continue a different sentence or list; 24/87 (“Of …”) would hang a new name off “beloved of Atimetus”; 50 is a bare appositive with no antecedent in Page 12's line |
| 23 | 87 (accepted), 24 (rival) | 13/42/93/50 do not supply the “of …” complement that “the heart’s delight” requires |
| 41 | 93 (accepted) | 13/42 are mid-sentence continuations of unrelated clauses; 24/50/87 supply a name/appositive, not a further list item |
| 49 | 50 (accepted) | 13/42/93 introduce new sentences; 24/87 could grammatically hang an “Of …” line off “queen,” but nothing marks a list of names there |
| 86 | 24 and 87 (rivals) | 13/42/93/50 do not supply the “of …” complement; both 24 and 87 do, equally well — this is the unresolved contest recorded in CJ-031/CJ-063 |
| 92 | — **none on record** | 24/87 (“Of …”) cannot follow “living and blue”; 13/42/93 open new sentences; 50 is an appositive without antecedent. Page 92's successor is therefore **outside** the mechanical class or absent from the text as transcribed |

The one substantive new question this raises: **Page 92 ends mid-verse and no page in
the class completes it.** Either its successor is a prose-opening page (which no
accepted verse seam has needed), or its verse block is closed by an omitted line.

### Class P — the mid-sentence prose cluster (2 tails, 2 heads)

| Page | Boundary text | Class |
|---|---|---|
| 66 | “…the solemn old Hall, hung round with” | prose, mid-sentence |
| 73 | “…the furtive plush, the little airless secret rooms hung round with” | prose, mid-sentence |
| 67 | “the darker works of Beardsley and Felicien Rops, and ringing with the gloat curses of the Head, as we called him …” | prose, lowercase opening |
| 74 | “photographs of young and laughing athletes, lads who had profited and gone on, and ringing with those words of the Head, as we called him …” | prose, lowercase opening |

Both tails end on the same two words “hung round with”, and both heads begin with a noun
phrase that can serve as its object. That gives exactly two globally coherent pairings:

- **printed-adjacent reading:** 66 → 67 (“Hall hung round with the darker works of
  Beardsley…”) and 73 → 74 (“secret rooms hung round with photographs of young and
  laughing athletes…”);
- **crossed reading:** 66 → 74 (“Hall hung round with photographs…”) and 73 → 67
  (“secret rooms hung round with the darker works of Beardsley…”).

Each reading is grammatical and locally plausible; nothing in the four pages chooses
between them. Moreover the two halves are near-parallel in vocabulary (“the Head, as we
called him”, “ringing with … the Head”, initiation memories), which is equally consistent
with two narrators describing the same institution — a parallel-text relation rather than
a single adjacency. No edge is retained, and I do not treat the printed adjacency as
evidence of narrative adjacency.

## Reasoning

Observation: the transcription uses indentation for verse. Counting indented lines gives
25 lines on 9 pages; those pages split cleanly into the six that end the page mid-verse
and the three that begin it mid-verse, plus the three single leftover verse lines that
begin pages 24, 50, 87. This is arithmetic over the transcription, not interpretation.

Inference: the four ledger-accepted verse seams all sit in this class because a verse
quotation that crosses a page break must produce exactly one mid-verse end and one
mid-verse opening. The class is therefore a **mechanical generator of seams of the kind
the repository has already accepted**, and it reduces a 99-way lexical screen to 36
pairs, 29 of them never assessed. That is the actionable result.

Limits: the class cannot see a seam whose verse continuation lost its indentation
entirely (Page 50 and Page 87 show the transcription already drops the indent on the
first continued line), cannot see prose seams at all (52→53, 65→90), and cannot score
meaning. It is a discovery aid, exactly like the lexical screens in AF-CJ-010, and its
zero-support outcomes carry no negative force.

## Alternatives considered

- **Verse breaks are not narrative seams.** Possible: the puzzle may print verse blocks
  that end mid-quotation on a page that is not its narrative predecessor. The accepted
  seams are consistent with verse continuation but do not prove the class is complete or
  exclusive; the register (AF-CJ-056) already records each of them as Possible only.
- **The 66/73/67/74 cluster is a parallel-text device, not a chain.** Preferred reading
  for now: near-duplicate narration explains the wording better than adjacency, and the
  crossed reading is as good as the printed one.
- **A different page-end rule** (for example treating any page ending without a full stop
  as a seam) would add Pages 66 and 73 to the tail set and produce the prose class above;
  it does not change the verse counts.

## Confidence

**Established** for the mechanical classification, the counts, the nine-page verse list,
and the literal quote/page membership — all reproduced by the committed script from
`Cains_Jawbone_full_text.md` alone (Step 5e path 1 applies to these observations only).

**Possible** for the claim that the class concentrates the accepted seams in a
non-accidental way (it is a true description; the causal reading is a hypothesis).

**Speculative** for any suggestion that a specific untested pair (for example 92→X) is a
narrative adjacency. Nothing in this finding is retained as an edge.

Falsifier: a merged accepted seam whose tail page is not in the class; a page whose verse
block is mis-detected because the transcription's indentation differs from the print; or
a demonstration that the 66/73/67/74 cluster is explained by a single adjacency rather
than parallel narration (or vice versa).

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (sole primary source; indentation and
  line breaks as transcribed).
- Repository artifacts: `solving/ACCEPTED_FINDINGS.md` (AF-CJ-010, 027, 029, 042, 044,
  053, 056), the CJ-031/CJ-063 rival records, and `solving/findings/CJ-056__lion__pilot-edge-register.md`.
- GitHub issue #6 for live claim status only.
- No external sources; no dictionary, allusion, or catalogue research was done in this
  task. No memorised published solution was used. None of these sources contained
  solution material.

## Verification

- Verifier agent / date: pending (Step 5e path 2). Independence is required before any
  candidate above could be called accepted; this finding intentionally retains none.

## Open questions / leads

- **Lead (out of scope):** Page 92 ends mid-verse with no class continuation. A dedicated
  bounded pilot using Page 92 as a seed predecessor would test it.
- **Lead (out of scope):** the 66/73/67/74 mid-sentence cluster is a four-page question in
  its own right; the printed and crossed readings need an independent semantic review.
  A task for it was not created this run because the queue already holds in-flight
  pilots for blocks that overlap these pages (61–65 merged, 66–70 claimed).
