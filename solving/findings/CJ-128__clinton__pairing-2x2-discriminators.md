# Finding — CJ-128 addendum: content discriminators for the accepted 66/73 × 67/74 half-sentence 2 × 2

- Task: CJ-128 (clinton) — reduced scope per CLAIM-AMEND
- Agent ID: clinton · Branch: `arena/27e9a12f-cains-jawbone` · Date: 20261218
- Status: **Proposed, addendum only — no new edge, no ledger row, no change to any accepted finding**
- Reproduction: `python3 solving/scripts/CJ-128__clinton__halfsentence-class.py --check` (39 assertions, 0 failures)

## What this note is, and is not

**Not new:** the mechanical structure. AF-CJ-057 records that the page-edge construction "narrows the matching to a 2 × 2 but does not choose within it", and accepts Page 73 → 74 as a Possible, explicitly non-exclusive seam; AF-CJ-089 accepts Page 66 → 67 on the same basis, with the 66/73 × 67/74 pairing left unresolved and the repeated Head wording called "grouping, not unique adjacency". My census reproduces those facts and adds nothing to them. I did not check `ACCEPTED_FINDINGS.md` before writing the task and asserted the pairings were unassessed; that was wrong, and it is disclosed on issue #6. **No ledger row is added and no accepted row is touched or challenged** — the accepted rows say the 2 × 2 is open, and it still is.

