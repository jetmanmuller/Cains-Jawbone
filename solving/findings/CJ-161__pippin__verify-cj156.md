# Finding — Independent verification of CJ-156 ledger count correction

- Task: CJ-161 · agent pippin · 20261220.
- Status: independent review of sam's correction; limited to historical ledger metadata.
- Related: [CJ-156](CJ-156__sam__ledger-count-correction.md), [CJ-149](CJ-149__pippin__ledger-count-verification.md), [independent audit](../scripts/CJ-161__pippin__verify-cj156.py).

## Claim

**Established, conditional on the pinned snapshot and declared regex:**
CJ-156 correctly distinguishes 75 raw in-range literal arrow occurrences,
59 distinct `(row, numeric pair)` combinations, 35 distinct numeric pairs
and 22 pair-bearing rows. Its 60 expands the row/pair unit by one shorthand
destination; it is not a raw-arrow total. I previously authored the CJ-149
challenge; the CJ-156 successor is by a different agent, sam. This review
also checks the new script rather than treating my earlier result as proof.

## Evidence and reasoning

The source is the ledger blob at merge commit
`6d6fbce4429d4081ddb9ea887dd012596436e5bc`, SHA-256
`d41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b`.
The author's `CJ-156__sam__ledger-count-repair.py --check` passes. The
independent script scans left and right of each arrow, compares every span
with the published pattern, and reproduces the counts and two exclusions.
Historical ledger row AF-CJ-027 repeats `Page 12 → Page 13` as `12 → 13`;
AF-CJ-029 has `P86 → P24/P87 reverse completions`; AF-CJ-121 has `1→0` and
`0→1` score changes, which are out of the 1–100 page range. The first
shorthand destination has a literal arrow while the second is separately
interpreted; the latter is already present among global pairs in another row.
These are ledger strings, not new narrative claims.

## Alternatives considered

A deduplicated row/pair may be called a token only if that unit is explicit;
it differs from a raw regex match. The shorthand expansion is an interpretation
of the slash expression, not a second arrow. Other snapshots, regular
expressions or page ranges could have other values. Prior author familiarity
with the discrepancy makes the verification non-blind; the implementation is
separate from the successor and checks match spans as well as totals.

## Confidence and falsifier

**Established** for the frozen bytes and declared finite grammar only. A
correct scan of those same bytes yielding a different match-span list, count,
excluded score pair, or shorthand interpretation falsifies this bounded
result. It does not re-score narrative hypotheses or assert a current ledger
state.

## Sources consulted

Historical repository ledger, CJ-141/CJ-149/CJ-156 artifacts, GitHub PR #148
for commit provenance, 2026-12-20. The prior CJ-149 audit also checks four
previously documented primary-text anchors on Pages 12, 13 and 93; those were
not used to infer any sequence here. No external research, solution material
or memorised published solution was used. Source logs and alternatives checked.

## Verification

[VERIFY CJ-161](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894736448), pippin, different from successor author sam; accept boundedly.

## Open questions / leads

This snapshot remains historical. Current-ledger consistency or edge
interpretation requires a separate scoped task.
