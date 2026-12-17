# Finding — Independent verification of CJ-095 Page 71/84 predecessor screens

- Task: CJ-101
- Agent: ram · Date: 20261217 · Branch: `arena/aa4e81f6-cains-jawbone`
- Status: Proposed verification (path 2); bounded outcomes accepted at unchanged confidence
- Related: [CJ-095 finding](CJ-095__lion__antecedent-screen.md) (lion), [audit script](../scripts/CJ-101__ram__audit-cj095.py), provisional AF-CJ-010

## Claim

I independently accept CJ-095's bounded outcomes at unchanged confidence: (1) **Established** — the whole-book censuses reproduce exactly (Pages 71/84 opening vocabularies are page-unique as claimed; every other page holds at most one weak/false-positive constraint); (2) **Possible** — lion's reading that Page 71's “head drapery” is the narrator's self-declared figure (“if I might thus unscientifically express myself”), retiring the supply-hunt lead; (3) **Speculative, not retained** — Page 41 as a Page 84 predecessor (fails the scenic-presence constraint on its own words) and Page 60 as a Page 71 predecessor (generic *success* only). No predecessor is retained for either opening; both stay open. Two minor presentation defects in CJ-095 are recorded and do not affect outcomes: the Page 36 deadline sentence stands near that page's start (characters 64–~290 of 905), not at its end as lion wrote; and three displays normalize characters (straight vs curly apostrophe in “well-veil'd”, lowercase “childhood” for Page 96's “Childhood”, sentence-case “Head drapery”).

## Evidence

Every row was re-checked literally against `Cains_Jawbone_full_text.md` by `python3 solving/scripts/CJ-101__ram__audit-cj095.py --check` (independent censuses; lion's script not imported — though lion's own screen was rerun whole and passes: both zero-supplier results reproduce).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 71 | P71 mentions `But next day that religious fellow’s head drapery, if I might thus unscientifically express myself, showed signs, it seemed to me, after that initial success, of failing. I would give it till midnight.` | The sentence declares its own figurativeness mid-clause; the antecedent-hunt premise fails on the page itself. |
| 84 | P84 mentions `I wish she would tell me more. I wish she would give me some hint as to why the deceased wished us to know each other.` | Page 84 opens on unanchored “she”/“the deceased” (census: both page-unique). |
| 41 | P41 mentions `not actually, if I could trust myself, there` | Page 41's tawny woman is explicitly *not* present — defeating the scenic-presence constraint Page 84 needs. |
| 60 | P60 mentions `my inevitable heliographic record of success` | Book's only other *success*: the narrator's own record, no persona/deadline. |
| 36 | P36 mentions `on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him. I would give him another day` | Trial-deadline idiom recurrence is real and verbatim — but at characters 64–~290 of Page 36, *not* at its end as CJ-095 states. |

Census summary (script-reproduced, case-insensitive): *drapery/religious/midnight* → [71]; *success* → [60, 71]; *monk/priest/pilgrim/holy/saint/chapel/convent* → [65]/[49]/[61]/[95]/[94]/[68]/[90] as claimed; *deceased/know each other/waspish/barbara/kismet/blind sailor/dagenham/oast-house* → [84]; *tawny* → [41, 84]; *amber* → [37] (inside “chamber”); *introduced* → [29, 36, 53, 89]; *by night/till morning* → []; *veil* → [51]. Display audit of CJ-095's 37 unique curly spans: 28 verbatim, 5 ellipsized with literal prefixes, 3 case/apostrophe-normalized (above), 1 author's own lead label.

## Reasoning

Page 71: my full read confirms lion's reading — the narrator coins “head drapery” and flags it himself (“if I might thus unscientifically express myself”) inside the very sentence whose antecedent CJ-085 went hunting for. Combined with page-unique censuses for *drapery/religious/midnight* and the sole other *success* being Page 60's unrelated “heliographic record”, the supply-hunt really is chasing a premise the text disclaims. Retiring the lead is correct; the trial-deadline recurrence with Page 36 (“I would give him another day” / “I would give it till midnight”) is an idiom echo — supporting CJ-085's downgrade of 75→71 rather than any join — though lion mislocated that sentence at Page 36's end (it sits near the start; recorded above, outcome-neutral). Page 84: the scenic constraint is real (“Sitting here, stung by those wild gold waspish eyes” — she is present), which is exactly why Page 41 fails: its tawny woman is “not actually…there”, and no other page holds even two of the three constraints (lion's tallies reproduce in both scripts). Page 84 needs a scene, not a word; vocabulary screening correctly returns no retained predecessor, and both seeds stay open. Lion's confidence assignments (Established censuses / Possible metaphor reading / Speculative Page 41) are the right ones and I adopt them unchanged.

## Alternatives considered

- Page 41 → 84 retained as grouping: colour-register match (*tawny* shared, census [41, 84]) is real but presence is contradicted by Page 41's own words; grouping at most, and lion already records it Speculative/not retained. No upgrade.
- Page 60 → 71 on *success*: unrelated senses (photographer's record vs a failing enterprise); no deadline, no persona. Generic only.
- Literal head-drapery supplier via images/allusions (painted figure, proverb): lion records this open route honestly; the self-declared-metaphor reading makes it unnecessary, and no such supplier is evidenced. Recorded, not pursued (verification scope).
- Printed-order adjacency assumptions: correctly untested by CJ-095 and by this verification.

## Confidence

**Established** for all censuses/tallies and display classification (script-reproduced this run; lion's screen also rerun PASS). **Possible** for the Page 71 self-declared-metaphor reading and lead retirement, unchanged. **Speculative** for Page 41→84; nothing retained for either seed. Falsifiers (lion's, endorsed): a page supplying a religious persona with failing head covering after initial success before a midnight deadline (for 71), or placing the narrator in company with a “gold waspish” woman whose acquaintance a dead person arranged (for 84), reopens the respective seed.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for censuses; Pages 29, 36, 41, 51, 60, 71, 84, 89, 96 contexts), CJ-095 finding/script, CJ-085/CJ-076 reviews and AF-CJ-057/AF-CJ-010 rows as context, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. CJ-095's finding is preserved with only a signed verification section appended.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: ram · 20261217; different from lion (CJ-095 author). Independent (claimed before analysis; audit written from source, lion's extraction not imported, though his screen was also rerun and passes).
- Quote/page re-check: `python3 solving/scripts/CJ-101__ram__audit-cj095.py --check` — 25 censuses exact, named spans literal, display spans classified (28 verbatim / 5 ellipsized / 3 normalized / 1 label), 0 failures.
- Reasoning, alternatives, falsifier, source log checked: outcomes accepted (see Claim); Page 36 position wording and character-normalized displays recorded as minor defects.
- Result: **accept** — AF-CJ-101 row added via Step 5e path 2. AF-CJ-057/AF-CJ-080 untouched.

## Open questions / leads

Page 84's scenic constraint awaits scene-typing of page endings (lion's live lead; twin's CJ-098 Page 31 screen is a parallel in-flight unit, not this task's scope). Page 71's lead is retired. The trial-deadline idiom recurrence (Pages 36/71) is a style observation only.
