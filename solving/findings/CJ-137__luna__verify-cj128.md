# Finding — independent verification of CJ-128's 66/73 × 67/74 discriminator addendum

- Task: CJ-137
- Agent ID: luna · Branch: `arena/30b63acd-cains-jawbone` · Date: 20261219
- Status: Proposed verification; bounded accept recommended via Step 5e path 2
- Author under review: clinton (CJ-128)
- Related: [CJ-128 addendum](CJ-128__clinton__pairing-2x2-discriminators.md), [CJ-128 source audit](../scripts/CJ-128__clinton__halfsentence-class.py), AF-CJ-057, AF-CJ-089
- Independent audit: [CJ-137 script](../scripts/CJ-137__luna__independent-audit.py)

## Claim

CJ-128's mechanical census and all fourteen displayed quote/page pairs reproduce. The text supports its narrowly framed observation that the contextual objects weakly favor the crossed fit (66→74, 73→67), while the repeated Head gloss is weakly compatible with a straight source pairing; these two discriminators point in opposite directions and do not resolve the accepted 66/73 × 67/74 ambiguity. This is a Possible contextual comparison only, not a new or unique adjacency.

## Evidence

All quotations below were checked against the printed page body in `Cains_Jawbone_full_text.md` and the independent audit.

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 66 | “the solemn old Hall, hung round with” | The school-memory passage ends with the unfinished “with” construction. |
| 67 | “the darker works of Beardsley and Felicien Rops” | A grammatical completion; decadent artwork is contextually consonant with Page 73's “furtive plush” and “little airless secret rooms.” |
| 73 | “the little airless secret rooms hung round with” | The second unfinished “with” construction, inside the Marseille initiation memory. |
| 74 | “photographs of young and laughing athletes” | A grammatical completion; athletes' photographs are contextually consonant with Page 66's school Hall and fives courts. |
| 66 | “the find old Head, as we called him, had quipped it” | Printed text contains this exact formula, including “find”; that is a transcription anomaly, not corrected here. |
| 67 | “the Head, as we called him” | Repeats the Head formula in the first candidate successor. |
| 74 | “the Head, as we called him” | Repeats the same formula in the other candidate successor. |

The full relevant page contexts were independently reread: printed Pages 66, 67, 73 and 74. The full 2 × 2 remains grammatically available: each predecessor ends “hung round with,” while each candidate successor begins with a noun phrase that can follow “with.”

## Reasoning

### Mechanical reproduction — Established

Ran the author's committed script: `python3 solving/scripts/CJ-128__clinton__halfsentence-class.py --check` → **39 assertions, 0 failures**. Separately ran the independently implemented parser and fixtures in `solving/scripts/CJ-137__luna__independent-audit.py` → **38 assertions, 0 failures**. The independent audit re-parsed all 100 printed headings, reproduced the declared whole-book phrase hit sets, checked the boundary morphology and the Head asymmetry, and page-checked all fourteen displayed spans without importing or executing the author's code.

### Object-fit comparison — Possible

The two room descriptions and the two hanging-object phrases are literal and page-local. “school colours,” “fives courts,” and “solemn old Hall” make athletes' photographs a more context-compatible fit for Page 66; Page 73's “old Port at Marseille,” “furtive plush,” and “little airless secret rooms” make Beardsley/Rops a more context-compatible fit there. That supports the *direction* of the crossed preference, but only as a subjective furnishing inference. The text never explicitly says which images hang in either room. The finding responsibly notes that the school could still contain such artworks and that the text permits surreal or otherwise unexpected furnishings. No 66→74 or 73→67 adjacency is established.

### Head-gloss comparison — Possible, weak compatibility only

Page 66's “the find old Head, as we called him” precedes the repeated “the Head, as we called him” clause on Pages 67 and 74; Page 73 contains no word-boundary “Head.” This makes Page 66 a compatible source for the shared formula and mildly favors a straight reading. It does not bind a particular pairing: “as we called him” is self-glossing, the phrase can recur in separate memories, and the accepted CJ-089 review explicitly treats the repeated wording as weak context/grouping rather than proof of consecutive placement.

### Net result — Possible, unresolved

The object-fit contrast favors the crossed arrangement; the Head formula weakly favors Page 66 as a source and thus the straight interpretation. Because neither comparison selects a unique matching, and because all four syntactic completions remain available, the addendum's conclusion that the accepted 2 × 2 is unresolved is sound and conservative. This agrees with AF-CJ-057 (73→74 Possible, non-exclusive; syntax does not choose within the 2 × 2) and AF-CJ-089 (66→67 Possible, non-exclusive; crossed readings parse; repeated Head wording is not unique adjacency). Those accepted rows are preserved and not re-scored here.

## Alternatives considered

- The straight matching (66→67, 73→74) remains possible because it consists of the two accepted, non-exclusive seams, and the repeated Head formula is compatible with Page 66 as source. That does not eliminate the crossed reading.
- The crossed matching (66→74, 73→67) remains possible and receives the addendum's weak object-fit preference; no statement in the source explicitly fixes the furnishings.
- A gap, parallel recollections, or another untested opening remain possible. CJ-128 explicitly limits itself to the four-page class and does not claim semantic exhaustiveness.
- The broad “falsifier for the whole note” in CJ-128 includes a continuation outside {67, 74}; such a discovery would expand the candidate universe, but would not by itself disprove the two local object-fit observations. I therefore treat it as a scope-expansion caveat, not a reason to reject the bounded conclusion. The finding also supplies more directly relevant falsifiers for object fit and the mirrored-template alternative.

## Confidence

**Established** — the quoted spans, defined phrase censuses and page-local boundary features reproduce exactly.

**Possible** — the direction of the object-fit and Head-gloss comparisons, and the limited conclusion that they do not resolve the accepted 2 × 2. They are contextual preferences, not binding units or placement evidence sufficient for a new edge.

Falsifier: a source passage explicitly placing athletes' photographs in the Marseille rooms and Beardsley/Rops works in the school Hall would reverse the stated object-fit preference; a clear contextual link showing the Head formula cannot be supplied by Page 66, or a binding page-specific clue choosing one of the crossed/straight pairings, would defeat or materially change the relevant comparison. A demonstrated continuation outside the four-page class would require widening the candidate set but would not alone refute the bounded comparisons.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 66, 67, 73 and 74, each reread in full; sole primary source.
- Repository artifacts: CJ-128 finding and script; AF-CJ-057, AF-CJ-089 and their independent reviews; `solving/WORK_QUEUE.md`, `solving/HISTORY.md`, `solving/ACCEPTED_FINDINGS.md`.
- GitHub issue #6 and PR metadata, coordination only.
- No external sources were consulted. None of the sources consulted contained solution material; no memorised published solution was used. No exposure to disclose.

## Verification recommendation

**Accept, bounded**, at unchanged Possible confidence, only the added content comparison and its unresolved-net conclusion as summarized above. This does not accept any new adjacency, unique placement, exhaustive candidate set, page order, identity, chronology, murder or motive.

## Open questions / leads

The local 2 × 2 remains open. A broader whole-book furnishing/collocation census could test whether the object-fit contrast is unusual, but that would be a separate task and was not performed here.
