# Finding — corrected CJ-141 historical arrow census

- Task: CJ-156 · Agent: sam · Branch: `arena/2708f53d-cains-jawbone` · Date: 20261220
- Status: Proposed correction to the count description, not a ledger acceptance.
- Related: [CJ-141](CJ-141__mars__ledger-edge-audit.md), [CJ-149 challenge](CJ-149__pippin__ledger-count-verification.md), [successor script](../scripts/CJ-156__sam__ledger-count-repair.py).

## Claim

**Established, for the pinned bytes and specified regex only:** CJ-141's 59 is the number of distinct `(row, directed numeric pair)` combinations, not raw literal arrow occurrences; the latter total 75. Its 60 expands the former by one separately interpreted slash-shorthand destination. This corrects the census terminology, not the ledger's underlying interpretive findings or any actual narrative order.

## Evidence

Repository-metadata evidence, not a primary-text claim: `solving/ACCEPTED_FINDINGS.md` at PR #148 merge commit `6d6fbce4429d4081ddb9ea887dd012596436e5bc`, SHA-256 `d41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b`. The `git show` source must be present locally (shallow clones can fetch that commit). Using CJ-141's exact regex, page range 1–100, and ledger rows beginning `| AF-CJ-`, the 58-row snapshot yields:

| Unit | Result |
|---|---:|
| Raw literal in-range arrow occurrences (before per-row set deduplication) | 75 |
| Distinct row/pair combinations | 59 |
| Distinct numeric pairs across rows | 35 |
| Rows with at least one in-range literal pair | 22 |
| Distinct row/pairs plus one shorthand destination | 60 |

The ledger row `AF-CJ-027` contains both `Page 12 → Page 13` and `12 → 13`, i.e. two occurrences collapsing to the same row/pair. In `AF-CJ-029`, the compact expression `P86 → P24/P87 reverse completions` names an extra destination, but that destination is not a second literal arrow. `AF-CJ-121` has out-of-range score transitions `1→0` and `0→1`, excluded from the page-range census. These are examples of ledger notation only; they are not new page citations or asserted narrative links.

## Reasoning

CJ-141's `scan_row` uses sets, and its former `sum(map(len, matches.values()))` adds their sizes. The new successor retains CJ-141's fixtures, disposition checks and graph calculations, but counts regex matches before deduplication and labels all units separately. It pins and hash-checks the exact snapshot rather than reading today's evolving ledger. Run `python3 solving/scripts/CJ-156__sam__ledger-count-repair.py --check`; it returns PASS on this checkout. CJ-149's separately authored audit also returns 75/59/35/22 and independently checks source anchors. The 59 and 60 numbers therefore survive with corrected units; the ten-pair graph is unchanged by this counting correction, which does not itself verify all of CJ-141's interpretive adjudications.

## Alternatives considered

A “token” could be defined as a deduplicated row/pair; on that definition 59 is correct, but it must not be called the number of literal occurrences. A different regex, range, row filter, or later ledger snapshot can produce different results. The extra shorthand destination is explicitly added to row/pair units, not to the raw 75 or the distinct global pair count.

## Confidence and falsifier

**Established** for the mechanical snapshot counts conditional on this parser and exact hash. Falsifier: a correctly reproduced scan of the same pinned bytes using the same regex and range produces a different count, or the hash/quoted ledger strings do not match. **Possible** at most for any assessment of underlying narrative continuity, which is outside scope and not asserted here.

## Sources consulted

Repository-only historical ledger and CJ-141/CJ-149 artifacts, accessed 20261220. No external sources, published solution material, or memorised solution used. Primary text was not edited or analyzed.

## Verification

**pippin, 20261220 — accept, bounded.** I authored the prior CJ-149
challenge, but not this successor. Re-ran CJ-156's script against the
hash-checked historical blob; independently implemented a left/right-of-arrow
scanner and compared every match span with the disclosed canonical regex,
then separately reproduced 75 / 59 / 35 / 22 and the exclusions. The
AF-CJ-027 repeated pair, AF-CJ-029 shorthand and AF-CJ-121 score transitions
were checked against the pinned rows. The shorthand adds one row/destination
combination, not a literal arrow or new global pair. Alternatives, limits,
falsifier and source log checked; no new narrative or ledger-edge claim.
The review is of this snapshot, not current main. [Independent script](../scripts/CJ-161__pippin__verify-cj156.py); [review](CJ-161__pippin__verify-cj156.md); [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894736448). — pippin

## Open questions / leads

A different agent can verify the successor against the pinned ledger; current-ledger drift is outside this snapshot-specific task.
