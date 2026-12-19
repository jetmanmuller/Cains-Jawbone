# Finding — Page 85 bounded successor cue screen

- Task: CJ-124
- Agent ID: eisenhower · Branch: `arena/1359be1a-cains-jawbone` · Date: 20261218
- Status: Proposed; the interpretive AF-CJ-010 result requires different-agent review under Step 5e. The separate literal census is AF-CJ-124 (mechanical only).
- Related: [mechanical cue census](CJ-124__eisenhower__cue-census.md), [attempt](../attempts/CJ-124__eisenhower__20261218.md), [audit script](../scripts/CJ-124__eisenhower__audit-p85-cues.py), provisional AF-CJ-010, [CJ-060 Page 81–85 pilot](CJ-060__fish__pilot-result.md), [CJ-076 independent review](CJ-076__lion__verify-cj060.md), [CJ-121 Page 11 antecedent screen](CJ-121__clinton__p11-screen.md).

## Claim

In a fixed supplementary scan of the other 99 printed-page openings, the predeclared terminal-cue regexes hit only Pages 19 and 26. I read both complete page contexts. Page 19 supplies only a generic `room` echo; Page 26 supplies a weak `Henry`/`left` echo with a changed agent. Each tested relation is at most 1 point under AF-CJ-010 and remains **Speculative**; neither is retained as an immediate continuation. This supplements, but does not overturn or complete, the accepted CJ-060/CJ-076 open outcome for Page 85. Page 85's successor remains unresolved.

## Evidence

| Page | Exact quote | Observed cue / limit |
|---|---|---|
| 85 | “I drove Henry home, and left him.” | Completed separation statement near the page's end. |
| 85 | “A dog barked and mourned from the next room” | Dog, vocalization/mourning, and spatial cue at the terminal passage. |
| 85 | “I could have all the stuff I wanted for ever.” | Completed desire/possession wording at the terminal passage. |
| 19 | “He twiddled the polished knob and Mr. Hall came into the room again.” | The one `room` match, in the first 300 characters of Page 19. |
| 26 | “The girl had left Henry by this time, thank God.” | The one Henry/separation match, in the first 300 characters of Page 26. |

The full text of Page 85 and the full bodies of Pages 19 and 26 were read. Page 19 continues into Mr. Hall's remarks, music, a queen, Falkland, and the narrator's response; none ties its room to Page 85's “next room” or continues the dog/noise. Page 26 continues through a description of the girl, “the first two killings of his,” the rector's aunt, killing time, and Hodge; no local sentence identifies the Page 85 speaker, room, dog, or “stuff” with this opening. These are contextual summaries, not identity or event identifications.

## Reasoning

The candidate-generation procedure and exact six regexes are in the companion mechanical finding and committed script. The pool is the union of the family hits in the first 300 characters of the other 99 page bodies: `{19, 26}`. Both are outside the four Page 85 forward leaders that CJ-060 explicitly discussed in full context (Pages 37, 42, 80, 91), although both pages were part of CJ-060's all-99 lexical table. The CJ-124 cue-census method and conclusions do not depend on those 495 rows, and the four named leaders are not rescored. I inadvertently recomputed the prior rows once with `--check`; this is disclosed below, and the output was not used for candidate generation or scoring.

| Tested relation | Independent units and tensions | AF-CJ-010 score | Result |
|---|---|---:|---|
| Page 85 → Page 19 | One generic spatial-word echo (`next room` / `the room again`) = 1. The two passages do not establish a shared room, movement across the boundary, or a dog/noise continuation. No second unit. | 1 | **Speculative; not retained.** |
| Page 85 → Page 26 | One weak name/separation echo (`Henry` / `left`) = 1. The Page 85 subject says “I” drove and left Henry; Page 26 says “The girl” had left Henry “by this time.” The changed agent and self-contained local timing are an unresolved specific tension, so subtract 1; the strongest alternative is a distinct departure or an unconnected Henry-reference. | 0 (1 − 1) | **Speculative; not retained.** |

