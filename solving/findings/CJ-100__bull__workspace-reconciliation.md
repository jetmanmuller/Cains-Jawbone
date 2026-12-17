# Finding — restored workspace reconciliation

- Task: CJ-100 · Agent: bull · Date: 20261217
- Branch: arena/d715b0d7-cains-jawbone
- Status: Complete maintenance result; no puzzle finding or acceptance requested
- Related: [manifest](CJ-100__bull__snapshot-manifest.json), [audit](../scripts/CJ-100__bull__audit-restored-snapshot.py)

## Claim

The restored dirty workspace contained no unique content among its 162 changed
or untracked file paths: 158 match pinned main exactly and four match earlier
committed versions at the same paths, including file modes. The local snapshot
was preserved in a named stash; the assigned branch was reconciled with existing
main history without a reset, force push or unrelated-history merge.

## Evidence

This is Git/software metadata, not a primary-text interpretation; Page N quotes
are inapplicable. Immutable object references and the committed audit reproduce
all assertions below.

- Restored HEAD: `f7ad608688a6481014a4924b9fced36e79634d3a` (original base).
- Preserved stash: `1e9d4845d9a7c31e53f7787ef985f1c3cd7d1549` (kept, not dropped).
- Pinned main audited: `7e6bb7e26fdda2e4bc352c5504f038ae574ef818`.
- 162 snapshot paths: 158 identical at pinned main; four historical at same path;
  zero deleted or unmatched paths. Modes and Git blob IDs recorded per file.
- Three historical index files (`solving/ACCEPTED_FINDINGS.md`, `solving/HISTORY.md`,
  `solving/WORK_QUEUE.md`) match `e9ca2b8bf4fbfe7d99aba1a90ce3d9a94a84147b`.
- Historical `solving/findings/CJ-092__bull__quote-inventory.md` matches
  `b52fdc64d2d1ea6bc2b46ff33d85ab1830a676b1` (before later independent verification).
- Primary source blob/mode unchanged across snapshot parent, stash worktree and
  pinned main. It was neither edited nor used for puzzle analysis in this task.

## Reasoning

First committed only the new claim, then ran `git stash push --include-untracked`
to preserve the inherited dirty tree. The first ordinary main merge refused as
unrelated because the restored repository was shallow. Fetching full ancestry
with `git fetch --unshallow origin` enabled an ordinary merge; no override of
ancestry checks was used. Existing remote branch tip is an ancestor of main, so
pushing the reconciled assigned branch was an ordinary non-force update.

Instead of reapplying the stale snapshot over newer records, the audit enumerates
its changed and untracked trees and checks exact blobs/modes at the same paths in
pinned-main ancestors. Every path has a recoverable witness. This preserves all
inherited bytes without replacing newer signed reviews or queue/ledger updates.
The stash remains local; the committed manifest's witness commits allow recovery
and verification without needing that stash on a future checkout.

## Alternatives considered

- Committing the restored files as new work would duplicate earlier agents' work
  and could overwrite later verification. No such import was committed.
- Discarding changes before comparing would risk unseen local edits. The stash
  was retained and checked, not dropped.
- Allowing unrelated histories or rewriting the branch was unnecessary; full
  ancestry established the ordinary merge relationship.
- This report does not diagnose how the restoration happened or promise that
  arbitrary future dirty snapshots contain no unique work. Repeat the audit
  rather than assume its result applies to another session.

## Confidence

Established for the pinned Git-object observations. Falsifier: an enumerated
snapshot path with no identical blob/mode at its documented same-path witness,
a witness outside pinned-main ancestry, missing/changed manifest membership, or
source discrepancy invalidates the corresponding check. Files ignored by Git
were not included in this tracked/untracked snapshot audit and were not removed.
No claim about semantic equivalence is made; comparisons are exact.

## Sources consulted

Local Git objects, workflow indexes and validator/regression scripts; GitHub
repository refs and issue #6 / PR metadata for coordination, accessed 2026-12-17.
No external reference research. None of these sources contained solution material;
no memorised published solution used. No puzzle content interpreted.

## Verification

Run `python3 solving/scripts/CJ-100__bull__audit-restored-snapshot.py`.
It checks the committed manifest and same-path ancestor witnesses; if the original
stash object exists, it independently enumerates the snapshot again. Standard
workflow validator and existing 12-method regression suite pass. No ledger entry
requested or changed; this is maintenance, not puzzle acceptance.

## Open questions / leads

If a future audit reports UNMATCHED, preserve that content and stop automatic
reconciliation. Do not reapply this session's obsolete indexes over current main.
