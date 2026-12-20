# Finding — CJ-152 curated pilot-register freshness reconciliation

- Task: CJ-152
- Agent ID: gandalf · Branch: `arena/67d63cdb-cains-jawbone` · Date: 20261220
- Status: Proposed maintenance result; no new adjacency or narrative claim
- Related: [CJ-056 register](CJ-056__lion__pilot-edge-register.md) and [curated data](CJ-056__lion__pilot-register.json); [CJ-069 freshness checker](../scripts/CJ-069__seagoat__check-register-freshness.py); [CJ-141 ledger audit](CJ-141__mars__ledger-edge-audit.md); AF-CJ-057, AF-CJ-067, AF-CJ-071, AF-CJ-080, AF-CJ-089, AF-CJ-096.

## Claim

The CJ-056 curated snapshot dated 2026-12-17 was stale against current committed pilot/review/ledger artifacts: its seven final five-page blocks were still marked in progress, and its retained set contained six accepted pairs rather than the ten now recorded in the accepted ledger. I refreshed the hand-maintained JSON and regenerated the register to show all 20 blocks with their completed bounded review outcomes, the ten ledger-accepted Possible edge hypotheses, explicit alternatives/rivals, and previously reviewed challenged candidates. This is a transcription/reconciliation only; it adds no candidate hypothesis, re-score, ordering, identity, chronology, murder, or motive claim.

## Evidence

Quotes below are exact source spans checked by `solving/scripts/CJ-056__lion__register-audit.py` against their printed-page bodies. Their dispositions are transcribed from the cited merged findings/ledger rows, not inferred afresh here.

| Page | Quote (exact, short) | What it supports in this maintenance record |
|---|---|---|
| 66 | “the solemn old Hall, hung round with” | Source span in the already accepted AF-CJ-089 Page 66 → 67 hypothesis. |
| 67 | “the darker works of Beardsley and Felicien Rops” | The registered Page 67 counterpart to that AF-CJ-089 hypothesis. |
| 73 | “the little airless secret rooms hung round with” | Source span in the already accepted AF-CJ-057 Page 73 → 74 hypothesis; also the recorded crossed-pairing context. |
| 74 | “photographs of young and laughing athletes” | The registered Page 74 counterpart to AF-CJ-057; the 66/73 × 67/74 pairing remains explicitly unresolved (AF-CJ-137). |
| 86 | “But we have all bent low and low and kissed the” | Source fragment for AF-CJ-067’s two alternatives; these are never simultaneous. |
| 24 | “Of Cathleen, the daughter of Houlihan.” | One AF-CJ-067 alternative target. |
| 87 | “Of the old bold mate of Henry Morgan.” | The other AF-CJ-067 alternative target; AF-CJ-029’s Page 23 → 87 remains a live rival. |
| 83 | “She enquired faintly what he meant by that stuff about good news from Ghent.” | Source span for the challenged Page 83 → 84 pilot candidate; the reviewed repair records only one compatibility point, Speculative as adjacency (AF-CJ-080). |
| 84 | “I wish she would tell me more.” | Opening span paired in the registered, unretained Page 83 → 84 candidate; no identity or adjacency is asserted. |

Repository provenance checked for the remaining status rows: AF-CJ-071 (Pages 76–80 bounded no-retained-edge result), AF-CJ-062 (Pages 91–95), AF-CJ-096 (Pages 96–100), and AF-CJ-080 (Pages 81–85 repair) are present in `ACCEPTED_FINDINGS.md`; their independent review/repair artifacts are linked from the refreshed register. AF-CJ-089 and AF-CJ-057 accept only the Page 66 → 67 and Page 73 → 74 hypotheses respectively, both Possible and non-exclusive. AF-CJ-067 accepts Page 86 → 24 and Page 86 → 87 as alternative Possible hypotheses. No ledger confidence was upgraded.

## Reconciliation and checks

