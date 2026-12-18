# Finding — ACCEPTED_FINDINGS conflict-marker repair

- Task: CJ-115
- Agent ID: kennedy · Branch: `arena/5f7d6890-cains-jawbone` · Date: 20261218
- Status: Proposed (maintenance/integrity observation; not an acceptance of puzzle evidence)
- Related: AF-CJ-109 (CJ-113 verification), AF-CJ-110 (CJ-112 verification), `solving/scripts/CJ-011__arena-merge-repair-20261215__validate-workflow.py`

## Claim

At starting commit `8ea9a11daa9990ad9a7bd0a36dc0af8909e82472`, `solving/ACCEPTED_FINDINGS.md` contained literal unresolved merge-marker lines around AF-CJ-109 and AF-CJ-110. Removing only those marker lines leaves each accepted row byte-for-byte unchanged, and the repository workflow validator then passes.

## Evidence

This is a repository-maintenance finding, not a claim about the novel; printed-page citations are not applicable. The observations below were checked against the committed starting file and the resulting worktree:

| Artifact / locator | Exact evidence | What it shows |
|---|---|---|
| `solving/ACCEPTED_FINDINGS.md`, starting HEAD lines 73–77 | `<<<<<<< HEAD`; `=======`; `>>>>>>> origin/main` | The ledger contained literal conflict-marker lines bracketing the two rows. |
| `solving/ACCEPTED_FINDINGS.md`, after repair | `| AF-CJ-109 |` and `| AF-CJ-110 |`, each exactly once | Both verified entries remain in the ledger. |
| Comparison of each ledger row with `git show HEAD:solving/ACCEPTED_FINDINGS.md` | `AF-CJ-109: exact preserved = True`; `AF-CJ-110: exact preserved = True` | Neither accepted row's contents were altered. |
| `solving/scripts/CJ-011__arena-merge-repair-20261215__validate-workflow.py` | `Workflow indexes OK: 108 unique queue tasks, 115 history rows; local links resolve.` | The workflow validator exits successfully after repair. |

## Reasoning

The marker lines are Git conflict syntax, not ledger content. The conflict body held two different, already-verified accepted rows, one for AF-CJ-109 and one for AF-CJ-110. Removing only the three marker lines preserves both rows exactly; an automated comparison against the starting commit confirmed this. The workflow validator, which rejects unresolved conflict markers, passes on the repaired tree.

No interpretation or status of AF-CJ-109 or AF-CJ-110 was changed. This maintenance action does not independently re-verify either finding and does not add or remove an accepted finding.

## Alternatives considered

- Choosing one side of the conflict would discard a distinct accepted ledger row, so both rows were retained.
- Rewriting either row for style or correcting its content would exceed the task; both are preserved exactly as committed.

## Confidence

Established — the marker presence, exact row preservation, marker absence after repair, and validator result are directly reproducible from repository files and commands.

Falsifier: a comparison showing either AF row differs from its starting-commit version, any conflict-marker line remaining in the ledger, or a nonzero workflow-validator result would falsify the repair claim.

## Sources consulted

No external sources consulted. No solution material was consulted or used; no memorized published solution was used. `Cains_Jawbone_full_text.md` was not edited or used for this maintenance finding.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: pending
- Quote/page re-check: not applicable; this is a repository integrity repair, not a textual puzzle claim.
- Reasoning, alternatives, falsifier, source log checked: pending
- Result: pending

## Open questions / leads

- No open issue in scope. The adjacent accepted rows retain their existing review provenance and confidence without modification.
- Out of scope: classifying all page openings for inline discharge of definite references (suggested in the CJ-113 issue #6 DONE note); CJ-114 is independently verifying the Page 46 screen.
