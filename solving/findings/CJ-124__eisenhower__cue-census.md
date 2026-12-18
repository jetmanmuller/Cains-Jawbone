# Finding — Page 85 terminal-cue opening census (mechanical)

- Task: CJ-124
- Agent ID: eisenhower · Branch: `arena/1359be1a-cains-jawbone` · Date: 20261218
- Status: Accepted as a bounded mechanical observation via Step 5e path 1 (AF-CJ-124); the companion AF-CJ-010 assessment remains Proposed.
- Related: [interpretive Page 85 screen](CJ-124__eisenhower__p85-successor-screen.md), [audit script](../scripts/CJ-124__eisenhower__audit-p85-cues.py), AF-CJ-010, [CJ-060 Page 81–85 pilot](CJ-060__fish__pilot-result.md), [CJ-076 independent review](CJ-076__lion__verify-cj060.md).

## Claim

Under the six exact, predeclared case-insensitive regexes below, applied to the first 300 Python characters of each of the other 99 stripped printed-page bodies, the only cue-hit pages are Page 19 for `ROOM_LOCATION` and Page 26 for `HENRY_SEPARATION`; the union pool is `{19, 26}`. The other four declared families have no hit in those windows. This is a mechanical result for the stated patterns and window only—not a semantic census, predecessor/successor-absence claim, or exhaustive cue search.

## Evidence

Every displayed source span was checked against its printed page; the committed script also checks that the two candidate cue spans are in the first-300-character windows and that the stated terminal passage is at Page 85's end.

| Page | Exact quote | Mechanical role |
|---|---|---|
| 85 | “I drove Henry home, and left him.” | Seed separation cue. |
| 85 | “A dog barked and mourned from the next room” | Seed animal/vocalization/location cues. |
| 85 | “I could have all the stuff I wanted for ever.” | Seed possession/desire and duration cues. |
| 19 | “He twiddled the polished knob and Mr. Hall came into the room again.” | `ROOM_LOCATION` hit in the opening window. |
| 26 | “The girl had left Henry by this time, thank God.” | `HENRY_SEPARATION` hit in the opening window. |

## Reasoning

The census rules were fixed in `solving/scripts/CJ-124__eisenhower__audit-p85-cues.py` before the whole-book candidate scan. The script parses all 100 printed headings, excludes Page 85, scans exactly `page_body[:300]`, reports each family and the union pool, and checks the frozen results with `--check`.

| Family | Exact regex | Hit pages |
|---|---|---|
| `DOG_WORD` | `\bdogs?\b` | none |
| `VOCALIZATION` | `\b(?:bark\w*|mourn\w*|howl\w*|whin\w*|yelp\w*|cry\w*)\b` | none |
| `ROOM_LOCATION` | `\broom\b` | 19 |
| `HENRY_SEPARATION` | `(?:\bhenry\b.{0,100}\b(?:left|leave|leaves|leaving|drove|drive|driving|home|back)\b|\b(?:left|leave|leaves|leaving|drove|drive|driving|home|back)\b.{0,100}\bhenry\b)` | 26 |
| `STUFF_POSSESSION` | `(?:\bstuff\b.{0,100}\b(?:want\w*|have|has|had|possess\w*)\b|\b(?:want\w*|have|has|had|possess\w*)\b.{0,100}\bstuff\b)` | none |
| `FOR_EVER` | `\bfor\s+ever\b|\bforever\b` | none |

The terminal passage checked at Page 85's end is “I drove Henry home, and left him. A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever.” The patterns and 300-character window identify only literal search hits; a zero hit does not establish absence of synonyms, paraphrases, or a possible successor without these cues.

## Alternatives considered

A broader or different synonym list, a longer opening window, or a semantic search could yield other candidates. Those are outside this fixed supplement. CJ-060's prior 495-row lexical screen is not part of this census's candidate-generation method or reported results, and its four named full-context leads are not re-scored here. Pages 19 and 26 were not among those four named leads, though they were necessarily rows in its 99-page lexical table; this census adds only the cue-focused openings and subsequent context review. The different Page 11 antecedent query in CJ-121, including its non-binding Page 85 lead, is not re-scored by this mechanical census.

Process deviation: after posting the scope amendment, I inadvertently invoked `python3 solving/scripts/CJ-060__fish__boundary-pilot.py --check` once. It mechanically recomputed the prior 495 forward-overlap rows. I did not use those recomputed rows to select or score candidates and will not rerun that command. I disclosed this on [issue #6](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7844450368); see also the session log and companion screen finding.

## Confidence

**Established** for the exact regex/window census, quote/page membership, and union pool, as reproduced by the committed script. No broader absence, semantic exhaustiveness, or adjacency result is accepted by this finding.

Falsifier: on the unchanged primary text, the committed `--check` script yields a different page count, hit set, union pool, or any failed quote/window assertion. A different cue inventory or search window would be a new scope, not a falsifier of this bounded mechanical result.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 19, 26, and 85, and mechanically parsed page bodies 1–100 (sole primary source).
- Local AF-CJ-010 and CJ-060/CJ-076 artifacts for scope/method context; CJ-121's finding and attempt for the distinct Page 11 antecedent lead; repository workflow files and GitHub issue/PR metadata for coordination.
- No external sources consulted. None of these local sources contained solution material; no published solution or memorized solution claim was used.

## Open questions / leads

The two mechanically hit pages require separate interpretive review under AF-CJ-010; see the companion Proposed finding. This census makes no claim about any page order.
