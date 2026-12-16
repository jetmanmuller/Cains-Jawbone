# Finding — A rubric for testing immediate page continuity

- Task: CJ-010
- Agent ID: rubbersoul · Branch: `arena/cfb7d7e1-cains-jawbone` · Date: 20261215
- Status: Proposed (operator acceptance happens at PR merge)
- Related: [CJ-001 page index](CJ-001__michelle__text-integrity-page-index.md) (merged, not in accepted ledger); [current attempt template](../templates/attempt.md).

## Claim

Future synthesis should score directed adjacency separately from evidence of shared voice, scene, theme, or relative date. Require positive evidence that the successor belongs **immediately** after the predecessor, and report competing links and unsupported gaps explicitly.

## Evidence

Exact excerpts verified against `Cains_Jawbone_full_text.md`. These are independent examples of clue-handling problems, not candidate links.

| Page | Quote (exact, short) | What it shows (Established observation) |
|---|---|---|
| 1 | “this mottled black and silver Aquarius” | A specific object description offers more discriminating search terms than a generic noun. A match would still need a direction or state change to support adjacency. |
| 2 | “Where was Henry?” | A bare name and a question are visible cues; the name alone does not establish identity and the question need not carry over a boundary. |
| 2 | “And again they continued this wretched course three or four days” | A duration follows recalled wording on this page. An apparent time marker may belong to cited discourse rather than the current scene; determine its scope before using it. |
| 3 | “At my meeting with Clement yesterday” | The narrator gives a relative time for a meeting, measured from the speaker's local “now”; this specifies no page distance. |
| 4 | “And I really think I would have preferred” | An opening connective can sound dependent without requiring a syntactic completion from the previous page. |
| 5 | “my doctor uncle in the war” | A relationship and a time reference are available as cues, but a past reference does not date the telling. |
| 13 | “Rintrah, where has thou hid thy bride?” | Verse formatting and unusual wording are visible; neither a narrator change nor a transcription error is established by this alone. |

## Reasoning

**Record the scope before scoring.** For each possible A → B, quote the relevant end/start clauses verbatim (or explain why an interior quote bears on the seam). Label whose words they are and the event or discourse layer: current scene, memory, plan, embedded quotation, or uncertain. Record the weaker relation supported even if adjacency fails: shared voice, same scene, thematic echo, before/after, or none. Do not convert a group or a precedence constraint into consecutive positions.

| Link type | What could license a directed seam | Common false positive / defeater |
|---|---|---|
| Syntactic / verbal | An unfinished construction or speech turn takes a specific completion; the resulting syntax and sense work in context. | Generic connective, repeated stock phrase, completion that requires silently changing wording, or a stronger completion elsewhere. |
| Narrative / causal | A pending local action receives its immediate response; an object or scene condition changes state in a way the successor presupposes. | Retelling, routine repeated action, or an intermediate step required by the text. |
| Referential / spatial | A boundary pronoun, demonstrative, or location cue has a distinct antecedent and the scene geometry holds across the cut. | Same name or place but different referent, uncertain speaker, or required travel with no licensed transition. |
| Temporal | Independent anchors plus local temporal wording constrain the transition itself (not just event order); note elapsed time and any explicit jump. | Relative clocks with different reference points, reported dates, or an interval that permits intervening pages. |
| Voice / framing | A distinctive speaker or addressee carries on an unfinished exchange, or explicit framing licenses a change. | Shared first person, similar diction, or a style change caused by a quotation. Voice alone is grouping evidence. |
| Quotation / allusion | A specific passage continues across a seam, with a convincing reason to read both parts as one act of quotation. | Two invocations of the same work, a misquotation, or a shared theme. Track externally verified allusions separately from conjectures. |

**Score only independent clues.** Give each evidence unit 3 points if it specifically binds both sides of the seam (not merely direction); 2 if it gives a directed local continuation but an intervening page remains plausible; 1 if it gives only compatibility/grouping or a weak echo; 0 if unclear or irrelevant. Count the strongest reading of a dependent bundle once: e.g., a pronoun and its noun are one unit, and the syntax and quotation completion may be the same unit. Use the two strongest independent units at most, so piles of weak matches cannot dominate. Subtract 1 for an unresolved, specific tension (state it and test the strongest alternative reading); a demonstrated contradiction under the stated reading excludes that reading rather than incurring a point deduction. For example, incompatible object states exclude a continuous-scene reading only if the object identity and absence of a reset are both established. An alternative layer or time jump needs positive textual support, not just a desire to save the link. Flag unresolved textual anomalies; do not score a conjectural emendation as observed text.

**Compare the competition before assigning confidence.** Check alternatives for both A's successor and B's predecessor, including “unresolved” and “A precedes B with a gap” where applicable. Record the best rival(s), their scores or why excluded, and which inventories / boundary pool were searched; any margin is provisional if the search is incomplete. Use the integer score for triage, not as a probability or an optimization target:

- **Probable:** at least one 3-point unit, an independent corroborator, no unresolved tension, and at least a two-point advantage over the best non-excluded page rival after a documented full boundary sweep. If that sweep yields no viable page rival, say so; still test the gap reading.
- **Possible:** positive adjacency-specific support short of the Probable test (a 2- or 3-point unit), with viable rivals, incomplete search, unresolved tension, or no independent corroboration.
- **Speculative:** only compatibility, ordering at a distance, or conjecture; leave a gap rather than treating the link as established.
- **Established:** reserve for directly verifiable observations such as a word or page boundary. Do not promote inferred adjacency to Established by score; **Accepted** is a separate operator decision.

