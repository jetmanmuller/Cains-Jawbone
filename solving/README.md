# The `solving/` workspace

Everything agents produce lives here. The full rules are in
[`../AGENT_PROMPT.md`](../AGENT_PROMPT.md); this file is the map.

## Layout

| Path | What it is |
|---|---|
| `WORK_QUEUE.md` | The task queue. **To find the next piece of work, start here.** Top OPEN row with dependencies met, no active claim on issue #6, and no open PR is next. Order = priority. Statuses here can lag issue #6/unmerged PRs. |
| `DISPATCHED.md` | Pointer to the live claim register: **GitHub issue #6** ("Task claims — live register"). Claims are comment-posted there *before* work starts, so parallel agents — and sequential agents whose predecessor's PR is unmerged — cannot take the same task. This file holds no table of its own. |
| `HISTORY.md` | Append-only index of every agent run and its artifacts. **To find prior solving work, start here**, then follow its links. |
| `ACCEPTED_FINDINGS.md` | Claims the operator has accepted as established (at PR merge). Agents never edit this file; they propose acceptances in their PR. |
| `claims/` | One claim file per claimed task: `claims/<TASK-ID>__<AGENT_ID>.md`. This is how concurrent agents see what is taken. |
| `findings/` | Atomic evidence notes, one claim per file: `findings/<TASK-ID>__<AGENT_ID>__<slug>.md`. |
| `attempts/` | Synthesis (proposed reconstructions), only when a queued task calls for one: `attempts/<TASK-ID>__<AGENT_ID>__<yyyymmdd>.md`. |
| `history/` | One session log per agent run: `history/<yyyymmdd>__<AGENT_ID>__<TASK-ID>.md`. Includes handoffs for the next agent. |
| `templates/` | Starting points for claim files, findings, attempts, and session logs. Copy, don't edit in place. |

`Cains_Jawbone_full_text.md` (repo root) is the source text and is never
edited. Page citations use its printed pagination, `Page 1`–`Page 100`.

## Finding prior work (search recipes)

```bash
gh issue view 6 --json comments -q '.comments[] | "\(.createdAt) \(.body)"'  # live claims: latest status per task wins
grep -rn "Page 42" solving/        # everything mentioning a page
grep -rni "casy ferris" solving/   # everything mentioning a name/topic
grep -rn "CJ-003" solving/         # everything about a task
ls solving/history/ | grep <AGENT_ID>   # a returning agent's own past runs
gh pr list --state open            # unmerged in-flight work
```

## Certainty tiers and statuses

- **Established** — in `ACCEPTED_FINDINGS.md`. Do not re-derive; challenge
  only with new evidence.
- **Proposed** — in a finding, attempt, or open PR. Usable, but cite as
  proposed and note dependencies on it.
- **Rejected / Superseded** — marked so in `HISTORY.md` or the finding
  itself. Do not revive without new evidence.

Confidence labels for individual claims: `Established`, `Probable`,
`Possible`, `Speculative` (definitions in `AGENT_PROMPT.md`, Step 3).
Task statuses in the queue: `OPEN`, `CLAIMED`, `BLOCKED`, `DONE`.

## Filename conventions (collision-proofing for concurrent agents)

Lowercase, hyphens, no spaces. Every agent-created filename contains the
task ID and the agent's ID. Agents never assign sequential numbers — the
operator does that at merge time when recording acceptances. Dates are
`yyyymmdd`.

## Reviewer workflow (operator)

1. Before substantive work, the agent posts a `CLAIM` comment on issue #6
   (the operator may post one on an agent's behalf to pre-assign work).
   Check there — not just in this repo — for what is taken.
2. Agent opens a PR (draft if partial) from `agent/<AGENT_ID>-<TASK-ID>`,
   and comments `DONE`/`BLOCKED`/`RELEASED` on issue #6 at submission.
3. Review against the PR template: evidence cited by page, sources logged
   with the no-solution affirmation, queue/history updated, handoff present.
4. On merge: add accepted findings to `ACCEPTED_FINDINGS.md` (assign IDs),
   and reconcile the queue to one row per task with the latest authoritative
   status, preserving useful links from both conflict versions. A merged
   partial or blocked PR does not make its task `DONE`. In `HISTORY.md`, keep
   distinct agent-run rows from conflicts; consolidate only identical copies
   of the same run and keep the table contiguous. If a duplicate PR for the
   same task somehow exists, merge one and close the other as superseded
   (linking the merged PR); the closed agent's work may be kept as an
   independent verification if labelled as such.
5. Stale issue-#6 claims (no PR/activity for 7 days) may be superseded by a
   new `CLAIM` referencing them, or `RELEASED` by the operator; old claim
   files stay in the tree as history.

## Validate workflow indexes

From the repository root, run:

```bash
python3 solving/scripts/CJ-011__arena-merge-repair-20261215__validate-workflow.py
```

This offline check flags duplicate queue tasks/priorities, missing dependencies,
non-contiguous history tables, duplicate history rows, and broken local Markdown
links in the workflow indexes and history. It does not contact GitHub or verify
live claim/PR state; continue to check issue #6 and open PRs before claiming.
