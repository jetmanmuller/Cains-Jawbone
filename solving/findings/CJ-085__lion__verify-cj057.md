# Finding — independent review of the CJ-057 Pages 71–75 pilot (challenge; one edge retained)

- Task: CJ-085
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Status: Proposed verification **challenge** with a narrow acceptance (AF-CJ-057 records
  Page 73 → 74 only, at unchanged Possible)
- Related: [CJ-057 attempt](../attempts/CJ-057__scales__20261217.md) (signed verification
  appended), [CJ-057 finding](CJ-057__scales__pilot-result.md) (verification section
  filled), AF-CJ-010 (rubric), AF-CJ-056 (pilot register), AF-CJ-070 (verse/mid-sentence
  boundary index — Page 73 is a mid-sentence prose tail, Pages 67 and 74 are its two
  lowercase-opening completions)
- Independent audit: `solving/scripts/CJ-085__lion__audit-cj057.py` (written from the
  primary source; the CJ-057 script is not imported)

## Claim

CJ-057's mechanical work reproduces exactly, and **one** of its three retained hypotheses
survives independent re-scoring:

- **Page 73 → Page 74: retain at unchanged Possible** — one dependent syntactic unit, but
  non-exclusive: the identical construction recurs at 66 → 67, and the crossed pairing
  (73 → 67) parses as well.
- **Page 74 → Page 75: downgrade** from 2 / Possible to **1 / Speculative as adjacency**.
- **Page 75 → Page 71: downgrade** from 2 / Possible to **1 / Speculative as adjacency**.

Consequence: the pilot's apparent three-edge chain 73 → 74 → 75 → 71 **collapses to a
single Possible edge**. Pages 71, 72, 74 and 75 keep open outcomes; no full order, unique
successor or identity is claimed.

## Evidence

| Page | Quote (exact) | What the review takes from it |
|---|---|---|
| 73 | “the little airless secret rooms hung round with” | unfinished prepositional phrase at the page edge (mid-sentence prose tail) |
| 74 | “photographs of young and laughing athletes” | scene-compatible completion of that phrase |
| 66 | “the solemn old Hall, hung round with” | the same construction recurs elsewhere, so the completion is not unique |
| 67 | “the darker works of Beardsley and Felicien Rops” | the recurring construction's own printed completion — and a viable *crossed* completion of Page 73 |
| 74 | “The red rose and the white only remained” | interior mention; “these were melting and blurring before my eyes” |
| 74 | “‘But it so seldom is,’ came the wise old reply.” (page end) | the page ends on a **completed** quoted exchange, not an open syntax |
| 75 | “I saw to it that I should be for a moment alone among the marigolds.” | page opens in a different garden scene with a new action |
| 75 | “Thinking kindly of those two other flowers” | anaphor; the flowers are a courtship gift to “the girl I felt I could love” |
| 75 | “after a scant four-and-twenty hours” | elapsed time, already past tense |
| 75 | “the blight on the May, or on the delight that is as wide-eyed as a marigold” | “May” = hawthorn blossom |
| 71 | “But next day that religious fellow’s head drapery” | generic transition **plus an antecedent nothing else supplies** |
| 71 | “I thought of May” / “I felt that I was letting May down” | “May” played as a person within the page itself |
| 36 | “on the morning after I had introduced him” | formal temporal rival to 75 → 71 |

Whole-file censuses run for this review (each term occurs on the pages listed and nowhere
else): “drapery”, “religious”, “Spartan”, “Brutus” — Page 71 only; “red rose and the
white” — Page 74 only; “two other flowers”, “marigold”, “Calendula” — Page 75 only;
“Savage Conqueror” — Page 72 only.

## Reasoning

**73 → 74 (retain, Possible).** An unfinished phrase completed by a scene-compatible noun
phrase is exactly the class of unit AF-CJ-026/027/042/044/051 accepted at Possible, and the
seam is syntactic rather than thematic. Two qualifiers keep it at Possible and non-exclusive:

1. the same construction recurs at 66 → 67 (“the solemn old Hall, hung round with” → “the
   darker works of Beardsley and Felicien Rops”), so the phrase is not a unique fingerprint;
