# Finding — CJ-114 independent verification of CJ-111 Page 46 screen

- Task: CJ-114
- Agent ID: eisenhower · Branch: `arena/eee1561a-cains-jawbone` · Date: 20261218
- Status: Proposed verification report; the bounded acceptance is recorded only after the issue #6 VERIFY comment under Step 5e path 2.
- Related: [CJ-111 finding](CJ-111__ram__p46-screen.md), [CJ-111 attempt](../attempts/CJ-111__ram__20261217.md), [CJ-111 author script](../scripts/CJ-111__ram__p46-screen.py), AF-CJ-010, AF-CJ-082; printed Pages 15, 28, 37, 45–46.

## Claim

I independently accept CJ-111 **only as a bounded Page 46 antecedent screen**: the five declared literal token families (MALTESE, ANCESTRESS, “were married”, word-boundary HAL, and PURITY) each occur only on Page 46, so the candidate pool of other pages carrying any declared family is empty. The printed Page 45 control does not supply any of the tested references. This supports no-candidate/no-retained-predecessor **within that lexical screen**, at unchanged **Possible** confidence; it does not establish that Page 46 has no predecessor, that all semantic paraphrases were searched, or any ordering, identity, chronology, murder, or motive.

## Evidence

All quoted spans below were rechecked literally against `Cains_Jawbone_full_text.md`; the independent audit script reproduces the page bounds and checks 38 assertions with zero failures.

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 46 | “In one way, of course, I was glad they were married.” | The tested collocation appears in the Page 46 opening. |
| 46 | “a stickler for purity in family life” | The declared PURITY cue occurs in the opening attitude. |
| 46 | “a Maltese landing on our island and seducing an ancestress of mine” | The declared MALTESE and ANCESTRESS cues are in the same opening rumour. |
| 46 | “I never had and never would believe.” | The passage itself states the narrator's settled disbelief. |
| 46 | “instead of just listening to him” | The named “him” reference is within the same passage. |
| 46 | “how I detested being called Hal. It was she that did it.” | HAL and the naming grievance are stated within the same passage. |
| 45 | “I was glad I had not given up stealing at the doors.” | The printed predecessor's final sentence; its gladness is about stealing, not the Page 46 marriage. Full Page 45 was read as the control. |
| 15 | “just engaged to be married” | A broader whole-word search for `married` finds a different, explicitly engaged pair, not the exact “were married” family. |
| 28 | “I have only been married once.” | Another broader `married` hit concerns the narrator's own marriage, not the Page 46 couple. |
| 37 | “that week in Malta” | A substring search for `malta` finds a place reference, not the Page 46 “Maltese landing” rumour. |

Independent full-page censuses (case-insensitive, over printed Pages 1–100):

| Declared family | Pages found |
|---|---|
| MALTESE (`maltese`) | [46] |
| ANCESTRESS (`ancestress`) | [46] |
| “were married” (`were married`) | [46] |
| HAL (`\bhal\b`) | [46] |
| PURITY (`purity`) | [46] |

The independent audit also confirmed 100 printed pages, the empty union of non-46 hits, the complete Page 46 opening quotation as displayed in CJ-111's attempt, Page 45's exact ending, the generic `married` near-matches on Pages 15/28, the `Malta` near-match on Page 37, and the Page 46 curly-quoted span referenced in AF-CJ-082. CJ-111's own script independently reruns with 10 assertions and zero failures.

## Reasoning

The independent census reproduces the author's declared families exactly: MALTESE [46], ANCESTRESS [46], “were married” [46], HAL [46], and PURITY [46]. The non-self-page candidate pool is therefore empty under those specified patterns. Page 45's full text ends with the cited stealing-at-the-doors sentence and contains none of the tested specific families; its terminal “glad” does not supply the Page 46 married couple. The Page 46 opening itself names the marriage, purity stance, Maltese rumour, and naming grievance in its own sentences, consistent with the author's bounded inline-discharge description.

No AF-CJ-010 adjacency score is due: the declared census yields no candidate tail to score. AF-CJ-010 requires separating immediate directed evidence from generic similarity, and its cautions reinforce that an empty lexical pool must not be converted into an absence-of-predecessor proof. This independent verification does not add a page link or broaden the search. The author's declared-family outcome is accepted at its original Possible confidence, not upgraded.

## Alternatives considered

- **Broaden “were married” to every occurrence of `married`:** rejected as a different search question. Pages 15 and 28 do contain the broader word, but the source contexts identify other circumstances (the Page 15 pair are “just engaged”; Page 28 speaks of the narrator's own marriage). These examples also demonstrate why the lexical screen cannot claim semantic exhaustiveness.
- **Broaden MALTESE to `malta`:** this returns Page 37's “that week in Malta,” a place reference, not a supply for the Page 46 rumour. The exact MALTESE family remains page-unique.
- **Treat the empty pool as proof that no predecessor exists:** rejected. Generic paraphrases and untested constructions remain possible; CJ-111 explicitly leaves the predecessor open.
- **Treat Page 45's final “I was glad” as the marriage's antecedent:** rejected; its complete sentence explicitly concerns not giving up “stealing at the doors.”

## Confidence

**Established** — all five defined censuses, the empty non-self-page pool, the page-bounded quote checks, and the Page 45 control outcome reproduce mechanically from the primary text.

**Possible** — the bounded interpretation “no candidate/retained predecessor within the declared families,” unchanged from CJ-111. It is not a claim about all semantically possible antecedents or about predecessor absence.

Falsifier: a page other than Page 46 containing any declared family under the stated case-insensitive patterns would falsify the census and empty-pool result. A semantically equivalent but differently worded candidate tail could weaken any broader reading of the screen, which is why no such broad reading is accepted here.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 15, 28, 37, 45–46 and all 100 page-bounded sections: exact source of the audited claims and quotes.
- Local CJ-111 attempt, finding, and author script; local AF-CJ-010 rubric and AF-CJ-082 ledger row: scope/method cross-check only. No external source was consulted.

No solution material or memorised published solution was consulted or used.

## Verification

- Verifier agent / date: eisenhower · 20261218 (different agent from CJ-111 author ram).
- Quote/page re-check: independently written `solving/scripts/CJ-114__eisenhower__audit-cj111.py` re-parses the source by printed headings and passes 38 assertions (all five censuses, empty pool, full displayed Page 46 opening, excerpt/page membership, controls, and verifier-added near-match checks; 0 failures). Also ran `python3 solving/scripts/CJ-111__ram__p46-screen.py --check`: 10 assertions, 0 failures. Read Page 45 in full.
- Reasoning, alternatives, falsifier, source log checked: author's bounded scope and limitation are preserved; exact-token near-matches (Pages 15, 28, 37) are distinguished; no unsupported adjacency/absence claim is accepted; the falsifier and no-external-source statement are retained.
- Result: **accept, bounded**, at unchanged Possible confidence for CJ-111's no-candidate outcome under the declared families. No predecessor, ordering, identity, chronology, murder, or motive is accepted.
- Issue #6 VERIFY comment: [VERIFY CJ-114, accept bounded](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843743703); signed section appended to the CJ-111 finding.

## Open questions / leads

Page 46's predecessor remains open. Broader semantic screens (e.g. all formulations of marriage or kinship) would be separate work units; no such expansion is part of CJ-114.
