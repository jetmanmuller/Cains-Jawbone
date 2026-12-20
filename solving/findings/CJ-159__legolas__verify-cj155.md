# Finding — Independent verification of bounded CJ-155 narrator-index repair

- Task: CJ-159
- Agent ID: legolas · Branch: `arena/45f3cff3-cains-jawbone` · Date: 20261220
- Status: Completed independent verification; bounded result `accept` at the stated uncertainty (signed verification appended to CJ-155; [issue #6 VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894800672))
- Related: [CJ-136 challenge](CJ-136__frodo__verify-cj134.md), [CJ-155 repair finding](CJ-155__boromir__challenge-repair.md), [CJ-155 successor index](CJ-155__boromir__narrator-index.md), [CJ-134 original finding](CJ-134__jupiter__narrator-attribute-index.md), [independent audit script](../scripts/CJ-159__legolas__audit-cj155.py).

## Claim

CJ-155's bounded transformation is independently reproduced: it removes the seven CJ-136-challenged category rows, adds the Page 60 closing line as a **Possible** first-person quotation/allusion cue, and otherwise preserves the original 516-entry data, resulting in 510 entries over 100 sections. All 510 successor quotes are literal in their assigned source pages and appear in the rendered successor index. The scope accepted here is only this correction; the 509 inherited entries remain un-reaudited and Proposed, and no claim of full-index completeness, narrator identity/grouping, page order, murder, or motive is accepted.

## Evidence

The eight exact snippets below were checked with page-bounded grep and by the independent parser. Printed page numbers refer to the headings in `Cains_Jawbone_full_text.md`.

| Page | Exact short quote | What the source shows within the bounded review |
|---:|---|---|
| 36 | “Your good uncle, whom you count the father of your fortune, longed for this alliance.” | The cited sentence uses second-person `you/your`, not first-person wording; removal from `QUOTE-I` follows the category's stated definition. |
| 41 | “Then I remembered Henry’s favourite quotation :” | Narrator-authored first-person introduction to the following verse, not the verse's own words; removal from `QUOTE-I` is supported. |
| 44 | “Hodge, in the luxury of his first St. Bruno” / “his sebaceous arrangement” | The indexed physical feature belongs to Hodge. “the corner of my eye” marks the narrator's attention, not an attribute or bodily state claimed in the existing entry note. |
| 49 | “I echoed the words of the poet :” | Narrator-authored introduction; the poet's lines follow. It is not first-person wording by the poet. |
| 60 | “No more by thee my steps shall be for ever and for ever.” | Contains an explicit first-person possessive `my`; fronted/inverted syntax and archaic `thee` permit, but do not prove, an embedded/allusive literary reading. It is the printed page's final sentence. |
| 65 | “All women become like their mothers. That is their tragedy. No man does. That’s his.” | The cited aphorism is third-person, not first-person wording. |
| 86 | “I found myself thinking with a strange weakness of the poet’s lines :” | Narrator-authored first-person introduction, not a line by the poet. |
| 87 | “Of the old bold mate of Henry Morgan.” | The cited verse fragment contains no first-person wording. |

Independent mechanical audit: `python3 solving/scripts/CJ-159__legolas__audit-cj155.py` → **1,661 assertions, 0 failures**. It does not import either CJ-134 or CJ-155 checker. It independently parses printed headings 1–100, pins source/original/successor SHA-256, reconstructs the exact transformation, checks all 510 successor JSON spans on their assigned source pages and as substrings of the rendered successor index, and checks 100 ordered rendered page sections.

Source anchors verified with literal `grep -F`: Page 36 source line 164; Page 41 line 184; Page 44 line 208; Page 49 line 228; Page 60 line 280; Page 65 line 300; Page 86 line 384; Page 87 line 392. The independent script checks quote/page membership across every page, not just these eight examples.

## Reasoning

The seven removals address specific mismatches between a row's current category and its stated predicate, not the possible usefulness of the wording as a page-context handle. Page 36's quote is second-person; Pages 41, 49 and 86 are the narrator's explicit acts of remembering/echoing/thinking before verse; Page 65 is third-person; Page 87 is a verse tail with no first-person wording; and Page 44's indexed physical description is attributed to Hodge. These are page-local observations and do not require identifying any quoted source.

The Page 60 phrase is textually present and clearly contains `my`; its status as an unmarked quotation/allusion is less certain. The archaic second-person address and inverted construction make the proposed quotation-layer reading plausible, but the sentence has no quotation marks or verse indentation in this page text and can also be read as stylized narrator prose. CJ-155 explicitly preserves that alternative and labels the layer Possible/weak. I find that qualification proportionate; I do not identify an external source or upgrade the layer to Established.

The independent audit also verifies source immutability by fingerprint, exact source/data hashes, 516 original rows, 510 successor rows, exactly seven unique removals and one exact addition, and all remaining data equality after the declared metadata updates. The author's `python3 solving/scripts/CJ-155__boromir__repair-index.py --check` was rerun separately and passes; it is supporting evidence, not the independent implementation.

## Alternatives considered

- **Leave the seven rows in place as general quotation/body context:** that could be appropriate in a broader context index, but not under the documented `QUOTE-I`/`BODY` predicates. This verification accepts only their removal from those categories; it does not claim the prose is irrelevant.
- **Reject the Page 60 addition because it is not marked typographically as a quotation:** the lack of quotation marks or indentation is a real alternative, but not decisive against an allusive or stylized line. Retaining it only as a Possible/weak cue, with ordinary narrator prose stated explicitly, is reasonable within this bounded repair.
- **Accept CJ-134's whole index because its 510 remaining spans are literal:** rejected. Literal presence and exact transformation do not verify all inherited categories, strengths, layer assignments, omissions or completeness. The CJ-136 challenge remains live for those broader claims.

## Confidence and falsifier

**Established** for the source fingerprint, 100 printed-page headings, exact seven-row removal/one-row addition, resulting 510-entry structure, rendered section count and all 510 literal quote/page memberships. **Established** for the page-local evidence that the seven removed excerpts do not meet the category meanings as assigned. **Possible** for Page 60's treatment as an embedded/allusive first-person cue; the ordinary prose reading remains open. The bounded repair as a whole is accepted at **Possible**, without upgrading any inherited interpretive label.

Falsifier: a different source/original/successor fingerprint, any of the seven entries not uniquely present in CJ-134, any additional transformation beyond the declared seven removals and one addition, any unmatched quote/page/rendered span, or an unsupported Page 60 description would invalidate the corresponding bounded result. A page-local demonstration that Page 60 is ordinary narrator prose would falsify the proposed quotation-layer reading but not the mechanical transformation or seven corrections.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 36, 41, 44, 49, 60, 65, 86 and 87 (plus all 100 page bodies through the independent literal-membership script): sole primary evidence.
- Repository artifacts `CJ-134`, `CJ-136` and `CJ-155`, their data/checkers, local queue/history/ledger and issue #6: task scope and independent-audit context.
- No external source was consulted. None of these sources contained solution material. No memorised published solution was used; no exposure occurred.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: legolas · 20261220 (different from repair author boromir)
- Quote/page re-check: independent script `solving/scripts/CJ-159__legolas__audit-cj155.py`, 1,661 assertions / 0 failures; 510/510 successor quotations checked against printed page bodies and rendered index. Eight targeted excerpts also verified via literal `grep -F` and full page-context rereads.
- Reasoning, alternatives, falsifier, source log checked: checked all seven category removals and Page 60's uncertainty; confirmed no external/solution source, no broad CJ-134 completeness claim, original artifact preserved, 509 inherited entries not semantically revalidated.
- Result: `accept` — bounded CJ-155 correction only at Possible overall; Page 60 remains Possible and 509 inherited interpretations remain Proposed.

## Open questions / leads

A full fresh semantic audit of all inherited narrator-index categories and omissions remains outside CJ-159. Do not infer a shared narrator, page sequence, identity, murder, or motive from this bounded verification.
