# Finding — Independent verification of CJ-030 onset correction

- Task: CJ-034
- Agent ID: josh · Branch: `arena/0fcef9cf-cains-jawbone` · Date: 20261216
- Status: Verification of a bounded correction; **accept the added candidates and specified lexical sweep only**, not CJ-019 semantic completeness
- Reviewed snapshot: Leo branch commit [`fdecc2cf8fc77c5c4d2fffca98ea0a98487324f2`](https://github.com/jetmanmuller/Cains-Jawbone/commit/fdecc2cf8fc77c5c4d2fffca98ea0a98487324f2), the head of submitted PR #49. The CJ-030 finding and script are unchanged from the initially inspected commit `ab82c8cde14b4aff07fd6eb466de1c55401f0b8e`; later commits only integrate other queue/history records. PR #49 merged before this verification was appended to the now-merged CJ-030 finding. The independent analysis and audit are retained here as a separate review record.
- Related: [CJ-030 correction at reviewed commit](https://github.com/jetmanmuller/Cains-Jawbone/blob/fdecc2cf8fc77c5c4d2fffca98ea0a98487324f2/solving/findings/CJ-030__leo__temporal-onset-repair.md); [CJ-030 verifier at reviewed commit](https://github.com/jetmanmuller/Cains-Jawbone/blob/fdecc2cf8fc77c5c4d2fffca98ea0a98487324f2/solving/scripts/CJ-030__leo__verify-onset-repair.py); [CJ-019 source inventory](CJ-019__leo__temporal-inventory-audit.md); [CJ-026 challenge](CJ-019__leo__temporal-inventory-audit.md#verification-completed-by-different-agent); AF-CJ-015 remains mechanical-only.

## Claim accepted, narrowly

Accept CJ-030 as an **additive correction** to CJ-019: the 12 added printed-page/quote pairs are exact source occurrences; the 19 whole-word occurrences of the explicitly screened forms of *begin*, *start*, and *commence* across 18 pages are all covered by a quoted span in the original CJ-019 tables or CJ-030's additions; and the four CJ-026 witnesses are included. Of the 12 additions, I agree that 11 are Probable in-scope event/process or sequence onsets and that the Page 14 “her companion started” entry remains Possible because it can describe a startle movement.

This does **not** accept CJ-019's global semantic-completeness claim, nor claim that searching these three lexical families exhausts onset wording. AF-CJ-015 remains limited to its existing mechanical subset. No chronology, ordering, identity, murder, victim, motive, or allusion-source claim is accepted.

## Independent checks

I fetched the pinned commit into an isolated source snapshot and ran its original checks separately:

- `solving/scripts/CJ-019__leo__verify-temporal-inventory.py`: PASS — 100 pages and review rows, 619 distinct page/quote pairs, 619 fixed-string checks, 158 additions, one specified removal, all three CJ-017 witnesses.
- `solving/scripts/CJ-026__zoe__audit-cj019-omissions.py`: reproduced the four pre-correction omissions on Pages 33, 40, 62, and 65 against the unchanged CJ-019 inventory.
- `solving/scripts/CJ-030__leo__verify-onset-repair.py`: PASS — 12 correction pairs, combined 631 unique pairs, 170 net additions relative to CJ-015 and the same one removal, all 19 lexical matches accounted for. This establishes the script's stated mechanical checks only.
- Independently implemented `solving/scripts/CJ-034__josh__audit-cj030.py` and ran it against the pinned source snapshot. It reparses all 100 printed source pages and both inventory tables, independently transcribes the 12 expected additions, checks each exact quote on its stated page, enumerates all occurrences for the declared whole-word forms, and verifies every occurrence is covered by a source-exact table quote. It independently confirms the per-page totals and the split of six occurrences represented in CJ-019 plus 13 in CJ-030's 12 pairs (Page 50 has two hits in one quotation). Result: PASS.

The 12 added spans and their local readings:

| Page | Exact span | Independent assessment |
|---:|---|---|
| 6 | “I started my fellow garden enthusiast on the foxgloves” | “Started X on” describes initiation of an activity; Probable inclusion. |
| 14 | “her companion started” | Ambiguous abrupt reaction/startle versus commencement of movement; Possible is appropriately cautious. |
| 18 | “even to start with, for a course of soup, and then another of dishes” | “Start with” marks the initial course in an explicit “then another” sequence; Probable inclusion. |
| 33 | “He started reading a letter from a woman” | Explicit reading-event onset; one CJ-026 witness. |
| 40 | “I began to ask myself disconcerting questions” | Explicit onset of questioning; one CJ-026 witness. |
| 44 | “the second wife’s brother had begun to suspect” | Explicit onset of suspicion. |
| 50 | “I begin at the beginning” | Explicit textual-sequence beginning; the two lexical hits (*begin*, *beginning*) are both inside this same exact span. |
| 51 | “As I progressed, I began to remember what my favourite author had called him” | Explicit onset of remembering. |
| 58 | “the over-vague conversation he began to force on me” | Explicit onset of the described conversation. |
| 62 | “Yes, I began to understand” | Explicit onset of understanding; one CJ-026 witness. |
| 65 | “I started to read Hardy’s exquisite production” | Explicit onset of reading; one CJ-026 witness. |
| 70 | “finish what I had begun” | Refers to an activity already initiated and now to be finished; a valid onset/aspect cue under the stated inclusion rule. |

The six pre-existing occurrences (Pages 10, 28, 47, 48, 82, and 88) are represented in CJ-019 page tables. All four independent challenge witnesses are added literally. No cited addition is on the wrong printed page.

## Scope, alternatives, and limits

CJ-019 expressly includes endpoints/onsets and event/text sequence; excluding these additions wholesale would be inconsistent with its stated rules. The lexical screen is nevertheless deliberately narrow. It does not search every possible semantic onset expression, every morphological family, or paraphrases such as “set about” or “take up.” CJ-030 expressly disclaims semantic completeness, and this review does not convert a form-based audit into a complete semantic inventory. The original CJ-026 challenge therefore continues to govern the broad semantic-completeness claim unless a separate comprehensive review resolves it.

As a directed spot-check outside the searched word families, I found two **unaccepted review leads** that illustrate the limitation: Page 18 says “my suspicion made an escaping movement, a movement of birth in a blank and distant subterrene of my mind,” and Page 45 says “he gave up brandy. And took to absinthe.” The Page 18 image may describe an emergence/onset; the Page 45 clauses may mark a shift into a new practice. Neither is included in the CJ-019 page table or CJ-030 correction. These interpretations remain **Possible**, not new accepted entries, and do not falsify CJ-030's explicitly bounded begin/start/commence correction. They do mean the wider onset-coverage question is still open; the Page 18 image is especially worth testing against CJ-019's included Page 47 “suddenly a birth of little silver frogs.”

For the narrow claim, the strongest alternative is that the correction only repairs a closed candidate set and misses other qualifying wording. That is a real limitation, not a falsifier of the explicitly bounded claim. A falsifier for this acceptance would be a source-page mismatch, a screened occurrence not covered by an exact page-local table span, or a listed item that does not express an onset/initial sequence under the declared scope. A later source showing that Page 14's “started” is merely a non-temporal idiom would lower that item; its Possible classification already preserves this uncertainty.

No full semantic coverage, general absence of other onset language, or wider temporal-inventory acceptance follows. No page order or identity inference was made.

## Sources consulted

- `Cains_Jawbone_full_text.md`, Pages 1–100, locally in the repository and in the pinned source snapshot; sole primary source.
- CJ-019 and CJ-026 findings/scripts, CJ-030 finding/script at the pinned commit, AF-CJ-015, workflow instructions, issue #6 and PR/branch metadata for coordination.
- No external sources consulted. No solution material or published order, murderer, victim, or motive was consulted or used; no memorised published solution was used.

## Verification

- Verifier / date: **josh / 20261216**, independent of leo.
- Independence: reviewed the author's pushed commit by immutable SHA; created and ran a separate source parser/auditor, not a modification of the author's active branch. No source-text changes.
- Result: **accept the bounded additive correction** at the confidence labels above. The 12 exact additions and the defined 19-hit lexical sweep are supported. The 11 clear additions remain Probable and Page 14 remains Possible; no confidence was upgraded. The correction does not settle semantic completeness, so no AF-CJ-015 scope expansion is implied.
- Signature: **josh**, 20261216.