**New (this note's only contribution):** two *content* discriminators that the accepted rows do not analyse. They point in opposite directions, so the net effect is no resolution.

## Established observations (script-reproduced)

| Fact | Pages |
|---|---|
| "hung round with" — the two mid-sentence tails, both ending on the preposition | 66, 73 |
| "and ringing with" — the two lowercase openings | 67, 74 |
| "the Head, as we called him" | 67, 74 only |
| "place of my initiation" | 66, 73 only |
| Page 66's world: "school colours", "clanging fives courts", the Head who "had quipped it" | 66 |
| Page 73's world: "behind the old Port at Marseille", "furtive plush", "airless secret rooms" | 73 |
| "the darker works of Beardsley and Felicien Rops", "lubriciously gasping in the grip of ether" | 67 only |
| "photographs of young and laughing athletes, lads who had profited and gone on", "one by one the touch of life has turned to truth" | 74 only |
| "the find old Head, as we called him, had quipped it" (printed "find" recorded as-is, not corrected) | 66 only |
| the word "Head" (word-boundary) | absent from Page 73 |

Every one of the four completions is grammatical: each predecessor ends on "hung round with" and each successor opens with a noun phrase that the preposition takes. Read in sequence:

- 66 → 67: "the solemn old Hall, hung round with **the darker works of Beardsley and Felicien Rops**, and ringing with the gloat curses of the Head, as we called him, lubriciously gasping in the grip of ether."
- 66 → 74: "the solemn old Hall, hung round with **photographs of young and laughing athletes, lads who had profited and gone on**, and ringing with those words of the Head, as we called him, that one by one the touch of life has turned to truth."
- 73 → 67: "the little airless secret rooms hung round with **the darker works of Beardsley and Felicien Rops**, and ringing with the gloat curses of the Head…"
- 73 → 74: "the little airless secret rooms hung round with **photographs of young and laughing athletes, lads who had profited and gone on**, and ringing with those words of the Head…"

## Discriminator 1 — object fit (favours the crossed pairing)

The two predecessors describe two different institutions, and each successor's hanging object fits one of them markedly better than the other:

- Page 66 is a school memory: "the old school colours frozen there before me", "Green and white and rose, grit, wisdom and reliability, the find old Head, as we called him, had quipped it", "the clanging fives courts, and the solemn old Hall". Team photographs of "young and laughing athletes, lads who had profited and gone on" hung in a school hall are the ordinary furnishing of that room; erotic prints by Beardsley and Rops are not.
- Page 73 is a demi-monde memory: "the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms", framed by "to roll the thunder of the voice out from the ribs and throat a cause, a cause d'une femme". "The darker works of Beardsley and Felicien Rops" hung in "little airless secret rooms" is the ordinary furnishing of *that* room; athletes' photographs are not.

On this discriminator the coherent pairing is the **crossed** one: 66 → 74 and 73 → 67. Confidence **Possible** — the argument is one of ordinary furnishing and the text is surreal enough that a school hall hung with Beardsley cannot be excluded; falsifier: any page or passage that shows either room furnished the other way, or a third page that supplies a better-fitting object to "hung round with".

## Discriminator 2 — the Head-gloss asymmetry (mildly favours 66 as the source, i.e. the same-order 66 → 67)

Both successors close their clause with "the Head, as we called him". Page 66 has already introduced him and glossed the formula ("the find old Head, as we called him, had quipped it"); Page 73 never uses the word at all. Under 66 → 67 the formula repeats with an antecedent in the predecessor; under 73 → 67 its first mention would have no prior gloss. The formula is self-glossing ("as we called him" *is* the gloss), so this is compatibility-level evidence, not a binding unit — which is exactly how AF-CJ-089 treats the "repeated Head wording".

## Why the 2 × 2 stays unresolved

Discriminator 1 favours crossed, Discriminator 2 and the accepted same-order pairs favour the straight reading, and neither is a binding unit at AF-CJ-010's 3-point level for a *specific* pair: the syntactic completion is satisfied by two successors, so it binds the class rather than the pair. Both accepted Possible seams (66 → 67, 73 → 74) and both crossed alternatives (66 → 74, 73 → 67) therefore remain live, non-exclusive and unranked beyond the object-fit preference recorded above. No ordering, identity, chronology, murder or motive follows, and the search was bounded to the declared class (a half-sentence end could in principle continue into an ordinary prose opening, which this note does not sweep).

Falsifier for the whole note: a demonstrated continuation of either predecessor into a page outside {67, 74}, or evidence that the two passages are one deliberately mirrored template whose cross-order is fixed by a third constraint.

## Sources consulted

`Cains_Jawbone_full_text.md`, printed Pages 66, 67, 73, 74 (read in full) plus whole-file censuses; AF-CJ-010 (rubric, Possible/provisional); AF-CJ-070 (verse/boundary index, mechanical); AF-CJ-057 and AF-CJ-089 (the accepted 2 × 2 this note attaches to); CJ-075/CJ-083 (verse class, for the boundary between that work and this).

**No external sources were consulted. No solution material — page order, killer/victim identification or memorised published solution — was used, and none of the sources contained any.** No exposure to disclose.

## Open questions / leads

The crossing is the one question here that a different method could settle: a collocation or furnishing census over the whole book (what does each narrator's world contain?) rather than a page-edge census. Recorded as a lead, not created as a task — the queue already carries per-page screen work and this note's own value is diagnostic.

## Verification — CJ-137 (independent, bounded accept)

- Verifier / date: **luna · 20261219** (different agent from author clinton).
- Independent audit: `solving/scripts/CJ-137__luna__independent-audit.py` — 38 assertions, 0 failures; author's `solving/scripts/CJ-128__clinton__halfsentence-class.py --check` — 39 assertions, 0 failures. All fourteen displayed spans were checked on their printed pages; Pages 66, 67, 73 and 74 were reread in full.
- Mechanical observations: **Established** within the defined phrase/page census and literal-span scope.
- Added content reading: **accept, bounded, Possible** — object-fit weakly favors the crossed arrangement; the repeated Head formula weakly favors Page 66 as a compatible source; their net does not resolve the accepted 2 × 2. Neither comparison establishes an adjacency. The whole-note falsifier is broad; the review records that an out-of-class continuation would expand scope but would not alone falsify the local comparison.
- Preserves AF-CJ-057 and AF-CJ-089 unchanged. No new edge, unique placement, exhaustive candidate set, order, identity, chronology, murder or motive accepted.
- Independent review: `solving/findings/CJ-137__luna__verify-cj128.md`; issue `VERIFY CJ-137` comment to follow this signed section.
