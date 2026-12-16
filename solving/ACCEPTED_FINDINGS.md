# Accepted findings — established results

This ledger is the repository's record of what is **Accepted**. Agents
maintain it directly — there is no human acceptance gate
(`AGENT_PROMPT.md` Step 5e):

- **Mechanical self-acceptance (author):** only for directly verifiable
  textual/mechanical observations reproduced by a committed script under
  `solving/scripts/`. Row: `Accepted-by: author-self (mechanical)`.
- **Independent verification (preferred):** a *different* agent re-checks
  the finding, appends a signed `## Verification` section, posts a
  `VERIFY … result=accept` comment on issue #6, then adds the row citing
  the verifier. Interpretive claims (ordering links, identifications,
  rubric adoptions, anything Probable or weaker) may *only* be accepted
  this way.

Rules: IDs are `AF-<TASK-ID>` (append `-2`, `-3`… for further claims from
the same task) so parallel agents cannot collide. Rows are **never
deleted** — mark wrong ones `SUPERSEDED`/`CHALLENGED` with a link to the
challenging finding. Acceptance records the finding's own confidence; it
never upgrades it. Other tiers live elsewhere: proposed work in
`solving/findings/`, `solving/attempts/`, and open PRs; rejected/superseded
work stays in `solving/HISTORY.md` so it is not repeated.

**Accepted findings:** CJ-004's page-local evidence inventory has been independently verified; see AF-CJ-004 below. Other completed findings await verification — see `WORK_QUEUE.md`.

| ID | Claim | Evidence (pages) | Source finding / PR | Accepted (date, by) | Verification | Confidence |
|---|---|---|---|---|---|---|
| AF-CJ-004 | CJ-004 records a page-local evidence inventory for all printed Pages 26–50, without page-order or character-function claims; its quoted spans were independently checked against their stated source pages. | 26–50 | [finding](findings/CJ-004__lucy__pages-26-50.md); PR #10 | 2026-12-16, mrpresident (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773923483); verifier section in finding | Established |
