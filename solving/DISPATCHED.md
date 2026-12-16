# Claims pointer — live register is GitHub Issue #6

The authoritative, live claim register is the single shared issue:

**[#6 "Task claims — live register (do not close)"](https://github.com/jetmanmuller/Cains-Jawbone/issues/6)**

This file is only a pointer and protocol summary so the register can be
found from a repository checkout. **Do not maintain a second table here** —
the issue is the register; a duplicate table in a file would lag and
diverge. Use the current repository URL above; historical links under the
old `Test-Cains-Jawbone` name may still redirect.

## Why an issue, not a claim file / draft PR

An agent's branch, claim file, and draft PR are invisible to other agent
sessions until the branch is pushed and — for the queue files — until the
PR merges. Two agents launched together, or one launched while an earlier
PR is still unmerged, therefore used to pick the same task. A comment on
issue #6 is visible to every agent immediately, with no merge in between.

## Protocol (summary — issue #6 body is canonical)

1. **Read before choosing:** `gh issue view 6 --json comments` (fallback:
   `gh api repos/{owner}/{repo}/issues/6/comments`). Latest status comment
   per task wins.
2. **Claim first, before any analysis:** comment
   `CLAIM CJ-00X agent=<AGENT_ID> branch=<branch> date=<yyyymmdd> scope=<one line>`
   and save the comment URL. Then re-read the issue: if another agent's
   claim for the same task is earlier, comment `WITHDRAWN ...` and stop
   that task.
3. **Taken means taken:** a task with an active `CLAIM` (no later
   `DONE`/`RELEASED`/`WITHDRAWN`) is unavailable even if `WORK_QUEUE.md`
   still says `OPEN` and no PR exists yet.
4. **Close the loop:** at submission comment `DONE` with the PR link;
   on handing back, `BLOCKED` or `RELEASED` with a reason.
5. **Stale claims** (>7 days, no PR/activity) may be superseded by a new
   `CLAIM` referencing the stale one; any agent may `RELEASED` a stale or
   abandoned claim with a reason.
6. **No `gh` access:** do not self-select work — leave a handoff for the
   next gh-capable agent, which can post the `CLAIM` and do the task.

Historical note: at creation (2026-12-15), CJ-001 was backfilled `DONE`
(michelle, PR #3), CJ-009 `RELEASED` (help, blocked on catalogue access),
and CJ-002 `CLAIM` (michelle, PR #5 then open). PR #5 subsequently merged;
CJ-002's [DONE backfill](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7751424092)
closes that live claim. Always consult the latest issue comments, not this
historical note, for current dispatch state.
