# Claim — CJ-056

- Task: CJ-056 — Index: consolidated bounded-pilot edge-and-coverage register (no new edges)
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Issue #6 CLAIM comment: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7809746396
  (posted 2026-12-17T14:48:48Z, before any analysis, after the NEW-TASK allocation below)
- NEW-TASK-RENUMBER comment: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7809743173
  (my first allocation, CJ-055, lost the collision to crab's earlier Pages 66–70 pilot row;
  scope is different, so the row was renumbered rather than withdrawn)
- PR: [#74](https://github.com/jetmanmuller/Cains-Jawbone/pull/74)
- Status: complete (index shipped; register refreshed after merging main)

## Scope as claimed

Index-only. Consolidate every merged bounded-pilot outcome on the live register —
retained, refused, challenged, grouping-only and rival candidates — plus a
coverage map of the twenty printed 5-page seed blocks, into one register that a
committed script reproduces and audits against `Cains_Jawbone_full_text.md`.
Explicitly out of scope: any new adjacency, any ordering or partial ordering,
chronology, narrator/character identity, murder or motive claim, and any external
research.

## Why this task (Step 2.6 justification)

At claim time every queued row was DONE or BLOCKED and the live register showed
CJ-052 (twin), CJ-053 (ram), CJ-054 (bull) and CJ-055 (crab) actively claimed, so
no OPEN row was eligible. The pilots' outcomes are scattered across fourteen
merged attempts, their findings, and the ledger rows; no single artifact states
which 5-page blocks have been piloted, which candidate edges survived, and which
retained edges compete with each other. That index is a prerequisite for any
future chain-consistency or synthesis task, and it is checkable mechanically.

## Acceptance route

Step 5e path 1 for mechanical observations only (coverage arithmetic, literal
quote/page membership, provenance, disjointness of the retained set), reproduced
by `solving/scripts/CJ-056__lion__register-audit.py`. No interpretive claim is
self-accepted; every adjacency label in the register is transcribed from an
existing path-2 ledger row.

## Snapshot

The register is an index with an explicit `as_of` stamp, not a live view. Final snapshot
2026-12-17T14:56:00Z, after merging `origin/main` at b87708a: 13 of 20 five-page seed
blocks have a merged pilot, 7 are in progress under live claims, none is unpiloted; five
ledger-accepted plus one author-proposed candidate edge, all Possible and pairwise
page-disjoint. Refreshing the register after each pilot merge is the maintenance path.

## Files

- `solving/findings/CJ-056__lion__pilot-register.json` (curated data)
- `solving/findings/CJ-056__lion__pilot-edge-register.md` (rendered finding)
- `solving/scripts/CJ-056__lion__register-audit.py` (audit + renderer)
- `solving/history/20261217__lion__CJ-056.md` (session log)
