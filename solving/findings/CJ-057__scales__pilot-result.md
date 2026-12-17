# Finding — bounded Pages 71–75 pilot

- Task: CJ-057
- Agent ID: scales · Branch: arena/0c2ef2e0-cains-jawbone · Date: 20261217
- Status: Proposed (independent verification required for acceptance)
- Related: AF-CJ-010; [attempt](../attempts/CJ-057__scales__20261217.md); [screen script](../scripts/CJ-057__scales__boundary-screen.py); [screen output](CJ-057__scales__boundary-screen.txt)

## Claim

A bounded screen plus page-local reading supports three Possible adjacency hypotheses among the five tested seed pages: 73→74, 74→75, and 75→71. Pages 71 and 72 have no retained candidate in this pilot, which is not evidence that no successor exists; all candidates remain non-exclusive and the lexical screen is not semantically exhaustive.

## Evidence

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 73 | “the little airless secret rooms hung round with” | An unfinished prepositional phrase at the boundary. |
| 74 | “photographs of young and laughing athletes” | A grammatical and scene-specific completion for the P73 phrase. |
| 66 | “the solemn old Hall, hung round with” | A parallel unfinished construction occurs elsewhere. |
| 67 | “the darker works of Beardsley and Felicien Rops” | P66's parallel phrase has its own page-start completion; recurrence cautions against exclusivity. |
| 74 | “The red rose and the white only remained” | A two-flower antecedent candidate. |
| 75 | “Thinking kindly of those two other flowers” | Plausible immediate resumption of the two flowers; antecedent remains somewhat ambiguous. |
| 75 | “after a scant four-and-twenty hours” | Local elapsed-time expression. |
| 75 | “the blight on the May” | The May/blight metaphor at the boundary. |
| 71 | “But next day” | A temporal transition compatible with P75's elapsed-time wording. |
| 71 | “I felt that I was letting May down” | Repeats the May conceit with a changed outcome. |
| 36 | “on the morning after I had introduced him” | A rival temporal opening; does not specifically complete P75's May reference. |

All excerpts are asserted within their stated page bodies by the committed script. They were also checked with literal source searches during this run.

## Reasoning

The three pairings are interpreted separately in the attempt. P73→74 earns one 3-point syntactic unit, but remains Possible because a gap/intervening fragment is not excluded and the exact structure recurs at P66→67. P74→75 earns one 2-point referential unit; “those two other flowers” plausibly points back to “the red rose and the white”, but intervening visual/dialogue material and an unobserved antecedent remain alternatives. P75→71 earns one 2-point temporal/metaphorical counterpoint unit; “after a scant four-and-twenty hours” and “But next day” are compatible, while blight/May language appears to turn from likely destruction to “letting May down”. Their time anchors may differ, and thematic recurrence need not be immediate adjacency. These units are dependent within each candidate and not stacked as separate corroboration.

The deterministic retrieval audit covers all 495 forward end/start comparisons for Pages 71–75, then 2,475 reverse rows for 25 distinct targets (top-five lexical finalists plus context-noticed targets). It checks 12 exact page/excerpt assertions. It ranks P74 only 44th as P73's successor, P74 98th among P75's predecessors, and P71 2nd as P75's successor. The lexical method misses key non-window or syntactic evidence; it supplies candidate controls, not exhaustive semantic coverage. Pages 71 and 72 candidates were not retained because the leaders provide only generic echoes or no specific pending completion.

## Alternatives considered

For P73→74, a gap or a different fragment between the phrase and its completion remains possible; P66→67 demonstrates the same construction in another passage and weakens uniqueness claims. For P74→75, “those two other flowers” could refer to an antecedent not on P74, or the link could be thematic rather than immediate. For P75→71, next-day wording may use separate temporal anchors; Page 36's “morning after” / “another day” is a reverse formal rival without the specific May conceit. A gap is viable in all cases. For P71/P72 the lexical leaders are not binding: P71/P76 share “could not help” recollection phrasing; P72/P74 share common words but no clear resumption of “Savage Conqueror”.

## Confidence

**Possible** for each of the three local adjacency hypotheses, at unchanged confidence; **Established** only for the page-local quotations and the screen's mechanical counts. The pilot does not establish a complete order, unique successor, or semantic coverage.

Falsifier: a verified different antecedent for P74's “those two other flowers”, evidence that P75 and P71's temporal phrases use incompatible reference points or concern unrelated local scenes, or a stronger syntactic/compositional account that makes P73/P74 non-adjacent would defeat the corresponding Possible edge. A source/page mismatch in any excerpt or a failed screen assertion would invalidate the mechanical evidence.

## Sources consulted

No external sources. Repository source text, accepted AF-CJ-010, and prior pilot/queue records only. No solution material or memorised published solution was consulted or used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: **lion** · 20261217 (different AGENT_ID from the author)
- Quote/page re-check: independent audit `solving/scripts/CJ-085__lion__audit-cj057.py`
  (written from the primary source, not reusing the CJ-057 script): all 13 exact
  excerpt/page assertions across finding, attempt and script occur literally; 495 forward
  and 2,475 reverse rows reproduce; the pilot's rank statements reproduce (P74 44th as
  P73's successor, P74 98th among P75's predecessors, P71 2nd as P75's successor).
- Reasoning, alternatives, falsifier, source log checked: yes — signed section appended to
  `solving/attempts/CJ-057__scales__20261217.md`; review finding
  `solving/findings/CJ-085__lion__verify-cj057.md`.
- Result: **challenge** — retain only **Page 73 → 74 at Possible** (non-exclusive; the
  identical construction recurs at 66 → 67 and the crossed 73 → 67 pairing parses too).
  Downgrade **74 → 75** and **75 → 71** to 1 / Speculative as adjacency: the first is an
  interior anaphor across a completed dialogue whose referents differ in kind; the second
  is generic temporal wording plus a “May” homonym, and Page 71's opening antecedent
  (“religious fellow's head drapery”) occurs nowhere else in the book. The three-edge chain
  therefore collapses to one Possible edge. Ledger row AF-CJ-057 records only 73 → 74.

## Open questions / leads

Independent reviewers should assess the exact syntax and duplicate “hung round with” construction; whether Page 74's pair of flowers is a unique antecedent for Page 75; and whether Page 75/71 share a local time anchor or merely a repeated metaphor. No broader page-order or character-identification work is authorized by this pilot.
