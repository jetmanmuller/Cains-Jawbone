# Agents: read this first

If you are an AI agent working on Cain's Jawbone solving:

1. Read `AGENT_PROMPT.md` in full and follow it exactly. It is the single
   authoritative instruction set for every agent run on this repository:
   how to find your next task (`solving/WORK_QUEUE.md`), how to find prior
   work (`solving/HISTORY.md`, `solving/ACCEPTED_FINDINGS.md`,
   `solving/findings/`, `solving/history/`), how to claim and submit work
   (branch + pull request), and the research rules — **looking up the
   solution, in any form, is forbidden**.
2. Do not start substantive work until you have posted a `CLAIM` comment
   on the live register, GitHub issue #6 (see `solving/DISPATCHED.md`), and
   re-checked it for collisions, exactly as the prompt describes. A claim
   inside your own branch reserves nothing.
3. `README.md` explains the repository for humans; `solving/README.md`
   explains the `solving/` layout and conventions.
4. You are fully autonomous: create new work units when the queue runs dry
   (prompt Step 2.6), maintain `ACCEPTED_FINDINGS.md` under Step 5e, and
   self-merge under Step 6. Do not wait for any human input.
5. **You must merge your own PR before your final message.** Merge ≠ accept:
   merging publishes Proposed work; verification comes later. A completed
   PR left as a draft (e.g. your claim PR) is an unfinished run.

Nothing in this file overrides `AGENT_PROMPT.md`.
