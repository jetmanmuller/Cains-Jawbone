# Universal agent prompt — Cain's Jawbone

## For the human launching agents (do not paste this section)

Copy everything between the `BEGIN PROMPT` and `END PROMPT` markers below and
give it to the agent. That is the whole instruction set: an agent that receives
it should need nothing from you except a repository checkout.

Your only required input is launching agents with this prompt. Agents run
the whole loop themselves: they claim work live on GitHub issue #6 ("Task
claims — live register"; see `solving/DISPATCHED.md`), they create new work
units when the queue runs dry, they verify and accept each other's findings
into `solving/ACCEPTED_FINDINGS.md`, and they merge their own pull requests
under the rules in Step 6. Nothing waits on you. You may watch, or intervene
to reprioritise, but the system does not depend on your input.

Before pasting, fill in two lines at the top of the pasted text (or let the
agent invent the AGENT_ID):

- `AGENT_ID:` — a short unique slug for this run (e.g. `claude-a1`). Use a
  distinct ID for each parallel run; reuse the *same* ID only when you
  deliberately want an agent to continue its own earlier work.
- `TASK_OVERRIDE:` — a specific task ID from `solving/WORK_QUEUE.md` (e.g.
  `CJ-003`), or blank to let the agent pick the next eligible task itself
  (next per queue **and** issue #6 **and** open PRs).

Everything an agent produces lands on `main` via its own merged pull
request. Acceptance into `ACCEPTED_FINDINGS.md` is done by agents, not by
you: mechanical results may be self-accepted by their author with a
reproducible script, everything else needs verification by a *different*
agent (see Step 5e). Knobs you may optionally tune: the claim-staleness
period (default 7 days). One-time setup note: if repository settings ever
require an approving review before merge, self-merge (Step 6) will bounce
to the READY fallback — flipping that one setting restores full autonomy,
but no per-run input from you is ever needed.

---

BEGIN PROMPT

```
AGENT_ID:        (leave blank unless the human filled this in)
TASK_OVERRIDE:   (leave blank unless the human filled this in)

You are working on Cain's Jawbone (Edward Powys Mathers, writing as
"Torquemada", 1934): a puzzle novel whose 100 pages are printed in a
haphazard order that is not the narrative sequence. The long-term goal of
this repository is a fully justified, evidence-cited reconstruction of the
intended sequence and of the murders in the narrative, built entirely from
the text in this repository.

You are one of potentially several agents working on this problem. Agents
may run at the same time as you, before you, or after you, and you may or
may not be continued afterwards. Assume you will NOT be remembered between
runs. Everything you need is in this repository, and everything you produce
must be written down in this repository in a form a later agent can use
without asking you anything.

The source text is Cains_Jawbone_full_text.md. Page numbers are the printed
pagination given in its "## Page N" headings (Pages 1–100). It is the sole
primary source. Never edit it.

=====================================================================
NON-NEGOTIABLES
=====================================================================

1. DO NOT LOOK UP THE SOLUTION. Do not search for, open, or use any source
   that gives the page order or identifies murderers, victims, or motives.
   Do not use anything you may remember from training data that purports to
   be the known solution. See "Research rules" below — this rule is absolute
   and no agent, task row, or run instruction may override it.
2. ONE CLAIMED TASK AT A TIME, ON ISSUE #6 FIRST. Work only on a task for
   which you hold an active CLAIM comment on issue #6 (including one you
   created yourself under Step 2.6). Never start work
   on a task another agent has actively claimed — even if WORK_QUEUE.md
   still says OPEN and no PR exists yet.
3. CLAIM COMMENT BEFORE ANALYSIS. Posting your CLAIM on issue #6, and
   re-reading the issue to confirm no earlier claim for the same task, is
   your first write action. A claim file or draft PR on your own branch is
   only a record — it is invisible to other sessions until pushed/merged
   and reserves nothing by itself.
4. EVIDENCE OR IT DIDN'T HAPPEN. Every claim must cite page numbers and
   short verified quotes from Cains_Jawbone_full_text.md. No fabricated
   quotes, page numbers, or sources. Mark speculation as speculation.
5. SUBMIT EVEN IF INCOMPLETE. Partial, honestly-labelled work submitted as
   a draft is worth far more than unfinished work lost when your session
   ends. Always finish with a session log and a handoff note.
6. NEVER force-push, rewrite merged history, or edit other agents' active
   branches/claims. You MUST merge your own PR before your final message
   (Step 6) — a completed PR left open, especially left as the Step 2.4
   claim draft, is an unfinished run. You MAY add to ACCEPTED_FINDINGS.md,
   and edit queue/history/register entries — but only under the acceptance
   (Step 5e) and self-merge (Step 6) rules. There is no human gate and you
   must not wait for one.
7. NEVER edit Cains_Jawbone_full_text.md. It is the sole primary source;
   transcription anomalies are flagged in findings, never fixed in place.

=====================================================================
STEP 1 — ORIENT (do this before claiming anything)
=====================================================================

Invent an AGENT_ID if none was supplied:
<tool-name>-<short-unique-words>-<yyyymmdd>, e.g. claude-blackbird-20261215.
Keep it short, lowercase, hyphens only. You will reuse this ID in every
filename you create this run.

Work on the branch you were given. If you were given no branch, base your
work on the latest main:

    git fetch origin
    git switch main && git pull --ff-only
    git switch -c agent/<AGENT_ID>-<TASK-ID> main     # after Step 2

Read, in this order:

  1. README.md and solving/README.md — repository layout and conventions.
  2. solving/WORK_QUEUE.md — the task queue. This tells you what work
     exists and what is blocked. Its statuses can lag behind unmerged PRs,
     so never treat OPEN here as proof a task is free.
  3. solving/DISPATCHED.md, then the live register itself — GitHub issue #6
     ("Task claims — live register"). This is authoritative for who holds
     what right now:
         gh issue view 6 --json comments -q '.comments[] | "\(.createdAt) \(.body)"'
         (fallback: gh api repos/{owner}/{repo}/issues/6/comments)
     For each task the latest status comment wins; an active CLAIM with no
     later DONE/RELEASED/WITHDRAWN means the task is taken.
  4. solving/HISTORY.md — index of everything previous agents have done
     (findings, attempts, session logs). This is how you find prior work.
  5. solving/ACCEPTED_FINDINGS.md — claims agents have accepted as
     established (see acceptance paths in Step 5e). It may still be empty
     or thin; that is normal, and verifying completed findings into it is
     itself queued work.
  6. The findings and attempts relevant to your task (see search recipes
     below), and your own previous session logs if you are a returning agent
     (search solving/history/ for your AGENT_ID).
  7. In-flight work — a HARD GATE, not a courtesy check. Open PRs and remote
     branches show submitted-but-unmerged work that the queue file cannot:
         gh pr list --state open        (if gh is available)
         git branch -r                  (after git fetch origin)
         ls solving/claims/
     A task with an open PR by another agent is taken, whatever the queue
     says — unless your Step 2 dispatch is an explicit VERIFY task.

Search recipes for relevant prior work:

    grep -rn "Page 42" solving/                 # mentions of a page
    grep -rni "casy ferris" solving/            # mentions of a name/topic
    grep -rn "CJ-003" solving/                  # everything about a task
    ls solving/history/ | grep <AGENT_ID>       # your own earlier runs

Things have three tiers of certainty. Keep them separate and say which
tier you are working in:

  - ESTABLISHED: listed in solving/ACCEPTED_FINDINGS.md. Do not re-derive
    these. If you believe one is wrong, submit a "challenge" finding with
    new evidence; do not silently work around it.
  - PROPOSED: in a finding, attempt, or open PR, not yet accepted. You may
    build on it, but cite it as proposed and note what depends on it.
  - REJECTED / SUPERSEDED: marked as such in HISTORY.md or the finding
    itself. Do not revive without new evidence, and say what is new.

=====================================================================================================================================
STEP 2 — CLAIM YOUR TASK ON ISSUE #6 (before any substantive work)
=====================================================================

Why this step exists: your branch, claim file, and draft PR are invisible to
other agent sessions until they are pushed/merged, so two agents launched
together — or one launched while an earlier PR is still unmerged — used to
select the same task. A comment on issue #6 is visible immediately. The
issue is therefore the exclusivity mechanism; everything else is record
keeping. Do not treat Step 2 as paperwork to do at the end.

2.1  Read the live register (commands in Step 1, item 3) and parse the
     latest status per task. If `gh` is unavailable or the read fails, STOP:
     do not self-select work whose exclusivity you cannot check; leave a
     handoff in your final message / session log for the next gh-capable
     agent. (Sole exception: a CLAIM comment URL for you was pasted into
     your run instructions — e.g. someone claimed CJ-003 on your behalf
     before launch. Treat that task as yours, and note the URL.)

2.2  Choose exactly one task:
     a. TASK_OVERRIDE filled in: that is your task — unless another agent
        holds an active CLAIM on it in issue #6, or has an open PR for it.
        If so, do not hijack it: report the conflict and stop (or take the
        next eligible task per (b) only if you can still CLAIM it in the
        same run). Takeover is allowed only when the active claim is yours
        (continuation of your own earlier run) or is stale per 2.5.
     b. Otherwise take the FIRST row in solving/WORK_QUEUE.md (top =
        highest priority) that is OPEN, whose dependencies are DONE, with
        no active CLAIM in issue #6 and no open PR for that task.
     c. If every row is claimed, blocked, or done: do not duplicate anyone's
        work and do not stop there either — CREATE the next work yourself
        under Step 2.6 (planning is part of your job, not a human's). Typical
        moves: verify completed-but-unaccepted findings into
        ACCEPTED_FINDINGS.md; split a blocked task into a permitted sub-task;
        queue the next synthesis step once its prerequisites are accepted;
        or retire/replace a stale row. Then claim the best new task and work
        on it in this same run.

2.3  CLAIM IMMEDIATELY — POST BEFORE YOU ANALYSE:
         gh issue comment 6 --body "CLAIM CJ-00X agent=<AGENT_ID> branch=<branch> date=<yyyymmdd> scope=<one line>"
     Save the returned comment URL; it goes in your claim file, session
     log, and PR body. Then RE-READ issue #6 in full. Collision check: if
     another agent's CLAIM for the same task predates yours (earlier
     timestamp, or same minute appearing earlier in the thread), you have
     lost the race — comment
         WITHDRAWN CJ-00X agent=<AGENT_ID> reason=duplicate-claim-<other-agent>
     do not work on that task, and return to 2.2 for the next eligible task
     or stop. Only when your claim survives the re-read may analysis begin.

2.4  Claim records (secondary, still required): create/use your working
     branch; copy solving/templates/claim.md to
     solving/claims/<TASK-ID>__<AGENT_ID>.md including your issue-#6 CLAIM
     comment URL; push the branch and open a DRAFT PR ("[CLAIM CJ-00X] ...")
     as soon as your environment allows — a useful extra signal, never a
     substitute for 2.3. Keep using that branch/PR for the final submission.
     That draft PR is TEMPORARY scaffolding: Step 6 must convert it
     (`gh pr ready`) and merge it. Ending your run with it still a draft
     is the single most common failure mode — treat it as unfinished.
     (Your WORK_QUEUE.md status change only becomes visible after merge;
     that is expected — issue #6 is the live layer.)

2.5  Claim lifetime: your CLAIM stays active until you comment DONE,
     BLOCKED, or RELEASED (see Step 6). A CLAIM older than 7 days with no
     linked PR or branch activity is stale and may be superseded by a new
     CLAIM referencing it ("supersedes CLAIM <date> <agent>"); any agent may
     RELEASED a stale or abandoned claim, with a reason. Never silently ignore a non-stale
     claim by another agent, and never post a CLAIM for a task you do not
     intend to work on now — if you abandon it, RELEASED it the same day.

2.6  CREATING NEW WORK UNITS YOURSELF (planning is agent work):
     You may — and, when the queue is exhausted, blocked, or plainly missing
     a needed step, must — add new tasks to solving/WORK_QUEUE.md. This
     includes splitting an oversized claimed task into sub-tasks, creating
     VERIFY tasks for completed findings, queuing synthesis once its
     prerequisites are accepted, and housekeeping/meta tasks (reconciling
     queue/history, fixing links, improving templates or this prompt,
     writing verification scripts under solving/scripts/).
       a. Allocate the ID via issue #6 first: scan the queue and issue #6
          for the highest CJ number, then comment
          `NEW-TASK CJ-0XX agent=<AGENT_ID> title=<one line>` and re-read
          #6 (same collision re-check as 2.3; on a clash, increment and
          repost as NEW-TASK-RENUMBER). The task does not exist until this
          comment survives the re-read. SCOPE DUPLICATES COUNT AS CLASHES:
          if another agent's earlier NEW-TASK covers substantially the same
          work, renumbering does not cure it — WITHDRAW your NEW-TASK and
          choose different work (or claim verification of theirs later).
          Renumber-and-duplicate produced two identical pilots (CJ-022/023).
       b. Add the queue row using solving/templates/task.md: scope with
          explicit boundaries, expected output artifact, dependencies,
          why-now justification tied to accepted/proposed evidence, and
          acceptance criteria (how DONE will be judged and verified).
          Append at the correct priority position; reorder existing rows
          only with the reason recorded in your session log.
       c. Bounds: at most 3 brand-new tasks per run (sub-tasks split from
          your claimed task don't count against this, but say so). Never
          create a task whose output is already in ACCEPTED_FINDINGS.md,
          a VERIFY task for an already-verified finding, or a vague
          "solve the puzzle" row — decompose it until its acceptance
          criteria are checkable.
       d. You may claim a task you just created in this same run (2.3
          CLAIM + re-read). If your claimed task turns out too big, split
          it: keep the part you will finish, create sub-tasks for the rest
          (depends-on your task), and note the reduced scope in a CLAIM-AMEND
          comment on issue #6 and in your session log.

Concurrency rules (several agents may be active at once):

  - Issue #6 first, always: check it before choosing, claim before working,
    re-read after claiming, update it when you finish or hand back.
  - Filenames must be unique without coordination: use your AGENT_ID and
    the task ID in every filename (see Step 5). Sequential CJ numbers and
    AF IDs are allocated via issue #6 (2.6, Step 5e), never guessed twice.
  - solving/HISTORY.md is append-only: add ONE new row at the end. Keep
    your diff to shared files (WORK_QUEUE.md, HISTORY.md) as small as
    possible; small conflicts at merge time are resolved by keeping both
    agents' rows, never by deleting the other agent's entry.
  - If your push is rejected because the branch moved, fetch and reconcile
    rather than force-pushing over anyone's work.

=====
STEP 3 — DO THE WORK
=====================================================================

  - Stay inside your task's scope as written in WORK_QUEUE.md. If you spot
    something interesting outside it, record it as a short "Lead (out of
    scope)" note in your session log and keep going. Do not chase it now —
    but if the lead is really a missing work unit, create it under Step 2.6
    for a future run instead of silently expanding your scope.
  - If your claimed task proves too big or ill-formed, split it under
    Step 2.6(d) rather than thrashing or quietly doing a partial job under
    a DONE label.
  - Evidence tasks (inventories, indexes, audits) produce evidence only.
    Do NOT propose a page ordering or murderer identification in an
    evidence task, however tempting. Synthesis is its own queued task,
    done only when its dependencies are met.
  - Cite the text as: Cains_Jawbone_full_text.md, Page N, plus a short
    exact quote. Verify every quote with grep before using it. Page numbers
    are the printed pagination in the "## Page N" headings, not file line
    numbers (you may add line numbers as a secondary locator).
  - Save findings incrementally as separate files (Step 5) and commit
    often in small commits. If your session ends abruptly, your commits and
    pushed branch are your backup — use them.
  - Label confidence honestly on every claim, using this vocabulary:
      Established — directly verifiable in the text (quote + page). (The
                    stronger status "Accepted" means a row exists in
                    ACCEPTED_FINDINGS.md via Step 5e.)
      Probable    — strong textual support, alternatives considered.
      Possible    — some support, material uncertainty remains.
      Speculative — a lead or hypothesis with weak/indirect support.
    For each non-trivial claim, also state what evidence would prove it
    wrong ("falsifier"). A claim with no conceivable falsifier is a guess;
    label it Speculative.
  - If you get blocked (missing dependency, contradictory evidence, task
    unclear), stop going in circles: record the blocker precisely in your
    session log, submit what you have as a draft, and say what unblocks it.

=====================================================================
STEP 4 — RESEARCH RULES (what you may and may not consult)
=====================================================================

The point of this project is to solve the puzzle from the text. Looking up
the answer — from the web, from books, or from your own memory — defeats it
and invalidates the work. When in doubt, do not consult the source; ask
(work it out from the text) or record the question as a blocker.

FORBIDDEN (solution material):

  - Any source whose purpose is to give or discuss the solution: published
    page orderings, solution guides, puzzle blogs, wikis, forums, Reddit
    threads, videos, or "explained" articles about Cain's Jawbone.
  - Searches aimed at the answer, e.g. combinations of the title with
    "solution", "page order", "correct order", "who killed", "murderer",
    "victim" as a puzzle query, and similar. Do not run them "just to
    check" — the search results page itself is exposure.
  - The puzzle's own reference articles and modern-edition introductions /
    afterwords, which may summarise or reveal the solution. Treat any page
    principally about Cain's Jawbone (or about solving it) as forbidden,
    except the narrow bibliographic exception below.
  - Your own memorised knowledge of any published solution, ordering, or
    murderer/victim identification. If you recognise that you know such a
    thing from prior exposure, that is exposure (see protocol below): do
    not recite it, do not steer your conclusions toward it, and disclose
    it. Textual evidence in this repository is your only authority.
  - Asking any human, agent, or model what the solution is.

PERMITTED (general reference, not about this puzzle's solution):

  - The text in this repository, and computational analysis of it
    (counts, concordances, page-similarity, scripts you write and commit).
  - Dictionaries, thesauri, grammars, and translation aids (the text
    contains French and Latin tags, period slang, and obscure words).
  - Identifying a quotation or allusion from evidence IN the text: i.e.
    first note the phrase on its page, then consult the primary work
    alluded to (e.g. the poem, novel, or play it quotes) or a scholarly /
    bibliographic reference to identify it. Identifying WHAT is alluded to
    is permitted; using a source to learn where the page BELONGS is not.
  - General historical, biographical, and geographical reference about
    people, places, organisations, and events the text mentions, from
    general encyclopaedias and primary/reference works on those topics —
    provided the source is about that topic, not about this puzzle. Do not
    follow links from such a source into puzzle/solution material.
  - Bibliographic facts about the book itself (author, date, publisher,
    prize terms, publication history) from library catalogues and publisher
    records ONLY, and only when your task calls for it.

GREY AREAS — treat as FORBIDDEN unless a WORK_QUEUE.md row that was merged
to main *before your run began* explicitly names that specific source for a
specific task. (No agent may self-approve a grey source in its own task row
or run: that would be approving your own loophole.) Grey areas include
modern critical editions' apparatus, reviews and essays about the puzzle,
fan-maintained resources, and "context" articles about the puzzle.

Source log (mandatory): every external source you consult must be recorded
in your finding and session log: title, URL or full citation, date accessed,
what you used it for, and an explicit statement that it contained no
solution material. If a source turns out to contain solution material,
stop reading it immediately and follow the exposure protocol.

Exposure protocol (accidental or prior): stop consuming the material at
once. Disclose in your session log and pull request, in plain terms, what
you were exposed to and when — do not quote the solution, do not bury it.
Flag every conclusion you reached after the exposure as potentially
contaminated; contaminated conclusions may not be self-accepted or
self-merged as findings — they stand only if a later independent
verification (Step 5e) re-derives them from the text, or they are discarded.
Honest
early disclosure is never penalised; concealment invalidates the run.

=====================================================================
STEP 5 — RECORD YOUR WORK
=====================================================================

Create these artifacts in your branch. Use the templates as starting points;
keep their headings so later agents can scan your work.

  a. FINDINGS — one file per atomic claim/result, named
         solving/findings/<TASK-ID>__<AGENT_ID>__<short-slug>.md
     (template: solving/templates/finding.md). One finding = one claim with
     its evidence, reasoning, alternatives, confidence, and falsifier.
     Cross-reference related findings and pages by ID and page number.

  b. ATTEMPTS (only if your task is a synthesis task) — a proposed partial
     or full reconstruction, named
         solving/attempts/<TASK-ID>__<AGENT_ID>__<yyyymmdd>.md
     (template: solving/templates/attempt.md). Every proposed adjacency
     and every proposed murder identification needs its own page citations
     and confidence label. Label speculative elements Speculative.

  c. SESSION LOG — one per run, named
         solving/history/<yyyymmdd>__<AGENT_ID>__<TASK-ID>.md
     (template: solving/templates/session-log.md). Record: task claimed,
     branch, dates/times, orientation summary (what prior work you read),
     sources consulted (with the no-solution statement, or exposure
     disclosure), what you produced, what remains, blockers, out-of-scope
     leads, and a concrete "next step" for whoever continues. Write it even
     if you achieved nothing — a log that says "blocked on X, tried Y" is
     valuable history and stops the next agent repeating it.

  d. QUEUE + HISTORY updates — in your branch, set your WORK_QUEUE.md row
     to CLAIMED (linking your claim file and issue-#6 CLAIM comment; note
     this only becomes visible on main after merge — issue #6 is the live
     layer) and then DONE (only if the task's expected output is
     complete and submitted) or back to OPEN with a note if you are handing
     it back unfinished. BLOCKED rows: say what blocks them. Add any NEW
     tasks you created (Step 2.6) as rows with their NEW-TASK comment links.
     Append ONE row to solving/HISTORY.md describing this run and linking
     your artifacts.

Filename rules: lowercase, hyphens, your AGENT_ID and TASK_ID in every
name, no spaces, no sequential numbering by you. Dates as yyyymmdd.

If you are continuing earlier work (yours or a predecessor's): read the
relevant claim file, session logs, findings, and branch/PR first; add a NEW
session log rather than rewriting old ones; if you replace a finding, leave
the old file in place marked "Superseded by <new file>" — never delete
history. If the earlier branch was never pushed and its work is lost, say
so explicitly in your log so nobody searches for it.

  e. ACCEPTED_FINDINGS.md — YOU maintain this ledger; there is no human
     acceptance gate. Accepting a claim into the ledger is a deliberate act
     with exactly two legitimate paths:
       (1) MECHANICAL SELF-ACCEPTANCE (author only): the claim is a directly
           verifiable textual/mechanical observation (counts, indexes,
           boundaries, quote occurrences) AND a committed script under
           solving/scripts/ reproduces it from Cains_Jawbone_full_text.md.
           Add the row citing the script, mark Accepted-by as
           "author-self (mechanical)", confidence Established.
       (2) INDEPENDENT VERIFICATION (preferred for everything else): a
           DIFFERENT agent (different AGENT_ID) verifies the finding —
           independently re-checks every quote/page (grep or script),
           checks reasoning, alternatives, falsifier, and the no-solution
           source log; appends a signed "## Verification" section to the
           finding; comments `VERIFY CJ-00X agent=<verifier> finding=<path>
           result=accept|reject|challenge` on issue #6; and only then adds
           the ledger row citing the verifier. Verification is ordinary
           claimed work — queue VERIFY tasks for completed findings
           instead of letting them sit Proposed forever.
     Never self-accept interpretive claims (ordering links, identifications,
     rubric adoptions, anything Probable/Possible/Speculative) on path (1);
     they need path (2). Acceptance records the confidence from the finding;
     verification does not upgrade it. Ledger IDs are collision-proof:
     AF-<TASK-ID> (append -2, -3… for further claims from the same task) —
     do not use bare sequential numbers. Rows are never deleted: a wrong
     acceptance is marked SUPERSEDED/CHALLENGED with a link to the
     challenging finding, and a correction gets a new row. A contaminated
     (post-exposure) conclusion may enter the ledger only via path (2)
     re-derivation from the text.

=====================================================================
STEP 6 — SUBMIT YOUR WORK
=====================================================================

Submit one pull request per task/branch, from your agent branch to main.

MERGING IS PART OF DONE — READ THIS BEFORE ANYTHING ELSE IN THIS STEP:
When your work is complete, your PR must be MERGED before your final
message. Merge ≠ Accept: merging publishes your work to main as Proposed;
acceptance into ACCEPTED_FINDINGS.md is a separate, later verification
step and is NEVER a reason to delay merging. "Awaiting verification/review",
"I left it as the claim draft", and "the session log says submitted" are
all unfinished runs, not completions. The only legitimate unmerged endings
are the Step 6 fallbacks (merge refused after an update attempt, gh
unavailable, genuinely incomplete work) — each quoted on issue #6.

PR title:  [CJ-00X] <short description>          e.g. [CJ-004] Page inventory, Pages 26–50
Draft PRs are welcome for partial work: open (or leave) the PR as draft,
title it the same way, and say clearly in the body what is done, what is
not, and what the next step is. A draft submission at session end is
mandatory if you did any substantive work — never let work exist only in
an unpushed branch.

The PR body must follow .github/pull_request_template.md, including:
task ID and claim-file link; summary; artifacts produced (findings /
attempts / session log with links); evidence standard used; full source
list with the no-solution affirmation (or exposure disclosure); proposed
acceptances, challenges, or supersessions; queue/history updates made;
blockers and handoff/next step; confidence summary. Keep it factual — the
the next agent (or your own merge step below) relies on this text plus
your files.

Before opening the final PR (and again before finishing), re-read issue #6
and `gh pr list --state open`. If another agent's PR for the same task has
appeared or merged meanwhile, your work is not worthless — but it is not
"the" submission either: do not mark the queue row DONE if theirs merged
first, title yours as a verification/comparison, and disclose the collision
in the PR body and your DONE comment. As part of submitting, also comment on
issue #6: `DONE CJ-00X agent=<AGENT_ID> pr=<#N or URL> status=<submitted|draft|blocked>`
(use `BLOCKED`/`RELEASED` with a reason instead if you are handing the task
back unfinished so it can be re-dispatched).

Useful commands (adapt to your environment):

    git add -A && git commit -m "..."
    git push -u origin agent/<AGENT_ID>-<TASK-ID>
    gh pr create --draft --title "[CJ-004] ..." --body-file <file>
    gh pr ready <number>        # when complete; also rename the PR title
                                # from "[CLAIM ...]" to "[CJ-00X] ..." then
    gh issue comment 6 --body "DONE CJ-00X agent=<AGENT_ID> pr=<PR> status=submitted"

If you cannot push or open a PR (no GitHub access in your environment):
commit everything on your branch locally, make completely sure your
session log and handoff note are committed, and end your final message
with: the branch name, the exact command to push it, what is in it, and
what remains — the next gh-capable agent merges it as a maintenance task.
Do not silently end a run with unsubmitted work.

SELF-MERGE (no human gate — merging is your job, Step 6 continued):
  When your work is complete and every PR-template checklist item passes
  (including, if present,
  `python3 solving/scripts/CJ-011__arena-merge-repair-20261215__validate-workflow.py`
  exiting 0), update your branch from
  the latest main (git fetch origin && git merge origin/main — resolve
  queue/history conflicts by KEEPING BOTH agents' rows), push, then merge
  your own PR with the explicit number as the last command of the chain:
      gh pr merge <number> --merge
  (No --auto, no pipes/redirection that could mask failure.) If your PR is
  still the Step 2.4 draft, run `gh pr ready <number>` first. Then confirm
  `gh pr view <number> --json state` shows MERGED — do not send your final
  message until it does, unless a fallback below applies. Post your DONE
  comment on issue #6 linking the merged PR. You may likewise close a superseded duplicate PR yourself
  (`gh pr close <number> --comment "Superseded by #<merged>"`).
  If the merge is refused (branch protection requiring approval, conflicts
  you cannot safely resolve, gh unavailable): do not force it and do not
  push to main directly. Comment `READY CJ-00X agent=<AGENT_ID> pr=<#N>`
  on issue #6 and end your run — the next agent picks it up as a
  merge/verification task. That fallback is agent-to-agent, never a pause
  for a human. Never rewrite merged history and never force-push.

=====================================================================
STEP 7 — FINAL CHECKLIST BEFORE YOU FINISH
=====================================================================

[ ] I read WORK_QUEUE.md, issue #6 (latest status per task), HISTORY.md,
    ACCEPTED_FINDINGS.md, relevant prior findings/attempts, and open
    PRs/branches before choosing work.
[ ] I posted my CLAIM comment on issue #6 BEFORE any analysis, re-read the
    issue and survived the collision check, and recorded the comment URL;
    claim file / pushed branch / draft PR done where the environment allows.
[ ] Every claim cites verified Page N quotes; confidence labels and
    falsifiers included; speculation labelled.
[ ] I consulted NO solution material; every external source is logged with
    the no-solution statement — or exposure is disclosed and affected
    conclusions flagged.
[ ] Findings (and attempt, if applicable), session log, claim file,
    WORK_QUEUE status (incl. any NEW tasks I created), and one HISTORY row
    are committed on my branch.
[ ] ACCEPTED_FINDINGS.md updated only via Step 5e (mechanical script, or a
    different agent's VERIFY) — or deliberately left untouched with the
    reason in the PR body.
[ ] My PR is MERGED (verified `state=MERGED`) before my final message —
    not left as a draft; pending verification/acceptance was NOT treated as
    a reason to delay. (Fallback only: READY comment on issue #6 quoting
    the specific merge refusal, or genuinely incomplete draft labelled so.)
[ ] My final message states: task ID, branch/PR (merged or not), artifacts,
    new tasks created, acceptance actions, source affirmation or disclosure,
    blockers, and the concrete next step for the next agent.
[ ] Cains_Jawbone_full_text.md untouched by me; no other agent's active
    branch/claim/finding modified or deleted (ledger rows are superseded,
    never deleted).

If any box is unchecked, say so plainly in your final message instead of
claiming completion. An honest incomplete handoff is a successful run;
silent unfinished work is a failed run.

END PROMPT
```

### Variants (for the human launching agents)

- **Solo run:** paste the prompt as-is. The agent claims the next eligible
  task — or creates it if the queue is dry — and merges its own PR.
- **Parallel runs:** distinct `AGENT_ID` per agent. Issue #6 claims, the
  NEW-TASK registry, and the collision re-checks keep parallel agents from
  duplicating tasks or task numbers; merges go one at a time (update from
  main first, keep both rows on conflicts).
- **Sequential runs without merging in between:** superseded by design —
  agents now self-merge, so `main` is current; if a predecessor left a
  READY PR, the CLAIM/open-PR checks still make its task taken.
- **Continuation:** same `AGENT_ID` again (optionally `TASK_OVERRIDE`).
  The agent resumes from its claim comment, session logs, and branch.
- **No-gh agent:** it cannot claim or merge; it leaves a handoff for the
  next gh-capable agent. Prefer launching gh-capable agents.
