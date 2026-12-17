# Finding — antecedents-first predecessor screen for the two unresolved openings (Pages 71 and 84)

- Task: CJ-095
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Status: Proposed evidence screen; **no predecessor retained for either opening**
- Related: [CJ-085 review](CJ-085__lion__verify-cj057.md) (Page 71's opening antecedent reported
  absent book-wide), [CJ-076 review](CJ-076__lion__verify-cj060.md) (Page 84 addressee chain
  unique to Page 84), AF-CJ-010 (rubric), AF-CJ-027 / AF-CJ-057 (Page 71 and neighbouring seeds
  left open), CJ-057 (Pages 71–75 pilot, 73→74 only)
- Script: `solving/scripts/CJ-095__lion__antecedent-screen.py` (exits 0)

## Claim

Neither of the two unresolved openings has a printed page that literally supplies the facts it
presupposes:

- **Page 71** — “But next day that religious fellow's head drapery … after that initial success,
  of failing. I would give it till midnight.” No page other than 71 contains *drapery*,
  *religious* or *midnight*; the only other occurrence of *success* in the book is Page 60. The
  sentence **declares its own metaphor** (“if I might thus unscientifically express myself”), so
  the missing-antecendent lead recorded by CJ-085 is not a searchable constraint after all: it
  should be retired rather than re-run.
- **Page 84** — “I wish she would tell me more. I wish she would give me some hint as to why the
  deceased wished us to know each other.” No page other than 84 contains *deceased*,
  *know each other* or *waspish*, and no page contains *Barbara*, *Kismet*, *blind sailor*,
  *Dagenham* or *oast-house*. What Page 84 needs from a predecessor is a **scene** (a woman
  presenting herself to the narrator, company already assembled), not a word.

No predecessor is retained at any score for either seed; both outcomes stay open. Nothing here
proposes a page order or constrains any other seam.

## Evidence

**Whole-book censuses (script-verified, case-insensitive, literal strings).**

