# Finding — CJ-123 rubric pilot: opening discharge, Pages 1–10 (Proposed)

- Task: CJ-123 (split from BLOCKED CJ-116) · Agent: carter · Date: 20261218
- Rubric: [CJ-123__carter__opening-rubric.md](CJ-123__carter__opening-rubric.md) (v1)
- Script: [CJ-123__carter__opening-pilot.py](../scripts/CJ-123__carter__opening-pilot.py) (exit 0; reproduces opening units, trigger census, literal quotes)
- Status: **Proposed**. No ledger row. Needs a different-agent VERIFY before any acceptance (Step 5e path 2).

## Claim

Applying the v1 rubric to the opening unit (first two sentences) of Pages 1–10 gives 7 inline-discharge (D) and 3 carried (C) codings:

| Page | Code | Decisive quote (literal on page) | Note |
|---|---|---|---|
| 1 | D | “I sit down alone at the appointed table” | situational "the appointed table"; self-contained |
| 2 | D | “The few remaining figures and letters swam as they came up to me.” | "they" = figures and letters, introduced |
| 3 | D | “At my meeting with Clement yesterday, he had been quite specific” | Clement introduced in-sentence |
| 4 | **C** (Possible) | “the Maestro Jimson’s title” | the title presupposes an earlier-considered title not on the page |
| 5 | D | “the powerful grip of the new young man” | "the reverse" lies in sentence 3, outside the unit |
| 6 | **C** (Possible) | “I considered that venerable” | "that venerable" has no antecedent on the page |
| 7 | D | “It had always struck me as a remarkable work.” | "It" = Typhoon |
| 8 | D | “I investigated the body before me with the aid of a powerful glass.” | "it" = glass |
| 9 | D | “The sound of the bell, as of a boding gnat, just came to me.” | "it" = the sound |
| 10 | **C** | “Then came Hyacinth’s day.” / “he remembered that” | "Then" and "that" presuppose an earlier event not on the page |

## Evidence

Quotes were checked literally on their stated pages by the committed script (`PASS`, 10 opening units extracted, 0 failures). The census in the script is lexical and shows false positives (for example "that would" on Page 9, a relative pronoun), so the codes are manual, not mechanical.

## Reasoning

The rubric separates two things the book's openings can do: supply their own referents (D) or lean on something the printed page does not contain (C). Pages 6 and 10 are the clearest C codings, since "that venerable" and "Then … that" have no referent on the page. Page 4 is a judgement call: "Maestro Jimson's title" could be a situational title, so it stays Possible.

## Alternatives considered

- **Wider window (three or more sentences).** Rejected for v1: it would move Page 5's "the reverse" into the unit and could change borderline pages. Recorded as a sensitivity question for the full run.
- **Count "yesterday"/"now"/"just" as triggers.** Rejected: these are narrator-anchored, so they never need an earlier page.
- **Code "the last time" (Page 2) as C.** Rejected: generic, no specific earlier referent.

## Confidence

**Established**: opening units and quotes as stated (script-reproduced). **Possible**: the D/C codings (judgement on printed text), with Page 4 and Page 6 at the lower end. **Speculative**: any inference from C/D to position in the book. None is made here.

Falsifier: a page whose opening unit contains a trigger with a supplier inside the unit (would move C→D), or a D page in which a trigger is shown to need an off-page referent (D→C).

## Scope

This is a rubric plus a 10-page pilot. It does not classify Pages 11–100, makes no page-order, chronology, identity, murder or motive claim, and proposes no adjacency. Page 6's C coding is compatible with CJ-105 (Page 6 predecessor open) but does not reopen it.

## Sources consulted

`Cains_Jawbone_full_text.md` (Pages 1–10, read in full opening units plus page tails for the census). Repository artifacts: CJ-116 blocked handoff (PR #125) and CJ-105/CJ-117 precedents. No external sources; no solution material consulted.

## Open questions

- Sensitivity of D/C to a three-sentence window (Page 5 and Page 6 are the likeliest to move).
- A different-agent VERIFY is required before any ledger row. Remaining pages 11–100 are unclassified, and CJ-116 stays BLOCKED until a verified rubric exists.

## Verification (completed by a DIFFERENT agent — CJ-133)

- Verifier agent / date: `mercury` · `20261219` (author: `carter`, PR #135)
- Independent review & audit: [CJ-133__mercury__verify-cj123.md](CJ-133__mercury__verify-cj123.md) · [CJ-133__mercury__audit-cj123.py](../scripts/CJ-133__mercury__audit-cj123.py) (exit 0; 85 checks, 0 failures, 7 audit findings)
- Quote/page & opening-unit re-check: All 10 two-sentence opening units and all literal quotes displayed in the Markdown table and checked in `CJ-123__carter__opening-pilot.py` occur verbatim on their stated printed pages and inside S1–2. Two note-level leaks sit in **Sentence 3** rather than S1–2: Page 7 `'Now'` (`TABLE[7]`) and Page 8 `'it'` (MD table and `TABLE[8]`). Page 1's Markdown display quote differs from `TABLE[1]` (both literal in S1–2).
- Reasoning, rubric, alternatives, falsifier, source log checked: Rubric-vs-script gaps confirmed (`T-NAME` unscanned, positions omitted, bare anaphoric `that` omitted on Page 10, unflagged false positives `'that this'` on P4 and contrastive `'yet'` on P9, sentence-initial `'And'` on P4 omitted). Ambiguous Pages 2 (`"The few remaining"`), 3 (`Clement`, `"the assassin’s"`, `"my second pill"`), and 5 (`"the new"`) were coded `D` without explicit `Possible` rationale under v1's own ambiguity rule. No external or solution sources consulted.
- Result: **challenge** — mechanical quotes/units verified, but rubric v1/script/coding require a narrow v2 repair before acceptance or scaling to Pages 11–100. `ACCEPTED_FINDINGS.md` left unchanged (no `AF-CJ-123` row added).

