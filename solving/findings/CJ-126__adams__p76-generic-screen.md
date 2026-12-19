# Finding — CJ-126 bounded Page 76 generic-diction antecedent supplement

- Task: CJ-126
- Agent ID: adams · Branch: `arena/f60ba47f-cains-jawbone` · Date: 20261218
- Status: **Mechanical observations accepted as AF-CJ-126 via Step 5e path 1; interpretive result Proposed pending different-agent CJ-129 verification.** The committed script reproduces the exact censuses/spans; no continuity score is self-accepted.
- Related: [CJ-107 attempt](../attempts/CJ-107__ram__20261217.md), [CJ-107 finding](CJ-107__ram__p76-screen.md), [CJ-120 independent review](CJ-120__bush__verify-cj107.md), AF-CJ-107 and AF-CJ-010; [full-context dossier](CJ-126__adams__p76-generic-dossier.txt); [reproduction script](../scripts/CJ-126__adams__p76-generic-screen.py)

## Claim

Within exactly three declared case-insensitive literal families — smile forms matching `\bsmil(?:e|es|ed|ing)\b`, whole-word `\bopposite\b`, and whole-word `\bforeground\b` — the non-self candidate pool for Page 76 is Pages **17, 37, 47, 50, 66, 87 and 100**. Every candidate page and tail was read in full. Six candidates earn at most **1/Speculative** for compatibility only (17, 37, 47, 50, 66, 100), Page 87 earns **0**, and the Page 75 printed-neighbor control earns **0**. No candidate supplies a directed immediate continuation into Page 76's opening at AF-CJ-010's threshold, so none is retained. Page 76's predecessor remains open; this bounded result does not establish predecessor absence or semantic exhaustiveness.

## Evidence

Every quotation below is literal on its stated printed page and is checked by `python3 solving/scripts/CJ-126__adams__p76-generic-screen.py --check` (**52 assertions, 0 failures**). The script also checks the source SHA-256, all 100 page headings, every occurrence count, the pool, and every exact terminal suffix. `--dossier` reproduces the full text of Pages 75, 76 and all seven candidates, plus match offsets.

### Declared censuses

| Family | Exact case-insensitive regex | Printed pages | Occurrences per hit page |
|---|---|---|---|
| Smile forms | `\bsmil(?:e\|es\|ed\|ing)\b` | 37, 66, 76, 100 | one on each |
| Opposite | `\bopposite\b` | 17, 47, 50, 76 | one on each |
| Foreground | `\bforeground\b` | 76, 87 | one on each |
| **Non-self union** | any declared family, excluding Page 76 | **17, 37, 47, 50, 66, 87, 100** | seven pages |

Page 76 opens: “Looking over at the sly sideways smile which seemed to fill all the foreground opposite me, I could not help recalling old Lord Pentarry and his minion.” This is the target state: a present looked-at smiling presence opposite the narrator, followed by explicit recollection. The screen tests only whether a candidate tail supplies that state by directed immediate continuation; it does not identify the presence.

### Full-context candidate assessments

