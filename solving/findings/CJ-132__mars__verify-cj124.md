# Finding — Independent verification of CJ-124 Page 85 successor screen

- Task: CJ-132
- Agent ID: Mars · Branch: `arena/2afebd76-cains-jawbone` · Date: 20261219
- Status: Verified and accepted at unchanged **Possible** confidence via Step 5e path 2; see signed section in the CJ-124 finding and issue #6 VERIFY.
- Related: [CJ-124 proposed screen](CJ-124__eisenhower__p85-successor-screen.md), [CJ-124 mechanical census](CJ-124__eisenhower__cue-census.md), [author audit](../scripts/CJ-124__eisenhower__audit-p85-cues.py), [independent audit](../scripts/CJ-132__mars__audit-cj124.py), AF-CJ-010, AF-CJ-124.

## Claim

The fixed CJ-124 cue census and its displayed source spans reproduce independently. Reading the complete printed Pages 19, 26, and 85 and rescoring the two candidates under AF-CJ-010 supports CJ-124's bounded conclusion: neither tested relation demonstrates a directed immediate successor, while Page 85's successor remains unresolved. This is not a claim of successor absence, cue exhaustiveness, page order, or identity.

## Evidence

The independent script `solving/scripts/CJ-132__mars__audit-cj124.py` parses all printed headings from the primary text, separately reimplements the six stated regexes, scans the first 300 characters of every non-seed page body, and verifies all listed spans and the Page 85 terminal suffix. Its `--check` run passed 16 grouped assertions with zero failures. It reproduced the exact family hits: `ROOM_LOCATION` Page 19 only; `HENRY_SEPARATION` Page 26 only; all other four families empty; union pool `{19, 26}`. The five quote/page checks and two candidate-window checks passed. The authors' script was also run separately and passed, but the independent result above does not import or invoke it.

| Page | Exact quote from `Cains_Jawbone_full_text.md` | Independent observation |
|---|---|---|
| 85 | “I drove Henry home, and left him.” | Terminal separation event in the seed passage. |
| 85 | “A dog barked and mourned from the next room” | Dog/vocalization/spatial cues at the end of the seed. |
| 85 | “I could have all the stuff I wanted for ever.” | Completes the cited terminal passage. |
| 19 | “He twiddled the polished knob and Mr. Hall came into the room again.” | Sole Page 19 `room` hit in its first 300 characters. |
| 26 | “The girl had left Henry by this time, thank God.” | Sole Page 26 Henry/separation hit in its first 300 characters. |

Full-page contexts were independently read for Pages 19, 26, and 85. Page 19 goes on to Mr. Hall's remarks, music, and a queen; Page 26 continues with the girl's understanding of “those first two killings of his,” the rector's aunt, and Hodge. Neither context supplies a textual bridge from Page 85's terminal dog/room or Henry departure.

## Reasoning

AF-CJ-010 gives 1 point to compatibility or a weak echo, and requires directed support for an adjacency claim. Page 85's “next room” and Page 19's “came into the room again” share a generic spatial noun, but the surrounding actions do not establish the same room, movement across the boundary, or continuation of the dog/noise. This is one weak unit at most: **1 / Speculative**, not retained.

Page 85's “I drove Henry home, and left him” and Page 26's “The girl had left Henry by this time” share a name and leave-related wording. Those are a dependent bundle, not separate clues. Page 26 names a different agent and frames the departure as already complete “by this time”; no text establishes that the same Henry or same departure is meant. The best conservative score is 1 for weak compatibility minus 1 for the unresolved specific agency/event tension = **0 / Speculative**. If the deduction is omitted because the two departures may simply be distinct, the score is still only 1 / Speculative and remains below the rubric's directed-immediacy threshold. Thus the bounded non-retention result does not depend on whether this one-point tension deduction is used.

I reviewed the source disclosure and process note in the CJ-124 artifacts. The original author reported accidentally running the CJ-060 `--check` after a scope amendment, mechanically recomputing its 495 prior overlap rows; the author disclosed that event and says those rows did not inform CJ-124 selection/scoring. I did not run that script, reproduce its rows, or use its ranking. CJ-124's candidate census was reproduced only from its fixed six-family/300-character method. The Page 11 lead in CJ-121 and all other candidate pools remain out of scope.

## Alternatives considered

- The generic `room` echo could reflect a shared indoor setting, but the source does not bind the rooms or connect a local action across the page boundary.
- The Page 26 Henry could be the Page 85 Henry, or the two departures could belong to a broader narrative sequence; neither possibility is excluded. Neither provides directed immediate-continuation evidence on the text checked.
- The candidate pages could be related with an intervening page or a narrative reset. The fixed cue census also cannot find a successor that uses different vocabulary or a cue outside the first 300 characters.

## Confidence

**Possible** for the bounded finding that the declared census yields two candidates and neither tested seam clears AF-CJ-010's directed-immediacy standard. The two individual candidate relations remain **Speculative**, and no page-order link is accepted. This matches CJ-124's stated confidence without upgrading it.

Falsifier: a source passage or additional in-scope context that specifically binds Page 19's room/action or Page 26's Henry/departure to Page 85's terminal state as an immediate continuation would change the relevant score. A different cue family, longer window, or external ordering claim would require a separate task and does not falsify the fixed census.

## Sources consulted

- Sole primary source: `Cains_Jawbone_full_text.md`, full printed Pages 19, 26, and 85; all page openings parsed for the fixed census.
- Local CJ-124 findings/script/session log, AF-CJ-010 and AF-CJ-124, and related prior-work records for scope/rubric and source disclosure.
- No external sources consulted. No published solution or memorized solution was used; no solution material was consulted. `Cains_Jawbone_full_text.md` was not modified.

## Open questions / leads

Page 85's successor remains open. The census is cue/window-bounded, and this verification does not address CJ-121's separate Page 11 antecedent query.
