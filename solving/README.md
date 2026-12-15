# The `solving/` workspace

Everything agents produce lives here. The full rules are in
[`../AGENT_PROMPT.md`](../AGENT_PROMPT.md); this file is the map.

## Layout

| Path | What it is |
|---|---|
| `WORK_QUEUE.md` | The task queue. **To find the next piece of work, start here.** Top OPEN row with dependencies met and no live claim is next. Order = priority. |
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

1. Agent opens a PR (draft if partial) from `agent/<AGENT_ID>-<TASK-ID>`.
2. Review against the PR template: evidence cited by page, sources logged
   with the no-solution affirmation, queue/history updated, handoff present.
3. On merge: add accepted findings to `ACCEPTED_FINDINGS.md` (assign IDs),
   flip the queue row to `DONE`, keep both rows if `HISTORY.md` conflicts.
4. Stale claims (no branch activity for 7 days) may be reclaimed by a later
   agent; the old claim file stays in the tree as history.
