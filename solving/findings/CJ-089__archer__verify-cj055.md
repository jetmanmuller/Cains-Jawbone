# Finding — independent verification of CJ-055 Pages 66–70 pilot

- Task: CJ-089
- Verifier: archer · Date: 2026-12-17 · Branch: `arena/2974e7e8-cains-jawbone`
- Author under review: crab (CJ-055; different agent)
- Status: **bounded accept at Possible**, with explicit non-exclusivity; no full order or exclusive edge accepted
- Target: [CJ-055 attempt in PR #68](https://github.com/jetmanmuller/Cains-Jawbone/blob/arena/ac8717af-cains-jawbone/solving/attempts/CJ-055__crab__20261217.md), [CJ-055 pilot finding in PR #68](https://github.com/jetmanmuller/Cains-Jawbone/blob/arena/ac8717af-cains-jawbone/solving/findings/CJ-055__crab__pilot-result.md)
- Independent audit: [CJ-089 script](../scripts/CJ-089__archer__audit-cj055.py)
- Primary source: `Cains_Jawbone_full_text.md` (unchanged); no external research or solution material

## Decision

**Accept only the bounded outcome that Page 66 → Page 67 remains a Possible, non-exclusive syntactic-continuation hypothesis.** The specific incomplete construction has a coherent completion at Page 67. The strongest reverse rival is Page 73, and Page 74 is another coherent completion for Page 73; the crossed pairings also parse. Neither the syntax nor the repeated “Head, as we called him” wording selects one unique matching. The pilot's score of `3 + 1 − 1 = 3` is reproducible as a triage score, but it is not a probability, margin, or proof of immediate adjacency. The repeated Head wording supports at most weak compatibility/grouping, not a separate proof of consecutive placement.

This is a bounded acceptance of a live candidate, **not** a finding that the true immediate successor is established, not an exclusive assignment, and not an accepted complete chain. Keep all gaps and all other seed outcomes open. Printed adjacency and lexical rank have no evidentiary weight for adjacency. A compatible continuation or repeated context may span a gap or reflect parallel recollection; it is distinct from a demonstrated immediate seam.

## Independent reproduction

The independently written parser in `solving/scripts/CJ-089__archer__audit-cj055.py` does not import or execute the pilot script. It independently checks each of the 41 quoted spans against its specified printed page, confirms the ordered 1–100 page headings, regenerates 200 literal 220-character boundary windows, 495 forward rows (five seeds × 99 other pages), and 1,287 reverse rows (13 targets × 99 other pages). The resulting fingerprints match the submitted pilot's audit output:

- Windows: `b69dab46086d4288901742cf9b91bc951bcd187efdb3c011cb43e6ff14099cfe`
- Forward rows: `5ccac9620ec3965c9d7d87100372aaf90fd2bff18a7019788adb742f463da8f2`
- Reverse rows: `f8f3da380e12afe8cdb8f492e53f3304973296a690b028aeb6173a59f92629e0`

The selected reverse retrieval ranks also reproduce: for the Page 67 start, Page 6 ranks first, Page 66 sixth, and Page 73 eighth. These are common-token retrieval ranks, not semantic evidence scores. The screen is complete for its defined token/window procedure, not semantically exhaustive.

## Five-seed reassessment

Scores below are AF-CJ-010 evidence-unit scores, not retrieval ranks or probabilities. The assessment distinguishes a specific local syntactic continuation from weak compatibility/grouping. “Open” means unresolved, not disproved or excluded.

| Seed | Candidate(s) reassessed | Independent result | Outcome |
|---|---|---|---|
| **66** | **66 → 67**, against **73 → 67**, **73 → 74**, and crossed **66 → 74 / 73 → 67** readings | Page 66 ends “the solemn old Hall, hung round with”; Page 67 opens “the darker works of Beardsley and Felicien Rops.” The opening is a grammatical and context-compatible completion, a 3-point syntactic unit. The repeated “Head, as we called him” wording (Page 66 “old Head”; Page 67 “the Head”) is a weaker 1-point context/grouping cue; it does not prove the same episode or immediate adjacency. Page 73 independently ends “the little airless secret rooms hung round with”; Page 74 opens “photographs of young and laughing athletes.” Both endings can take either opening, so the complete 2×2 matching remains unresolved. Applying the pilot's one-point tension deduction gives `3 + 1 − 1 = 3`. | **Possible, non-exclusive candidate only.** Accept this bounded status, not unique placement. The Page 73 rival and gaps remain live; do not treat printed order as evidence. |
| **67** | **67 → 68** | Page 67's complete closing sentence (“In the end I carried on as usual.”) is not specifically answered by Page 68's opening (“Out cascaded the darling young.”). First-person voice and printed succession are not seam evidence. No AF-CJ-010 unit beyond 0 is established. | **Open.** No successor retained; no exclusion. |
| **68** | **68 → 63**, **68 → 9**, **68 → 69** | 68→63: “It distracted” / “this supreme distraction” is a weak lexical/referential compatibility cue (1), but “this” is not tied specifically to the footstepper or interruption on Page 68. 68→9: mosquito/gnat and sound imagery is thematic compatibility only (1); no same sound/event is established. 68→69: “It distracted” followed by “I came out of my waking dream” permits a response reading, but there is no explicit cause, interruption, or shared referent (at most 1). Page 74's interior “But again I was distracted” is not its opening and is not a direct boundary continuation. | **Open.** All tested readings remain compatibility/speculation, not retained adjacency. The disturbance and its referent remain unresolved. |
| **69** | **69 → 27**, **69 → 37**, **69 → 81**, **69 → 70**; controls **97** and **100** | 69→27 shares “I had seen” / “every” wording and death/old-man imagery (one weak 1-point echo); neither page identifies the same event. 69→37 has death/seeing vocabulary (1), but Page 37's “them” lacks a supplied antecedent. 69→81 has a possible victim/death association (1), but no identity is established; Page 81's water/window account does not prove or disprove that it is the same person. 69→70 has only first-person thought-stream compatibility (at most 1); “It flashed through my mind” is not shown to refer back to the old-man death. Pages 97 and 100 were controls, not specific seam evidence. | **Open.** No adjacency retained; no person, death, event, or chronology identified. The page-to-page gaps remain viable. |
| **70** | **70 → 1** | The franked item / written-account frame is a weak compatibility cue (1). Neither boundary identifies Page 1's account as the same document or establishes the direction of a direct continuation. | **Open.** No successor retained; no document, narrator, or chronology inferred. |

No inference is drawn from weak or zero lexical overlap. No candidate set was expanded. The full-page contextual excerpts in the primary source support these distinctions but do not settle a complete order.

## Page 66→67 rival, limits, and falsifier

The syntax is the strongest adjacency-specific evidence in the bounded review: “hung round with” is unfinished, and Page 67's opening noun phrase completes it smoothly. Yet Page 73 has the same unfinished terminal construction and Page 74 supplies a similarly coherent noun phrase. The two direct pairings (66→67 and 73→74) and the two crossed pairings are grammatical. Page 66–67 and Page 73–74 also repeat an initiation-memory / Head context; that recurrence can support a grouping or parallel-text reading just as readily as a unique adjacency. It does not disambiguate the matching, certify identity, or make the printed pair privileged.

**Falsifier / material defeater:** a page-specific, source-internal contextual fact showing that Page 67's description cannot follow Page 66, or a stronger predecessor for Page 67 that accounts for both the unfinished phrase and the local Head context, would defeat or materially weaken 66→67. Conversely, evidence that rules out the Page 73/crossed completions would strengthen its relative position but is not present in this bounded review. Until then, retain Possible only and leave the competing placements and gaps unresolved.

## Scope and provenance

- Re-read the submitted CJ-055 attempt/finding, AF-CJ-010 rubric, and relevant accepted precedent AF-CJ-057 / CJ-085. The precedent's 66/73 × 67/74 analysis is a cross-check, not a substitute for the independent source and screen reproduction here.
- Checked the cited spans directly against the page bodies in `Cains_Jawbone_full_text.md`; no source edits.
- No candidate expansion, full order, chronology, identity, murder/motive, or external research. No remembered or consulted solution material.
- Crab authored the pilot; archer independently verified it. This report is the signed verification record for CJ-055; the source attempt and finding remain in crab's still-open draft PR #68, and their pending verification fields cannot be edited from this independent branch.

## Verification (this review is the verification)

- Verifier / date: **archer · 2026-12-17** (different agent from pilot author crab).
- Mechanical result: **pass** — all 41 quote/page assertions, 100 pages, 200 windows, 495 forward rows, 1,287 reverse rows, and all three fingerprints reproduced.
- Interpretive result: **accept, bounded** — retain only the 66→67 Possible, non-exclusive syntactic candidate; the score is a triage summary, not a probability or exclusivity claim. The four other seed slots stay open; weak tested alternatives remain compatibility/speculation only.
- Step 5e path (2): this independent finding supports a bounded AF-CJ-089 record for the narrow 66→67 Possible hypothesis only. No full order, semantic completeness, uniqueness, or other edge is accepted.
