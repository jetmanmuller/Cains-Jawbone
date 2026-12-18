# Finding — Independent verification of CJ-121 Page 11 bounded antecedent screen

- Task: CJ-122
- Agent ID: kennedy · Branch: `arena/5366de2c-cains-jawbone` · Date: 20261218
- Status: Proposed; bounded accept of CJ-121 result with original Possible confidence unchanged
- Related: [CJ-121 attempt](../attempts/CJ-121__clinton__20261218.md); [CJ-121 finding](CJ-121__clinton__p11-screen.md); [CJ-121 source script](../scripts/CJ-121__clinton__p11-screen.py); [AF-CJ-010](CJ-010__rubbersoul__continuity-rubric.md); AF-CJ-042 (accepted Possible, non-exclusive Page 41→93); AF-CJ-101 (Page 41→84 unretained rival)

## Claim

I independently reproduced CJ-121's declared Tier A/Tier B censuses, Tier C final-200-character Henry sweep, 31-page non-self candidate pool, and displayed page excerpts. After reading the full candidate pages and reassessing their tails against Page 11 under AF-CJ-010, I retain CJ-121's bounded conclusion: no candidate reaches the rubric's directed-continuation threshold, and no page is retained as Page 11's predecessor. This accepts neither predecessor absence nor semantic exhaustiveness; the tested links remain unretained and Page 11 remains open.

## Evidence

All textual quotes below are exact short excerpts from `Cains_Jawbone_full_text.md` at the printed page specified. `solving/scripts/CJ-122__kennedy__audit-cj121.py` independently parsed the 100 headings, re-derived the declared censuses/pool, and checked candidate-table anchors/endings, Page 11 spans, and the rival boundary quotations: **108 assertions, 0 failures**. The author's `python3 solving/scripts/CJ-121__clinton__p11-screen.py --check` also passes **96 assertions, 0 failures**; that run is supplementary, not the independent reproduction.

The independent full-page censuses reproduce the Tier A results: eleven families hit Page 11 only (`“Ravager”`, `“Orchard”`, `“capstan”`, `“tuned and broken”`, `“short legs”`, `“almost pups”`, `“Grundy”`, `“Sapphic”`, `“queer old Dean”`, `“second dog”`, `“cast up”`); `“de Quincey”` hits Pages 11 and 76 only. Tier B reproduces the nine published pools, including the stem-style WEEP/TEARS/EMOTIONAL family (which also catches “Weeps” on Page 13 and “weeping” on Page 32). Tier C finds Henry in each listed tail among Pages 2, 5, 16, 21, 36, 44, 47, 78, 85, 91, 94, 100. Their union, minus Page 11, is exactly 31 pages: 2, 5, 10, 13, 16, 20, 21, 22, 28, 32, 36, 37, 40, 41, 43, 44, 47, 51, 61, 67, 72, 76, 78, 82, 84, 85, 91, 94, 95, 98, 100. The audit checks every displayed candidate-row excerpt against its named page and confirms the exact ending used in the row.