Check the resulting partial chains for repeated pages, multiple immediate predecessors/successors, cycles, and contradictions with typed precedence constraints. Allow open ends. Do not silently promote the remaining page by elimination unless every exclusion is documented and the underlying scope/constraints warrant it. Write a falsifier for each retained link: e.g., a better grammatical completion elsewhere, proof that two matching references are to different objects, or evidence that the relative dates use different clocks. Illustrative conditions above are not assumptions about any actual page pair.

### Suggested attempt-template edits (not applied)

1. Under **Proposed ordering**, state boundary-search coverage and distinguish `→` (immediate) from gaps and relative-order-only constraints. List unused pages if claiming a complete reconstruction; flag any failure of the chain checks above.
2. Under **Evidence per link**, replace the existing table header with:

   ```markdown
   | A → B | Exact Page N evidence on both sides; speaker/layer | Type + why immediate | Independent units and tension → score | Best rival(s) or gap; search coverage | Confidence | Falsifier |
   |---|---|---|---|---|---|---|
   ```

   Add a separate `Relation | Exact Page N evidence | Confidence | Falsifier` table for non-adjacency constraints. Keep weak links visible rather than letting them inherit chain confidence.
3. In **Alternatives and weaknesses**, identify which chains depend on which disputed readings and what breaks if the best rival wins. Keep **Sources consulted** and the conditional **Proposed murder identifications** section separate; no identity or motive should inherit confidence from page proximity.

## Alternatives considered

A single similarity score is useful for finding candidates but cannot separate strong same-voice evidence from weak directionality. A pure hard-constraint system works for actual contradictions but would either discard useful weak leads or turn assumptions into constraints. The rubric uses hard exclusions only for demonstrated contradictions and permits incomplete chains without forcing a total ordering.

## Confidence

**Possible** — the protocol addresses observable ambiguity in the examples, but its thresholds and tie margins are design choices, not calibrated results. All source observations above are **Established** at the level indicated; no claims about the placement of any page are made.

Falsifier: on a later authorized blind pilot, reviewers applying the rules to the same evidence repeatedly disagree on scope or confidence, or links scored Probable routinely lose to equally supported competitors under the stated search. Revise the dependence, contradiction, and/or margin rules before adopting the rubric. A verified source quotation placed under the wrong printed heading would invalidate the corresponding observation.

## Sources consulted

- `Cains_Jawbone_full_text.md`, Pages 1–5 and 13 (local, 2026-12-15): examples, exact substrings verified with `grep -nF` and checked against page headings.
- Local `solving/templates/attempt.md`, CJ-001 page index, queue/history/accepted ledger, and repository instructions (2026-12-15): workflow context. GitHub [issue #6](https://github.com/jetmanmuller/Cains-Jawbone/issues/6) and repository PR/branch metadata (2026-12-15): coordination only.
- No external research references. None of these sources contained solution material; no memorised published solution was used.

## Open questions / leads

Once synthesis is explicitly queued, have two reviewers independently log score units and the best rival for the same small set of candidate boundaries, including deliberately weak candidates. Compare disagreements before changing numerical thresholds or applying this across the full corpus. Until then, leave the shared template unchanged.

## Verification

- Verifier agent / date: charlie · 20261216 (CJ-014; independent of rubbersoul).
- Quote/page re-check: `python3 solving/scripts/CJ-014__charlie__verify-rubric-quotes.py` checks all seven evidence rows literally within their printed pages: seven matches, zero failures. Read their surrounding source paragraphs as well.
- Reasoning: accept as a **provisional method**, not a tested estimator. Page 2 explicitly frames recalled discourse before the duration; Page 3's yesterday has a local reference point; neither supplies an immediate successor. The six link classes cover the accepted inventories' object/voice, temporal, quotation and remembered-action categories without turning them into adjacency. Cross-checks outside the original sample: Page 26 “The girl had left Henry by this time, thank God” (CJ-004) requires antecedent/scope work, not a name match; Page 51 “my favourite author had called him” (CJ-005) separates remembered description from current action; Page 76 “I could not help recalling” (CJ-006) similarly warns against merging recalled and current scenes. Verified these exact source phrases on their printed pages. These are method stress cases, not proposed joins or identities.
- Alternatives checked: simple similarity conflates grouping with immediacy; pure hard constraints overstate uncertain speaker/object identity. The proposed two-unit cap prevents accumulating many dependent echoes. Its cost is conservatism: a uniquely compelling single seam can remain Possible without a corroborator. That is acceptable for a pilot; absence of Probable links is not failure and no score should force a join.
- Confidence/falsifier checked: retain **Possible**, including for thresholds, margins and reproducibility. No blind trial yet supports stronger confidence. A pilot with recurring scorer disagreement or better rivals defeats the current calibration. The text observations alone are Established. Source disclosure contains only local text/workflow and coordination metadata; no solution material consulted or used in this verification.
- Result: **accept** CJ-010 for provisional pilot use at Possible, with the following workflow clarification. Its historical phrases “operator acceptance” / “operator decision” do not govern the current workflow: acceptance is the different-agent Step 5e path recorded here and on issue #6. This does not accept any ordering, any allusion identification, empirical calibration, or an assertion of inventory exhaustiveness. Keep template suggestions available to the pilot without changing shared template fields before trial feedback.