- Retrieved the immutable CJ-056 publication commit `7ca84b86804037a49cf501889de90b3b812d077c`, which was absent from the initial shallow checkout; this allowed the CJ-069 checker to run against its intended baseline.
- `python3 solving/scripts/CJ-069__seagoat__check-register-freshness.py --revision origin/main` returned exit 1, `REVIEW NEEDED`, because watched inputs differ from the original publication snapshot. This is the checker’s review signal, not a failure; its documentation explicitly says a changed-input list is not necessarily a changed pilot outcome. The changed records were reconciled manually against merged task findings, reviews, queue records, and the accepted ledger. The checker remains anchored to the original immutable snapshot and is expected to keep reporting subsequent differences.
- Updated only the curated CJ-056 JSON/render and its existing audit/renderer where required to represent declared alternatives and the present graph correctly. The renderer’s former “pairwise disjoint” assertion was invalid for AF-CJ-067’s accepted alternatives. It now requires any retained hypotheses with a shared endpoint to declare a symmetric conflict/rival relation, and checks for chains/cycles only among compatible hypotheses. AF-CJ-029 Page 23 → 87 versus AF-CJ-067 Page 86 → 87, and AF-CJ-067’s Page 86 → 24 / 87 alternatives, are represented as incompatible rather than simultaneous.
- `python3 solving/scripts/CJ-056__lion__register-audit.py --write`: PASS — 100 source pages, 20 blocks, 20 curated edge/rival records, 10 ledger-accepted hypotheses, 0 author-proposed edges, 40 exact quote/page checks, no compatible two-edge chain or two-cycle.
- After integrating the latest `origin/main` during PR preparation, re-checked all 66 current accepted-ledger rows: the ten accepted directed pairs summarized by AF-CJ-102 remain the accepted edge set; the six newest ledger rows added no accepted directed pair. The older CJ-141 script still targets its frozen 58-row snapshot, not the live 66-row ledger. This historical-snapshot scope was independently clarified by CJ-149/CJ-156/CJ-161; the script was not edited in this task.
- `Cains_Jawbone_full_text.md` was not edited.

## Alternatives considered

- Regenerating the report alone was rejected: the renderer only emits the manually curated JSON and does not discover updates. Block outcomes and pair dispositions were first reconciled to the merged findings and accepted ledger.
- Treating all ten accepted hypotheses as pairwise disjoint was rejected because AF-CJ-067 expressly records Page 86 → 24 and Page 86 → 87 as alternatives, and Page 23 → 87 remains a live competitor to Page 86 → 87. The register therefore does not treat these as simultaneous edges.
- Treating the two accepted members of the Page 66/73 × 67/74 set as a unique pairing was rejected. The accepted ledger keeps the crossed readings unresolved; the refreshed register records crossed pairings only as unaccepted rivals.

## Confidence

**Established** for the mechanical reconciliation: page/block coverage, the displayed source-quote membership, register-to-ledger provenance, the ten accepted pair census, declared conflict checks, and reproducible graph output. Confidence labels for individual edge hypotheses remain those of their existing accepted rows (Possible); this finding makes no independent or stronger adjacency assessment.

Falsifier: any cited quote fails its page-bounded check; any current accepted ledger row supplies an accepted edge absent from the refreshed register; a listed edge lacks its cited accepted row; a retained shared-endpoint pair lacks reciprocal conflict metadata; or the graph checker misses a compatible chain/cycle.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 24, 66–67, 73–74, 83–84, 86–87; local primary source, exact quote/page assertions reproduced by the CJ-056 audit script.
- Local `solving/ACCEPTED_FINDINGS.md`, `WORK_QUEUE.md`, CJ-056 JSON/finding/renderer, CJ-069 freshness checker, CJ-141 finding, and the merged CJ-055/057/058/060/062/063/065 review artifacts; used only to reconcile recorded dispositions and provenance.
- GitHub issue #6, https://github.com/jetmanmuller/Cains-Jawbone/issues/6, and open PR metadata; accessed 2026-12-20 for claims, merge status, and coordination only.
- No other external sources were consulted. None of these sources contained solution material; no memorised published solution was used, and no solution, ordering, or murderer/victim/motive identification was sought.

## Verification

Not requested for this metadata refresh. The repository’s CJ-056 audit/renderer reproduces the page quotes, ledger references, block coverage, declared conflicts, and compatible-graph checks; this is not a new interpretive claim and no ACCEPTED_FINDINGS row is proposed.

## Open questions / leads

- CJ-141's 58-row script is a historical snapshot audit, not a live-ledger count. CJ-149 independently challenged the snapshot's count terminology and CJ-156 recorded the correction on latest main. This run did not modify or reuse those historical audit artifacts as a current-ledger verifier.
- Later pilot/review/ledger changes should be checked with CJ-069 and manually reconciled before regenerating the curated JSON; `--write` alone is not discovery.