| Candidate → 11 | Literal seam evidence (Page N) | Independent AF-CJ-010 reassessment |
|---|---|---|
| 2 → 11 | P2: “Where was Henry?” / “Would he appreciate?” | 1, Speculative: weak Henry-presence echo, answered within P2 (“he was standing by her”); no directed response. |
| 5 → 11 | P5: “Henry ... was plying his intended fifth”; tail “that irritated me beyond endurance.” | 0: Henry is present and the tail closes on irritation about another person's talk. |
| 10 → 11 (printed control) | P10: “till I could have howled”; “My mistress wore them”; final question about tiring of her | 1, Speculative: animal-adjacent/master–mistress grouping only; no seam unit. |
| 13 → 11 | P13: “Henry was now stooping over the other body”; “But one never knew.” | 0: Henry is present in the episode; the page ends on a closed uncertainty. |
| 16 → 11 | P16: “Should I make an effort and go back to Henry? He was ready to love.” | 1, Speculative: weak absence/return question echo; its lover relation and available Henry do not supply the advice situation. |
| 20 → 11 | P20: “We have circled and circled till we have arrived home again, we two.” | 1, Speculative: weak return echo only; a closed quoted line, not a directed continuation. |
| 21 → 11 | P21: “succeeded at last in making friends with Henry”; “And he was not so far wrong.” | 0: Henry is present; closed tail. |
| 22 → 11 | P22: “He always talked to me about murder”; “I was banished and slept miserably with Flora.” | 1, Speculative: animal/master and murder-talk grouping; no directed bridge or identity established. |
| 28 → 11 | P28: “blind-tooled on the green”; “You might not hear of her again.” | 0: “blind” describes book tooling, not an injured companion; tail closes on a different woman. |
| 32 → 11 | P32: “Henry had also gone to-day”; tail “My job might prove him right.” | 1, Speculative: internal Henry-absence compatibility, but tail shifts to an unnamed person's view of the narrator's job. |
| 36 → 11 | P36: “Henry was always made up too. He had buried the corpse; only the eyes showed.” | 0: completed past recollection; no pending seam state. |
| 37 → 11 | P37: “I realised that I would have to do something”; tail “who would believe me?” | 0: the intended action is mid-page; the ending is a separate concealment suspicion. |
| 40 → 11 | P40: “the Irishman’s malapropism”; tail “I did not linger to pay court to her.” | 0: embedded tale/malapropism is not a carried Ireland report; departure closes the page. |
| 41 → 11 | P41: “it was still the first dog”; open tail “... and bath and a Social Hall” | 0: the shared dog/training motifs do not overcome the open verse-list tail; AF-CJ-042 accepts P41→P93 as Possible/non-exclusive (“And pipes for closets all over, and cutting the frames,” P93), while AF-CJ-101 records P41→P84 unretained. The watch-interval alternative is not needed for this result. |
| 43 → 11 | P43: “Emotional stuff”; tail “thicks the lusty breathing of the sun.” | 0: aside plus quoted-verse ending, no directed continuation. |
| 44 → 11 | P44: “What would he do? ... But I was wrong.” | 1, Speculative: a weak question/self-correction echo; the immediate antecedent is the second wife’s brother, and the supposed answer remains unprovided. CJ-042 also scored this pair 1; no upgrade. |
| 47 → 11 | P47: “Henry does not like it at all”; tea-brand close “Special Orange Supreme.” | 0: passing Henry remark; closed joke, no support for the advice state. |
| 51 → 11 | P51: “I would have to go slow”; “I pick out some low person for my dearest friend.” | 0: the first phrase is interior; the ending is quoted verse. |
| 61 → 11 | P61: “one could really almost weep at his morbid mistrust of sheep.” | 0: generic emotional reaction to Dickens’s animals, closed tail. |
| 67 → 11 | P67: “should I merely weep?”; “In the end I carried on as usual.” | 1, Speculative: a weak weeping/decision echo, resolved on P67 and not a directed response. |
| 72 → 11 | P72: “Those emotional times were trying to us all”; “It was called Savage Conqueror.” | 0: emotional phrase is at the head, not a seam cue; ending closes a novel discussion. |
| 76 → 11 | P76: “Tools must be tooled in the de Quincey sense”; tail “I would have to think it over.” | 1, Speculative: shared author-name and deliberation are weak compatibility; different proposition, no continued quotation, and a deferential rather than directed ending. |
| 78 → 11 | P78: “must, as Henry said, learn the hateful art, how to forget. Yes, I would have to learn that.” | 1, Speculative: Henry-advice theme, but the lesson differs and is closed within P78. |
| 82 → 11 | P82: “He was the third dog I had had in London”; tail “with all the cold weight of my certainty.” | 0: named pet context, closed image, no supported match to Page 11's speaker. |
| 84 → 11 | P84: “What would I do now, if the other leaned across”; tail “She is delightful.” | 1, Speculative: weak hypothetical-question echo, answered within P84 and not about Henry's advice. |
| 85 → 11 | P85: “I drove Henry home, and left him. A dog barked and mourned from the next room”; final clause “I could have all the stuff I wanted for ever.” | 1, Speculative: strongest structural lead (Henry separation plus mourning dog beside Page 11's “there was no need ... to weep” and dog frame), but dog/narrator identity and a directed response are unproved; P85 closes on satisfaction. Preserve as a lead, not an edge. |
| 91 → 11 | P91: “as if Henry had been playing about with this exhibit. I would have to take steps.” | 1, Speculative: weak Henry/action compatibility; surmise and a decided course, not a demonstrated advice response. |
| 94 → 11 | P94: “And Henry was waiting for me.” | 0: the tail makes Henry present/awaiting, against the Page 11 counterfactual absence reading. |
| 95 → 11 | P95: “Because I had decided what to do”; “I told him all” | 0: decision and report are already complete, not a pending request for advice. |
| 98 → 11 | P98: “Whom should I trust with that?”; “like a bruise on the breast of the evening.” | 1, Speculative: generic counsel-question echo, with different object and a closed scenic ending. |
| 100 → 11 | P100: “Good-bye, Henry. He drops awa. . . . .” | 1, Speculative: Henry departure is weak compatibility, outweighed by the strongly closing farewell cadence; no immediate response identified. |

Independent count: fourteen candidates receive at most one compatibility/grouping point (Pages 10, 16, 20, 22, 32, 44, 67, 76, 78, 84, 85, 91, 98, 100); the remaining seventeen receive zero. This matches the author's 14/17 tally, although I lower Page 2 from 1 to 0 and raise Page 67 from 0 to 1. Both adjustments reflect the same bounded principle—Page 2's Henry-presence question is answered internally, while Page 67's explicit weeping choice is a weak echo despite being resolved there—and neither changes the no-candidate-at-threshold result. No page is retained.

Page 11's seam evidence itself is literal: Page 11 opens “If Henry had been there he could have told me what to do,” then supplies “His great voice, tuned and broken at the capstan bar”; within the opening paragraph it says “my true friend Ravager,” “since we was almost pups,” “my short legs,” and “there was no need for me to weep.” The first sentence is syntactically complete and the page opens in prose. The particular report/allusion is also stated there: “the Grundy Sapphic of yesterday” and “de Quincey that murders in Ireland did not count.” These observations support a self-contained opening, not a proof that no earlier page is needed.

## Reasoning

I independently parsed each printed page and reproduced all published token-family hits and the exact union pool. I then read all 31 pool pages in full (printed Pages 2, 5, 10, 13, 16, 20, 21, 22, 28, 32, 36, 37, 40, 41, 43, 44, 47, 51, 61, 67, 72, 76, 78, 82, 84, 85, 91, 94, 95, 98, 100), with special attention to the entire boundary tails and every table excerpt. Each proposed relation remains at most compatibility/grouping or has a specific closure/state mismatch; none shows a Page-11-specific response, syntactic completion, or required referential bridge. The tally correction above is conservative and does not change the outcome.

The strongest lead is Page 85, but its evidence is not enough for adjacency: it ends with Henry being left at home, a dog “bark[ing] and mourn[ing] from the next room,” then the narrator's satisfaction “for ever” (Page 85). Page 11's opening does supply a dog frame and says “there was no need ... to weep” (Page 11), but no text identifies the Page 85 dog with the Page 11 speaker or makes the latter's opening a response to the former. The lead remains Speculative, unretained, and a useful later test target.

Page 41 provides the most tempting rival because it mentions the “first dog” and “my husband’s training” (Page 41), but ends mid-list (“... and bath and a Social Hall,” Page 41). Its accepted Page 93 continuation begins “And pipes for closets all over, and cutting the frames” (Page 93; AF-CJ-042, Possible and non-exclusive); the different P41→P84 alternative is unretained (AF-CJ-101). This supports rejecting 41→11 as the displayed list continuation without relying on the ambiguous watch interpretation. Page 11 begins continuous prose, not a continuation of the list.

The report that Page 41→93 is non-exclusive is essential: verification does not turn it into a unique page placement. AF-CJ-027's Page 12→13 accepted seam is not implicated by this screen. No character, dog, place, allusion-source, murderer, victim, motive, full order, or chronology is identified.

## Alternatives considered

- **Treating Tier A's mostly page-unique vocabulary as universal predecessor absence:** rejected. These are declared lexical carriers only. Generic or differently phrased antecedents can be missed.
- **Promoting Page 85→11:** rejected. It is the strongest structural resemblance in this pool, but no directed transition or dog/narrator identity is in the text excerpts checked; its confidence remains Speculative.
- **Promoting Page 41→11 on “first dog”/“second dog” and training/teaching echoes:** rejected. The page ends in a live verse-list quotation with the accepted Possible 41→93 rival, and the Page 11 opening is prose. The watch interpretation is not required for this rejection.
- **Using Page 2's Henry question as a seam:** not retained. Page 2 answers “Where was Henry?” with “he was standing by her”; any move to Page 11's counterfactual would require an unshown state/scene change and is only a weak name/question echo.
- **Raising Page 44, Page 78, or Page 98 from general thematic parallels:** rejected. Page 44's “he” belongs to the second-wife's brother question and closes “But I was wrong” (Page 44); Page 78 closes the lesson “learn that” (Page 78); Page 98's trust question shifts to “May” and ends in scenery (Page 98). None states Page 11's advice request.

## Confidence

**Established** for the independent printed-page parse, declared census outputs, 31-page pool, and checked quote/page membership (script reproduces these). **Possible** for the bounded no-retained-candidate outcome, unchanged from CJ-121; the numerical scores are triage judgments under AF-CJ-010, not probabilities. Every individual candidate adjacency remains **Speculative** at most and unretained. No claim of exhaustive semantic search or predecessor absence is accepted.

Falsifier: an omitted page with a declared-family hit; a displayed excerpt that does not occur on its stated page; a candidate tail whose full local context actually supplies an unresolved Page 11-specific decision/referent and a directed immediate response; or evidence from Page 11 itself that positively identifies a particular screened tail as its immediate incoming context. A direct textual identification of the Page 85 mourning dog with Page 11's narrator would require reassessing that candidate, but by itself would still not establish immediate adjacency.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (sole primary source; local; read-only). All 31 candidate pages were read in full; audit checks all displayed table anchors and boundary-ending excerpts.
- Local repo materials: CJ-121 attempt/finding/script/session log; AF-CJ-010; AF-CJ-042 and AF-CJ-101; CJ-022/CJ-023 only as background; issue #6 and PR #132 metadata for coordination.
- No external sources consulted. No solution material, published page order, murderer/victim identification, or memorized published solution was used. Nothing consulted contained solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: kennedy · 20261218 (different from author clinton)
- Quote/page re-check: `python3 solving/scripts/CJ-122__kennedy__audit-cj121.py` — 108 assertions, 0 failures; independently reparses all 100 page headings, reproduces 12 Tier A and 9 Tier B family pools, Tier C Henry tail list and the union pool, and checks all candidate-row spans/endings plus P11, P41/P93, P85 and ledger-rival references. Author script `--check`: 96 assertions, 0 failures.
- Reasoning, alternatives, falsifier, source log checked: full 31 pages re-read, candidate table independently rescored, Page 85 structural lead and Page 41→93/41→84 alternatives reviewed; source log contains no external material; falsifier and lexical/exhaustiveness limits preserved. The tally remains fourteen 1-point candidates and seventeen 0-point candidates; I lower P2 from 1 to 0 and raise P67 from 0 to 1, both documented above. No result changes and no candidate reaches 2.
- Result: **accept (bounded)** — independent censuses, pool, displays and no-retained-edge conclusion are confirmed at the author's unchanged Possible confidence. The two score-level disagreements are recorded; no adjacency, exhaustiveness or absence claim is accepted.

## Open questions / leads

- Page 11's predecessor remains open; the bounded census does not prove absence.
- Page 85→11 remains the strongest Speculative lead in the pool but was not retained. Any future test should not assume the dog is the same entity as Page 11's speaker.