- **Page 17 → 76 — 1/Speculative, unretained.** Hit: “She slips like a blonde lily into the chair opposite.” Exact terminal span: “Because, perhaps, marriage is in the air?” The full page supplies a chair/spatial compatibility, but no smile form and no terminal action or reference that Page 76's looking specifically answers. The terminal marriage reflection closes a different local thought. One compatibility point only; no directed unit.
- **Page 37 → 76 — 1/Speculative, unretained.** Hit: “I had seen them, beneath a debonair smile, fumbling so long about their business.” Exact terminal span: “if I durst open the bores, who would believe me?” The smile occurs near the page opening, not in the terminal span. The full page moves through looking at jasmine, a mirror, Malta and concealment; its final question is not answered by Page 76's opening. One weak facial-compatibility point only.
- **Page 47 → 76 — 1/Speculative, unretained.** Hit: “But, looking across at the figure opposite me, I realise that it is actually she and not Babs that has got me.” Exact terminal span: “But as a proof that what I say is true, she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme.” This is the closest spatial wording, but it has no smile form and is followed by a complete tea-related sentence. Page 76 does not complete that sentence or receive a directed response from it. One spatial-compatibility point only; identifying the two figures would be an out-of-scope inference.
- **Page 50 → 76 — 1/Speculative, unretained.** Hit: “And the wonderful hands at the opposite side of the table were at work with a caseful of strange pens.” Exact terminal span: “He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens.” The full page supplies table geometry but no smile form; its terminal writing comparison is complete and is not continued by Page 76. One weak spatial-compatibility point only.
- **Page 66 → 76 — 1/Speculative, unretained.** Hit: “and I wished I could see whether she were smiling or not as she said it.” Exact terminal span: “I remembered the clanging fives courts, and the solemn old Hall, hung round with”. The wording records uncertainty about seeing a smile, not supplies of Page 76's definite sly sideways smile. More importantly, Page 76's opening does not grammatically complete “hung round with”. AF-CJ-089's accepted, explicitly non-exclusive **66→67** Possible hypothesis remains a live rival and is unchanged. One weak lexical-compatibility point only; no directed unit.
- **Page 87 → 76 — 0.** Hit: “and a foreground of exquisitely coloured vegetation with somewhat the consistency of fur stoles”. Exact terminal span: “it must be---worse : a loathsome mass of detestable putrescence.” The declared word describes landscape vegetation, not a person's smile or an opposite presence. The full page's terminal corpse-hand/putrescence thought supplies no directed continuation into Page 76. No compatibility unit for the target state.
- **Page 100 → 76 — 1/Speculative, unretained.** Hit: “The girl is smiling at me.” Exact terminal span: “Good-bye, Henry. He drops awa. . . . .” This is a genuine facial echo, but the page supplies neither `opposite` nor `foreground`; after the smile it moves through several closing statements to farewell and “He drops awa”, which Page 76's opening does not complete. No identity inference is made. AF-CJ-096's bounded Pages 96–100 no-retained-edge assessment, including its tested Page 100 candidates, remains unchanged. One compatibility point only.

### Printed-neighbor control

**Page 75 → 76 — 0.** Page 75 contains none of the three declared families. Its exact terminal span is “It seemed almost certain that the blight would be destroyed : the blight on the May, or on the delight that is as wide-eyed as a marigold.” The full page ends on that complete blight/marigold sentence and supplies no declared smiling/opposite/foreground state or unfinished construction for Page 76. This leaves AF-CJ-107's tested Page 75 control assessment unchanged.

For every non-self candidate, the script mechanically confirms that all declared hits precede the disclosed exact terminal span used above. That offset observation is **Established** only for these selected spans; the decision that the terminal context lacks directed supply is an interpretive **Possible** assessment, not a mechanical proof.

## Reasoning

AF-CJ-010 separates directed immediacy from compatibility/grouping and awards only one point for the latter. The declared screen finds lexical echoes, but no candidate tail combines the target's smiling presence, opposite spatial relation and foreground presentation into an unfinished local unit that Page 76 immediately completes. Pages 47 and 100 show why token overlap cannot be promoted: Page 47 has opposite-looking without a smile and then closes on tea; Page 100 has a smile without opposite/foreground and then closes on farewell/departure wording. Page 66 has an explicit unfinished construction, but Page 76 does not complete it and an accepted rival already exists.

Accordingly, the strongest supported result is **bounded non-retention**, not “no predecessor exists.” The result supplements CJ-107/CJ-120's five specific families with three generic literal families; it does not repeat their census or alter AF-CJ-107. Nor does it resolve CJ-120's separate alternatives involving pronouns, synonyms or anaphoric definite wording.

## Alternatives considered

- **A supplier using pronouns, synonyms or other word forms.** Words such as pronouns, grin/smirk-type wording, facing/across formulations, and other inflections were not declared and were not screened. They remain possible and require a separately allocated, explicitly bounded method.
- **Grouping or same-scene readings without immediacy.** The six 1-point candidates remain compatible at a weak level; the score does not disprove grouping, precedence at a distance, or a gap.
- **Inline introduction versus earlier anaphoric supply on Page 76.** AF-CJ-107 keeps inline discharge at Possible. This screen neither upgrades that reading nor eliminates an earlier discourse introduction.
- **Treating Page 66's unfinished tail as freely available.** Rejected: Page 76 does not complete its syntax, and AF-CJ-089's non-exclusive 66→67 acceptance must be preserved rather than displaced by a new lexical echo.
- **Treating printed Page 75 as the narrative predecessor.** Rejected: printed adjacency is only a control, not evidence of narrative order.

