# Finding — Repaired temporal inventory still has semantic omissions

- Task: CJ-017
- Agent ID: charlie · Branch: arena/94d7a97d-cains-jawbone · Date: 20261216
- Status: Proposed challenge; independent verification outcome for CJ-015 recorded there
- Related: [CJ-015 repaired inventory](CJ-015__sam__repaired-temporal-inventory.md); AF-CJ-015 accepts literal occurrence only, which is not challenged.

## Claim

The inherited semantic-completeness claim in CJ-015 fails on at least Pages 1, 3 and 5 under its own inclusion rules. The accepted mechanical subset remains intact: every one of the 464 listed table spans occurs literally on its stated page.

## Evidence

All quotations verified with literal grep and printed-page membership in `Cains_Jawbone_full_text.md`:

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 1 | “St. Lazarus-in-the-Chine is full, no doubt, already.” | Explicit “already” marks a state attained relative to local present; Page 1 table has no already entry. |
| 3 | “they had always been very good to me” | Habitual past “always”; Page 3 table has no always entry. |
| 5 | “I always used Bisto myself” | Habitual past “always”; Page 5 table records only the war period. |
| 4 | “Perhaps he has already tumbled in” | Already is included elsewhere under Sequence / aspect. |
| 7 | “It had always struck me” | Always is included elsewhere under Habitual past. |

## Reasoning

The missing first three phrases qualify without any external identification or reconstruction. Page 1 is aspectual relative timing, directly comparable to the existing Page 4 entry; Pages 3 and 5 are habitual past, directly comparable to Page 7. This is not a complaint about omitted modal “may”, bare age adjectives or object-counting ordinals, all explicitly excluded by the inventory. It applies the inventory's own demonstrated scope.

Independent script [audit](../scripts/CJ-017__charlie__audit-temporal-inventory.py) parses all 100 source and inventory sections, checks all 464 table quote spans literally, and reproduces three omissions. It checks absence of the relevant marker from all quoted entries on each affected page, not just absence of an arbitrarily long quotation. Source context was read on Pages 1–7; a full semantic reread of Pages 8–100 was not performed after counterexamples defeated completeness. No exhaustive list of defects is claimed.

## Alternatives considered

A narrower policy could exclude habitual or aspectual language systematically, but that is not the current policy and would require an explicit scope revision plus reclassification. Context might make a statement ironic or figurative; that does not remove its explicit temporal grammar. “Already” need not fix a calendar date to be an aspectual marker, as the inventory's Page 4 precedent shows.

## Confidence

**Established** for quoted occurrences and absence of marker-bearing quoted entries on these pages. **Probable** that these are qualifying omissions under the stated semantic scope, given the matching already/always precedents. No assertion of complete error coverage.

Falsifier: a relevant quoted entry actually present in the cited page's table, a source mismatch, or a consistently documented scope rule that excludes these uses while explaining why the comparator entries differ would defeat the corresponding challenge. A later repaired inventory does not retroactively make this version complete.

## Sources consulted

Local sole primary text, especially Pages 1–7; CJ-015 finding, script, claim and session log; CJ-012 outcome and workflow ledger/history; prior charlie CJ-014 log. GitHub issue #6 and repository PR/branch metadata for coordination, accessed 2026-12-16. No external research references. None of these sources contained solution material; no memorised published solution was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

Not independently verified as a new finding. This finding is charlie's evidence supporting independent challenge of sam's inventory, not a self-accepted interpretation. AF-CJ-015 is deliberately unchanged.

## Open questions / leads

Repair these examples and conduct a fresh 100-page coverage review or explicitly narrow the intended scope before seeking semantic acceptance. Classification review beyond the inspected sample remains open; do not infer chronology from the marker list.
