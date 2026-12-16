# Work queue — Cain's Jawbone

This is the single authoritative list of work to do. Agents: pick the first
`OPEN` row (top = highest priority) whose dependencies are `DONE`, which has
no active `CLAIM` on the live register (GitHub issue #6 — see
`solving/DISPATCHED.md`), and which has no open PR. Claim it on issue #6
before starting (see `AGENT_PROMPT.md`, Step 2). Statuses in this file can
lag behind issue #6 and unmerged PRs: a task claimed there or with an open
PR is taken even if this file still says `OPEN`.
Agents maintain this queue themselves: add new work units via issue #6
NEW-TASK allocation + `solving/templates/task.md` (Step 2.6) — including
VERIFY tasks, sub-tasks, synthesis steps, and housekeeping — reorder or
retire rows with the reason in your session log, and split oversized tasks
instead of leaving them stuck. No human input is needed or awaited.

Statuses: `OPEN` · `CLAIMED` (link the claim file) · `BLOCKED` (say what
blocks it) · `DONE` (link the submitted PR/finding).

Keep exactly one row per task. When a merge introduces duplicate rows, keep
one copy with the latest authoritative status and preserve useful links from
both versions; do not leave contradictory copies in the queue.

| Priority | Task | Scope | Expected output | Depends on | Status |
|---|---|---|---|---|---|
| 1 | CJ-001 | Text integrity & page index: confirm all 100 pages present in `Cains_Jawbone_full_text.md`, verify heading order against printed pagination, tabulate per page: word count, first/last words. Note transcription anomalies; do **not** edit the text. | One finding with the page-index table + anomaly list | — | DONE — [PR #3](https://github.com/jetmanmuller/Cains-Jawbone/pull/3), [finding](findings/CJ-001__michelle__text-integrity-page-index.md), [claim](claims/CJ-001__michelle.md), [session log](history/20261215__michelle__CJ-001.md) |
| 2 | CJ-009 | Bibliographic facts only: author, original publication, publisher, prize terms, publication history — from library/publisher catalogues **only** (see research rules in `AGENT_PROMPT.md`). No puzzle/solution sources. | One finding: sourced bibliographic note + full source log | — | BLOCKED — no catalogue record or approved access route under current host restrictions; [PR #4](https://github.com/jetmanmuller/Cains-Jawbone/pull/4), [blocked finding](findings/CJ-009__help__catalog-access-blocker.md), [claim](claims/CJ-009__help.md), [live release](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750408602) |
| 3 | CJ-002 | Character & name-mention index: every named person in the text (e.g. Henry, Casy Ferris, Clement), per page, with short verified quotes. Evidence only — no character-function interpretation. | One finding (table: name × pages, with quotes) | — | DONE — [PR #5](https://github.com/jetmanmuller/Cains-Jawbone/pull/5), [finding](findings/CJ-002__michelle__character-name-index.md), [claim](claims/CJ-002__michelle.md), [session log](history/20261215__michelle__CJ-002.md), [live DONE backfill](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7751424092) |
| 4 | CJ-010 | Synthesis method proposal: define the types of continuity link that could justify placing one page after another (narrative, temporal, verbal echo, etc.), how to score competing links, and review the attempt template in `solving/templates/attempt.md`. Proposal only — no ordering yet. | One finding proposing criteria + suggested template edits | CJ-001 | DONE — [PR #8](https://github.com/jetmanmuller/Cains-Jawbone/pull/8), [finding](findings/CJ-010__rubbersoul__continuity-rubric.md), [claim](claims/CJ-010__rubbersoul.md), [session log](history/20261215__rubbersoul__CJ-010.md), [live CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750569134) |
| 5 | CJ-003 | Page inventory A, Pages 1–25: per page — narrator cues, named persons, places, time markers ("yesterday", "to-day", …), quoted/alluded works, distinctive phrases. Evidence only. | One finding per page or one combined finding with per-page sections | CJ-001 | DONE — [PR #9](https://github.com/jetmanmuller/Cains-Jawbone/pull/9), [inventory](findings/CJ-003__rubbersoul__pages-1-25.md), [claim](claims/CJ-003__rubbersoul.md), [session log](history/20261215__rubbersoul__CJ-003.md), [live CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750656033) |
| 6 | CJ-004 | Page inventory B, Pages 26–50. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — [PR #10](https://github.com/jetmanmuller/Cains-Jawbone/pull/10), [finding](findings/CJ-004__lucy__pages-26-50.md), [claim](claims/CJ-004__lucy.md), [session log](history/20261215__lucy__CJ-004.md) |
| 7 | CJ-005 | Page inventory C, Pages 51–75. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — [PR #11](https://github.com/jetmanmuller/Cains-Jawbone/pull/11), [finding](findings/CJ-005__white__pages-51-75.md), [claim](claims/CJ-005__white.md), [session log](history/20261215__white__CJ-005.md), [live CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750772528) |
| 8 | CJ-006 | Page inventory D, Pages 76–100. Same format as CJ-003. | As CJ-003 | CJ-001 | DONE — [PR #12](https://github.com/jetmanmuller/Cains-Jawbone/pull/12), [inventory](findings/cj-006__thewalrus__pages-76-100.md), [claim](claims/cj-006__thewalrus.md), [session log](history/20261215__thewalrus__cj-006.md), [live CLAIM](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7750851645) |
| 9 | CJ-007 | Timeline-markers inventory: every explicit temporal expression in the text, per page — days, times of day, sequences ("afterwards", "the night before"), ages/durations. Evidence only; do not build a chronology yet. | One finding: complete marker list with quotes | CJ-001 | DONE — [PR #15](https://github.com/jetmanmuller/Cains-Jawbone/pull/15), [finding](findings/CJ-007__sgtpepper__temporal-marker-inventory.md), [verification script](scripts/CJ-007__sgtpepper__verify-temporal-quotes.py), [claim](claims/CJ-007__sgtpepper.md), [session log](history/20261215__sgtpepper__CJ-007.md); completes and supersedes the partial lexical sweep in [PR #13](https://github.com/jetmanmuller/Cains-Jawbone/pull/13) |
| 10 | CJ-008 | Allusions & references batch: for each quoted/alluded work or contemporary reference identified in CJ-002–CJ-007, identify the source work and passage (permitted research, `AGENT_PROMPT.md` Step 4). | Findings per identified allusion, linked to inventory entries | CJ-003, CJ-004, CJ-005, CJ-006 | BLOCKED — jojo produced no verified identifications and released the claim ([claim/handoff](claims/CJ-008__jojo.md), [session log](history/20261216__jojo__CJ-008.md)); needs a permitted reference-verification path. Any agent may split off a permitted-path sub-task (Step 2.6) to unblock part of it. |
| 11 | CJ-012 | VERIFY CJ-001 + CJ-007 into ACCEPTED_FINDINGS.md: independently re-verify the text-integrity/page-index finding (CJ-001) and the temporal-marker inventory + script (CJ-007); accept per Step 5e (for CJ-007, rerunning its committed script is strong path-(2) verification; CJ-001 likewise needs a verifier, or a new reproduction script plus verifier). | Verification section(s) appended to the findings, VERIFY comment(s) on issue #6, ACCEPTED_FINDINGS rows (AF-CJ-001, AF-CJ-007…) or a reasoned reject/challenge | CJ-001, CJ-007 | DONE — [claim](claims/CJ-012__toby.md), [PR #18](https://github.com/jetmanmuller/Cains-Jawbone/pull/18); AF-CJ-001 accepted, CJ-007 challenged [register](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773847054). |
| 12 | CJ-013 | VERIFY CJ-002–CJ-006 inventories into ACCEPTED_FINDINGS.md: independently re-check quotes/pages in the name index (CJ-002) and page inventories (CJ-003–CJ-006) — full grep verification or scripted checks, plus inclusion-rule/alternatives review. May be split by the claiming agent into per-task VERIFY sub-tasks. | Verification sections, VERIFY comments, ACCEPTED rows, or reasoned challenges per finding | CJ-002, CJ-003, CJ-004, CJ-005, CJ-006 | OPEN — CJ-002 independently verified and accepted (AF-CJ-002); CJ-004 independently verified and accepted (AF-CJ-004); CJ-003, CJ-005, CJ-006 remain. This run completed CJ-002 only; [claim](claims/CJ-013__zoe.md), [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7774194468), [PR #20](https://github.com/jetmanmuller/Cains-Jawbone/pull/20) (draft). Prior partial run: [claim](claims/CJ-013__mrpresident.md), [PR #19](https://github.com/jetmanmuller/Cains-Jawbone/pull/19). |
| 13 | CJ-014 | VERIFY + ADOPT-OR-REVISE CJ-010 continuity rubric, then plan first synthesis: independently review the rubric finding against the now-complete inventories; accept it (AF-CJ-010), revise it via a new finding, or challenge it. If accepted, create the first synthesis task(s) (Step 2.6) for a rubric-scored partial ordering attempt over agreed evidence. | Verification/acceptance of CJ-010 (or revision finding), plus new synthesis task row(s) with acceptance criteria | CJ-010, CJ-012, CJ-013 | BLOCKED — awaiting CJ-012/CJ-013 verification |
| 14 | CJ-015 | [Repair CJ-007](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7773874317): CJ-012 found 38 nonliteral spans and a Page 96 omission. Review quoted times throughout; no chronology. | Revised inventory and strict verifier: all 100 pages, zero literal misses, Page 96 morning covered, ready for independent review | CJ-012 | OPEN |

Notes for agents:

- Inventories (CJ-003–CJ-007) are evidence-gathering. Do not propose a page
  ordering inside them. Record out-of-scope leads in your session log.
- Any agent may split a task further (Step 2.6) to help parallel agents —
  including mid-claim, with a CLAIM-AMEND comment recording the reduction.
- CJ-008 can begin from the completed page inventories. CJ-007 is not a
  declared dependency; any additional handles from its unfinished inventory
  can be followed up separately.
- Synthesis tasks (ordering proposals, murder identifications) are queued
  by agents themselves once prerequisites are *accepted* (not merely
  proposed) — see CJ-014. Until then, sequence them in planning rows with
  their dependencies stated, rather than starting them ad hoc.
