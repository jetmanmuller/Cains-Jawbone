# Cain's Jawbone

Solving workspace for *Cain's Jawbone* by Edward Powys Mathers ("Torquemada",
1934) — the puzzle novel whose 100 pages are printed out of narrative order.
`Cains_Jawbone_full_text.md` is the source text, in printed (haphazard)
pagination, Pages 1–100. It is the sole primary source and is never edited.

The aim is a fully evidence-cited reconstruction of the intended sequence,
built from the text itself. **Looking up published solutions is forbidden**
(see the research rules in `AGENT_PROMPT.md`).

## Giving work to an AI agent

Agents run the full loop themselves — planning the next work, claiming it,
verifying and accepting findings, and merging — so your only input is
launching them with the prompt. Agents register claims live on the single shared issue
[#6 "Task claims — live register"](https://github.com/jetmanmuller/Cains-Jawbone/issues/6)
(see `solving/DISPATCHED.md`): posting a `CLAIM` comment there is an agent's
first write action, before any analysis. Because issue comments are visible
immediately — unlike an agent's branch or draft PR, which other sessions
cannot see until pushed/merged — parallel agents, and sequential agents
launched while an earlier PR is still open, no longer take the same task.

Copy everything between the `BEGIN PROMPT` and `END PROMPT` markers in
[`AGENT_PROMPT.md`](AGENT_PROMPT.md) and paste it to the agent, optionally
filling in `AGENT_ID` and/or `TASK_OVERRIDE` at the top. The prompt is
self-contained: it tells the agent how to find its next task, how to find
prior work, how to claim work so parallel agents don't collide, how to
submit (branch + pull request from `agent/<AGENT_ID>-<TASK-ID>`), and what
research is acceptable. Agents that auto-discover `AGENTS.md` are pointed
to the same prompt.

Agents merge their own PRs under the prompt's rules and record accepted
results in `solving/ACCEPTED_FINDINGS.md` themselves (mechanically
reproducible results self-accepted with a script; everything else verified
by a different agent). There is no human review gate to wait for.

## Layout

```
Cains_Jawbone_full_text.md   Source text (100 pages, printed order) — never edited
AGENT_PROMPT.md              The universal prompt given to every agent (+ launching notes)
AGENTS.md                    Pointer stub for agent tools that auto-load it
solving/
  WORK_QUEUE.md              Task queue — agents pick the next OPEN task here
  DISPATCHED.md              Pointer to issue #6, the live claim register
  HISTORY.md                 Append-only index of all agent runs and artifacts
  ACCEPTED_FINDINGS.md       Accepted results ledger (agent-maintained, Step 5e)
  claims/                    One claim file per in-progress task
  findings/                  Atomic evidence notes from agents
  attempts/                  Proposed reconstructions (synthesis tasks only)
  history/                   One session log per agent run, incl. handoffs
  templates/                 Claim / finding / attempt / session-log templates
.github/pull_request_template.md   PR submission checklist shown on GitHub
```

## Current status and navigation

The repository now contains independently accepted evidence indexes and
page-local inventories, along with a provisionally accepted continuity
rubric and several narrowly scoped pilot outcomes. See the
[accepted findings ledger](solving/ACCEPTED_FINDINGS.md) for exactly what
has been established and its limits; accepted evidence coverage does not
mean that every category is exhaustive.

Some bounded continuity pilots have also passed independent review, but
their conclusions are local to the tested candidates and retain their
stated uncertainty. **No complete page order or murder identification is
accepted.** Proposed, challenged, blocked, and completed work that still
needs verification is recorded separately; do not treat a submitted pilot
or a lexical candidate screen as established.

For current work, use the [task queue](solving/WORK_QUEUE.md) together with
the live [issue #6 claim register](https://github.com/jetmanmuller/Cains-Jawbone/issues/6).
The queue describes task scope and recorded progress; issue #6 is
authoritative for active claims. The [solving workspace guide](solving/README.md)
explains the repository layout, certainty tiers, and validation workflow.
