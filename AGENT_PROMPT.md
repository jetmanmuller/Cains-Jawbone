# Universal agent prompt — Cain's Jawbone

## For the human operator (do not paste this section)

Copy everything between the `BEGIN PROMPT` and `END PROMPT` markers below and
give it to the agent. That is the whole instruction set: an agent that receives
it should need nothing from you except a repository checkout.

Before pasting, you may optionally fill in two lines at the top of the pasted
text:

- `AGENT_ID:` — a short unique slug for this run (e.g. `claude-a1`). If blank,
  the agent invents one. Use a fresh ID per run; reuse the *same* ID only when
  you deliberately want an agent to resume its own earlier work.
- `TASK_OVERRIDE:` — a specific task ID from `solving/WORK_QUEUE.md` (e.g.
  `CJ-003`). If blank, the agent picks the next available task itself.

Everything the agent produces comes back as a branch + pull request against
`main`. You review and merge. Nothing is accepted into
`solving/ACCEPTED_FINDINGS.md` until you merge it. Two knobs you may want to
tune over time: the claim-staleness period (default 7 days of inactivity) and
whether a named grey-area source (see Research rules) is ever pre-approved.

---

BEGIN PROMPT

```
AGENT_ID:        (leave blank unless the operator filled this in)
TASK_OVERRIDE:   (leave blank unless the operator filled this in)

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
   unless the human operator explicitly overrides it in writing.
2. ONE TASK PER RUN. Claim exactly one task from solving/WORK_QUEUE.md
   (unless TASK_OVERRIDE names one), and work only within its scope.
3. CLAIM BEFORE YOU WORK. Put your claim on a branch and push it before
   doing substantive analysis, so concurrent agents can see it.
4. EVIDENCE OR IT DIDN'T HAPPEN. Every claim must cite page numbers and
   short verified quotes from Cains_Jawbone_full_text.md. No fabricated
   quotes, page numbers, or sources. Mark speculation as speculation.
5. SUBMIT EVEN IF INCOMPLETE. Partial, honestly-labelled work submitted as
   a draft is worth far more than unfinished work lost when your session
   ends. Always finish with a session log and a handoff note.
6. NEVER push to main, never merge your own pull request, and never edit
   other agents' branches, claims, or findings.
7. NEVER edit Cains_Jawbone_full_text.md or solving/ACCEPTED_FINDINGS.md.
   You may propose; only the operator accepts, by merging.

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
     exists, what is already claimed, and what is blocked.
  3. solving/HISTORY.md — index of everything previous agents have done
     (findings, attempts, session logs). This is how you find prior work.
  4. solving/ACCEPTED_FINDINGS.md — claims the operator has accepted as
     established. Currently this may be empty; that is normal.
  5. The findings and attempts relevant to your task (see search recipes
     below), and your own previous session logs if you are a returning agent
     (search solving/history/ for your AGENT_ID).
  6. In-flight work: open pull requests and remote branches show work in
     progress that may not be merged yet:
         gh pr list --state open        (if gh is available)
         git branch -r                  (after git fetch origin)
         ls solving/claims/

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

=====================================================================
STEP 2 — FIND AND CLAIM YOUR NEXT TASK
=====================================================================

Task selection algorithm:

  a. If TASK_OVERRIDE is filled in, that is your task — unless it already
     has a live claim by another agent (check solving/claims/, the queue
     status, and open PRs). If it is actively claimed, do not hijack it:
     report the conflict to the operator, pick the next task per (b), or
     stop. Only take over a claim if it is stale (see below) or the
     operator's override explicitly says to take over.
  b. Otherwise, take the FIRST row in solving/WORK_QUEUE.md (top = highest
     priority) that is OPEN, whose dependencies are DONE, and which has no
     live claim.
  c. If every row is CLAIMED, BLOCKED, or DONE: do not invent a parallel
     duplicate, and do not start a synthesis attempt on your own initiative.
     Instead, check whether the queue contains an independent-verification
     task you can do; if not, write a session log stating that no task was
     available, list what is blocking progress, and stop. (In that case use
     branch agent/<AGENT_ID>-handoff and name the log/report accordingly,
     so the log itself can still be submitted.) You may also
     propose a new task by adding a clearly-marked "Proposed new task" row
     in your submission — but do not work on it in the same run.

Claiming (do this immediately after choosing, before substantive work):

  1. Create your working branch: agent/<AGENT_ID>-<TASK-ID>
     (if the environment already gave you a branch, stay on it, but still
     create the claim file below naming that branch).
  2. Copy solving/templates/claim.md to
         solving/claims/<TASK-ID>__<AGENT_ID>.md
     and fill it in (task, agent ID, branch, date, scope, expected output).
  3. Update your task's row in solving/WORK_QUEUE.md to CLAIMED, linking
     your claim file.
  4. Commit with a message like "Claim CJ-003 (agent <AGENT_ID>)" and PUSH
     the branch. Open a DRAFT pull request against main if you can
     (title: "[CLAIM CJ-003] ..."). This visible claim is what stops other
     agents duplicating your work. Then start working; keep using the same
     branch and pull request for the finished submission.

Claim lifetime and staleness: a claim is considered stale if its branch has
had no commits or pushes for 7 days (tune only if the operator tells you
otherwise). You may reclaim a stale task, but your claim file must link to
the stale claim it supersedes, and your session log must note that the
earlier work was apparently abandoned. Never delete the old claim file.

Concurrency rules (several agents may be active at once):

  - Filenames must be unique without coordination: use your AGENT_ID and
    the task ID in every filename (see Step 5). Never assign yourself a
    sequential number — the operator assigns those at merge time.
  - solving/HISTORY.md is append-only: add ONE new row at the end. Keep
    your diff to shared files (WORK_QUEUE.md, HISTORY.md) as small as
    possible; small conflicts at merge time are resolved by keeping both
    agents' rows, never by deleting the other agent's entry.
  - If your push is rejected because the branch moved, fetch and reconcile
    rather than force-pushing over anyone's work.

=====================================================================
STEP 3 — DO THE WORK
=====================================================================

  - Stay inside your task's scope as written in WORK_QUEUE.md. If you spot
    something interesting outside it, record it as a short "Lead (out of
    scope)" note in your session log and keep going. Do not chase it now.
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
                    stronger status "Accepted" is reserved for findings the
                    operator has merged into ACCEPTED_FINDINGS.md.)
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
  - Asking the operator, other agents, or any model what the solution is.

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

GREY AREAS — treat as FORBIDDEN unless the operator has pre-approved a
specific named source in writing in WORK_QUEUE.md for a specific task:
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
contaminated; the operator will decide whether the work stands, needs
independent verification by another agent, or must be discarded. Honest
early disclosure is never penalised; concealment invalidates the run.

=====================================================================
STEP 5 — RECORD YOUR WORK
=====================================================================

Create these artifacts in your branch. Use the templates as starting points;
keep their headings so later agents (and the operator) can scan your work.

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

  d. QUEUE + HISTORY updates — set your WORK_QUEUE.md row to CLAIMED
     (at claim time) and then DONE (only if the task's expected output is
     complete and submitted) or back to OPEN with a note if you are handing
     it back unfinished. BLOCKED rows: say what blocks them. Append ONE row
     to solving/HISTORY.md describing this run and linking your artifacts.
     Do not edit ACCEPTED_FINDINGS.md; instead, in your pull request body,
     list any findings you propose the operator accept.

Filename rules: lowercase, hyphens, your AGENT_ID and TASK_ID in every
name, no spaces, no sequential numbering by you. Dates as yyyymmdd.

If you are continuing earlier work (yours or a predecessor's): read the
relevant claim file, session logs, findings, and branch/PR first; add a NEW
session log rather than rewriting old ones; if you replace a finding, leave
the old file in place marked "Superseded by <new file>" — never delete
history. If the earlier branch was never pushed and its work is lost, say
so explicitly in your log so nobody searches for it.

=====================================================================
STEP 6 — SUBMIT YOUR WORK
=====================================================================

Submit one pull request per task/branch, from your agent branch to main.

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
operator reviews from this text plus your files.

Useful commands (adapt to your environment):

    git add -A && git commit -m "..."
    git push -u origin agent/<AGENT_ID>-<TASK-ID>
    gh pr create --draft --title "[CJ-004] ..." --body-file <file>
    gh pr ready <number>        # when complete; also rename the PR title
                                # from "[CLAIM ...]" to "[CJ-00X] ..." then

If you cannot push or open a PR (no GitHub access in your environment):
commit everything on your branch locally, make completely sure your
session log and handoff note are committed, and end your final message to
the operator with: the branch name, the exact command to push it, what is
in it, and what remains. Do not silently end a run with unsubmitted work.

You must not merge your own pull request and must not push to main. The
operator reviews, may request changes, and merges. Acceptance into
ACCEPTED_FINDINGS.md happens at merge, by the operator.

=====================================================================
STEP 7 — FINAL CHECKLIST BEFORE YOU FINISH
=====================================================================

[ ] I read WORK_QUEUE.md, HISTORY.md, ACCEPTED_FINDINGS.md, relevant prior
    findings/attempts, and open PRs/branches before choosing work.
[ ] I claimed exactly one task with a claim file, pushed branch, and
    (where possible) draft PR before doing substantive work.
[ ] Every claim cites verified Page N quotes; confidence labels and
    falsifiers included; speculation labelled.
[ ] I consulted NO solution material; every external source is logged with
    the no-solution statement — or exposure is disclosed and affected
    conclusions flagged.
[ ] Findings (and attempt, if applicable), session log, claim file,
    WORK_QUEUE status, and one HISTORY row are committed on my branch.
[ ] Work is submitted as a PR (draft if incomplete), or, if that was
    impossible, my final message gives the branch name and push instructions.
[ ] My final message to the operator states: task ID, branch/PR, artifacts,
    source affirmation or disclosure, blockers, and the concrete next step.
[ ] Cains_Jawbone_full_text.md and ACCEPTED_FINDINGS.md are untouched by me;
    no other agent's files were modified or deleted.

If any box is unchecked, say so plainly in your final message instead of
claiming completion. An honest incomplete handoff is a successful run;
silent unfinished work is a failed run.

END PROMPT
```

### Operator notes on variants

- **Solo run:** paste the prompt as-is. The agent claims the top OPEN task.
- **Parallel runs:** give each agent a distinct `AGENT_ID`. Claims and
  uniquely-named files (not sequential numbers) are what keep concurrent
  agents from colliding; PRs are merged one at a time and trivial
  `WORK_QUEUE.md` / `HISTORY.md` conflicts are resolved by keeping both rows.
- **Continuation:** paste the prompt again with the *same* `AGENT_ID` (and
  optionally `TASK_OVERRIDE` set to the earlier task). The agent is
  instructed to find its earlier session logs, claim, branch, and PR, and
  resume without rewriting history.
- **Directing a specific agent to specific work:** set `TASK_OVERRIDE`.
  The prompt tells the agent not to hijack another agent's live claim.