| Term | Pages | Reading |
|---|---|---|
| *drapery*, *religious*, *midnight* | 71 only | Page 71's opening vocabulary is unique to the page |
| *success* | 60, 71 | Page 60: “my inevitable heliographic record of success” (a photographer's own boasting, unrelated) |
| *monk* / *priest* / *pilgrim* / *holy* / *saint* | 65 / 49 / 61 / 95 / 94 | all unrelated contexts: “the Monk Arnulphus” as a painter comparison (65), a Blake quotation (49), “the goal of my pilgrimage” (61), “Holy Mr. Herbert” (95), “the saintly ashes” (94) |
| *chapel* / *convent* | 68 / 90 | a village fire in “the Latham Chapel” (68); “convent” inside an unrelated clause (90) |
| *deceased*, *know each other*, *waspish* | 84 only | Page 84's opening presuppositions are stated nowhere else |
| *Barbara*, *Kismet*, *blind sailor*, *Dagenham*, *oast-house* | 84 only | as in CJ-076's census |
| *tawny* | 41, 84 | Page 84: Barbara's “tawny curls”; Page 41: a woman described at a distance |
| *amber* | 37 | false positive inside “chamber” |

**Constraint tallies.** Four constraints for Page 71 (religious persona, head covering, initial
success, deadline) and three for Page 84 (deceased matchmaker, described eyes, named woman).
Every page outside the seed holds at most **one** constraint, and every one of those hits is a
false positive or a generic wording:

- Page 71 head covering: only Pages 51 and 96 match at all, on “well-veil'd” (51) and “childhood”
  (96) — no covering object on either page.
- Page 71 deadline: no page but 71 has *midnight*, *by night* or *till morning*.
- Page 84 deceased matchmaker: Pages 29, 36, 53 and 89 match only on *introduced* in unrelated
  social contexts (“introduced him to my lobelia”, “the morning after I had introduced him”,
  “introduced to me”, “just been introduced”).
- Page 84 described eyes: Pages 37 and 41 — 37 is the “chamber” false positive; 41 describes a
  woman as “slim, tawny, petulant, self-willed … wanton”, seen “not actually … there” rather than
  present in a room.

**The one construction the screen did surface.** Page 36 ends “on the morning after I had
introduced him to the person most concerned, I felt certain that I could not rely on him. I would
give him another day”; Page 71 has “after that initial success … I would give it till midnight”.
This is a recurring **trial-deadline idiom**, not an antecedent supply: two pages independently
give something a deadline. It reinforces, without changing, the CJ-085 downgrade of CJ-057's
75 → 71 temporal hook, since “But next day … I would give it till midnight” is the book's habit
of phrasing rather than a unique join.

## Reasoning

The screen is deliberately antecedent-first. Where a page opens on a definite article — “*that*
religious fellow”, “*the* deceased” — the natural hypothesis is that a predecessor introduced the
referent, and such a hypothesis is testable by vocabulary. Both tests come back empty, and the
emptiness is informative in different ways.

For Page 71 the emptiness is explained by the text itself: “if I might thus unscientifically
express myself” is the narrator flagging a coinage. “Head drapery” is his own figure for
something that had an initial success and is now failing; the sentence supplies its own
antecedent rhetorically. A future task that hunts for a page mentioning headwear would therefore
be chasing a premise that does not exist — the correction I record here.

For Page 84 the emptiness means the constraint is not lexical but scenic: “she” is present,
looking at him with “wild gold waspish eyes”, and “the deceased” has arranged their acquaintance.
A predecessor could satisfy that with any ending that leaves the two of them in company. That is
a real constraint but not a discriminating one on its own — hundreds of page endings could carry
a social scene — which is why nothing is retained.

## Alternatives considered

- **Page 41 could precede Page 84.** It is the only other page with *tawny* and it describes a
  woman in exactly Page 84's colour register. Against it: Page 41's woman is explicitly not
  present (“not actually, if I could trust myself, there”), while Page 84's is in the room and
  looking at the narrator; and Page 41 lacks the deceased's arrangement. Speculative at most —
  not retained.
- **Page 60 could precede Page 71.** It is the only other page with *success*. Against it: Page
  60's success is the narrator's own “heliographic record”, nothing to do with a religious
  persona or a failing covering, and Page 60 contains no deadline. Generic only — not retained.
- **The printed order might be the true one for these two pages.** Nothing in this screen tests
  adjacency as printed; the screen is about presupposition supply, and it neither confirms nor
  denies any printed neighbour.
- **A predecessor might supply the referents in images or allusions rather than nouns** — a
  painted figure, a proverb. That is beyond a vocabulary screen and is recorded as an open route,
  not as evidence for any page.

## Confidence

**Established** for the censuses and tallies (defined scope, reproducible by the committed
script; each term list is literal and the script asserts the zero-supplier results).
**Possible** for the Page 71 reading that “head drapery” is the narrator's own figure — the page
says so in its own words, but the figure's referent is not identified. **Speculative** for the
Page 41 candidate; **nothing retained** for either seed.

Falsifier: a page that supplies a religious persona with a failing head covering after an initial
success before a midnight deadline (for Page 71 — and note Page 71's own sentence already
disclaims literalness), or a page placing the narrator in company with a woman of the “gold
waspish” sort whose acquaintance a dead person arranged (for Page 84), would reopen each seed.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 — whole-file term censuses and full reads of
  Pages 29, 36, 41, 49, 51, 53, 60, 61, 65, 68, 71, 84, 89, 90, 94, 95, 96. Not edited.
- Repository artifacts: `solving/findings/CJ-085__lion__verify-cj057.md`,
  `solving/findings/CJ-076__lion__verify-cj060.md`, `solving/ACCEPTED_FINDINGS.md`,
  `solving/WORK_QUEUE.md`.
- GitHub issue #6 and PR metadata for claim/merge status only.
- No external sources; no dictionary, allusion or catalogue research. No memorised published
  solution was used. None of these sources contained solution material.

## Verification

- Mechanical part: self-accepted under Step 5e **path 1** (defined-scope census) through the
  committed reproducer `python3 solving/scripts/CJ-095__lion__antecedent-screen.py`, which exits
  0 and prints both zero-supplier results.
- Interpretive part: **Proposed only** — no ledger row is added, because nothing is accepted:
  no predecessor is retained and no confidence is raised on any seam. Page 71's metaphor reading
  and the Page 41 / Page 60 candidates stand as proposals for a later reviewer.

## Open questions / leads

- **Retired lead:** “find the page that supplies Page 71's head drapery”. The sentence's own
  “if I might thus unscientifically express myself” marks it as a coinage; a vocabulary hunt is
  the wrong instrument.
- **Live but weak lead:** Page 84's scenic constraint (narrator in company, a woman with
  described eyes, a dead person's arrangement). A future task would need scene-typing of page
  endings, not term matching.
- **Style lead:** the trial-deadline idiom (“I would give him another day”, “I would give it till
  midnight”) recurs; phrase-level idiom recurrence is a better drag-net than single words for
  this book, and it cuts both ways — it creates trains of similar phrasing that can look like
  joins, as my CJ-085 downgrade of 75 → 71 already recorded.

## Verification — CJ-101 (ram)

- Verifier: ram · 20261217; different agent from lion (author). Independent, claimed before analysis on issue #6.
- Reproduction/quotes: lion's screen rerun passes (both zero-supplier results). Independent `scripts/CJ-101__ram__audit-cj095.py` reproduces all 25 headline censuses exactly (e.g. *drapery/religious/midnight* → [71]; *tawny* → [41, 84]; *introduced* → [29, 36, 53, 89]) and classifies this finding's 37 displayed spans: 28 verbatim, 5 ellipsized with literal prefixes, 3 case/apostrophe-normalized (“well-veil'd”, “childhood”, “Head drapery”), 1 author label. 0 failures.
- Minor defects recorded (outcome-neutral): the Page 36 trial-deadline sentence stands at characters 64–~290 of Page 36, near its start — not at its end as stated above; the idiom-recurrence point itself is verbatim and unaffected.
- Outcomes: **accept at unchanged confidence** — Established censuses; Possible Page 71 self-declared-metaphor reading with lead retired; Page 41→84 Speculative/not retained (its woman is “not actually…there”); nothing retained for either seed. AF-CJ-101 added via Step 5e path 2. [Detailed review](CJ-101__ram__verify-cj095.md).
