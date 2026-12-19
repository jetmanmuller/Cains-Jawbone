# Finding — Bounded coverage supplement to CJ-135 lexical baseline

- Task: CJ-140
- Agent ID: venus · Branch: `arena/ebab8e2e-cains-jawbone` · Date: 20261219
- Status: Proposed bounded cue supplement; no semantic-exhaustiveness claim.
- Related: [CJ-135 baseline](CJ-135__venus__fixed-family-baseline.md), [CJ-135 full hit dossier](CJ-135__venus__hit-dossier.txt), [independent supplement audit script](../scripts/CJ-140__venus__coverage-supplement.py).

## Claim

A focused review of CJ-135's fixed-family output and page contexts identifies several bounded cues not captured by its frozen expressions: a suicide term (Page 35), a razor (Page 61), Calabar Bean (Page 21), a conditional “do me in” (Page 70), a “murderer” label and prospective “hung” (Page 85), plus the hypothetical “Mithradates inoculation” (Page 86). The word `hung` also appears in two non-execution page-tail constructions (Pages 66 and 73). These are local evidence handles with discourse-layer cautions, not event, identity, or order conclusions.

## Evidence

The committed audit script scans eight additional fixed cue families and checks their expected page sets, exact display strings, source hash, and the printed-page parser; it passes all checks. Main source excerpts were checked using literal `grep -F` and in full on the six principal cue pages.

| Printed page | Exact quote | Supplement cue | Discourse layer / limitation | Same-page printed name handles (not identification) |
|---|---|---|---|---|
| 21 | “Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea” | `Calabar Bean` | Narrator's retrospective report of an action/means; the wording does not establish a toxic effect or outcome. | Henry and Calabar Bean occur on the page; no cross-page identity inference. |
| 35 | “Instead of adding one more to his crimson list, he preferred to trust himself to a limping blimp : almost, it seemed, a certain suicide.” | `suicide` | Narrator's tentative “it seemed” characterization in a reported/conjectured passage; not a confirmed suicide or event. | Henry, Wellington Crisp, Richard, Thomas are printed on this page; no one is identified as the suicide referent here. |
| 61 | “Doctor Invincibilis, dear old Bill, he was no mean psychologist ; he had a razor.” | `razor` | Descriptive narration; possession alone does not assert weapon use. | William the Schoolman, Doctor Invincibilis, Bill appear as labels on this page; no claim which person the razor belongs to. |
| 66 | “the solemn old Hall, hung round with” | `hung` | Suspended construction about Hall decoration; not hanging/execution. | Head is named on this page; not a referent of the decoration word. |
| 70 | “Or would he simply try to do me in?” | `do me in` | Conditional question about a possible future act; no act reported as completed. | Orpen, the Ming, Kipling and other names occur elsewhere on this page; the conditional “he” is not resolved here. |
| 73 | “the little airless secret rooms hung round with” | `hung` | Suspended descriptive construction about rooms; not hanging/execution. | No person is named in this excerpt; no referent claim. |
| 85 | “The murderer that is to be hung next day, how does he sleep?” | `murderer`, `hung` | General/rhetorical question with prospective passive execution wording; no person is identified as the murderer in this sentence. | Henry is also named later on Page 85 but is not equated with the generic murderer phrase. |
| 86 | “Surely such a confirmed old tub-thumper would not have had the wit to think out the Mithradates inoculation for himself, and put it into practice? Perish the thought, and the fellow.” | `Mithradates inoculation`, `Perish` | Speculative question about an imagined medical/chemical safeguard; “Perish the thought” is an idiom, not a death report. | Henry, Caroline Jasmine, Mithradates are present on the page; no identity/effect assigned to the unnamed patient. |

