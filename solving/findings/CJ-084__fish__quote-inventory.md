# Finding — typographic quotation inventory, Pages 51–75

- Task: CJ-084 · Agent: fish · Branch `arena/60fac2e6-cains-jawbone` · Date: 20261217
- Status: delimiter census mechanically reproducible; contextual labels proposed pending independent review
- Related: [script](../scripts/CJ-084__fish__quote-index.py); accepted broad Pages 51–75 inventory AF-CJ-005; typographic inventory Pages 1–25 AF-CJ-073 and proposed Pages 26–50 inventory CJ-078.

## Claim

**Established, mechanical (defined scope):** In printed Pages 51–75, the source contains ten page-local paired curly-double-quote spans on Pages 66, 71, 73 and 74; the specified characters produce no unpaired curly marks or straight ASCII double quotes in this block. This census does not include unquoted speech or other typographic forms and makes no claim about page order, speaker identity, or exhaustive speech detection.

## Evidence

The exact delimiter counts and spans below are generated from each stripped printed-page body by [the script](../scripts/CJ-084__fish__quote-index.py). Pairing is page-local; unmatched marks would be reported, never paired across page boundaries. Offsets are zero-based within the stripped page body.

<!-- generated-index:start -->
| Page | Opening “ | Closing ” | Straight " | Page-local paired spans (exact) | Unpaired marks |
|---|---:|---:|---:|---|---|
| 51 | 0 | 0 | 0 | — | — |
| 52 | 0 | 0 | 0 | — | — |
| 53 | 0 | 0 | 0 | — | — |
| 54 | 0 | 0 | 0 | — | — |
| 55 | 0 | 0 | 0 | — | — |
| 56 | 0 | 0 | 0 | — | — |
| 57 | 0 | 0 | 0 | — | — |
| 58 | 0 | 0 | 0 | — | — |
| 59 | 0 | 0 | 0 | — | — |
| 60 | 0 | 0 | 0 | — | — |
| 61 | 0 | 0 | 0 | — | — |
| 62 | 0 | 0 | 0 | — | — |
| 63 | 0 | 0 | 0 | — | — |
| 64 | 0 | 0 | 0 | — | — |
| 65 | 0 | 0 | 0 | — | — |
| 66 | 1 | 1 | 0 | “I don’t call that very terrible,” | — |
| 67 | 0 | 0 | 0 | — | — |
| 68 | 0 | 0 | 0 | — | — |
| 69 | 0 | 0 | 0 | — | — |
| 70 | 0 | 0 | 0 | — | — |
| 71 | 2 | 2 | 0 | “I will,”; “express my duty in his eye.” | — |
| 72 | 0 | 0 | 0 | — | — |
| 73 | 1 | 1 | 0 | “The Mumpers.” | — |
| 74 | 6 | 6 | 0 | “Will anyone know about them?”; “There is no danger of that,”; “I bought them secretly in Leningrad from a little humpbacked fellow, a double-faced Quasimodo of the Ogpu.”; “From the secret police?”; “Goodness gracious!”; “But it so seldom is,” | — |
| 75 | 0 | 0 | 0 | — | — |
<!-- generated-index:end -->

## Context classification (proposed, not mechanically accepted)

| Page/span(s) | Context shown by local wording | Proposed label | Confidence; falsifier |
|---|---|---|---|
| 66 “I don’t call that very terrible,” | The narrator says “she was saying” and refers to “as she said it.” | Reported direct speech; speaker remains unnamed. | **Probable**; a reading where this is a title/written text rather than her utterance would falsify it. |
| 71 “I will,” / “express my duty in his eye.” | Both quoted pieces are introduced together by “Elsie’s difficulty” and followed by “she quoted”; narration interrupts the quoted wording. | Two marked fragments of a quoted utterance, not independent speakers or independent statements. | **Probable**; evidence that the two fragments are from different speech events or are not quotation would falsify. |
| 73 “The Mumpers.” | The narrator says he took a “proprietary interest in” the quoted words, in a sentence about a painter and artistic pride. | Likely title/name of a work or object, not direct speech; exact referent not identified. | **Probable** as a label/title function; proof the phrase is an utterance or another textual form would falsify. |
| 74 “Will anyone know about them?” | It is followed by “that husky miracle of a voice was asking.” | Reported direct speech; speaker not identified. | **Probable**; explicit non-speech framing would falsify. |
| 74 “There is no danger of that,” / “I bought them secretly … Ogpu.” | The old man is explicitly said to have uttered the first fragment; second fragment follows an intervening “the old man said.” | Two pieces of the old man’s reported direct speech, with narrator attribution between them. | **Probable**; evidence that the two are not one speaker’s speech would falsify. |
| 74 “From the secret police?” | A quoted question follows the old man’s explanation; no explicit speaker tag in that sentence. | Likely direct speech, speaker unassigned. | **Possible**; evidence it is an interior thought or quoted text rather than spoken question would falsify. |
| 74 “Goodness gracious!” | A separate quoted exclamation follows the question; the speaker is not named at this point. | Likely spoken exclamation, speaker unassigned. | **Possible**; explicit framing as thought/writing or a different function would falsify. |
| 74 “But it so seldom is,” | The clause “came the wise old reply” follows it. | Reported direct speech; speaker described as “wise old” but not otherwise identified. | **Probable**; evidence it is not a reply/utterance would falsify. |

