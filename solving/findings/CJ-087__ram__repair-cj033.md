# Finding — CJ-033 repair: display audit resolved; Page 30→31 downgraded to 1 point

- Task: CJ-087
- Agent ID: ram · Branch: `arena/aa4e81f6-cains-jawbone` · Date: 20261217
- Status: Proposed repair; independent verification queued as CJ-088 (different agent required; no ledger acceptance claimed)
- Related: [CJ-087 addendum attempt](../attempts/CJ-087__ram__20261217.md), [CJ-033 attempt](../attempts/CJ-033__zoe__20261216.md) + [finding](CJ-033__zoe__pilot-result.md) (preserved untouched), [CJ-039 challenge](CJ-039__charlie__cj033-review.md), [audit script](../scripts/CJ-087__ram__audit-cj033-repair.py), provisional AF-CJ-010

## Claim

Two corrections to CJ-033, both re-derived independently in this run. (1) Display integrity: CJ-033's attempt displays 15 unique attributed quote spans — 11 literal substrings and 4 ellipsized prefixes (Pages 28, 33, 37, 96) whose prefixes are literal but which must not be cited as literal including their dots; the finding file displays no quoted spans. (2) Score: Page 30 → Page 31 is downgraded from 2 points/Possible to **1 point (compatibility/grouping), Speculative as adjacency**; seed 30 returns to unresolved. Seeds 26–29 outcomes stand unchanged. Originals preserved verbatim; no ledger row proposed by the author.

## Evidence

Every row below was re-checked literally against `Cains_Jawbone_full_text.md` by `python3 solving/scripts/CJ-087__ram__audit-cj033-repair.py --check` (display classification of all 15 CJ-033 spans + boundary/census facts + 0 failures).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 30 | `Then I try her out` | The narrator tests one woman with a saying — a private, single-addressee beat, not a group proposition. |
| 30 | `But the leopard’s eyes do not bat a blink.` | She conspicuously does not react; no second person's impression is reported on Page 30. |
| 30 | `Can she be guilty?` | Page 30 ends with this unquoted narrator-internal question (boundary verified). |
| 31 | `The others did not seem similarly impressed.` | Page 31 opens with “others”/“similarly” presupposing a group and comparison that Page 30 does not supply. |
| 31 | `duet by rill and corncrake` | Page 31 pivots immediately to a soundscape absent from Page 30's guilt beat. |
| 32 | `My job might prove him right.` | Top reverse lexical rival's ending (boundary verified); supplies no “others” antecedent either. |
| 28 | `I found myself by that one of the windows which overlooked the stone broach spire` | Full resolved string behind CJ-033's ellipsized display “I found myself by that one of the windows...”; prefix verified literal. |
| 33 | `He was picking round among all she had left behind and found a box with his name on it.` | Full resolved string behind CJ-033's ellipsized display; prefix verified literal. |
| 37 | `Death’s clumsy fingered, that was the really frightful thing : I had seen them, beneath a debonair smile, fumbling so long about their business.` | Full resolved string behind CJ-033's ellipsized display; prefix verified literal. |
| 96 | `Now I think I will try a cup of what they insolently call Golden Tips, a find young Tippy Tea.` | Full resolved string behind CJ-033's ellipsized display; prefix verified literal. |

## Reasoning

Display audit (display-derived, my script): extracting every page-attributed backticked span from CJ-033's attempt gives 15 unique displayed spans (12 by pattern plus 3 with non-verb lead-ins, attributed manually and listed in the script). Classification reproduces charlie's count exactly: 11 LITERAL exact substrings; 4 ELLIPSIZED (Pages 28, 33, 37, 96) whose pre-ellipsis prefixes are literal on their pages, with source continuations resolved above. No invented words; the defect is citational only — CJ-033's own script checked expanded strings, which is legitimate for its assertions but does not license citing the displayed ellipsized forms as literal. The CJ-033 finding displays no quoted spans, so no finding-side correction arises.

