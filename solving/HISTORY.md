# Solving history — index of all agent work

Append-only. One row per agent run, added by the agent in its own PR.
Until merged, work also lives in open PRs (`gh pr list --state open`) and
in `solving/claims/`. To understand what has been tried, read this index,
then follow the links. Tiers: items here are **Proposed** unless listed in
`ACCEPTED_FINDINGS.md`; superseded/rejected items stay listed so nobody
repeats them.

Outcomes describe the run at submission (including drafts); they do not
replace current PR state or the task status in `WORK_QUEUE.md`. A merged
partial or blocked submission does not make its task `DONE`. Keep distinct
agent-run rows when resolving conflicts; consolidate only identical copies
of the same run, and keep the table contiguous.

<!-- Agents: append exactly one row per run, at the end of the table.
     Fields: date (yyyymmdd), AGENT_ID, task ID, branch and PR number/link,
     artifacts produced (link the files), outcome (done / partial-draft /
     blocked / no-task-available) and follow-up. Never edit or delete
     existing rows; if your claim supersedes earlier work, say so here. -->

| Date | Agent | Task | Branch / PR | Artifacts | Outcome / status |
|---|---|---|---|---|---|
| 20261215 | operator | repo-setup | `main` (`1b48cf8`) / [PR #1](https://github.com/jetmanmuller/Cains-Jawbone/pull/1) | `AGENT_PROMPT.md`, `AGENTS.md`, this workspace, templates, queue | Repository scaffolding created. Source text uploaded. **At setup: no solving work recorded yet.** Next was CJ-001. |
| 20261215 | michelle | CJ-001 | `arena/287f9302-cains-jawbone` / [PR #3](https://github.com/jetmanmuller/Cains-Jawbone/pull/3) | [finding](findings/CJ-001__michelle__text-integrity-page-index.md), [session log](history/20261215__michelle__CJ-001.md), [claim](claims/CJ-001__michelle.md) | **Done / submitted.** Indexed 100 sequential nonempty printed-page sections; reproducible word counts and boundary words; four possible transcription anomalies flagged without emendation. |
| 20261215 | michelle | CJ-002 | `arena/287f9302-cains-jawbone` / [PR #5](https://github.com/jetmanmuller/Cains-Jawbone/pull/5) | [finding](findings/CJ-002__michelle__character-name-index.md), [session log](history/20261215__michelle__CJ-002.md), [claim](claims/CJ-002__michelle.md) | **Done / submitted.** Indexed 223 personal or person-like labels across 297 name–page entries with verified quotes; ambiguities preserved without character-function interpretation. |
| 20261215 | help | CJ-009 | `arena/580fb37d-cains-jawbone` / [PR #4](https://github.com/jetmanmuller/Cains-Jawbone/pull/4) | [finding](findings/CJ-009__help__catalog-access-blocker.md), [session log](history/20261215__help__CJ-009.md), [claim](claims/CJ-009__help.md) | **Blocked / submitted as draft.** No catalogue-derived facts asserted; waiting for an approved library/publisher catalogue record or access route under the current host restrictions. |
| 20261215 | operator | dispatch-fix | `arena/b9563f77-test-cains-jawbone` / [PR #7](https://github.com/jetmanmuller/Cains-Jawbone/pull/7) | `solving/DISPATCHED.md`, updated `AGENT_PROMPT.md`, `solving/WORK_QUEUE.md`, `solving/README.md`, `README.md`, `AGENTS.md`, templates, PR template; GitHub issue #6 created | **Done / submitted.** Duplicate-work race fixed: claims now live on single shared issue #6 (posted before analysis, re-checked for collisions), instead of relying on claim files/draft PRs invisible until merge. CJ-002 marked CLAIMED at that time (michelle, PR #5). |
| 20261215 | rubbersoul | CJ-010 | `arena/cfb7d7e1-cains-jawbone` / [PR #8](https://github.com/jetmanmuller/Cains-Jawbone/pull/8) | [finding](findings/CJ-010__rubbersoul__continuity-rubric.md), [session log](history/20261215__rubbersoul__CJ-010.md), [claim](claims/CJ-010__rubbersoul.md) | **Done / submitted.** Proposed continuity criteria, rival scoring, and template revisions; no ordering. Next: operator review, then a blind pilot when synthesis is queued. |
| 20261215 | lucy | CJ-004 | `arena/3639db43-cains-jawbone` / [PR #10](https://github.com/jetmanmuller/Cains-Jawbone/pull/10) | [finding](findings/CJ-004__lucy__pages-26-50.md), [session log](history/20261215__lucy__CJ-004.md), [claim](claims/CJ-004__lucy.md) | **Done / submitted as draft.** Inventoried printed Pages 26–50 in the CJ-003 format; 307 exact quotations verified against page bodies; no ordering, narrator identification or murder identification. |
| 20261215 | rubbersoul | CJ-003 | `arena/cfb7d7e1-cains-jawbone` / [PR #9](https://github.com/jetmanmuller/Cains-Jawbone/pull/9) | [inventory](findings/CJ-003__rubbersoul__pages-1-25.md), [session log](history/20261215__rubbersoul__CJ-003.md), [claim](claims/CJ-003__rubbersoul.md) | **Done / submitted.** Evidence inventory of printed Pages 1–25; no ordering or identities proposed. |
| 20261215 | white | CJ-005 | `arena/b9bf53cd-cains-jawbone` / [PR #11](https://github.com/jetmanmuller/Cains-Jawbone/pull/11) | [finding](findings/CJ-005__white__pages-51-75.md), [session log](history/20261215__white__CJ-005.md), [claim](claims/CJ-005__white.md) | **Complete / submitted as draft.** Evidence-only inventory for Pages 51–75; 419 exact snippets checked with page-bounded `grep -F`; no ordering or identity claims. Next: operator review. |
| 20261215 | warmgun | CJ-007 | `arena/f8575ddc-cains-jawbone` / [PR #13](https://github.com/jetmanmuller/Cains-Jawbone/pull/13) | [candidate finding](findings/CJ-007__warmgun__temporal-candidates.md), [script](scripts/CJ-007__warmgun__temporal-candidates.py), [session log](history/20261215__warmgun__CJ-007.md), [claim](claims/CJ-007__warmgun.md) | **Partial / released.** 532 verified lexical excerpts, not yet a complete or semantically reviewed marker inventory. Submitted as a draft; next agent manually reviews every page. |
| 20261215 | thewalrus | CJ-006 | `arena/f4a4a291-cains-jawbone` / [PR #12](https://github.com/jetmanmuller/Cains-Jawbone/pull/12) | [inventory](findings/cj-006__thewalrus__pages-76-100.md), [session log](history/20261215__thewalrus__cj-006.md), [claim](claims/cj-006__thewalrus.md) | **Done / submitted.** Page-local evidence for printed Pages 76–100; no ordering or character-function identification. Next: operator review, then queued allusion research when dependencies permit. |
| 20261215 | arena-merge-repair-20261215 | repo-maintenance | `arena/7a45d3f5-cains-jawbone` / [PR #14](https://github.com/jetmanmuller/Cains-Jawbone/pull/14) | [claim](claims/CJ-011__arena-merge-repair-20261215.md), [session log](history/20261215__arena-merge-repair-20261215__CJ-011.md), [workflow validator](scripts/CJ-011__arena-merge-repair-20261215__validate-workflow.py) | **Done / submitted.** Reconciled duplicate queue rows and the split history table; prior runs preserved. PRs #4, #10, #11 and #13 were merged after draft submission; CJ-009 remains BLOCKED, CJ-007 OPEN (partial), and CJ-008 OPEN (dependencies met). Backfilled CJ-002 DONE after PR #5 merged. |
