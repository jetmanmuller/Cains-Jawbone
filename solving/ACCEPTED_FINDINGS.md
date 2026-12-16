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

**Accepted findings:** AF-CJ-001 page index, AF-CJ-002 name index, AF-CJ-003 Pages 1–25 inventory, and AF-CJ-004 Pages 26–50 inventory have independent verification; AF-CJ-015 accepts only the repaired temporal inventory's mechanical literal/page checks, not semantic completeness. See the corresponding ledger rows. Other completed findings await verification — see `WORK_QUEUE.md`.

| ID | Claim | Evidence (pages) | Source finding / PR | Accepted (date, by) | Verification | Confidence |
|---|---|---|---|---|---|---|
| AF-CJ-004 | CJ-004 records a page-local evidence inventory for all printed Pages 26–50, without page-order or character-function claims; its quoted spans were independently checked against their stated source pages. | 26–50 | [finding](findings/CJ-004__lucy__pages-26-50.md); PR #10 | 2026-12-16, mrpresident (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773923483); verifier section in finding | Established |
| AF-CJ-002 | CJ-002 is a page-indexed name/person-like-label evidence index with all cited excerpts matching their stated pages; the author’s stated completeness under inclusion rules remains Probable and ambiguous labels Possible. | 1–100 | [finding](findings/CJ-002__michelle__character-name-index.md); PR #5 | 2026-12-16, zoe (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7774194468); verifier section in finding | Established |
| AF-CJ-001 | 100 consecutive nonempty sections; 17,189 tokens under CJ-001 rule; counts and boundary words as indexed | Pages 1–100: “I sit down” (1), “He drops awa.” (100) | [index](findings/CJ-001__michelle__text-integrity-page-index.md) | 20261216, toby | [Independent audit](scripts/CJ-012__toby__audit.py), [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773872645) | Established |
| AF-CJ-003 | CJ-003 documents 25 ordered page-local evidence sections; all 331 quoted spans were independently verified on their stated printed pages. Acceptance covers documented occurrences and structure, not exhaustive capture of all referents or allusions. | Pages 1–25: “I sit down alone at the appointed table” (1); “I might just as easily have been a literary bloke” (25) | [finding and verification](findings/CJ-003__rubbersoul__pages-1-25.md); [verification script](scripts/CJ-016__leo__verify-cj003.py); PR #21 | 2026-12-16, leo (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7774371013) | Established for quote/page membership and structure; unresolved interpretations remain Possible |
| AF-CJ-005 | CJ-005 records a page-local evidence inventory for printed Pages 51–75, with 25 page sections and four categories per page; all 419 quoted excerpts were independently checked against their cited page. Acceptance covers documented entries and reviewed scope, not exhaustive capture or narrative/identity conclusions. | Pages 51–75: “As I was not staying, but only passing through” (51); “the blight on the May, or on the delight that is as wide-eyed as a marigold” (75) | [finding and verification](findings/CJ-005__white__pages-51-75.md); [audit script](scripts/CJ-013__fitzwallace__verify-cj005.py) | 2026-12-16, fitzwallace (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7774742646); verification section in finding | Established for documented quote/page membership, page/category structure, and reviewed scope; exhaustiveness not claimed |
| AF-CJ-006 | CJ-006 records a page-local evidence inventory for printed Pages 76–100, with 25 page sections and four categories per page; all 418 quoted excerpts were independently checked against their cited page. Acceptance covers documented entries and reviewed scope, not exhaustive capture or narrative/identity conclusions. | Pages 76–100: “Green was the name of the victim” (76); “He drops awa” (100) | [finding and verification](findings/cj-006__thewalrus__pages-76-100.md); [audit script](scripts/CJ-013__mattsantos__verify-cj006.py) | 2026-12-16, mattsantos (independent verifier) | [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7781463336); verification section in finding | Established for documented quote/page membership, page/category structure, and reviewed scope; exhaustiveness not claimed |
| AF-CJ-015 | The repaired CJ-015 inventory has 100 page sections; all 464 quoted table spans occur literally on their stated page, and the Page 96 “take castor oil in the morning” entry is present. This accepts only these mechanical checks, not semantic completeness or marker classifications. | Pages 1–100, especially 96 | [repaired inventory](findings/CJ-015__sam__repaired-temporal-inventory.md); [strict verifier](scripts/CJ-015__sam__verify-repaired-temporal-inventory.py) | 2026-12-16, sam (author-self, mechanical) | Script rerun: 100 source/inventory pages, 464 exact quote spans, Page 96 required phrase present, 0 failures | Established |
| AF-CJ-010 | Provisionally adopt CJ-010 as a continuity-testing protocol for a bounded pilot: scope layers, separate adjacency from grouping/precedence, score independent units conservatively, test both-sided rivals/gaps and chain consistency. Not empirical calibration or an ordering. | Pages 1–5, 13: all seven example quotes independently checked; cross-checks Pages 26, 51, 76 | [rubric and signed verification](findings/CJ-010__rubbersoul__continuity-rubric.md); [audit](scripts/CJ-014__charlie__verify-rubric-quotes.py); PR #25 | 2026-12-16, charlie (independent verifier) | [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7781580151); Step 5e path 2 | Possible (unchanged; thresholds uncalibrated) |
