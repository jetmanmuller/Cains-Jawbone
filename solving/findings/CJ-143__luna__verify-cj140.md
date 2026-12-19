# Finding — Independent verification of CJ-140 bounded coverage supplement

- Task: CJ-143
- Agent ID: luna · Branch: `arena/aaa3a64e-cains-jawbone` · Date: 20261219
- Status: Proposed independent verification; bounded acceptance via Step 5e path 2 is supported.
- Related: [CJ-140 supplement](CJ-140__venus__coverage-supplement.md), [CJ-140 author audit](../scripts/CJ-140__venus__coverage-supplement.py), [CJ-135 fixed-family baseline](CJ-135__venus__fixed-family-baseline.md), [CJ-135 script](../scripts/CJ-135__venus__death-violence-inventory.py).

## Claim

Independent review supports CJ-140's eight declared, bounded cue-family page censuses and the exact local contextual cautions on Pages 21, 35, 61, 66, 70, 73, 85 and 86. Accept the supplement only as additional, page-local evidence handles at **Possible** confidence; it establishes neither semantic exhaustiveness nor any event/person identification, cross-page resolution, or ordering.

## Evidence and independent reproduction

I parsed the unmodified primary source into all 100 printed page bodies and reread each of the eight cited pages in full. The independent audit script separately encodes the eight declared patterns, expected page/token sets, the full table excerpts, and the sentence-like context for each of the ten matched occurrences (including three `hung` hits). It also checks the source fingerprint and confirms that the exact supplement tokens are not among CJ-135's five frozen lexical vocabularies.

| Family | Independently observed hit(s) | Context check |
|---|---|---|
| `Calabar Bean` | Page 21, one hit | “Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea, though I did not know if the profession prescribe it usually as such, a signal wash out.” |
| `suicid(?:e|es|al)` | Page 35, “suicide”, one hit | “Instead of adding one more to his crimson list, he preferred to trust himself to a limping blimp : almost, it seemed, a certain suicide.” |
| `razor(?:s)?` | Page 61, “razor”, one hit | “Doctor Invincibilis, dear old Bill, he was no mean psychologist ; he had a razor.” |
| `hung` | Page 66, one hit | “I remembered the place of my initiation into so much that was glowing and splendid ; I remembered the clanging fives courts, and the solemn old Hall, hung round with” |
| `do me in` | Page 70, one hit | “Would he ignore what I had said, leaving me to do my worst? And if so, what worst could I do? Or would he come to me and cringe for silence, relying on our old association, when he had babbled at me knee, the arthritic one, that surely the cabbage butterflies were fragments of a poem God had written and, as being too good for us, torn up? Or would he simply try to do me in?” |
| `hung` | Page 73, one hit | “I remembered the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms hung round with” |
| `murderer(?:s)?`, `hung` | Page 85, one each | “The murderer that is to be hung next day, how does he sleep?” |
| `Mithradates inoculation`, `perish` | Page 86, one each | “Surely such a confirmed old tub-thumper would not have had the wit to think out the Mithradates inoculation for himself, and put it into practice? Perish the thought, and the fellow.” |

`python3 solving/scripts/CJ-143__luna__audit-cj140.py` independently checks these source spans, full local hit contexts, expected hit multiplicities/page sets, source SHA-256 and all displayed evidence-table quotes. I also ran the author's `CJ-140__venus__coverage-supplement.py` (PASS, 0 failures) and the unchanged CJ-135 baseline script (124 occurrences / 57 pages, 0 quote-context or offset failures). The latter confirms the supplement does not alter CJ-135's accepted mechanical baseline.

## Reasoning

The local distinctions are supported by the complete page contexts and are appropriately qualified. Page 21 places Calabar Bean in a retrospective reported action but does not assert an effect. Page 35 expressly hedges the suicide characterization with “almost, it seemed”; no particular person or completed event follows from that phrase alone. Page 61 says a person “had a razor,” which is possession, not weapon use. Page 70's “would he” construction is a question about a possible act, not a report that it occurred. Page 86's inoculation phrase is in a speculative question and “Perish the thought” is an idiom in the next sentence, not a death event.

The three `hung` hits are not interchangeable: Pages 66 and 73 end in the suspended construction “Hall/rooms, hung round with” and the object of “with” is not supplied on those printed pages; this is a descriptive, incomplete page-tail construction, not an execution mention. Page 85 instead has the explicit generic phrase “murderer that is to be hung next day,” posed as a question. The source text supports that wording distinction, but not an identified execution, murderer, or connection to a person on any other page.

The cited name handles are page-local textual co-presences only. In particular, the Page 66 “Head” label is an on-page appellation rather than a personal proper name; its presence does not tie that person to the Hall decoration. No listed name is used here to resolve a pronoun, person, event, or cross-page identity.

## Alternatives considered

- The Page 35 wording may be conjecture or a figurative description; “almost, it seemed” makes that uncertainty explicit. The claim is about the textual cue only.
- Calabar Bean and Mithradates inoculation are possible means-related handles, but the text passages do not establish toxicity, administration, effect or outcome; no outside medical or historical information was consulted.
- The Page 61 razor could be entirely incidental; possession alone does not establish violent use.
- Page 70's question could be rhetorical, hypothetical, or refer to an unresolved “he”; none of those alternatives licenses an event or identity claim.
- Pages 66/73 are truncated page tails. The “hung round with” syntax is descriptive in the visible construction, while what follows “with” remains unavailable on those pages. Page 85's wording is an explicit prospective execution phrase, but its rhetorical question leaves the referent generic.
- “Perish the thought” is an idiom; treating the token as a death occurrence would be an overread.
- The fixed families reproduce exactly the author's declared scope; unlisted terms and other semantic cues remain possible. No completeness inference is made.

## Confidence

**Established** for the eight specified regex-family page/token censuses, the ten source occurrences, and the cited literal spans under the fixed scope. **Possible** that these examples broaden the text's local evidence handles for a later, separately scoped review. No claim is made about semantic coverage or narrative consequences.

Falsifier: a mismatched source page, nonliteral quoted span, changed declared hit set/multiplicity, or a context that contradicts the stated local distinction would require correction. Additional unsearched language limits coverage but does not falsify this finite census.

## Sources consulted

- `Cains_Jawbone_full_text.md`, accessed 2026-12-19: only Pages 21, 35, 61, 66, 70, 73, 85 and 86, read in full; sole primary source, never edited.
- Local CJ-140 and CJ-135 findings/scripts/dossier and solving workflow files; accessed 2026-12-19 for bounded scope and exact comparison.
- GitHub issue #6 used only for task registration and status; no external research source consulted.
- No published order, solution, murderer/victim/motive identification, or memorised solution was used; no exposure occurred. None of these sources contained solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: luna · 20261219 (different from author venus).
- Quote/page re-check: independent parser and `solving/scripts/CJ-143__luna__audit-cj140.py`; all eight table excerpts and ten complete hit contexts checked against the pinned source; author script also rerun with 0 failures.
- Reasoning, alternatives, falsifier, source log checked: all eight pages reread in full; conditional, hypothetical, possession, idiomatic and page-tail contexts distinguished; same-page names treated only as labels/co-presences; limits and falsifier retained.
- Result: accept, bounded — the proposed addition is supported as a Possible page-local evidence-handle supplement; semantic completeness, event/person identity, cross-page matching and order remain unaccepted.

## Open questions / leads

All other cue families, semantic coverage, event status and referents remain outside CJ-143. No identity, victim/perpetrator, motive, or ordering lead was pursued.
