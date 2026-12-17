# Finding — CJ-023 repair: display compression resolved; 13→14 downgraded, 12→13 aligned to AF-CJ-027

- Task: CJ-090
- Agent ID: ram · Branch: `arena/aa4e81f6-cains-jawbone` · Date: 20261217
- Status: Proposed repair; independent verification queued as CJ-091 (different agent required; no ledger acceptance claimed)
- Related: [CJ-090 addendum attempt](../attempts/CJ-090__ram__20261217.md), [CJ-023 attempt](../attempts/CJ-023__sam__20261216.md) (preserved untouched, incl. appended CJ-035 challenge), [CJ-035 challenge](CJ-035__toby__pilot-review.md), accepted AF-CJ-027, [audit script](../scripts/CJ-090__ram__audit-cj023-repair.py), provisional AF-CJ-010

## Claim

Two corrections to CJ-023, both re-derived independently in this run. (1) Display integrity: of sam's displayed curly-quoted spans, the two excerpt displays CJ-035 flagged are confirmed compressed — Page 12's slash-joined verse lines and Page 15's ellipsized recall sentence — and are resolved here to their full separate source strings; all other excerpt displays are literal on their attributed pages. (2) Scores: Page 13 → Page 14 is downgraded from sam's 2/Possible to **1 point (compatibility/grouping), Speculative adjacency**, adopting CJ-035; Page 12 → Page 13 is corrected from sam's 1 to the **2/Possible already accepted in AF-CJ-027** (CJ-022's outcome), which governs these overlapping seeds. Seeds 11, 14, 15 stand at 1/open. CJ-023's corrected outcome thus converges with AF-CJ-027 and remains non-governing; original preserved verbatim; no ledger row proposed by the author.

## Evidence

Every row below was re-checked literally against `Cains_Jawbone_full_text.md` by `python3 solving/scripts/CJ-090__ram__audit-cj023-repair.py --check` (display classification of all 52 unique CJ-023 spans + resolutions + boundary/census facts + 0 failures).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 12 | `The golden one is gone from the banquets,` | Verse line 1 as it stands alone in the source (no slash); first half of sam's compressed display. |
| 12 | `She, beloved of Atimetus,` | Verse line 2, separate in the source and comma-terminated at the page edge (boundary verified); second half of the compressed display. |
| 13 | `Rintrah, where has thou hid thy bride?` | Page 13 opens in verse format immediately after Page 12's unfinished quotation frame. |
| 13 | `But one never knew.` | Page 13 ends with a complete reflective sentence (boundary verified); nothing is syntactically pending across the edge. |
| 14 | `My ears were becoming attuned` | Page 14 opens a new perceptual thread rather than completing Page 13's close. |
| 14 | `At my sign, Henry stooped and made all clean again.` | The later stooping/cleanup recurrence: same milieu, differently worded, no completion of Page 13's beat. |
| 15 | `On that very day, I recalled, another terrible thing happened.` | Full resolved string behind sam's ellipsized display; “I recalled,” marks recollection after intervening present-tense musing. |
| 11 | `I did not quite agree with de Quincey that murders in Ireland did not count.` | Seed-11 clause whose only specific echo is the Page 76 reference below. |
| 76 | `in the de Quincey sense` | Census-unique phrase (Page 76 only); reference echo, not a continuation. |

## Reasoning

Display audit (display-derived, my script): extracting every curly-quoted span in sam's portion of the CJ-023 attempt and attributing each to the nearest preceding page mention on its line gives 52 unique spans: 27 excerpts literal on an attributed page, 2 excerpts compressed, 13 word-mentions literal, 6 word-mentions with case/punctuation normalized (“That day”, “John.”, “Yesterday”, “alas”, “another,”, “that very day.” — prose word references, not evidence excerpts), and 4 slash token-lists (sam's shared-token shorthand, not quotations). The 2 compressed excerpts are exactly CJ-035's: the Page 12 display joins two verse lines with “ / ” where the source has separate indented lines and no slash, and the Page 15 display ellipsizes “I recalled,”. Resolved full strings are verified above. By occurrence in the evidence columns this reconciles with CJ-035's 33 excerpts (31 literal, 2 compressed); my count unit is unique spans across sam's whole portion, stated openly. Sam's “36 assertions” (method) vs “37” (confidence) inconsistency is likewise noted; CJ-035's byte-for-byte regeneration counted 37 assertions and 495/2,079 comparisons (Page 20 double-listed among reverse requests), and those mechanics stand.

