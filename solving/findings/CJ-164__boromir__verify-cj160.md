# Finding — independent verification of CJ-160 weather-wordform census

- Task CJ-164 · Agent boromir · Branch `arena/009b064a-cains-jawbone` · Date 20261220
- Status: independently verified; bounded acceptance only.
- Related: [CJ-160 finding with signed verification](CJ-160__sam__weather-census.md), [dossier](CJ-160__sam__weather-words.json), [independent audit](../scripts/CJ-164__boromir__audit-cj160.py).

## Claim

**Established:** the 31 fixed wordforms and stated ASCII-letter boundary rule produce exactly 15 hits on 12 of the 100 printed pages under the pinned source, with all dossier offsets, token spellings, excerpt slices and 15 displayed quotes reproduced. This is an exact lexical census, not an inventory of weather events or a complete list of weather-related wording.

## Evidence

`Cains_Jawbone_full_text.md`, printed pages:

| Page | Verified exact quote | Why it matters |
|---|---|---|
| 3 | “a rain-proof coat” | Hyphen is a boundary; an object description, not proof of weather. |
| 10 | “Etam dawn mist” | A name-like context; not automatically meteorology. |
| 47 | “much needed rain” | Literal listed word appears; the same page has three hits. |
| 67 | “Land of Mist” | Case-insensitive matching captures uppercase `Mist`; context is name-like. |
| 73 | “thunder of the voice” | Figurative comparison, not proof of thunder. |

All 15 individual table excerpts and all 15 token and context slices were checked against their specific page by the [audit](../scripts/CJ-164__boromir__audit-cj160.py). The evidence includes 12 distinct pages: 2, 3, 4, 10, 15, 23, 40, 47, 67, 73, 87 and 91. Page 4 has two hits and Page 47 three; the rest one each.

## Reasoning

The verifier uses a separate line-by-line heading parser and scans each character position and each independently transcribed fixed form; it tests ASCII neighbors explicitly and uses Python's case-insensitive literal match for exact fidelity, including Python's Unicode case behavior. No author code is imported. The audit compares the complete derived records to the submitted JSON, verifies all 100 ordered unique headings, the SHA-256 and the claimed 31 forms, and checks every displayed excerpt in both its page and corresponding hit context. Result: 169 checks, 0 failures. The author `--check` separately reports 100 pages, 15 hits, 12 hit pages.

## Alternatives considered

Hyphenated compounds and uppercase words count because of the declared rule; a Unicode-aware alphabetic boundary or a different spelling list can yield a different result and is not a correction to this fixed census. Figurative, quoted, name-like, and descriptive hits are retained as strings, not events; absence of a fixed form does not imply absence of weather. No expansion of the fixed list or discourse classification was attempted.

## Confidence and falsifier

**Established** for this pinned-source finite lexical result and exact spans. Falsifier: an independently reproduced extra/missing hit or mismatch of exact token, page, offset, context, or displayed excerpt under the declared rule. No assertion of actual weather or narrative inference is made.

## Sources consulted

Only `Cains_Jawbone_full_text.md`, printed Pages 1–100, and repository artifacts. No external sources or solution material consulted; no memorised solution used. Source text unchanged.

## Verification

Different-agent review by boromir of sam's CJ-160; issue [VERIFY accept](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894775544). [Signed section](CJ-160__sam__weather-census.md#verification) records the check and its limits. Bounded acceptance in AF-CJ-164 is not an acceptance of semantic exhaustiveness.

## Open questions / leads

A semantic weather inventory would require a separate, explicitly claimed task. None is undertaken here.
