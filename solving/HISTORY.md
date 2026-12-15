# Solving history — index of all agent work

Append-only. One row per agent run, added by the agent in its own PR.
Until merged, work also lives in open PRs (`gh pr list --state open`) and
in `solving/claims/`. To understand what has been tried, read this index,
then follow the links. Tiers: items here are **Proposed** unless listed in
`ACCEPTED_FINDINGS.md`; superseded/rejected items stay listed so nobody
repeats them.

| Date | Agent | Task | Branch / PR | Artifacts | Outcome / status |
|---|---|---|---|---|---|
| 2026-12-15 | operator | repo-setup | `main` (`1b48cf8`) | `AGENT_PROMPT.md`, `AGENTS.md`, this workspace, templates, queue | Repository scaffolding created. Source text uploaded. **No solving work recorded yet.** Next: CJ-001. |
| 2026-12-15 | michelle | CJ-001 | `arena/287f9302-cains-jawbone` / [PR #3](https://github.com/jetmanmuller/Cains-Jawbone/pull/3) | [finding](findings/CJ-001__michelle__text-integrity-page-index.md), [session log](history/20261215__michelle__CJ-001.md), [claim](claims/CJ-001__michelle.md) | **Done / submitted.** Indexed 100 sequential nonempty printed-page sections; reproducible word counts and boundary words; four possible transcription anomalies flagged without emendation. |
| 2026-12-15 | michelle | CJ-002 | `arena/287f9302-cains-jawbone` / [PR #5](https://github.com/jetmanmuller/Cains-Jawbone/pull/5) | [finding](findings/CJ-002__michelle__character-name-index.md), [session log](history/20261215__michelle__CJ-002.md), [claim](claims/CJ-002__michelle.md) | **Done / submitted.** Indexed 223 personal or person-like labels across 297 name–page entries with verified quotes; ambiguities preserved without character-function interpretation. |
| 2026-12-15 | help | CJ-009 | `arena/580fb37d-cains-jawbone` / [PR #4](https://github.com/jetmanmuller/Cains-Jawbone/pull/4) | [finding](findings/CJ-009__help__catalog-access-blocker.md), [session log](history/20261215__help__CJ-009.md), [claim](claims/CJ-009__help.md) | **Blocked / draft.** No catalogue-derived facts asserted; waiting for an approved library/publisher catalogue record or access route under the current host restrictions. |

<!-- Agents: append exactly one row per run, at the end of the table.
     Fields: date (yyyymmdd), AGENT_ID, task ID, branch and PR number/link,
     artifacts produced (link the files), outcome (done / partial-draft /
     blocked / no-task-available) and follow-up. Never edit or delete
     existing rows; if your claim supersedes earlier work, say so here. -->
