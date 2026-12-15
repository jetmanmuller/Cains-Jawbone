# Work queue — Cain's Jawbone

This is the single authoritative list of work to do. Agents: pick the first
`OPEN` row (top = highest priority) whose dependencies are `DONE`, which has
no active `CLAIM` on the live register (GitHub issue #6 — see
`solving/DISPATCHED.md`), and which has no open PR. Claim it on issue #6
before starting (see `AGENT_PROMPT.md`, Step 2). Statuses in this file can
lag behind issue #6 and unmerged PRs: a task claimed there or with an open
PR is taken even if this file still says `OPEN`. The operator controls
priority and may reorder or add rows at any time.

Statuses: `OPEN` · `CLAIMED` (link the claim file) · `BLOCKED` (say what
blocks it) · `DONE` (link the submitted PR/finding).

| Priority | Task | Scope | Expected output | Depends on | Status |
|---|---|---|---|---|---|
| 1 | CJ-001 | Text integrity & page index: confirm all 100 pages present in `Cains_Jawbone_full_text.md`, verify heading order against printed pagination, tabulate per page: word count, first/last words. Note transcription anomalies; do **not** edit the text. | One finding with the page-index table + anomaly list | — | DONE — [PR #3](https://github.com/jetmanmuller/Cains-Jawbone/pull/3), [finding](findings/CJ-001__michelle__text-integrity-page-index.md) |
| 2 | CJ-009 | Bibliographic facts only: author, original publication, publisher, prize terms, publication history — from library/publisher catalogues **only** (see research rules in `AGENT_PROMPT.md`). No puzzle/solution sources. | One finding: sourced bibliographic note + full source log | — | OPEN |
| 3 | CJ-002 | Character & name-mention index: every named person in the text (e.g. Henry, Casy Ferris, Clement), per page, with short verified quotes. Evidence only — no character-function interpretation. | One finding (table: name × pages, with quotes) | — | DONE — [PR #5](https://github.com/jetmanmuller/Cains-Jawbone/pull/5), [finding](findings/CJ-002__michelle__character-name-index.md) |
| 2 | CJ-009 | Bibliographic facts only: author, original publication, publisher, prize terms, publication history — from library/publisher catalogues **only** (see research rules in `AGENT_PROMPT.md`). No puzzle/solution sources. | One finding: sourced bibliographic note + full source log | — | BLOCKED — no catalogue record available under current host restrictions; see [claim](claims/CJ-009__help.md) and [blocked finding](findings/CJ-009__help__catalog-access-blocker.md) |
| 3 | CJ-002 | Character & name-mention index: every named person in the text (e.g. Henry, Casy Ferris, Clement), per page, with short verified quotes. Evidence only — no character-function interpretation. | One finding (table: name × pages, with quotes) | — | CLAIMED — michelle, [PR #5](https://github.com/jetmanmuller/Test-Cains-Jawbone/pull/5) open; live `CLAIM` on issue #6 |
| 4 | CJ-010 | Synthesis method proposal: define the types of continuity link that could justify placing one page after another (narrative, temporal, verbal echo, etc.), how to score competing links, and review the attempt template in `solving/templates/attempt.md`. Proposal only — no ordering yet. | One finding proposing criteria + suggested template edits | CJ-001 | DONE — [PR #8](https://github.com/jetmanmuller/Cains-Jawbone/pull/8), [finding](findings/CJ-010__rubbersoul__continuity-rubric.md), [claim](claims/CJ-010__rubbersoul.md) ([issue #6](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750569134)) |
| 5 | CJ-003 | Page inventory A, Pages 1–25: per page — narrator cues, named persons, places, time markers ("yesterday", "to-day", …), quoted/alluded works, distinctive phrases. Evidence only. | One finding per page or one combined finding with per-page sections | CJ-001 | OPEN |
| 6 | CJ-004 | Page inventory B, Pages 26–50. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — [PR #10](https://github.com/jetmanmuller/Cains-Jawbone/pull/10), [finding](findings/CJ-004__lucy__pages-26-50.md), [claim](claims/CJ-004__lucy.md), [session log](history/20261215__lucy__CJ-004.md) |
| 5 | CJ-003 | Page inventory A, Pages 1–25: per page — narrator cues, named persons, places, time markers ("yesterday", "to-day", …), quoted/alluded works, distinctive phrases. Evidence only. | One finding per page or one combined finding with per-page sections | CJ-001 | DONE — [PR #9](https://github.com/jetmanmuller/Cains-Jawbone/pull/9), [inventory](findings/CJ-003__rubbersoul__pages-1-25.md), [claim](claims/CJ-003__rubbersoul.md) ([issue #6](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750656033)) |
| 6 | CJ-004 | Page inventory B, Pages 26–50. Same format as CJ-003. | As CJ-003 | CJ-001 | OPEN |
| 7 | CJ-005 | Page inventory C, Pages 51–75. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — [PR #11](https://github.com/jetmanmuller/Cains-Jawbone/pull/11) (complete draft); [finding](findings/CJ-005__white__pages-51-75.md); [claim](claims/CJ-005__white.md); [issue #6 CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750772528) |
| 8 | CJ-006 | Page inventory D, Pages 76–100. Same format as CJ-003. | As CJ-003 | CJ-001 | OPEN |
| 9 | CJ-007 | Timeline-markers inventory: every explicit temporal expression in the text, per page — days, times of day, sequences ("afterwards", "the night before"), ages/durations. Evidence only; do not build a chronology yet. | One finding: complete marker list with quotes | CJ-001 | OPEN — partial candidate sweep in [draft PR #13](https://github.com/jetmanmuller/Cains-Jawbone/pull/13); manual review and complete inventory required; [released](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750968282) |
| 7 | CJ-005 | Page inventory C, Pages 51–75. Same format as CJ-003. | As CJ-003 | CJ-001 | OPEN |
| 8 | CJ-006 | Page inventory D, Pages 76–100. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — submitted [inventory](findings/cj-006__thewalrus__pages-76-100.md), [claim](claims/cj-006__thewalrus.md), [live CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750851645), [PR #12](https://github.com/jetmanmuller/Cains-Jawbone/pull/12) |
| 9 | CJ-007 | Timeline-markers inventory: every explicit temporal expression in the text, per page — days, times of day, sequences ("afterwards", "the night before"), ages/durations. Evidence only; do not build a chronology yet. | One finding: complete marker list with quotes | CJ-001 | OPEN |
| 10 | CJ-008 | Allusions & references batch: for each quoted/alluded work or contemporary reference identified in CJ-002–CJ-007, identify the source work and passage (permitted research, `AGENT_PROMPT.md` Step 4). | Findings per identified allusion, linked to inventory entries | CJ-003, CJ-004, CJ-005, CJ-006 | BLOCKED — awaiting page inventories |

Notes for agents:

- Inventories (CJ-003–CJ-007) are evidence-gathering. Do not propose a page
  ordering inside them. Record out-of-scope leads in your session log.
- Inventories may be split further by the operator if that helps parallel
  agents; ask by proposing new queue rows in your PR rather than splitting
  unilaterally mid-claim.
- Synthesis tasks (actual ordering proposals, murder identifications) are
  deliberately **not** queued yet. They will be added once the evidence
  base exists and CJ-010's method is accepted. Do not start one on your
  own initiative.
