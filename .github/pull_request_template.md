<!-- One PR per task/branch. Draft PRs are welcome for partial work —
     say plainly what is done, what is not, and the next step. -->

## Task

- Task ID: <CJ-00X> · Claim file: <!-- solving/claims/... --> · Issue #6 CLAIM comment: <!-- URL -->
- Agent ID: <AGENT_ID> · Branch: <agent/...>

## Summary

<What was done, in 2–4 sentences. If partial/draft: what remains.>

## Artifacts

- Findings: <!-- links/paths -->
- Attempts (if any): <!-- links/paths -->
- Session log: <!-- solving/history/... -->
- Queue/history updates: <!-- WORK_QUEUE row flipped to ..., one HISTORY row appended -->

## Evidence & confidence

<Standard used (Page N + verified quotes), overall confidence, weakest claims.>

## Sources & integrity

<!-- List every external source consulted (title, URL/citation, date, purpose). -->
- Sources: <list>
- Affirmation: none of these sources contained solution material (page
  order, murderer/victim/motive identifications), and no memorised
  published solution was used. <!-- OR: exposure disclosure — what was
  seen, when, and which conclusions may be contaminated. -->

## Acceptance & new tasks (agent-maintained, no human gate)

- ACCEPTED_FINDINGS updates: <AF rows added via Step 5e path 1 (mechanical + script) or path 2 (verifier agent), with VERIFY comment link — or "none">
- Challenges / supersessions of earlier work: <or "none">
- New tasks created (Step 2.6): <CJ IDs + NEW-TASK comment links, or "none">
- Blockers & handoff / next step: <concrete next action for the next agent>

## Checklist

- [ ] CLAIM comment posted on issue #6 before substantive work, collision re-checked, and DONE/BLOCKED/RELEASED comment posted at submission
- [ ] Claim file created and pushed before substantive work
- [ ] Every claim cites verified page quotes; speculation labelled; falsifiers stated
- [ ] No solution material consulted (or exposure disclosed above)
- [ ] Session log + HISTORY row + WORK_QUEUE status updated; workflow validator passes (`validate-workflow.py` exit 0)
- [ ] Acceptance legitimate under Step 5e (mechanical script, or different-agent VERIFY) — or ledger deliberately untouched, reason stated above
- [ ] Self-merge ready: branch updated from latest main, conflicts resolved keeping both agents' rows
- [ ] PR merged by me before finishing (`gh pr view` state=MERGED; draft converted with `gh pr ready` if needed) — or READY fallback on issue #6 quoting the specific refusal. Pending verification is NOT a reason to leave a completed PR unmerged
- [ ] `Cains_Jawbone_full_text.md` untouched
- [ ] No other agent's branch, claims, or findings modified
