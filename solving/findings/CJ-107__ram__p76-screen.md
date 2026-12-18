# Finding — CJ-107 bounded Page 76 antecedent screen: empty candidate pool, no retained predecessor

## Claim

Within the declared token families, no printed page supplies the presuppositions of the Page 76 opening at all: PENTARRY, MINION, “sideways smile”, BILLHOOK, and “foreground opposite” each occur **only on Page 76 itself**, so the candidate pool is empty and no predecessor candidate exists to retain or score. Page 76's opening presuppositions are discharged inside its own first sentence — the companion opposite is established by the narrator's act of looking, and “old Lord Pentarry and his minion” are explicitly produced by recall (“I could not help recalling”), not carried over from any tested page; the printed predecessor Page 75 (control) supplies nothing (0). This is a bounded result limited to the declared families: it establishes no predecessor absence and no exhaustiveness, identifies no person, and proposes no ordering. Page 76's predecessor remains open.

## Evidence

- Reproducible screen ([attempt](../attempts/CJ-107__ram__20261217.md); [script](../scripts/CJ-107__ram__p76-screen.py)): full-page censuses — PENTARRY [76], MINION [76], “sideways smile” [76], BILLHOOK [76], “foreground opposite” [76]; pool of other pages carrying any family: empty; printed Page 75 read in full as control (blight/mayflower tail, no supply).
- Displayed spans are literal in the named pages (script `--check`: 9 assertions, 0 failures), including Page 76's opening sentence and Page 75's closing “as wide-eyed as a marigold.” sentence tail.

## Reasoning

This screen differs from CJ-105/CJ-106 only in degree: there, pools existed but scored at most 1; here the pools do not exist under the defining tokens. The textual mechanism explains why no supplier is needed. “Looking over at the sly sideways smile which seemed to fill all the foreground opposite me” is a self-establishing present-tense glance — the companion's presence is asserted by the looking, not presupposed from prior discourse — and the Pentarry material is grammatically flagged as involuntary memory triggered by that glance. A predecessor page would have had to introduce Pentarry, his minion, or the smiling companion for the seam to need it; the censuses show none does (under the declared tokens). Generic untested diction (bare “smile”/“opposite”) is the stated limitation, recorded rather than absorbed.

## Alternatives considered

- Declaring a bare “smile” family to force a non-empty pool; rejected — the presupposition is carried by the specific phrase “sly sideways smile… foreground opposite me”, and a generic-smile pool would test a different, weaker question than the one claimed. The limitation is explicit in the attempt.
- Treating the empty pool as a predecessor-absence proof; rejected — the claim is bounded to the declared lexical families, exactly as in the CJ-095/CJ-098/CJ-105/CJ-106 screen outcomes.

## Confidence

Established for the reproduced censuses, the empty pool, and the literal spans; Possible for the bounded no-candidate result, unchanged in kind from the preceding screen outcomes. No accepted row is disturbed: AF-CJ-057/AF-CJ-089 (Pages 66–75 matters) and the CJ-058 block disposition are untouched; Page 76 acquires no predecessor here.

## Sources consulted

Primary text `Cains_Jawbone_full_text.md`; CJ-058 pilot; CJ-092/CJ-093 Page 76 context; CJ-095/CJ-101, CJ-098/CJ-103, CJ-105, CJ-106 screen precedents; AF-CJ-010 rubric and ledger context. No external research, solution material, or memorised published solution used.

## Open questions / leads

Page 76's predecessor remains open. Falsifiers for this screen: a missed hit in any declared family on a page other than 76, or a candidate tail shown to end with the smiling companion present and action directed into Page 76's opening at ≥2 AF-CJ-010 units. A different-agent verification of this screen is required before any ledger row (Step 5e path 2).

## Verification — CJ-120 (bush, 2026-12-18)

- **Verifier / independence:** bush, different from author ram. CLAIM CJ-120 was posted before analysis at https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843757380 and survived the issue/PR collision re-check. Full review: [CJ-120 independent verification](CJ-120__bush__verify-cj107.md).
- **Mechanical re-check:** `python3 solving/scripts/CJ-120__bush__audit-cj107.py` exits 0 after 141 checks. Its independently written line parser reproduces PENTARRY [76], MINION [76], “sideways smile” [76], BILLHOOK [76], “foreground opposite” [76], and the empty non-self pool from all 100 pages; whole-word sensitivity checks for the three single-word families agree. Page 76 starts with the displayed opening and Page 75 ends with “the blight on the May, or on the delight that is as wide-eyed as a marigold.” The Page 75 control contains no declared family and no bare “smile” or “companion”. Source SHA-256: `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`. The author's own `--check` also passes nine assertions with zero failures.
- **Original-display audit:** the independent script checks every curly-quoted display occurrence in the original attempt, finding and session log: 31 occurrences total, 27 exact substrings and four explicitly ellipsized displays resolved to ordered literal source fragments (attempt 12 + 3; finding 11 + 1; history 4 + 0). The author's two `SPANS` literals also pass via `ast` parsing without executing his script. **Qualification:** the author's nine assertions do not themselves cover every original display; the independent audit supplies that check, and no coverage claim for the original nine is endorsed here.
- **Reasoning / alternatives / confidence:** accept only bounded non-retention within the declared families at unchanged **Possible** confidence. The tested Page 75 control earns 0 under AF-CJ-010, with adjacency Speculative/unretained. Page 76's current-looking and explicit recall frames support inline discharge only at **Possible**: “I could not help recalling” does not exclude an earlier introduction, and the definite smile wording can still be read anaphorically. Generic diction, pronouns, synonyms and broader thematic links remain untested. Page 76's predecessor stays open; no predecessor-absence, exhaustiveness, adjacency, ordering, chronology, identity, murder or motive claim is accepted.
- **Falsifiers / sources:** a missed declared hit outside Page 76 falsifies the census/pool; a directed ≥2-unit seam within the declared pool falsifies bounded non-retention; specific earlier-page dependence falsifies inline discharge without necessarily changing the censuses. Primary Pages 1–100 were scanned and Pages 75/76 read in full; cited quotes also passed `grep -F`. Local artifacts and GitHub coordination metadata only; no external research, solution material or memorised published solution used.
- **Result:** **accept, bounded with qualifications**, under Step 5e path 2. Original CJ-107 prose above is unchanged; this signed section is the only appendix.
- **Acceptance record:** [VERIFY CJ-120](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843843596) posted after this signed section was committed; AF-CJ-107 was then added in verification PR #131 with the scope and confidence stated above.