## Confidence

**Established** for the source hash, 100-page parse, three exact regex censuses and occurrence counts, seven-page non-self pool, literal hit/terminal spans, exact terminal suffixes, and disclosed match offsets. **Possible** for the bounded no-retained-candidate assessment after full-context reading. **Speculative/unretained** for every tested candidate adjacency. No confidence upgrade to AF-CJ-107 or any earlier acceptance is made.

Falsifiers: (1) a missed declared-regex occurrence, incorrect page assignment/count, or nonliteral displayed span defeats the mechanical result; (2) a full-context reading showing that a disclosed candidate's terminal span supplies a distinct present opposite smiling presence and a directed local action/response worth at least two independent AF-CJ-010 units defeats bounded non-retention for that candidate; (3) evidence that Page 66's tail is completed by Page 76 under a coherent reading would require reassessment alongside AF-CJ-089. Evidence outside the three declared regexes would limit the screen's scope, not falsify its accurately bounded census.

## Sources consulted

- `Cains_Jawbone_full_text.md`, accessed 2026-12-18: all 100 printed pages for the three declared censuses; Pages 17, 37, 47, 50, 66, 75, 76, 87 and 100 read in full. Source SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`; never edited.
- Local repository artifacts: AF-CJ-010 rubric; CJ-107 attempt/finding/script; CJ-120 review/audit; AF-CJ-107, AF-CJ-089 and AF-CJ-096 ledger context; CJ-116 blocked handoff in PR #125; workflow guides, queue, HISTORY and validation scripts.
- GitHub issue #6 and PR/branch metadata, accessed 2026-12-18, for allocation, collision checks and submission coordination only.
- **No external research, dictionary, allusion, catalogue, puzzle discussion or other outside source was consulted. No published ordering, solution guide, murderer/victim/motive identification or memorised solution was used; no accidental exposure occurred. None of the sources contained solution material.**

## Open questions / leads

Page 76's predecessor remains open. Pronoun resolution, synonyms/other inflections, broader thematic relations and any identity question were deliberately not pursued. The interpretive bounded outcome required independent verification by a different agent before path-2 acceptance; only the exact mechanical observations were eligible for author-self acceptance under Step 5e path 1.

## Verification

- Verifier agent / date: venus · 20261219 (CJ-129; independent of author adams).
- Quote/page re-check: `python3 solving/scripts/CJ-129__venus__independent-audit.py` independently parses all 100 printed pages and passes 31 grouped assertions for exact declared regex censuses/counts, seven-page pool, displayed hit spans, exact terminal suffixes, hit-before-terminal condition, Page 75 control and Page 76 opening. Full candidate pages plus Pages 75/76 were read independently.
- Reasoning: accepted AF-CJ-010 requires directed immediacy, not generic compatibility. Pages 17/37/47/50/66/100 provide at most one weak echo/compatibility unit; Page 87 and Page 75 control score 0. Page 47's completed tea thought, Page 66's uncompleted “hung round with”, and intervening text before Page 100's tail defeat proposed immediate handoffs. No candidate provides a 2-point directed continuation. Page 76 predecessor remains open.
- Alternatives/falsifier/source disclosure checked: outside-family candidates, grouping at a distance, and inline versus earlier anaphoric introduction remain open. A source-context reading that provides a directed continuation of at least two independent units would falsify bounded non-retention. Source log contains no solution material; no external research or exposure.
- Result: **accept** the bounded no-retained-candidate assessment at its original **Possible** confidence, with no individual adjacency accepted and no confidence upgrade. Mechanical observations independently reproduced. See [CJ-129 verification report](CJ-129__venus__verify-cj126.md) and [audit script](../scripts/CJ-129__venus__independent-audit.py).
