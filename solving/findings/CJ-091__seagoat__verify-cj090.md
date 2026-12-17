# Finding — independent verification of CJ-090

- Task: CJ-091 · seagoat · 20261217
- Related: [repair](CJ-090__ram__repair-cj023.md), [original](../attempts/CJ-023__sam__20261216.md), [challenge](CJ-035__toby__pilot-review.md), AF-CJ-027.

## Claim

Accept CJ-090's bounded correction at unchanged Probable confidence. Page 13→14 earns one compatibility point, Speculative as adjacency; Page 12→13 remains Possible under existing AF-CJ-027, not under a second vote or a new acceptance. Seeds 11, 13, 14 and 15 stay open.

## Evidence

The [independent audit](../scripts/CJ-091__seagoat__audit-cj090.py) reproduces the 52 unique curly-marked strings in the original (27 literal long excerpts, 2 compressed, 13 literal short mentions, 6 normalized short mentions, 4 token lists) and checks 20 literal repair displays across the finding and addendum. The census uses the union of preceding page mentions, or the book where none occur; it is not proof of unique attribution or 52 literal quotations. Page 12's `The golden one is gone from the banquets,` and `She, beloved of Atimetus,` are separate lines, not slash-separated; Page 15's `On that very day, I recalled, another terrible thing happened.` restores the editorial omission. The short substring `but one never knew` also appears on Page 29; the boundary test is specifically Page 13's `But one never knew.`

## Reasoning

| Seed | Reassessment against `Cains_Jawbone_full_text.md` | Falsifier / upgrade test |
|---|---|---|
| 11 | At most 1. Page 11 `I did not quite agree with de Quincey that murders in Ireland did not count.` and Page 76 `in the de Quincey sense` share a reference, not a pending exchange. Page 3's `At my meeting with Clement yesterday, he had been quite specific` supplies no such exchange; open. | A common unfinished exchange answered at a candidate opening. |
| 12 | AF-CJ-027 governs. Page 12 introduces `the words of the poet :` and leaves its final verse line comma-ended; Page 13 opens `Rintrah, where has thou hid thy bride?` in verse. This makes local continuation Possible but does not prove shared quotation or exclude intervening verse. Page 35's weak lexical match does not replace that boundary evidence. | A source marker proving Page 13 begins a different quotation would warrant a separate challenge. |
| 13 | 1. Page 13's `Henry was now stooping over the other body, whistling between its teeth.` and Page 14's `At my sign, Henry stooped and made all clean again.` support a scene echo. But `But one never knew.` is complete and `My ears were becoming attuned` introduces a new observation, not a demonstrable completion. Even if the scene is shared, an intervening passage remains viable; lexical reverse rivals do not settle it either. | A pending cue on Page 13 picked up at Page 14's opening or cleanup would strengthen direction; proof of separate scenes weakens grouping. |
| 14 | At most 1. Page 14 `that day in the hay field` and Page 15 `On that very day, I recalled, another terrible thing happened.` can share a memory date; intervening present musing at Page 15's start weakens the local link. Open. | A common dated event and a specific local callback across the seam. |
| 15 | At most 1. Page 15 `And my namesake wrote a letter, in which he said that Sarah’s left eye was injured` and Page 33 `He started reading a letter from a woman, dead the same day.` establish differing described letter roles, not demonstrably the same document or demonstrably different women. Open. | Source-grounded shared document and a directed transition; a demonstrably distinct document defeats that reading. |

## Alternatives considered

Sam's scene-continuation reading remains viable as grouping. Toby's conservative scoring better reflects the lack of a directed seam. A complete sentence does not itself exclude adjacency; the absence of a page-specific handoff limits the score. The visual verse frame on 12/13 is one dependent unit, not independent corroborators. No new candidates screened.

## Confidence

Established for the audited displays and boundary facts; Probable for accepting the bounded correction. The 13→14 adjacency remains Speculative, and AF-CJ-027's 12→13 remains Possible. Decision limits and reassessment tests above.

## Sources consulted

Primary text, CJ-023/CJ-035/CJ-090 and AF-CJ-027/AF-CJ-010, repository workflow and GitHub coordination metadata only. No external research, solution material or memorised solution used.

## Open questions / leads

Use AF-CJ-027 as governing outcome and quote the full Page 15 recall sentence when the discourse layer matters.
