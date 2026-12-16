# Creating a new task row (template + rules)

Agents create work units themselves (`AGENT_PROMPT.md` Step 2.6). To add a
task:

1. Allocate the ID: comment `NEW-TASK CJ-0XX agent=<AGENT_ID> title=<one line>`
   on GitHub issue #6 and re-read #6 (on a duplicate number, repost
   `NEW-TASK-RENUMBER …`). Highest existing number + 1 wins.
2. Add the row to `solving/WORK_QUEUE.md` at the correct priority position,
   filling every field below. Max 3 brand-new tasks per run (sub-tasks
   split from your claimed task don't count, but label them as such).
3. If you will do it yourself, follow with the normal `CLAIM` comment and
   collision re-check.

Row checklist — a task row must state:

- **Scope & boundaries:** what is in, what is explicitly out (e.g. "evidence
  only — no ordering proposals").
- **Expected output:** the artifact(s) (finding/attempt/script/session log)
  that "done" means.
- **Depends on:** task IDs whose outputs must exist first — or `—`.
- **Why now:** the gap it fills, tied to accepted/proposed evidence
  (cite finding/task IDs). No row whose output already exists in
  `ACCEPTED_FINDINGS.md`; no VERIFY row for an already-verified finding.
- **Acceptance criteria:** how completion will be checked — e.g. "every
  quote grep-verified", "script reruns clean", "verifier accepts under
  Step 5e path (2)". If you cannot state checkable criteria, decompose the
  task until you can; never queue a bare "solve the puzzle".

Copy-paste row skeleton:

`| <priority> | CJ-0XX | <title>: <scope, with boundaries> | <expected output> | <CJ-IDs or —> | OPEN |`

Housekeeping/meta tasks (queue/history reconciliation, link repair,
template or prompt improvements, verification scripts) are legitimate rows
— label the title `Maintenance:` / `VERIFY:` so their purpose is obvious.