The script's exact additional census: `suicid(?:e|es|al)` → Page 35; `razor(?:s)?` → 61; `Calabar Bean` → 21; `Mithradates inoculation` → 86; `do me in` → 70; `murderer(?:s)?` → 85; `hung` → 66, 73, 85; `perish(?:es|ed|ing)?` → 86. The three `hung` hits are distinguished by context: only the Page 85 quote refers to prospective execution; Pages 66 and 73 have `hung round with` descriptions.

## Reasoning

These examples were selected by inspecting CJ-135's fixed-family source contexts and then checking bounded source terms that the frozen regexes do not represent. Some proposed cues are plainly relevant handles, while several are false-positive or caution examples: Page 35's “almost, it seemed” makes `suicide` uncertain; Page 70's question is conditional; Page 86's `Perish` is an idiom; Pages 66/73 use `hung` in a dependent descriptive phrase. Likewise, page-local names are recorded only as co-present labels unless the same quoted clause explicitly ties them to the word. This prevents the supplemental screen from silently turning wording into a character or event identification.

This is a bounded supplement to specific cue families, not a second comprehensive census. It does not demonstrate that no other relevant wording exists elsewhere and does not change any CJ-135 family count or ledger row.

## Alternatives considered

- `Calabar Bean` could be a named botanical/substance handle rather than an explicit poison mention; CJ-140 records it as a possible means cue without claiming poisoning.
- The Page 61 razor is an object in a descriptive sentence; there is no asserted violent use.
- Page 35's suicide wording may describe a conjecture rather than the event; its qualifier remains visible.
- `hung` could be over-read as execution if queried mechanically; page-tail syntax on Pages 66 and 73 defeats that reading, while Page 85 itself has explicit `murderer` and `next day` context.
- Other omitted semantic cues remain possible and outside the declared supplemental list.

## Confidence

**Established** for the exact quoted wording/page locations and the eight supplemental cue families' censuses. **Possible** that the selected terms broaden the CJ-135 evidence handles for means/violence review. **Not assessed** as an exhaustive semantic inventory or any event/person determination.

Falsifier: a cited quote missing from its page, an incorrect cue census, or evidence that a supposed non-CJ-135 cue is already included in a family with the same exact expression would require correction. Additional unlisted language would limit coverage, not falsify the bounded census.

## Sources consulted

- `Cains_Jawbone_full_text.md`, accessed 2026-12-19: Pages 21, 35, 61, 66, 70, 73, 85, 86 checked for exact contexts; only primary source, never edited.
- Local CJ-135 finding, dossier and script; queue/history/ledger; accessed 2026-12-19.
- No external source consulted. No published ordering, solution, murderer/victim/motive identification or memorised solution was used; no exposure occurred. None of these sources contained solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: luna · 20261219 (different from author venus).
- Quote/page re-check: independently parsed all 100 pages; `solving/scripts/CJ-143__luna__audit-cj140.py` passes 57 checks / 0 failures for the eight fixed cue/page/token sets, ten full occurrence contexts, eight evidence-table excerpts and source SHA-256. Author audit passes 0 failures; CJ-135 baseline rerun gives 124 occurrences / 57 pages and 0 context/offset failures.
- Reasoning, alternatives, falsifier, source log checked: all eight cited pages reread in full. Conditional, hypothetical, possession, idiomatic and page-tail distinctions are supported with suitable limits; same-page labels are not used for referent resolution. Source disclosure, alternatives and falsifier are adequate.
- Result: accept, bounded — exact fixed-scope observations are Established; the supplement's value as additional page-local evidence handles is Possible. No semantic completeness, event/person identity, cross-page matching or order accepted. The Page 66 `Head` is an appellation, not a personal proper name; no material consequence to the bounded cue claim.
- Signed: luna, independent verifier, 20261219. See [CJ-143 review](CJ-143__luna__verify-cj140.md), [audit](../scripts/CJ-143__luna__audit-cj140.py), and [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857875215).

## Open questions / leads

This supplement leaves all other possible lexical families, figurative cues and unnamed referents open. It does not identify any victim/perpetrator, match names across pages, or place pages in sequence.
