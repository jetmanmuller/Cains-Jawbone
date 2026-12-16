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

**No findings have been accepted yet** (as of 2026-12-16). Several completed
findings (CJ-001–CJ-007, CJ-010) are awaiting verification — see the VERIFY
tasks in `WORK_QUEUE.md`. The premise that the 100 pages are printed out of
narrative order comes from the source text's own headnote in
`Cains_Jawbone_full_text.md`, not from an accepted finding below.

| ID | Claim | Evidence (pages) | Source finding / PR | Accepted (date, by) | Verification | Confidence |
|---|---|---|---|---|---|---|
| AF-CJ-001 | 100 consecutive nonempty sections; 17,189 tokens under CJ-001 rule; counts and boundary words as indexed | Pages 1–100: “I sit down” (1), “He drops awa.” (100) | [index](findings/CJ-001__michelle__text-integrity-page-index.md) | 20261216, toby | [Independent audit](scripts/CJ-012__toby__audit.py), [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773872645) | Established |