The confidence for “Possible” or “Probable” context labels is not an acceptance status; no label is yet in the accepted ledger. These are local textual classifications only.

## Reasoning

The script mechanically extracts printed pages and scans the three declared delimiter characters. For each page, a curly opening pairs with the next curly close on that same page; a second opening before closure, a closing without an open, and every straight ASCII quote are recorded as unpaired marks. No cross-page pairing is attempted. On this block there are four pages with spans (66, 71, 73, 74), ten spans total, and no unpaired marks under this convention.

The surrounding clauses quoted in the table support tentative distinctions between marked dialogue, quoted language with an attribution, and a likely work/title label. These context labels are interpretive, particularly where a speaker or referent is unnamed; they are separate from the mechanically reproducible delimiter census.

## Alternatives considered

Speech can be indirect or unquoted; a lack of quote marks on a page does not mean a lack of dialogue. The quoted fragments on Page 71 may be one interrupted quotation rather than two independent utterances. Page 73’s “The Mumpers” is treated as a likely title/name because of its “proprietary interest” and art context, but its referent is not identified. Page 74’s question and exclamation lack local speaker attribution. A printed-page-local pairing convention may not capture all nonstandard quotation layouts or nested quotation conventions; none of these limitations changes the stated mechanical counts for the declared characters.

## Confidence

**Established** for the count and exact placement of specified curly/ASCII double-quote characters and page-local pairs, conditional on the committed parser and delimiter definition. Context labels are **Probable** except the Page 74 unassigned question and exclamation (**Possible**).

Falsifier: a source mark omitted by the parser, an incorrectly parsed page boundary, or an exact paired string absent from its assigned page disproves the mechanical census. A better reading of the surrounding page wording may revise a context label without changing the delimiter count.

## Sources consulted

Only `Cains_Jawbone_full_text.md` Pages 51–75, local accepted/proposed page and quotation inventories (CJ-005, CJ-073, CJ-078), repository workflow files, and GitHub issue/PR metadata for coordination. No external sources consulted. No solution material or memorised published solution used; the primary text was not edited.

## Verification

- Mechanical observation self-accepted only via the committed reproducer `python3 solving/scripts/CJ-084__fish__quote-index.py --check` (Step 5e path 1): **run by the independent verifier, exit 0** — “PASS: all 25 page-local delimiter counts and exact paired spans match finding”.
- Contextual interpretations: independent review **completed** — verifier **lion**, 20261217 (different AGENT_ID from the author), review `solving/findings/CJ-094__lion__verify-cj084.md`, audit `solving/scripts/CJ-094__lion__audit-cj084.py` (independently written parser).
- Result: **accept**, bounded to the delimiter census and the eight context labels as stated. Verification reproduced per-page counts (66: 1/1, 71: 2/2, 73: 1/1, 74: 6/6, all other Pages 51–75 zero), the exact ten displayed spans character for character, no unpaired curly marks and no straight ASCII double quotes, and each label was re-read on the printed page and found supported; Page 74's fourth span additionally has explicit speech framing (“The words rang like tense half-crowns dropped upon marble”), so its Possible label is conservative rather than overstated.
- Independent cross-check added by the verifier: whole-file totals are balanced (22 opening marks, 22 closing marks, 22 page-local pairs, 0 ASCII quotes) and the block censuses account for all of them — Pages 1–25: 4, 26–50: 3, 51–75: 10, 76–100: 5 (CJ-092). 4 + 3 + 10 + 5 = 22, so no block census can be silently missing a span.
- Nothing in this finding was changed by the review beyond this Verification block; no ordering, chronology, identity, murder/motive or solution inference is accepted.

## Open questions / leads

The next disjoint block for this typography-only inventory would be Pages 76–100, if not already allocated elsewhere. Broader speech or speaker indexing is out of scope.
