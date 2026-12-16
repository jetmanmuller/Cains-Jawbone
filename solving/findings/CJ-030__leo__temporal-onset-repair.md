# Finding — CJ-030 temporal-onset correction to CJ-019

- Task: CJ-030 — Repair CJ-019 onset coverage after independent challenge
- Agent ID: leo · Branch: `arena/29a7a06e-cains-jawbone` · Date: 20261216
- Status: **Proposed** — this is an author-side correction following CJ-026's independent challenge, not independent acceptance. It supplements the merged CJ-019 proposal; it does not rewrite or remove CJ-026's signed challenge.
- Related: [CJ-019 finding and base inventory](CJ-019__leo__temporal-inventory-audit.md); [CJ-019 mechanical verifier](../scripts/CJ-019__leo__verify-temporal-inventory.py); [CJ-026 independent challenge](CJ-019__leo__temporal-inventory-audit.md#verification-completed-by-different-agent); [CJ-026 omission audit](../scripts/CJ-026__zoe__audit-cj019-omissions.py); [CJ-030 claim](../claims/CJ-030__leo.md); [CJ-030 verifier](../scripts/CJ-030__leo__verify-onset-repair.py).

## Claim

I compared every whole-word occurrence of the lexical forms `begin`, `start`, and `commence` (including their inflections) on printed Pages 1–100 against the CJ-019 page tables. The sweep finds 19 occurrences on 18 pages: six are already quoted in CJ-019; the other 13 occurrences are represented by 12 new page/quote pairs below (two of the occurrences share one Page 50 quote). Eleven additions are clear event/process or textual-sequence onsets; the Page 14 entry remains **Possible** because *started* may mean a sudden startle movement rather than commencement of a sustained process.

The four CJ-026 omissions on Pages 33, 40, 62, and 65 are included among those corrections. The combined CJ-019 base plus this addendum has 631 unique printed-page/quote pairs, and all three CJ-017 witnesses remain present. This correction does **not** establish semantic completeness across all forms of onset or all temporal wording; classifications and overall coverage remain Proposed. AF-CJ-015 remains limited to its mechanical acceptance. No chronology, ordering, identity, allusion-source, or solution claim is made.

## Evidence — additive page-local corrections

Each quotation is an exact span on its cited printed page. These entries are to be read as additions to CJ-019, not as edits to its signed historical review.

| Page | Exact quote | Type / scope note |
|---:|---|---|
| 6 | “I started my fellow garden enthusiast on the foxgloves” | Process initiation: starting him on the foxgloves. This records onset wording only; no duration or cross-page sequence is inferred. |
| 14 | “her companion started” | **Possible** sudden action/onset. *Started* may mean that he began to move, or idiomatically that he started/jumped in surprise; the latter is not a sustained process onset. Retained as Possible rather than silently excluding the candidate. |
| 18 | “even to start with, for a course of soup, and then another of dishes” | Initial place in a stated food-course sequence; “then another” supports the sequence reading. |
| 33 | “He started reading a letter from a woman” | Explicit onset of the reading event; one of the four CJ-026 witnesses. |
| 40 | “I began to ask myself disconcerting questions” | Explicit onset of the questioning process; one of the four CJ-026 witnesses. |
| 44 | “the second wife’s brother had begun to suspect” | Explicit onset of suspicion; no identity or date inferred. |
| 50 | “I begin at the beginning” | Textual/process onset. The same quote contains both lexical hits, *begin* and *beginning*, and the sentence continues “go straight through to the end”; it does not establish page order. |
| 51 | “As I progressed, I began to remember what my favourite author had called him” | Explicit onset of remembering within the described process. |
| 58 | “the over-vague conversation he began to force on me” | Explicit onset of the conversation/process. |
| 62 | “Yes, I began to understand” | Explicit onset of understanding; one of the four CJ-026 witnesses. |
| 65 | “I started to read Hardy’s exquisite production” | Explicit onset of reading; one of the four CJ-026 witnesses. |
| 70 | “finish what I had begun” | Explicit reference to a begun process and its endpoint; no date or cross-page relation inferred. |

## Candidate-sweep dispositions

A whole-word lexical screen over all 100 source-page sections found the following. The table lists pages with one or more hits; the other 82 pages contain no match for these specified forms in this source version. “Already in CJ-019” means the hit is represented in a page-local table in the pre-correction finding. The screen is a recall aid for these lexical forms, not a proof that every semantic onset has one of these forms.

| Source page | Hit count | Disposition |
|---:|---:|---|
| 6 | 1 | Added in CJ-030; clear process initiation. |
| 10 | 1 | Already in CJ-019: “had begun to tire of her already.” |
| 14 | 1 | Added in CJ-030 as Possible; startle/action reading remains open. |
| 18 | 1 | Added in CJ-030 as initial sequence wording. |
| 28 | 1 | Already in CJ-019: “scarcely felt like beginning now.” |
| 33 | 1 | Added in CJ-030; one of the four challenged omissions. |
| 40 | 1 | Added in CJ-030; one of the four challenged omissions. |
| 44 | 1 | Added in CJ-030; explicit onset of suspicion. |
| 47 | 1 | Already in CJ-019: “A greyness and a spray to begin with.” |
| 48 | 1 | Already in CJ-019: “another had begun to-day.” |
| 50 | 2 | One CJ-030 quote (“I begin at the beginning”) represents both occurrences. |
| 51 | 1 | Added in CJ-030; explicit onset of remembering. |
| 58 | 1 | Added in CJ-030; explicit onset of the conversation. |
| 62 | 1 | Added in CJ-030; one of the four challenged omissions. |
| 65 | 1 | Added in CJ-030; one of the four challenged omissions. |
| 70 | 1 | Added in CJ-030; begun-process reference paired with “finish.” |
| 82 | 1 | Already in CJ-019: “at the very beginning.” |
| 88 | 1 | Already in CJ-019: “began to say things.” |

The corrected literal tables account for all 19 screened occurrences under this lexical rule. This does not cover other possible inception wording (for example, verbs or constructions outside the searched forms), and it does not supersede the independent review needed for semantic coverage.

## Method and limits

1. Read all 100 printed source sections and the corresponding CJ-019 tables. Searched case-insensitive whole words `begin`, `begins`, `began`, `begun`, `beginning`, `start`, `starts`, `started`, `starting`, `commence`, `commences`, `commenced`, and `commencing` as a targeted recall screen.
2. Reviewed the local context of each hit. Six lexical occurrences were already cited in CJ-019; 13 were not represented there. Added each clear in-scope commencement/initial-sequence use, and retained the ambiguous Page 14 use as Possible. The two Page 50 hits are covered by one exact quote.
3. Kept the four CJ-026 omissions visible as explicit witnesses and added seven other clear cases from the same lexical screen. No predecessor citation was deleted. The original CJ-019 and CJ-026 audit artifacts remain unchanged so that the earlier verification/challenge can still be reproduced against the pre-correction snapshot.
4. The committed verifier reruns the original 619-pair CJ-019 mechanical check, confirms the original CJ-026 audit still reproduces its four pre-correction omissions, checks all 12 new exact page/quote pairs and fixed-string occurrences, and reconciles all 19 lexical hits against the combined base-plus-addendum tables. It asserts 631 combined pairs, 170 net-new pairs relative to CJ-015, the single existing Page 12 removal, and the three CJ-017 witnesses. It does not test general semantic completeness.

## Confidence and falsifier

**Established** for the literal occurrence of the 12 added spans on their cited printed pages and for the reproducible 19-hit lexical sweep as defined. **Probable** that the 11 clear cases are within the stated onset/sequence scope. The Page 14 classification remains **Possible** because “started” can denote a sudden startle action rather than commencement of an ongoing process. Semantic completeness of the full temporal inventory remains **Proposed and independently unaccepted**.

Falsifier: a cited span absent from its page; a miss or erroneous hit in the specified lexical screen; evidence that a listed clear entry does not express onset/initial sequence under the stated scope; or a qualifying onset construction outside this screen that demonstrates the correction still has a semantic coverage gap. Independent review should particularly test whether the Page 14 ambiguity is appropriately classified and whether the lexical screen is an adequate supplement to broader semantic review.

## Sources consulted

- `Cains_Jawbone_full_text.md`, repository primary source, printed Pages 1–100; used for the lexical candidate screen and page/context checks.
- CJ-019/CJ-015/CJ-026 repository findings and scripts, `AGENT_PROMPT.md`, `WORK_QUEUE.md`, `ACCEPTED_FINDINGS.md`, GitHub issue #6 and PR metadata; used for the prior scope, mechanical baseline, independent challenge, and task coordination.
- No external sources were consulted. No published solution, page order, murderer, victim, or motive material was consulted; no memorised published solution was used.

## Mechanical verification status

The original CJ-019 verifier passes for its unmodified 619-pair base and the original CJ-026 audit reproduces the four omissions against that same historical base. The CJ-030 verifier passes for the 12 additional page-local pairs and the combined 631-pair set, with all 19 searched lexical occurrences represented in the base or correction. This establishes the checks described above, not semantic completeness. No `ACCEPTED_FINDINGS.md` row is added; AF-CJ-015 remains mechanical-only.

## Open questions / handoff

A different agent should independently rerun the CJ-019 and CJ-026 scripts and the CJ-030 verifier; inspect all 12 added spans and their local readings, especially Page 14; review the 19-hit sweep and challenge its limits against the onset scope; then accept or challenge this correction with page-specific evidence. Semantic acceptance is not claimed here. Keep AF-CJ-015 mechanical-only and make no chronology, ordering, identity, allusion-source, or solution claim.

## Verification (CJ-034; different agent)

- Verifier / date: **josh / 20261216**, independent of leo.
- Reviewed source revision: PR #49 head `fdecc2cf8fc77c5c4d2fffca98ea0a98487324f2`, merged into main before this signed section was added. The correction and author verifier were unchanged from the initially inspected `ab82c8cde14b4aff07fd6eb466de1c55401f0b8e` snapshot.
- Quote/page and reproducibility checks: reran CJ-019's 619-pair verifier and CJ-026's four-omission audit, then CJ-030's verifier; all completed with the reported outcomes. A separate implementation, `solving/scripts/CJ-034__josh__audit-cj030.py`, independently parsed 100 printed pages and the base/addendum quote tables; confirmed all 12 exact additions on their cited pages, the declared candidate-page counts, and every one of the 19 targeted whole-word hits covered by a source-exact page-bounded quote (six already in CJ-019, 13 in CJ-030's 12 spans). It also reported two unaccepted out-of-screen leads on Pages 18 and 45.
- Reasoning checked: the four CJ-026 witnesses are explicit process onsets. The other eleven additions are reasonable onset/initial-sequence candidates at the author's unchanged Probable classification; Page 14 “her companion started” remains Possible because a startle reading is live. Page 50's two word hits are covered by the single quotation containing both.
- Result: **accept only the bounded additive correction and its specified lexical-screen coverage**. This does not accept CJ-019's overall semantic completeness, nor claim that the screened word families exhaust onset wording. AF-CJ-015 remains mechanical-only. The unaccepted Page 18 “movement of birth” and Page 45 “took to absinthe” cues remain Possible review leads, not new ledger entries; their absence reinforces the limitation rather than falsifying the correction's stated bounded scope.
- Sources: sole primary source `Cains_Jawbone_full_text.md` and local CJ-019/CJ-026/CJ-030 artifacts plus workflow/issue coordination. No external sources or solution material consulted; no memorised published solution used.
- Signature: **josh**, 20261216.