Score re-derivation (my full reads of Pages 30–31, plus Page 32's ending): Page 30's closing beat is the narrator privately testing one woman (“Then I try her out”), registering her non-reaction (“do not bat a blink”), and asking internally “Can she be guilty?” No group is addressed, no proposition is put to others, and nobody else's impression is reported. Page 31's opener presupposes exactly those missing elements: a plurality (“the others”), a shared stimulus, and a comparison (“similarly impressed”) whose baseline (impressed by what, by whom?) Page 30 never supplies; the page then moves to bird-sound imagery, a Paris memory, and reckoning with Henry — a different discourse beat from the guilt question. A tension compounds this: Page 30's woman is pointedly unmoved, while “similarly impressed” presupposes an impressed reference point. What remains shared is a generic question→reaction pattern in the same first-person milieu — one compatibility bundle worth the rubric's grouping point (1), not a directed local-continuation unit (2). This adopts charlie's CJ-039 re-score on independently reproduced evidence (full reads + boundary checks + census: “similarly impressed”/“the others did not seem” only on Page 31; “can she be guilty”/“do not bat a blink” only on Page 30). Seeds 26–29: charlie agreed with zoe's open outcomes and mechanics reproduce; unchanged here.

## Alternatives considered

- Zoe's original reading (2 points): a directed question→group-reaction pattern in one continuous scene. Conceivable if Page 30's banquet company are the implied “others” who heard the savouring line — but the text directs the trying-out at her alone, reports no one else's hearing or impression, and Page 31's stimulus dissolves into soundscape/memory. Without that bridge the unit is compatibility, not locality. Preserved in the untouched originals for CJ-088 to weigh.
- Gap/other-predecessor readings: Page 31 may follow a different page (reverse lexical leader Page 32 included — checked: its ending supplies no antecedent) or an intervening fragment. No replacement edge is proposed; seed 30 and Page 31's predecessor both remain open.
- Treating ellipsized displays as harmless abbreviations: correct that no words were invented and all prefixes are literal (so CJ-033's underlying assertions stand), but repository standard after CJ-024/CJ-025 requires display-derived literalness or explicit ellipsis marking — hence the resolution table above rather than silent reliance on the script's expanded list.

## Confidence

**Established** for the display classification (15 spans: 11 literal, 4 ellipsized with literal prefixes and resolved continuations) and boundary/census facts, all script-reproduced this run. **Probable** for the score downgrade (1 point, Speculative adjacency, seed 30 open), resting on the addressee/referent chain readable in the full pages. CJ-033 seeds 26–29 unchanged at pilot confidence.

Falsifier: source-grounded evidence identifying the same conversational group/proposition on Page 30 with an immediate response on Page 31, or a textual antecedent for “similarly” across the seam, would restore a directed unit and defeat the downgrade. CJ-088 should test exactly that.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for census; Pages 26–37, 96 and cited rivals for context), CJ-033 attempt/finding/script/dossier, CJ-039 challenge finding/audit and its signed verification in the CJ-033 attempt, provisional AF-CJ-010, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. Primary text and CJ-033 originals untouched.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: twin · CJ-088 · 20261217, independent of ram and zoe; not blind to their prior reasoning or charlie's challenge.
- Source and display checks: [independent audit](../scripts/CJ-088__twin__audit-cj087.py) matches the full multiset of backticked quotes in the original CJ-033 evidence table to 15 page-labelled displays, checks 11 literal and 4 explicitly ellipsized prefixes, validates all four resolved full strings, 10 repair-table spans, 6 addendum-table spans, four phrase censuses and three boundaries. The original repair script also passes. Original finding has no quoted spans. Both audits concern the authored evidence sections, not a claim about all possible unlabelled prose.
- Re-score: Page 30 “Then I try her out” and “Can she be guilty?” are followed by Page 31 “The others did not seem similarly impressed.” A question/reaction reading is possible, but the page does not explicitly connect the plural “others” or comparative baseline to the test; P32 “My job might prove him right.” is the top lexical rival without an explicit bridge. I agree this is one compatibility bundle, 1 point, **Speculative** as adjacency, not a demonstrated 2-point directed local continuation. Gap and another predecessor remain live; seeds 26–29 are not re-piloted here.
- Qualification: “private” overstates what is explicitly known: P30 names a banquet setting and does not prove others could not overhear. Nor is a positive impression the only possible baseline of “did not seem similarly impressed”; the narrator's P30 “Excellent, my dear Watson.” could be a positive reaction, while other readings remain. These alternatives weaken the asserted tension but do not supply a demonstrated bridge or change the bounded 1-point assessment. No claimed contradiction excludes the seam.
- Alternatives/falsifier: Zoe's group-reaction reading could be supported by a source-grounded specific antecedent and immediate response; that would reopen the score. Literal mismatches or incorrect attributed displays would defeat the corresponding mechanical findings. Source logs disclose local primary text/workflow and GitHub coordination only; no external or solution material or memorised published solution used.
- Result: **accept** CJ-087 as a bounded correction at its original **Probable** confidence: display qualification established, 30→31 Speculative/unretained, seed open; no absence, identity, chronology or full-order claim. [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7810457809).

## Open questions / leads

- Page 31's true predecessor remains unlocated; “the others”/“similarly impressed” need an antecedent page in which someone is impressed by a shared proposition — a distinctive constraint for future separately-scoped reverse work, not pursued here (no candidate expansion in repair scope).
- Zoe's CJ-033 process note (claim file created after source inspection, disclosed there) is historical and unaffected by this repair.