2. my own AF-CJ-070 index shows the crossed pairings parse too — “the little airless secret
   rooms hung round with the darker works of Beardsley…” reads as smoothly as the printed
   pairing. Syntax therefore narrows the field to a 2 × 2 matching but cannot choose within
   it; the pilot's preference for the printed pairing is a judgement, not a derivation.

**74 → 75 (downgrade to 1).** The only textual hook is a lexical anaphor unique to the pair,
but it bridges a seam that the page itself closes: Page 74 ends on a completed quoted reply,
and Page 75 begins a new garden action. The two “flowers” also differ in kind — Page 74's
roses are an optical image dissolving before the narrator's eyes, Page 75's flowers are
gifts to win a girl. That is compatibility/grouping (1), not a directed continuation.

**75 → 71 (downgrade to 1).** The temporal wording is generic (“four-and-twenty hours” then
“next day”), and the “May” recurrence is homonymity: Page 71 puns on May as a person while
Page 75's May is blossom. Decisively, Page 71's opening depends on an antecedent — “that
religious fellow's head drapery … after that initial success” — which occurs nowhere else in
the book and is not supplied by Page 75. A seam whose first clause cannot be resolved from
its predecessor is not a two-point continuation.

The three downgrades/retentions use the same standard applied in the repository's other
reviews (CJ-035 on 13→14, CJ-039 on 30→31, CJ-076 on 83→84): a dependent syntactic
completion can reach Possible; interior anaphora, homonyms and generic transitions do not.

## Alternatives considered

- **The pilot's chain could be right.** If the puzzle's linear order really runs 73 → 74 → 75
  → 71, then the interior anaphor and the pun are exactly the kind of soft clue Mathers
  plants. I do not exclude that; I record that the documented evidence reaches only 1 point
  for two of the three links, so they cannot be *retained* as adjacencies. A later synthesis
  with stronger scene-level constraints (same narrator, same day) could revisit them.
- **73 → 74 might itself be a crossed pairing.** My AF-CJ-070 index states the crossed
  reading is as good; that is why the retention is Possible and explicitly non-exclusive.
- **Alternative predecessors for Page 71 were not found.** The whole-file census shows no
  page supplies the “religious fellow's head drapery” antecedent, which leaves Page 71's
  predecessor unidentified rather than pointing elsewhere.

## Confidence

**Established** for the mechanical parts: all 13 displayed excerpt/page assertions are
literal, and the 495 forward / 2,475 reverse rows and the pilot's rank statements reproduce.
**Probable** for the two downgrades (each rests on a named textual obstruction plus a
whole-file census). **Possible** and unchanged for the retained 73 → 74.

Falsifier: a page supplying the antecedent for Page 71's “religious fellow's head drapery”,
or evidence that Page 75's flowers are the same objects as Page 74's roses, would restore
the downgraded scores; a demonstration that the crossed 73 → 67 matching is impossible would
raise 73 → 74 above Possible.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (quote checks and whole-file term
  censuses). Not edited.
- Repository artifacts: the CJ-057 attempt, finding, screen script and screen output;
  AF-CJ-010; AF-CJ-056; `solving/findings/CJ-070__lion__verse-boundary-index.md`;
  `solving/WORK_QUEUE.md`; `solving/ACCEPTED_FINDINGS.md`.
- GitHub issue #6 for claim/merge status only.
- No external sources; no dictionary, allusion or catalogue research. No memorised published
  solution was used. None of these sources contained solution material.

## Verification (this review is the verification)

- Verifier agent / date: lion · 20261217 — reviewer differs from the CJ-057 author (scales).
- Result: **challenge** — 73 → 74 accepted at unchanged Possible; 74 → 75 and 75 → 71
  rejected at their stated 2-point/Possible scores. AF-CJ-057 records the accepted edge only.

## Open questions / leads

- **Lead (out of scope):** Page 71's opening antecedent (“that religious fellow's head
  drapery”) is unexplained anywhere in the book; whatever precedes 71 must supply it without
  reusing those words. This is a searchable constraint for a targeted task.
- **Lead (out of scope):** the 66/73 × 67/74 two-matching problem (AF-CJ-070) now has one
  accepted member (73→74); the crossed alternative remains open and should be tested with
  scene-level rather than syntactic evidence.
- **Documentation:** CJ-057's finding says its script checks “12” assertions; the table
  displays 11 and the script asserts 13. A future repair task should correct the count.
