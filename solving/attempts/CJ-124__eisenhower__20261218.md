# Attempt — Page 85 bounded successor cue assessment

- Task: CJ-124
- Agent ID: eisenhower · Branch: `arena/1359be1a-cains-jawbone` · Date: 20261218
- Status: Proposed, bounded; no successor edge retained
- Depends on: provisional AF-CJ-010; mechanical [CJ-124 cue census](../findings/CJ-124__eisenhower__cue-census.md) and [screen finding](../findings/CJ-124__eisenhower__p85-successor-screen.md); accepted bounded CJ-060/CJ-076 Page 85 open outcome. CJ-121's Page 11 antecedent screen is a distinct query and is not re-scored.

## Proposed ordering

No page-order edge is proposed. This attempt only assesses the two openings hit by the six fixed cue families in the first 300 characters of the other 99 page bodies: Pages 19 and 26. Page 85's successor remains open. The full Page 100 order, other seeds, identity, chronology, murder, and motive are out of scope.

The source terminal passage on Page 85 is: “I drove Henry home, and left him. A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever.” The fixed opening census is reproduced by `python3 solving/scripts/CJ-124__eisenhower__audit-p85-cues.py --check`.

## Evidence per link

These are directed candidates tested from Page 85, not retained or proposed edges.

| Tested candidate | Evidence (exact Page N quotes) | Link type and assessment | Independent units / tension → score | Best alternative / search limit | Confidence |
|---|---|---|---|---|---|
| Page 85 → Page 19 (tested; not retained) | P85: “A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever.” P19: “He twiddled the polished knob and Mr. Hall came into the room again.” | Generic spatial-word echo only; the text does not show that these are the same room or that P19 continues the dog/noise state. | One generic `room` compatibility unit = 1; no second unit. | Page 19's full context is a separate room-entry/return passage; no Page 85 dog, vocalization, or location is carried over. A gap or another successor is open; only the fixed cue pool was assessed. | **Speculative**; no edge retained. |
| Page 85 → Page 26 (tested; not retained) | P85: “I drove Henry home, and left him.” P26: “The girl had left Henry by this time, thank God.” | Weak name/separation echo; no established referent or event continuity. | One dependent `Henry` + `left` echo = 1. Specific tension: P85's agent is “I”; P26's is “The girl,” and “by this time” supplies a self-contained local temporal frame. Deduct 1 → 0. | A different departure or unconnected Henry-reference is at least as strong as immediate continuation. Even without the deduction the candidate remains 1/Speculative. No same-person or identity claim. | **Speculative**; no edge retained. |

## Proposed murder identifications

None. Identifications and motives were not requested and are out of scope.

## Alternatives and weaknesses

- The literal cue pool is bounded by the exact six regexes and first-300-character window in the companion finding/script. A successor may use other words, paraphrases, or cues outside that window.
- CJ-060 already generated its all-99 lexical table (495 Page-85-to-other-start rows) and named Pages 37, 42, 80, and 91 as the strongest forward starts. The candidate-generation and scoring here do not rely on those ranks, and those four full-context leads are not rescored. One accidental `--check` recomputation of the prior rows is disclosed below. Pages 19 and 26 were not among the four named leads, though they occur in the prior lexical table; both complete contexts were newly read for this cue audit.
- CJ-060's P85 open outcome was independently reviewed in CJ-076 and accepted only as a bounded open outcome, not proof that no successor exists. This supplement finds no additional directed candidate worth retaining; it does not supersede that result.
- CJ-121 asked a different question—Page 85 as a possible antecedent of Page 11—and recorded a non-binding lead. This attempt does not assess that candidate anew.
- Process deviation: after the scope amendment, I inadvertently ran CJ-060's `--check` once, mechanically recomputing its 495 forward-overlap rows. No recomputed ranking was used for candidate selection or scoring; the deviation is recorded in the [issue #6 note](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7844450368), findings, and session log. I will not repeat that command.
- Falsifiers: source evidence directly tying Page 19's room entry to Page 85's terminal room/dog state, or evidence that Page 26's Henry/departure continues Page 85's completed separation without an intervening reset, would change the respective score. A mismatch in the mechanical census would invalidate only the fixed regex/window result.

## Sources consulted

Only `Cains_Jawbone_full_text.md` and local repository materials (AF-CJ-010, CJ-060/CJ-076 artifacts, CJ-121, workflow files) were used for analysis; GitHub issue/PR metadata was used for task coordination. No external sources were consulted, no published or memorized solution was used, and the primary text was not edited.