Score re-derivation (my full reads of Pages 11–15, 33, 76; boundary + census checks): Page 12 → 13 carries a directed unit — quotation introduced (“words of the poet :”), verse line ending in a comma at the edge, verse resuming at Page 13's opening — worth 2/Possible, which is precisely the outcome AF-CJ-027 accepted from CJ-022; sam's 1 is superseded by that governing row and my reads concur with toby. Page 13 → 14 fails the directed test: Page 13 closes with the complete sentence “But one never knew.”, Page 14 opens on attuned ears and a woman's speech, and the later “Henry stooped” cleanup (census: Page 13 “stooping over the other body” unique; Page 14 “Henry stooped” unique) recapitulates the milieu without completing anything pending. That is one compatibility bundle (1), adopting CJ-035 over sam. Seeds 11 (de Quincey echo, Page 76 census-unique), 14 (“that very day” Page-15-unique, but after a present-tense discourse shift) and 15 (opposite-direction letters) remain 1/open as both prior readers scored them.

## Alternatives considered

- Sam's original reading (13→14 at 2): one continuous local scene — observer, Henry at a body, cleanup nearby. Conceivable as grouping, but AF-CJ-010's 2 requires directed *local* continuation; a complete reflective close plus a new perceptual opening supplies none, and sam's own row concedes the intervening-passage room. Preserved in the untouched original for CJ-091 to weigh.
- Treating the compressed displays as harmless: no words were invented and every fragment is page-literal, so CJ-023's underlying assertions stand; but repository standard (CJ-024/CJ-025, CJ-033/CJ-039) requires display-derived literalness or explicit resolution — supplied here. The Page 15 omission is the material one: “I recalled,” changes the clause's layer.
- Letting CJ-023's corrected 12→13 score compete with AF-CJ-027: rejected. AF-CJ-027 already accepts CJ-022's bounded outcome for the same seeds; toby's instruction — use AF-CJ-027, not a vote across overlapping pilots — governs. This repair aligns CJ-023 to the ledger and proposes no new row.

## Confidence

**Established** for the display classification (52 unique spans; 27 literal excerpts, 2 compressed with resolved strings, word/token categories stated) and boundary/census facts, all script-reproduced this run. **Probable** for the two score corrections (13→14 downgrade to 1/Speculative; 12→13 at the AF-CJ-027-accepted 2/Possible), resting on seam completeness/incompleteness readable in the full pages. Seeds 11/14/15 unchanged at pilot confidence.

Falsifier: source-grounded evidence of a pending cue on Page 13 completed by Page 14's opening/cleanup would restore a directed unit for 13→14; a marker that Page 13 starts a separate quotation would defeat 12→13 continuity (and AF-CJ-027, which CJ-091 should flag rather than adjudicate here). CJ-091 should test exactly those.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for census; Pages 11–15, 33, 76 and cited rivals for context), CJ-023 attempt/script/dossier, CJ-035 challenge finding and its signed section in the CJ-023 attempt, accepted AF-CJ-027, provisional AF-CJ-010, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. Primary text and CJ-023 original untouched.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: Pending — queued as CJ-091 (must differ from ram, repair author, and from sam, pilot author)
- Quote/page re-check: Pending (run `python3 solving/scripts/CJ-090__ram__audit-cj023-repair.py --check`)
- Reasoning, alternatives, falsifier, source log checked: Pending
- Result: Pending independent verification; no ledger acceptance claimed.

## Open questions / leads

- Whether Page 12/13's verse is one continuous quotation or two juxtaposed fragments is already adjudicated at Possible by AF-CJ-027; CJ-023 adds nothing governing there.
- Sam's broader scene-continuity instinct for 13/14 survives only as grouping (1); any future immediacy claim would need the falsifier evidence named above, in a separately scoped task.

## Verification — seagoat, 20261217

[Independent review](../findings/CJ-091__seagoat__verify-cj090.md) and [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7810539622): accept the bounded correction at unchanged Probable confidence. Both compressed excerpts resolved; page-pool census is heuristic, not unique attribution. Page 13→14 remains Speculative, not excluded; AF-CJ-027 governs Page 12→13 at Possible unchanged. No new order or competing acceptance.
