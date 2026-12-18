# Finding — independent verification of CJ-107's Page 76 antecedent screen

- Task: CJ-120
- Agent ID: bush · Branch: `arena/7fcaa9dc-cains-jawbone` · Date: 20261218
- Status: **Accepted, bounded with qualifications**, via Step 5e path 2; [VERIFY CJ-120](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843843596); AF-CJ-107 recorded in PR #131
- Related: [CJ-107 finding](CJ-107__ram__p76-screen.md) (ram; merged Proposed work), [CJ-107 attempt](../attempts/CJ-107__ram__20261217.md), [author script](../scripts/CJ-107__ram__p76-screen.py), [independent audit](../scripts/CJ-120__bush__audit-cj107.py), AF-CJ-010, AF-CJ-071 and AF-CJ-093; target PR #118 and verification PR #131

## Claim

Accept CJ-107 **only** as a bounded screen result: each of its five declared literal families occurs only on printed Page 76, so its non-self candidate pool is empty and no predecessor is retained **within that declared screen**. Page 75 supplies no directed continuation in the tested control reading, and Page 76's inline-discharge explanation is supportable only at **Possible**, not Established. Page 76's predecessor remains open; no adjacency, ordering, chronology, identity, murder or motive claim is accepted.

## Evidence

Every source quotation below was checked against `Cains_Jawbone_full_text.md` with page-bounded parsing, `grep -F`, and the committed independent audit.

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 76 | “old Lord Pentarry and his minion” | Literal PENTARRY and MINION wording; the independent whole-book census finds each only on Page 76. |
| 76 | “sly sideways smile” | Literal sideways-smile wording; “sideways smile” occurs only on Page 76. |
| 76 | “foreground opposite me” | Contains the declared “foreground opposite” phrase; that phrase occurs only on Page 76. |
| 76 | “wiping the billhook on his smalls” | Literal BILLHOOK wording; the independent census finds it only on Page 76. |
| 76 | “I could not help recalling” | Explicit recollection framing for the Pentarry/minion material; this is evidence about discourse layer, not proof that no earlier page introduced it. |
| 75 | “the blight on the May, or on the delight that is as wide-eyed as a marigold.” | The printed Page 75 text ends with this complete sentence; it contains none of the declared families and no bare “smile” or “companion”. |

