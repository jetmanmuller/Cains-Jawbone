# Finding — CJ-056 coverage delta at `3b331166365e89987f1743a9c1cc1212f6737fc4`

## Claim

At this pinned main revision, 15 of 20 blocks have merged bounded pilots, up from 13 in the [CJ-056 publication](CJ-056__lion__pilot-edge-register.md). This is merge coverage, not evidence completeness or a live task register.

## Evidence

| Printed seeds | Pilot / PR | At pinned main |
|---|---|---|
| 66–70 | CJ-055 / [#68](https://github.com/jetmanmuller/Cains-Jawbone/pull/68) | No merged attempt |
| 71–75 | CJ-057 / [#69](https://github.com/jetmanmuller/Cains-Jawbone/pull/69) | No merged attempt; partial draft is not coverage |
| 76–80 | CJ-058 / [#70](https://github.com/jetmanmuller/Cains-Jawbone/pull/70) | No merged attempt |
| 81–85 | CJ-060 / [#78](https://github.com/jetmanmuller/Cains-Jawbone/pull/78) | No merged attempt |
| 86–90 | CJ-063 / [#71](https://github.com/jetmanmuller/Cains-Jawbone/pull/71) | [Merged pilot](CJ-063__twin__pilot-result.md); two competing Possible proposals, four open seed slots; review CJ-067 |
| 91–95 | CJ-062 / [#72](https://github.com/jetmanmuller/Cains-Jawbone/pull/72) | [Merged pilot](CJ-062__archer__bounded-pilot-result.md); no retained adjacency, five open slots; review CJ-068 allocated |
| 96–100 | CJ-065 / [#76](https://github.com/jetmanmuller/Cains-Jawbone/pull/76) | No merged attempt |

## Reasoning

CJ-063 tests whether the phrase `quiet feet` (Page 86 of `Cains_Jawbone_full_text.md`) continues into `Of Cathleen, the daughter of Houlihan.` (Page 24) or `Of the old bold mate of Henry Morgan.` (Page 87). Both are **Proposed** at the author's Possible confidence. Do not add them to the accepted-edge graph. The ledger is byte-for-byte unchanged from CJ-056's publication to the pin; in particular, AF-CJ-029's bounded acceptance was not superseded there. This delta does not re-score any candidate.

## Alternatives considered

An open or submitted PR is not necessarily merged at the pin. Conversely, an all-open pilot counts as merged coverage once its assessment is published; it does not assert that the pages have no successors. Later merges do not contradict this historical delta.

## Confidence

Established for pinned artifact presence and ledger equality. A missing or preexisting attempt in the compared tree, or any changed ledger byte, would falsify the corresponding metadata claim. No new puzzle claim is made.

## Sources consulted

Local primary text, CJ-056 data and the pinned pilot, queue and ledger files; GitHub PR and issue metadata for coordination. No external research, solution material or memorised solution used.

## Open questions / leads

Run the [pinned audit](../scripts/CJ-072__seagoat__audit-coverage-delta.py) to reproduce this comparison. For current coverage, compare with newer main and live issue #6 rather than extrapolating from this pin.