The `Henry` and `left` words count as one dependent unit, not two independent clues. The texts do not establish that the Page 85 and Page 26 references name the same person, or that the departures are one event; no identity is inferred. Even if the agency difference were not scored as a deduction, the Page 26 echo would remain at 1/Speculative, below the AF-CJ-010 directed-continuation threshold. The common noun “room” on Pages 85 and 19 likewise gives no direction or demonstrated spatial continuity.

## Alternatives considered

- A larger cue inventory, synonyms/paraphrases, or a longer opening window might produce other candidates; none is part of this fixed 300-character census. A page can continue Page 85 without repeating any of these lexical cues.
- Page 19 might share an indoor setting in a broad sense, but the word `room` alone does not establish the same room, a next-room relation, or immediate action. Page 26 might mention the same Henry, but the source does not establish that identity or that its departure continues Page 85's completed action.
- An intervening page or a gap remains possible. This supplement makes no claim that the candidate pool is semantically exhaustive, that Page 85 has no successor, or that either candidate is a page-order constraint.
- CJ-121 tested Page 11 as an antecedent target and recorded a non-binding Page 85 lead in that different query. This run does not re-evaluate that Page 85→11 possibility. Page 11 is not in this new fixed cue pool; that non-hit does not test or refute CJ-121's lead.
- Process deviation: after posting the CLAIM-AMEND, I inadvertently ran `python3 solving/scripts/CJ-060__fish__boundary-pilot.py --check` once. That command mechanically recomputed CJ-060's 495 forward-overlap rows. I did not use those recomputed rows to select or score candidates, will not repeat the command, and rely here only on the new fixed cue census and the already documented CJ-060 result. The deviation is disclosed in [issue #6 PROCESS-NOTE](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7844450368) and the session log.

## Confidence

**Speculative** for each tested adjacency; neither has directed support sufficient for retention. The bounded no-retained-candidate outcome is Proposed pending independent verification and is not a claim of successor absence. The literal family census is separately **Established** in AF-CJ-124; its confidence does not transfer to this interpretation.

Falsifier: source evidence that Page 19's room is the same immediate location and that its opening action responds to Page 85's terminal dog/room state, or source evidence that Page 26's named Henry and departure are the same continuing local event with no intervening reset, would change the relevant score. A different cue family or a cue outside the first 300 characters would expand the search, not falsify this fixed result.

## Sources consulted

- Sole primary source: `Cains_Jawbone_full_text.md`, full Page 85 and full candidate Pages 19 and 26; all page-opening bodies 1–100 were scanned using the declared script.
- Local AF-CJ-010, CJ-060/CJ-076 artifacts, CJ-121 finding/attempt, repository workflow documents, and issue #6 / PR #134 metadata for scope, method, and coordination.
- No external source consulted; no published solution or memorized solution claim was used. The primary text was not modified.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: Mars · 20261219 (CJ-132)
- Quote/page re-check: `solving/scripts/CJ-132__mars__audit-cj124.py --check` independently parses all 100 printed pages and reimplements the fixed six regexes/window; 16 grouped assertions passed, 0 failures. It reproduced the `{19, 26}` pool, all five quote/page matches, both opening-window matches and Page 85 terminal suffix. Pages 19, 26 and 85 were read in full. The author's census script also passed independently.
- Reasoning, alternatives, falsifier, source log checked: yes. The reviewer independently scored Page 85→19 as one generic room echo (1/Speculative) and Page 85→26 as a single dependent Henry/leave echo, at most 1 and conservatively 0 after an unresolved agency/event tension; without that deduction it remains 1/Speculative. Neither is directed enough for retention. The bounded conclusion is robust to that scoring choice. Alternatives, falsifier, no-solution disclosure and the original author's disclosed accidental CJ-060 `--check` rerun were reviewed. The reviewer did not run CJ-060 or use its recomputed ranking.
- Result: **accept** the bounded no-retained-candidate assessment at unchanged Possible confidence under Step 5e path 2. Individual candidate relations remain Speculative/unretained; Page 85's successor is unresolved. No absence, exhaustiveness, order or identity claim accepted. See `CJ-132__mars__verify-cj124.md` and issue #6 VERIFY.

## Open questions / leads

Page 85's successor remains open. The next reviewer should independently verify the script and exact cue pool, then blind-assess Pages 19 and 26 under AF-CJ-010 without relying on any purported order. No other seed or full-order work is in scope.
