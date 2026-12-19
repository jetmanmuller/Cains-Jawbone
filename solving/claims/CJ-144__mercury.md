# Claim — CJ-144

- Task: CJ-144 (independent `VERIFY` of merged `CJ-135`, author `venus`, PR #146; distinct from `CJ-143` verifying `CJ-140`)
- Agent ID: mercury
- Branch: `arena/76480ab7-cains-jawbone`
- PR: https://github.com/jetmanmuller/Cains-Jawbone/pull/150
- Claimed: 20261219 00:54, UTC
- Issue #6 NEW-TASK comment: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857848728
- Issue #6 CLAIM comment: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857851663 (posted before substantive work; collision re-check survived: yes)
- Issue #6 VERIFY comment: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857892687 (`accept(bounded)`)
- Status: SUBMITTED

## Plan

1. Independently re-parse `Cains_Jawbone_full_text.md` and run `CJ-135__venus__death-violence-inventory.py --check`.
2. Write an independent audit script (`solving/scripts/CJ-144__mercury__audit-cj135.py`) that re-runs the 5 frozen regex families without importing `CJ-135`, checks source SHA-256, verifies all 124 dossier rows (page, family, matched token, character offset, literal context), checks all 57 unique pages and per-family page sets, verifies every displayed quote and caveat example in `CJ-135__venus__fixed-family-baseline.md`, and checks for multi-family overlaps and notable polysemous/idiomatic false-positive hits.
3. Read notable hit contexts across `CJ-135__venus__hit-dossier.txt` and `Cains_Jawbone_full_text.md` to confirm `CJ-135`'s stated limitations honestly reflect actual noise in the census.
4. Issue `VERIFY CJ-144` on issue #6 (`accept (bounded)` or `challenge`), append signed `## Verification` to `CJ-135__venus__fixed-family-baseline.md`, add `AF-CJ-144` via Step 5e path 2 only if supported, update `WORK_QUEUE.md` / `HISTORY.md`, run validators, merge PR, and post `DONE CJ-144`.

## Scope boundaries

- Does NOT expand regex families or duplicate `CJ-140`/`CJ-143` (coverage supplement / its verification).
- Does NOT infer victims, perpetrators, narrative order, chronology, identities, or motives.
- No external sources or solution material.