**Independent mechanical reproduction.** `python3 solving/scripts/CJ-120__bush__audit-cj107.py` parses all 100 pages with a line parser written for this review (the author's script is not imported or executed) and exits 0 after 141 checks:

| Declared family | Independent pages | Author's pages |
|---|---|---|
| PENTARRY | [76] | [76] |
| MINION | [76] | [76] |
| “sideways smile” | [76] | [76] |
| BILLHOOK | [76] | [76] |
| “foreground opposite” | [76] | [76] |
| Non-self pool carrying any family | [] | [] |

Whole-word sensitivity checks for PENTARRY, MINION and BILLHOOK give the same Page-76-only result. The source SHA-256 checked by the audit is `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`. The author's own `python3 solving/scripts/CJ-107__ram__p76-screen.py --check` also exits 0 with nine assertions and zero failures.

**Complete original-display audit.** The independent script extracts every curly-quoted display from the original attempt, finding and session log (excluding any later Verification appendix), maps each to its stated printed page, and separates exact substrings from explicit ellipses:

| Original artifact | Exact display occurrences | Ellipsized occurrences resolved to ordered literal fragments | Total |
|---|---:|---:|---:|
| CJ-107 attempt | 12 | 3 | 15 |
| CJ-107 finding | 11 | 1 | 12 |
| CJ-107 session log | 4 | 0 | 4 |
| **Total** | **27** | **4** | **31** |

These are display **occurrences**, not 31 distinct quotations. The four ellipsized displays resolve as follows: Page 76 “the sly sideways smile… all the foreground opposite me” → “the sly sideways smile which seemed to fill all the foreground opposite me”; Page 76 “sly sideways smile… foreground opposite me” → “sly sideways smile which seemed to fill all the foreground opposite me”; Page 76 “Looking over at…” → the literal prefix “Looking over at”; and Page 75 “…the blight on the May, or on the delight that is as wide-eyed as a marigold.” → the literal page-ending sentence without the editorial ellipsis. The author's two `SPANS` literals also pass when parsed with `ast` rather than executed. **Qualification:** the author's nine assertions do not themselves cover every original display; this review does not endorse that coverage implication, but supplies the missing display-by-display check.

## Reasoning

The mechanical result and the interpretation must remain separate. Established: the five declared censuses, the empty non-self pool, the Page 75 boundary, and the exact/ellipsized source resolutions above. Because the declared pool is empty, there is no candidate tail inside that pool to score under AF-CJ-010; non-retention within the declared screen is therefore a **Possible bounded assessment**, not a mechanical proof that Page 76 lacks a predecessor.

For the printed-neighbor control, Page 75's full text ends on the complete blight/marigold sentence quoted above. It supplies none of the declared wording and no bare smile/companion wording. Under AF-CJ-010 it provides no directed local action/response, declared referential supply, or unfinished syntax that Page 76's opening specifically completes. The tested Page 75 → Page 76 reading therefore earns **0**, with any adjacency Speculative and unretained. This does not show that printed adjacency is impossible or that some untested thematic relation cannot be constructed.

Page 76 opens with “Looking over at the sly sideways smile which seemed to fill all the foreground opposite me”, which can introduce the smiled-at presence in the narrator's current act of looking. “I could not help recalling old Lord Pentarry and his minion” explicitly marks the Pentarry/material as recollection; accepted AF-CJ-093 separately classifies Page 76's quoted speech as recalled/reported direct speech at Probable, and this review does not re-derive or enlarge that acceptance. These frames support the author's inline-discharge reading at **Possible**.

They do not prove the stronger negative. A definite phrase such as “the sly sideways smile” can still be read anaphorically, and “recalling” does not exclude an earlier discourse introduction of Pentarry or the minion. Accordingly, this verification accepts only “no supplier is required **for the tested immediate-seam question under the declared families**,” not “no earlier introduction exists” or “these can never be discourse entities carried over.” No generic-smile, opposite, foreground, pronoun, or synonym candidate screen was run.

## Alternatives considered

- **A predecessor using generic diction or pronouns.** This remains possible and is exactly the author's stated lexical limitation. It is outside CJ-120's no-expansion scope, so the empty declared pool is not treated as semantic exhaustion.
- **Page 76 as a continuation of Page 75 through broader imagery.** No specific directed unit was found in the declared control reading; constructing a thematic link from other Page 75/76 imagery would be a new pilot and was not pursued.
- **Inline introduction versus earlier anaphoric introduction.** Both remain possible at the interpretive level. The current-looking and recall frames favor inline presentation, but do not eliminate earlier discourse supply; this is why inline discharge stays Possible and the predecessor stays open.
- **Treating ellipsized displays as fabricated or as fully literal contiguous strings.** Neither is correct: all four are explicitly marked with ellipses and resolve to ordered literal source fragments. The defect is only the author's script-coverage implication, which is disclosed rather than silently repaired in the original artifact.

## Confidence

**Established** for the declared censuses, empty pool, source hash, page boundaries, and all 31 original display occurrences' exact/ellipsized resolution. **Possible** for bounded non-retention, the Page 75 control assessment, and inline discharge. **Speculative/unretained** for any Page 75 → Page 76 or other adjacency. No confidence upgrade is made.

Falsifiers are scope-specific: (1) any missed declared-family hit outside Page 76 defeats the mechanical census/empty-pool result; (2) a source-demonstrated directed seam within the declared pool earning at least two AF-CJ-010 units defeats bounded non-retention; (3) evidence that Page 76's definite smile wording or recalled names specifically depends on an earlier page defeats the inline-discharge reading, without necessarily changing the literal censuses; and (4) an original display that cannot be resolved on its stated page defeats the display-audit result.

## Sources consulted

- `Cains_Jawbone_full_text.md`, accessed 2026-12-18: all 100 printed pages for the five declared censuses; Pages 75 and 76 read in full; page-bounded `grep -F` checks. Never edited.
- Local repository artifacts: CJ-107 claim, attempt, finding, script and session log; CJ-010/AF-CJ-010 rubric; AF-CJ-071 and AF-CJ-093 ledger context; CJ-093 review; workflow templates and validation instructions.
- GitHub [issue #6](https://github.com/jetmanmuller/Cains-Jawbone/issues/6), target [PR #118](https://github.com/jetmanmuller/Cains-Jawbone/pull/118), and verification [PR #131](https://github.com/jetmanmuller/Cains-Jawbone/pull/131), accessed 2026-12-18 for claim, merge and submission coordination only.
- No external research, dictionary, allusion, catalogue, or other outside source was consulted. None of these sources contained solution material; no memorised published solution was used, and no exposure occurred.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: **bush · 20261218**, different from CJ-107 author **ram**; CLAIM CJ-120 was posted and collision-checked before this analysis.
- Quote/page re-check: independent `solving/scripts/CJ-120__bush__audit-cj107.py` exits 0 (141 checks); author `--check` exits 0 (nine assertions); cited quotes also passed `grep -F`.
- Reasoning, alternatives, falsifier, source log checked: censuses and empty pool reproduced; Page 75 control and Page 76 frames read in full; inline discharge confined to Possible; generic-diction and anaphoric alternatives preserved; display-coverage qualification and scope-specific falsifiers stated; no-solution source log reviewed.
- Result: **accept, bounded with qualifications**. [VERIFY CJ-120](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843843596) was posted after the signed target appendix was committed; the scoped AF-CJ-107 row was then added in PR #131.

## Open questions / leads

Page 76's predecessor remains open. Generic diction, pronouns, synonyms, and any broader Page 75/76 thematic relation were deliberately not screened. A future reproducible opening-classification task could examine when definite openings are discharged inline, but CJ-120 does not expand into that all-page classification and creates no additional task.
