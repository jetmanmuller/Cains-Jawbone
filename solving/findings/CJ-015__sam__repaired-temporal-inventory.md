# Finding — Repaired page-by-page temporal inventory, Pages 1–100

- Task: CJ-015 — Repair CJ-007 temporal inventory
- Agent ID: sam · Branch: arena/5de9cb71-cains-jawbone · Date: 20261216
- Status: Proposed overall; mechanical literal/page-check claim accepted as AF-CJ-015 (semantic completeness still needs independent review)
- Related: repairs the proposed CJ-007 inventory (challenged in CJ-012); CJ-001 index (accepted); CJ-003–CJ-006 inventories and CJ-010 rubric (proposed). No ordering, character identification, or murder claim is made.

## Repair summary

This is a corrected, page-by-page copy of the proposed CJ-007 inventory, not a new chronology. I replaced the 38 spans reported as non-literal by the CJ-012 audit with exact source substrings (or tighter exact snippets where ellipses/line wraps had made a span non-literal), and added the omitted Page 96 morning phrase. The previous finding remains unchanged. The script `solving/scripts/CJ-015__sam__verify-repaired-temporal-inventory.py` checks every quoted table span against its printed page with exact, unnormalized substring matching and checks Page 96 coverage.

The Page 96 source contains the phrase “take castor oil in the morning” (`Cains_Jawbone_full_text.md`, Page 96). The added entry records only the explicit time-of-day wording inside the quotation; it does not infer the time of the surrounding scene.

## Claim

The repaired inventory contains exact, page-bounded quotations for every quoted temporal span it lists, and includes the previously omitted Page 96 phrase “take castor oil in the morning.” This is an evidence-only correction; it does not assert a page order or identify a murderer or victim.

## Evidence

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 96 | “take castor oil in the morning” | The source contains an explicit time-of-day phrase inside a remembered quotation; the repaired Page 96 inventory now records it. |
| 96 | “How vividly, whenever I adventure on stew now” | The existing Page 96 evidence also records a deictic present expression on the same printed page. |

The strict script checks all 464 quoted table spans, page headings 1–100, and the Page 96 morning entry against `Cains_Jawbone_full_text.md`.

## Reasoning

The CJ-012 audit identified 38 non-literal quote strings and one omitted Page 96 morning marker. The affected entries were compared with their printed page bodies; apostrophes and excerpt boundaries were corrected to literal substrings. Where ellipses or a verse line break made a quoted span non-contiguous, the replacement is a shorter exact phrase or an expanded exact source span. The new script then checks exact string membership without typography or whitespace normalization. This establishes quotation occurrence and Page 96 inclusion, not semantic completeness of every temporal marker.

## Alternatives considered

The prior CJ-007 inventory’s categories and scope notes are retained unless the quote needed repair; this task did not reclassify markers or re-read the 100-page inventory as an independent semantic audit. For the Page 96 phrase, the quotation says “in the morning,” but it describes the remembered medicine-taking rather than dating the surrounding scene. It is therefore recorded as quotation/time-of-day evidence, not as the scene’s time.

"Explicit" here means wording that itself denotes time, duration, sequence, age, or a named day/date. Context alone is not converted into a marker. Ordinals that merely count objects ("the third dog", "the second point") and bare age adjectives ("old", "young") are not counted as temporal markers; where the source uses an ordinal or an age adjective to locate an event in time, it is included and explained. The prior lexical sweep's modal "may", its matches on "old", and its object-counting ordinals are treated as false positives (see §4).

Completeness is a judgment, not a theorem: the predecessor reports a full manual read of all 100 pages, and this repair adds the specific omitted Page 96 marker identified by CJ-012. The inherited claim that the inventory captures every explicit marker remains **Probable and unverified**; an additional qualifying temporal expression absent from its page section would falsify completeness for that page. Exact occurrence of listed quotes is tested separately by the strict script.

## Repair method

1. Ran `solving/scripts/CJ-012__toby__audit.py` against the original inventory; it reported 38 spans that were not literal source substrings and flagged Page 96 “morning”.
2. Rechecked each affected page in `Cains_Jawbone_full_text.md`. For apostrophe and typography differences, used the source’s exact spelling. For excerpt ellipses or quoted verse line breaks, shortened or expanded the excerpt to a contiguous exact source span.
3. Added the exact Page 96 phrase “take castor oil in the morning” to the existing quotation/category evidence on that page.
4. Ran the new strict verifier, which does not normalize punctuation or whitespace and checks each table quote against only its stated printed page.

The inherited scope rules and page-local inventory follow. Its prior manual review is inherited evidence (CJ-007, challenged before this repair); this file is ready for fresh independent review rather than claiming its own semantic completeness.

## Method

1. Read all 100 page sections in full, in order.
2. Used warmgun's 532-candidate lexical sweep as a recall aid, then reclassified each candidate in context.
3. Added markers the vocabulary missed, including phrases built from ordinary nouns ("the hour", "petit déjeuner", "in the forenoon", "my name month", "closing day in Potsdam") and markers embedded in quotations.
4. Verified every quoted span against the page body with a page-bounded exact-substring check; the script used for this check is `solving/scripts/CJ-007__sgtpepper__verify-temporal-quotes.py`.
5. Kept the source's spellings and punctuation, including "to-day", "to-night", "petit déjeuner", and accented forms.

## Category key

- **Present** — deictic present: "to-day", "now", "this morning", clock times, meals.
- **Past** — deictic past: "yesterday", "the night before", "that day", "the day before".
- **Future** — prospective: "next day", "henceforth", "till midnight", "soon".
- **Duration** — intervals: "a fortnight", "six hours", "a few minutes", "for ever".
- **Age / stage** — life-stage anchors: "when I was ten", "as a tiny toddler".
- **Day / date** — named days and calendar or historical dates: "St. Wigbert's day", "1597", "the third of February".
- **Sequence** — connectives and aspectual markers: "then", "afterwards", "before", "after", "while", "once", "already", "yet", "never", "again".
- **Quotation** — temporal wording inside a quoted or alluded passage; the scope note identifies the layer.

## Confidence and falsifier

**Established** — the quoted spans in this repaired inventory occur literally in the printed page sections identified by their headings, and the Page 96 marker is present; the committed strict verifier reproduces these checks. **Probable (inherited, not newly established)** — the inventory is semantically complete across all 100 pages, based on the predecessor’s reported page-by-page manual review plus this repair.

Falsifier: any listed quote that the strict script cannot find verbatim on its specified page falsifies the literal-span claim; a further explicit temporal expression within the defined scope, found on a source page but absent from that page’s inventory, falsifies semantic completeness for that page.

## Sources consulted

- `Cains_Jawbone_full_text.md` (repository primary source), Pages 1–100, accessed 2026-12-16; used only to correct page-bounded quotations and add the Page 96 phrase.
- Repository artifacts `CJ-007__sgtpepper__temporal-marker-inventory.md`, `CJ-012__toby__audit.py`, and the CJ-012 session log; used to identify and reproduce the specific repair scope.
- No external sources consulted. No solution material was consulted.

## Verification

No independent reviewer has verified this finding in this run. The author-run mechanical check is `solving/scripts/CJ-015__sam__verify-repaired-temporal-inventory.py`; its current result is 100 source pages, 100 inventory pages, 464 literal quote spans checked, Page 96 morning phrase present, zero failures. This check supports only literal/page coverage, not semantic completeness.

## Open questions / leads

An independent agent should review completeness and classifications across all pages. In particular, re-scan for further explicit temporal expressions rather than relying only on exact-match verification of this inventory.

## Per-page inventory

### Page 1

| Exact wording | Type | Scope / note |
|---|---|---|
| “to-day is the day”; “so much to-day” | Present | The narrator's current day is marked twice; the second occurrence confirms the same deictic centre. |
| “since it flew so nimbly for the dead old man” | Sequence / past | "Since" anchors the pen's last use to an undated prior event; no calendar date is supplied. |

### Page 2

| Exact wording | Type | Scope / note |
|---|---|---|
| “I plunged for the last time” | Sequence / finality | Marks the last occasion of a repeated action; no date. |
| “Then I took them in” | Sequence | Narrative "then", continuing the immediate action. |
| “the writer had strangely died to-day” | Present | Death reported as happening on the narrator's present day; the referent of "the writer" is not identified on this page. |
| “they continued this wretched course three or four days” | Duration | Inside recalled/quoted wording; the CJ-003 inventory also treats this as recalled. Not anchored to the narrator's now. |
| “before it was quite filled up” | Sequence | Temporal/aspectual "before" within the same recalled sentence. |

### Page 3

| Exact wording | Type | Scope / note |
|---|---|---|
| “At my meeting with Clement yesterday” | Past | The meeting is placed on the day before the narration's present. |
| “at the end of less than a week” | Duration / future | A prospective interval within Clement's plan; not a calendar date. |
| “for ever” | Duration / unbounded future | “the glorious stuff galore for ever.” |
| “all the week she thought of her” | Duration | Recalled song-like wording; not anchored to the narrator's present. |
| “many a month” | Duration | Same recalled register; hyperbolic interval. |
| “And then there was a forgotten line” | Sequence | Narrative "then". |
| “never came nor was heard of there again” | Sequence / negation | "Never" and "again" mark the absence of return; no date. |

### Page 4

| Exact wording | Type | Scope / note |
|---|---|---|
| “now that this piled abomination is actually before me”; “there seems to be now a hole” | Present | Two occurrences of present "now" in the same scene. |
| “intent to buy the day’s buttonhole” | Present | "The day's" is the current day, not a separate date. |
| “once saw Henry taking the part of Lesurques” | Past | "Once" = on a former occasion; undated. |
| “Perhaps he has already tumbled in” | Sequence / aspect | "Already" marks completion relative to the speaker's assumption. |

### Page 5

| Exact wording | Type | Scope / note |
|---|---|---|
| “my doctor uncle in the war” | Historical period | A period reference ("the war"); the text does not date it here. |

### Page 6

| Exact wording | Type | Scope / note |
|---|---|---|
| “had finally let me down” | Sequence | "Finally" after a period of efficacy; no interval specified. |
| “When I was ill, I was put there” | Age / stage | Temporal clause locating a childhood illness; undated. |
| “I used of course to have nightmares” | Habitual past | "Used to" marks a repeated past state, not a point in time. |

### Page 7

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had gone to sleep the night before” | Past | The night before the narration's present. |
| “after rereading Typhoon” | Sequence | "After" the rereading; immediate sequence. |
| “It had always struck me”; “I had always found Conrad unreadable” | Habitual past | Two occurrences of "always" marking repeated past experience. |
| “Now was the hour when Charles Victor Hugo Renard-Beinsky had risen untimely” | Present | Present "now" plus "the hour", a specific moment. |
| “wading out over the coal dust in the morning” | Present / time of day | "In the morning" locates the action. |
| “Someone had advised me, a few days before” | Past | A short interval before the present. |

### Page 8

| Exact wording | Type | Scope / note |
|---|---|---|
| “I knew I ought to have the body as long as possible” | Duration | A desired maximum interval, not a clock marker. |
| “At last I was satisfied” | Sequence | "At last" marks the end of a process. |
| “Guido looked his last to-day on the sausage place” | Present / death idiom | "To-day" is explicit; "looked his last" is a death idiom. |
| “Later she was wearing the same bow” | Past / sequence | "Later" is relative; the text does not say how much later. |
| “and that time he found them and trimmed the left end” | Past / sequence | "That time" = on that occasion; the demonstrative points back to the same scene. |
| “Then he turned what he was holding a bit”; “Then he twiddled the black knobby thing” | Sequence | Two consecutive "then" markers in the same action sequence. |

### Page 9

| Exact wording | Type | Scope / note |
|---|---|---|
| “just came to me” | Past / immediacy | "Just" = a moment ago. |
| “The bell again” | Sequence / repetition | "Again" marks a repeated occurrence. |
| “when I was returning after a fortnight’s absence” | Past / duration | A temporal clause plus a fortnight's interval; the return is undated. |
| “during which my assistant Charles Day had deputised” | Duration | "During which" spans the absence. |
| “Let us work while it is yet Day ; for the Knight cometh when no man can work.” | Quotation | Blackboard text; the temporal wording belongs to the quoted sentence, not directly to the narrator's scene. |

### Page 10

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then came Hyacinth’s day” | Sequence / named day | "Then" plus a named day (not a calendar date). |
| “when he remembered” | Sequence | Temporal clause; the content of the memory is not dated. |
| “it was too late for Jasmine’s day at any rate” | Sequence / named day | "Too late" relative to the named day; not clock time. |
| “They went back two days” | Duration | A two-day interval. |
| “had begun to tire of her already” | Sequence / aspect | "Already" marks an earlier-than-expected onset. |

### Page 11

| Exact wording | Type | Scope / note |
|---|---|---|
| “where he cast up blinded that night” | Past | A specific past night. |
| “which were always good to me” | Habitual past | "Always" marks repeated conduct. |
| “since we was almost pups” | Sequence / past | "Since" an undated starting point. |
| “just at the end of the second dog” | Sequence | "Just" plus the end of an ordinal dog-sequence; not a clock marker. |
| “After all the Grundy Sapphic of yesterday” | Past / sequence | "Yesterday" is the explicit anchor; "after all" is concessive, not separately temporal. |
| “used not to happen” | Habitual past | Repeated past negation. |
| “when the queer old Dean was alive” | Past | Temporal clause; the Dean's lifetime is the interval. |

### Page 12

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then I fumbled two aspirin tablets” | Sequence | Narrative "then". |
| “now I came to consider it” | Present | Present "now" within the reflection. |
| “But a softer fellow” | Contrast | The contrast is set against the preceding description; no explicit temporal connective is needed. |
| “But then I suddenly remembered the words of the poet” | Sequence | "Then" plus "suddenly"; the verse that follows has no explicit time marker. |

### Page 13

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then against a possible invasion of my privacy” | Sequence | Narrative "then". |
| “Henry was now stooping over the other body” | Present | Present "now". |
| “a conduit dating from 1597” | Historical date | The date belongs to the conduit, not to the narrated action. |

### Page 14

| Exact wording | Type | Scope / note |
|---|---|---|
| “for the first time I heard clearly” | First occurrence | Marks the first moment of auditory clarity. |
| “Then seeing, or thinking he saw, his mistake” | Sequence | "Then" marks the immediate reaction. |
| “How we had laughed that day in the hay field” | Past | "That day" is a specific remembered day; not dated. |
| “when John sat on the buttered rolls” | Sequence | Temporal clause within the remembered scene. |

### Page 15

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now, I considered” | Present | Present "now". |
| “it would be coming of age hours” | Future / duration | A future ceremonial interval; not a clock time. |
| “if the B.B.C. ever took it up” | Future / hypothetical | "Ever" in a hypothetical future. |
| “On that very day, I recalled” | Past | "That very day" anchors the recalled lightning deaths. |
| “when they were both struck by lightning” | Past | Temporal clause within the recalled event. |

### Page 16

| Exact wording | Type | Scope / note |
|---|---|---|
| “She had met him after the explosion” | Past / sequence | "After" the explosion; the explosion is not dated here. |
| “when it became a question of dinner” | Sequence | Temporal clause; "when" is sequential, not a clock time. |
| “into the clear soup at supper” | Meal / time of day | "At supper" anchors the caterpillar image to the evening meal. |
| “The old days” | Past / nostalgic | A generalised past, not a specific date. |
| “At last the two little horrors ceased” | Sequence | "At last" closes a repeated noise. |

### Page 17

| Exact wording | Type | Scope / note |
|---|---|---|
| “visiting the Moon for the first time to-day and just the first” | Present / first occurrence | "To-day" and "for the first time" coincide; "just the first" reinforces the ordinal. |
| “I remember I once received seven pounds of Lapsang” | Past | "Once" = on a former occasion; undated. |

### Page 18

| Exact wording | Type | Scope / note |
|---|---|---|
| “I have never met any really wicked person before” | Past / negation | "Never" and "before" bound the narrator's experience up to the present. |

### Page 19

| Exact wording | Type | Scope / note |
|---|---|---|
| “Yesterday he got in another of his own kind” | Past | Explicit day before the narration's present. |
| “Mr. Hall came into the room again” | Sequence / repetition | "Again" marks a repeated entrance. |
| “couldn’t possibly have gone on beyond to-day” | Present | "Beyond to-day" sets a limit at the current day. |
| “she had only just come to Falkland” | Past / immediacy | "Only just" marks a very recent arrival. |

### Page 20

| Exact wording | Type | Scope / note |
|---|---|---|
| “Next day I would have to pay for all I had had” | Future | "Next day" is prospective from the scene's now. |
| “for all I would have later” | Future | "Later" is an unbounded future interval. |
| “they went off together, or at least on that same day” | Past | "That same day" anchors the couple's departure to a previously mentioned day. |
| “my waking, my strong tea, and my first pill” | Present / routine | "Waking" and the morning routine locate the sequence; "first pill" is an ordinal within the routine. |
| “We have circled and circled till we have arrived home again” | Sequence | "Till" marks the endpoint of a repeated circuit. |

### Page 21

| Exact wording | Type | Scope / note |
|---|---|---|
| “Afterwards I brought in my rough old friend Calabar Bean” | Sequence | "Afterwards" follows the confrontation. |
| “this on the very day when I had proved digitalis purpurea” | Past | "On the very day" plus "when"; the day is not otherwise dated. |
| “Already he felt that I was leading him” | Sequence / aspect | "Already" marks an earlier-than-expected state. |

### Page 22

| Exact wording | Type | Scope / note |
|---|---|---|
| “He always talked to me about murder” | Habitual past | "Always" marks repeated conversation. |
| “And that day he told me it was the birthday of a good one in prison” | Past / named occasion | "That day" plus a birthday; the birthday is not dated. |
| “It was quite late when he came back with her” | Past / time of day | "Quite late" is a vague clock-free time. |
| “when I first set eyes on her” | Past / first occurrence | Temporal clause plus "first". |

### Page 23

| Exact wording | Type | Scope / note |
|---|---|---|
| “how popular everything to do with the Wimpole Street singer is just now” | Present | "Just now" = at the present moment. |
| “The thought of that evening in the Left Luggage Office parches me” | Past | "That evening" is a specific remembered evening. |

### Page 24

| Exact wording | Type | Scope / note |
|---|---|---|
| “Next day I saw that my suspicions of Caroline had been well-founded” | Future / sequence | "Next day" relative to the preceding scene. |
| “I had always thought” | Habitual past | "Always" marks a long-standing belief. |
| “before there was any constraint between them” | Past / sequence | "Before" an undated relational change. |

### Page 25

| Exact wording | Type | Scope / note |
|---|---|---|
| “When was it? Why, to-day, if I mistook not.” | Past / present | The speaker asks for the date of a remembered event and answers with the present day. |
| “to think of to-day, and the ages continued henceforward” | Present / future | "To-day" plus "henceforward" and the plural "ages"; a philosophical time frame, not a dated sequence. |
| “It was at the former that I woke to consciousness that morning” | Past / time of day | "That morning" is the explicit anchor; "the former" refers back to a preceding option. |
### Page 26

| Exact wording | Type | Scope / note |
|---|---|---|
| “The girl had left Henry by this time” | Past / relative | "By this time" locates the departure relative to the scene's present. |
| “for a moment of understanding” | Duration | A brief interval; the nearby “first two” counts killings rather than clock time and is excluded. |
| “Killing time, yes. I was doing that.” | Idiom | The idiom denotes passing idle time; it supplies no measurable interval. |

### Page 27

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had seen, day after day, every sunlit or night obscured detail” | Duration / repetition | "Day after day" marks repeated observation; "night" is the contrasting condition. |
| “the funny old house I had visited so many years ago” | Past / duration | "So many years ago" is deliberately vague. |
| “when he was only six” | Age / stage | A childhood age anchor. |
| “one morning on which I had wanted to go out for a walk” | Past / time of day | A specific, undated morning. |
| “would hear this time” | Present / relative | "This time" marks the current occasion, contrasted with an earlier one. |

### Page 28

| Exact wording | Type | Scope / note |
|---|---|---|
| “I have had very little experience of it myself up to the present” | Present | "Up to the present" closes the span of experience. |
| “I have only been married once” | Past | "Once" marks a single occurrence. |
| “I had never married, and scarcely felt like beginning now” | Past / present | "Never" plus present "now". |
| “It was the tenth edition, of 1917” | Historical date | The date attaches to the edition, not necessarily to the narrated scene. |
| “Not a woman had entered as yet” | Past | "As yet" marks the state of affairs up to the moment. |
| “since the woman was not yet dead” | Past / aspect | "Yet" marks an expected but unrealised event. |

### Page 29

| Exact wording | Type | Scope / note |
|---|---|---|
| “It had always been my habit to rise with the lark” | Habitual past | "Always" marks a standing habit. |
| “if there was one going up at about nine” | Present / clock | "At about nine" is a clock approximation. |
| “I first arranged with Flora” | Sequence | "First" marks the initial arrangement in a sequence. |
| “at breakfast” | Present / meal | A meal-time anchor. |
| “Then with whetted appetite” | Sequence | Narrative "then". |
| “after an unsatisfactory visit to the spareroom” | Sequence | "After" the visit. |
| “On that day---and indeed I was well inspired” | Past | "On that day" anchors the gardening action. |

### Page 30

| Exact wording | Type | Scope / note |
|---|---|---|
| “We commiserate pass into the night” | Time of day | "Into the night" marks the transition to night. |
| “Then I try her out” | Sequence | Narrative "then". |

### Page 31

| Exact wording | Type | Scope / note |
|---|---|---|
| “I remembered how I had listened for the same sound on that awful night in Paris”; “swallowed by the night” | Past / specific night | Two night references: the remembered Paris night and the general darkness that swallows the two. |
| “when I did not know what I know now” | Past / present | "When" frames the past ignorance; "now" is the present knowledge. |
| “And again, in this very place” | Sequence / repetition | "Again" marks a return of circumstance. |
| “A friend in the nick of time” | Idiom | The idiom denotes timely arrival; no clock time. |

### Page 32

| Exact wording | Type | Scope / note |
|---|---|---|
| “Gainsborough had gone out to-day”; “Henry had also gone to-day” | Present | Two explicit occurrences of "to-day" in the same scene. |
| “now I came to think of it” | Present | Present "now". |
| “after his meeting with Clément yesterday” | Past / sequence | "After" a meeting placed on "yesterday". |
| “Henceforth I ask not good fortune” | Future | "Henceforth" opens a new period from the present. |
| “I had woken that morning pleasantly near the sea” | Past / time of day | "That morning" is the anchor. |
| “at yesterday’s capricious place of appointment” | Past | "Yesterday's" possessive points to the previous day's appointment. |

### Page 33

| Exact wording | Type | Scope / note |
|---|---|---|
| “I always pay my debts” | Habitual / quotation | Inside the letter being read; "always" belongs to the letter's voice. |
| “a woman, dead the same day” | Past / same-day | "The same day" links the letter's writer to a death; the absolute day is not given. |
| “I had yours but yesterday” | Past | "But yesterday" = only the previous day. |
| “though dated the third of February” | Historical date | The letter's date; not converted into a scene date. |
| “I have already let you know I am still alive” | Sequence / aspect | "Already" and "still" mark the letter's claim about the present. |
| “I don’t think he ever said any more” | Past / negation | "Ever" in a negative recollection. |

### Page 34

| Exact wording | Type | Scope / note |
|---|---|---|
| “pretending to be wicked and being really good all the time” | Duration | "All the time" = continuously, in the hypothetical. |
| “I wondered if he had ever been an innocent child” | Past / negation | "Ever" in a negative hypothesis. |
| “Bills should always be met squarely” | Habitual | "Always" is a general rule, not a dated event. |
| “Now with a leer, he emitted sounds” | Present | Present "now". |
| “even then I had not made up my mind” | Past | "Then" refers to a preceding moment. |

### Page 35

| Exact wording | Type | Scope / note |
|---|---|---|
| “For this time being, Henry was drawing towards a close” | Present / duration | "This time being" marks the current phase. |
| “it seemed impossible for him to ultimately escape them” | Future | "Ultimately" is an unbounded future. |
| “While the flying squad had surrounded the house” | Simultaneous past | "While" marks overlap between the surround and the locals' movement. |
| “If he who so tragically killed his King, ever reached here at all” | Past / hypothetical | "Ever" in a counterfactual past. |

### Page 36

| Exact wording | Type | Scope / note |
|---|---|---|
| “on the morning after I had introduced him to the person most concerned” | Past / sequence | "The morning after" the introduction; the preceding "yet" is contrastive, not temporal. |
| “I would give him another day” | Future / duration | "Another day" is a prospective interval. |
| “At eleven in the forenoon little Mavis Kitchener came” | Present / clock | An explicit clock time plus "forenoon". |
| “I spent an hour I could ill afford” | Duration | A one-hour interval. |
| “that she whose bidding I then did” | Past | "Then" refers to the earlier arrangement. |

### Page 37

| Exact wording | Type | Scope / note |
|---|---|---|
| “This time, of course, the male incarcerated” | Present / sequence | "This time" contrasts with an earlier occasion. |
| “young Alexander had sent him up the night before” | Past | "The night before" the previous day. |
| “Then I glanced at the rococo mirror” | Sequence | Narrative "then". |
| “soon after birth” | Past / sequence | "Soon after birth" is an early-life interval. |
| “never, save during that week in Malta” | Past / duration | "Never" plus "during that week"; the week is undated. |
| “when I met Ronald Firbank” | Past | Temporal clause within the Maltese week. |

### Page 38

| Exact wording | Type | Scope / note |
|---|---|---|
| “I was feeling better already” | Present / aspect | "Already" marks a change completed before the present. |
| “that tragic fortnight at Southend” | Past / duration | A fortnight-long episode; undated. |
| “as I stabbed once” | Past / repetition | "Once" marks a single action. |

### Page 39

| Exact wording | Type | Scope / note |
|---|---|---|
| “After all, in all my life with him, I had only had one coat” | Past / duration | "All my life" is a life-span interval; "after all" is concessive. |
| “He said this was his last day” | Past / finality | "Last day" marks a final occasion. |
| “they were two all for that year” | Past / calendar | "That year" is a year-frame; the year is not identified. |

### Page 40

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now that I was approaching journey’s end” | Present | Present "now" plus a spatial metaphor for ending. |
| “Her spelling was different and it was long ago” | Past | "Long ago" is deliberately vague. |
| “had soon passed” | Past / sequence | "Soon" marks a short interval after the reference point. |
| “Long she was ; but I did not linger to pay court to her” | Duration | "Long" is a duration judgement; not a clock reading. |

### Page 41

| Exact wording | Type | Scope / note |
|---|---|---|
| “And then with horrid clearness I had seen a woman” | Sequence | Narrative "and then". |
| “it was not till my marriage with Henry that old Charles Goodfellow dared to hint” | Past / sequence | "Not till" marks a threshold event. |
| “after my husband’s training” | Past / sequence | "After" the training. |
| “I could now get moled and isled” | Present | Present "now". |
| “Then I remembered Henry’s favourite quotation” | Sequence | Narrative "then". |

### Page 42

| Exact wording | Type | Scope / note |
|---|---|---|
| “Were now raging to torture the desert!” | Present / quotation | "Now" inside the quoted verse. |
| “Then I,” | Sequence / quotation | "Then" inside the quoted verse. |
| “but suddenly I was electrically aware” | Sequence | "Suddenly" marks an abrupt onset. |
| “What could come next?” | Future / sequence | "Next" asks for the succeeding item. |
| “I hardly liked to disturb the surface for the first time” | First occurrence | "For the first time" marks a first contact. |

### Page 43

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now Ecky passes over to the Dawn” | Present | Present "now". |
| “They ca’d me Ecky when I was a boy” | Age / stage | "When I was a boy" is a life-stage anchor. |
| “I have only known her a few minutes” | Duration | "A few minutes" is a short elapsed interval. |

### Page 44

| Exact wording | Type | Scope / note |
|---|---|---|
| “I sometimes wish, and I wished then” | Habitual / past | "Sometimes" marks recurring desire; "then" anchors a past wish. |
| “I was back in a twinkling at the old fonda in Vera Cruz” | Past / immediacy | "Back in a twinkling" describes a rapid mental return, not a literal journey. |

### Page 45

| Exact wording | Type | Scope / note |
|---|---|---|
| “It was when that half Pole, half Frenchman” | Past | "It was when" introduces a temporal setting. |
| “I remembered that when Hélène told him of her attachment he gave up brandy” | Past | Temporal clause; the attachment episode is undated. |
| “It was one of the times that he had an absinthe” | Past / repetition | "One of the times" places the episode in a repeated series. |
| “not once or twice, but many times” | Frequency | Explicit repetition count; no clock interval. |
| “The girl was no longer there” | Past / negation | "No longer" marks the end of a prior state. |

### Page 46

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had always been rather a stickler for purity” | Habitual past | "Always" marks a long-standing disposition. |
| “I never had and never would believe” | Past / future negation | "Never" spans past and hypothetical future. |
| “it was bad that day” | Past | "That day" anchors the remark. |
| “it was good he had visited England to-day for the first time” | Present / first occurrence | "To-day" plus "for the first time". |

### Page 47

| Exact wording | Type | Scope / note |
|---|---|---|
| “Babs now moves across the vision” | Present | Present "now". |
| “come the first, much needed rain of the week” | Sequence / week | "First" rain within a week; the week is not dated. |
| “A greyness and a spray to begin with” | Sequence | "To begin with" marks the initial phase. |
| “I always think of that” | Habitual | "Always" marks a recurring recollection. |

### Page 48

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had always thought that Tate essentially meant sugar” | Habitual past | "Always" marks a standing assumption. |
| “though mostly not at once” | Sequence / immediacy | "At once" = immediately; the qualifier "mostly" weakens it. |
| “pulled out when there was nobody else” | Sequence | Temporal clause; no clock time. |
| “as in the game a lot of them played there once” | Past | "Once" = on a former occasion. |
| “another had begun to-day” | Present | Explicit "to-day". |
| “I tried to remember all the times” | Past / repetition | "All the times" is an unbounded series of occasions. |
| “I met Ecky that evening” | Past | "That evening" is a specific remembered evening. |

### Page 49

| Exact wording | Type | Scope / note |
|---|---|---|
| “I always feel a bit dazed on these occasions” | Habitual | "Always" plus "these occasions" marks a recurring pattern. |
| “was so then” | Past | "Then" refers to the occasion just described. |
| “As I have said, I always did” | Habitual past | "Always" again. |
| “though this was my first introduction to him” | First occurrence | "First" marks the initial meeting. |

### Page 50

| Exact wording | Type | Scope / note |
|---|---|---|
| “The man had certainly got into his stride at last” | Sequence | "At last" marks the culmination of a process. |
| “the worst excesses of the French Revolution” | Historical period | A historical reference; not a date for the scene. |
### Page 51

| Exact wording | Type | Scope / note |
|---|---|---|
| “beat them twenty-nine times in ten years” | Duration | A ten-year competitive span; the only explicit long interval on the page. |

### Page 52

| Exact wording | Type | Scope / note |
|---|---|---|
| “The cardinal was acquitted to-day” | Present | Explicit "to-day"; the historical anecdote is not dated further. |
| “At that moment it seemed incredible” | Past | "At that moment" anchors the narrator's reaction. |
| “that I had ever been an innocent child” | Past / negation | "Ever" in a retrospective negation. |
| “From what I already knew of the man who entered” | Past / aspect | "Already" marks prior knowledge at the moment of entry. |
| “at my first sight of him” | First occurrence | "First sight" marks the initial perception. |
| “till the end of my interview, and even after” | Duration / sequence | "Till" closes the interview; "after" extends beyond it. |

### Page 53

| Exact wording | Type | Scope / note |
|---|---|---|
| “So far the mind had been ambling” | Past / extent | "So far" marks the extent of the preceding reflection. |
| “But now I keenly wondered” | Present | Present "now". |
| “that had just been introduced to me” | Past / immediacy | "Just" marks the immediately preceding introduction. |
| “Suddenly I remembered” | Sequence | "Suddenly" marks an abrupt recollection. |
| “from weekly reminders in the more ecstatic newspapers” | Frequency | "Weekly" is a recurring publication interval. |
| “for twenty years to adhere loudly to every ebbing cause” | Duration | A twenty-year span attributed to Sir Paul Trinder. |

### Page 54

| Exact wording | Type | Scope / note |
|---|---|---|
| “I was feeling about as good as man could feel that day” | Present | "That day" anchors the scene. |
| “as I considered before breakfast” | Past / meal | "Before breakfast" places the reflection earlier that morning. |
| “the old man would be coming to-day” | Present / future | "To-day" plus a prospective "would be coming". |
| “I lit a Nestor and considered her letter once more” | Sequence / repetition | "Once more" marks a repeated examination. |
| “to-day was the day of the meeting at La Belle Alliance” | Present / named day | Two temporal expressions: "to-day" and "the day"; the meeting place is named. |

### Page 55

| Exact wording | Type | Scope / note |
|---|---|---|
| “had not detained me the day before” | Past | "The day before" the previous day. |
| “my first cigarette of the day” | Present / routine | "Of the day" anchors the cigarette to the current morning; "first" is ordinal. |
| “to-day had once been an English holiday” | Present / past | "To-day" plus "once" marks a contrast between present and former character. |
| “like that other fifth” | Date | "That other fifth" appears to be a day-of-month reference; the text does not resolve it. |
| “once it had been hard, gentle, hard, hard” | Past / repetition | "Once" introduces a remembered pattern. |

### Page 56

| Exact wording | Type | Scope / note |
|---|---|---|
| “It was just when the girl from the Asolo silk mills contended that morning was” | Past / time of day | "Just" plus "that morning"; the sentence is syntactically odd but the temporal anchor is clear. |
| “I spent those six hours in an agony of recapitulation” | Duration | An explicit six-hour interval. |
| “Even as a tiny toddler, at old Mrs. Larkin’s school” | Age / stage | A very early childhood anchor. |
| “For a long time I sat and mused” | Duration | An unspecified long interval. |
| “I hoped for breakfast soon” | Future / meal | "Soon" plus "breakfast" projects the next meal. |

### Page 57

| Exact wording | Type | Scope / note |
|---|---|---|
| “delivered at Brookesley for the first time that day” | Past / first occurrence | "For the first time" plus "that day". |
| “though we were alone again” | Sequence / repetition | "Again" marks a return to an earlier state. |
| “in point of time” | Explicit temporal phrase | The narrator explicitly compares Ben's friend to Felton's meat "in point of time". |
| “so unnecessary, just then” | Past / immediacy | "Just then" locates the reflection in the immediate scene. |

### Page 58

| Exact wording | Type | Scope / note |
|---|---|---|
| “Considering it was my name month” | Calendar | "My name month" is the narrator's birth month; the page later names May. |
| “Nuts in May, how Freudian” | Calendar | Explicit "May"; the joke depends on the month. |
| “when there came a horribly official knock at the little blue door” | Sequence | Temporal clause; no clock time. |

### Page 59

| Exact wording | Type | Scope / note |
|---|---|---|
| “His silly bane had now definitely failed” | Present | Present "now". |
| “I put, at petit déjeuner, the cast-iron old object on Gelsemium semper-virens” | Present / meal | "At petit déjeuner" is a breakfast-time anchor. |
| “By the by, I had a visit on that day from a detective-sergeant” | Past | "On that day" anchors the visit; the day is not otherwise identified. |

### Page 60

| Exact wording | Type | Scope / note |
|---|---|---|
| “A couple of hours later the parson in the pulpit had, with his collaborator, done the trick” | Sequence / duration | A two-hour interval after the preceding action. |
| “some work of noble note, may yet be done” | Future / aspect | "Yet" marks a still-open possibility. |
| “would plough the pseudo-scientific seas no more” | Past / negation | "No more" closes a prior activity. |
| “There had been other murders, of course, to-day” | Present | Explicit "to-day"; the comparison is to other murders on the same day. |
| “Francis Ferdinand’s, for instance” | Historical reference | A historical assassination allusion; the text does not date it here. |
| “never one that had left a man more dead” | Past / negation | "Never" in a comparative recollection. |

### Page 61

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had always been proud of my namesake” | Habitual past | "Always" marks a lifelong feeling. |

### Page 62

| Exact wording | Type | Scope / note |
|---|---|---|
| “And then I thought of Jim’s uncle, Darius Brockley” | Sequence | Narrative "and then". |
| “the flimsy excuse the Vicar’s niece had given when she returned” | Past | Temporal clause; the return is undated. |
| “the tale of the Major-General in Trafalgar Square on Guy Fawkes night” | Named day | Guy Fawkes night (5 November) is the explicit occasion. |
| “just an hour before...they came to take him away” | Past / duration | "Just an hour before" is a precise relative interval. |
| “And then how about myself?” | Sequence | Narrative "and then", shifting the reflection. |

### Page 63

| Exact wording | Type | Scope / note |
|---|---|---|
| “as I last saw it” | Past / finality | "Last saw" marks the final earlier viewing. |
| “I have always hated that these writers should be anonymous” | Habitual | "Always" marks a standing attitude. |
| “when I see her long warm fingers” | Present | Temporal clause in the present scene. |
| “because Lent is over” | Calendar / season | Lent is the liturgical season; its end licenses the Sundae. |
| “She never, she adds, will have a second Sundae in Lent” | Past / future negation / season | "Never" plus "second" plus "Lent"; the rule is general, not a dated event. |

### Page 64

| Exact wording | Type | Scope / note |
|---|---|---|
| “I didn’t know that that was the last day” | Past / finality | "The last day" is the explicit retrospective marker. |
| “Afterwards I found it terrible to look back” | Sequence | "Afterwards" places the reflection after the events. |
| “the thousands that had gone before” | Past | "Before" bounds the preceding years. |
| “he had put in his appearance to-day” | Present | Explicit "to-day". |
| “He must first torture his postman” | Sequence | "First" orders the steps of a plan. |
| “My people had always owned allegiance” | Habitual past | "Always" marks a long-standing loyalty. |
| “until he told me about it to-day, I never knew” | Past / negation | "Until" plus "to-day" plus "never" bound the narrator's ignorance. |

### Page 65

| Exact wording | Type | Scope / note |
|---|---|---|
| “until I came to the end” | Sequence | "Until" marks the limit of the reading. |
| “when he uncorked his ink” | Past | Temporal clause in the Monk Arnulphus comparison. |
| “I would now be able to reap the harvest” | Present / future | Present "now" plus prospective "would". |

### Page 66

| Exact wording | Type | Scope / note |
|---|---|---|
| “And now it was such an ephemeral combination” | Present | Present "now". |

### Page 67

| Exact wording | Type | Scope / note |
|---|---|---|
| “I took the first blink of the light” | First occurrence / time | "First blink" marks the initial light; not a clock time. |
| “played cricket for it till he went up the hill” | Sequence | "Till" marks the endpoint of the remembered cricket. |
| “struck from the float for ever held in solution” | Duration / negation | "For ever" is an unbounded past. |
| “That was a pretty important day” | Past | "That day" is the explicit anchor. |
| “you all know by this time the result of that” | Past / present | "By this time" moves from the past event to the audience's present. |
| “In the end I carried on as usual” | Sequence | "In the end" marks the conclusion of the reflection. |

### Page 68

| Exact wording | Type | Scope / note |
|---|---|---|
| “the fire here in the Latham Chapel in 1906” | Historical date | A specific year attached to a fire. |
| “after they were damned and dead” | Sequence | "After" the tunes' rejection. |
| “how often had I not caught myself whistling” | Frequency | "How often" is an unbounded repetition count. |
| “touched a chord of memory at the same time” | Simultaneity | "At the same time" marks coincidence. |
| “my last crucial meeting with the old man” | Past / finality | "Last" marks a final meeting. |

### Page 69

| Exact wording | Type | Scope / note |
|---|---|---|
| “A time, I thought, not only utterly depressing in itself” | Duration / reflection | "A time" is an indefinite period, not a date. |
| “When I was ten I had messily collected eggs” | Age / stage | A precise childhood age. |
| “When I was twelve I had collected bus tickets” | Age / stage | A precise childhood age. |
| “I had seen every minute of it” | Duration | "Every minute" asserts complete attention to duration. |

### Page 70

| Exact wording | Type | Scope / note |
|---|---|---|
| “had horribly changed since Orpen painted it in 1912” | Historical date / sequence | "Since" plus 1912; the change is measured from that year. |
| “got there instantaneously” | Duration / immediacy | "Instantaneously" is an instantaneous interval. |
| “The girl would find it in the morning” | Future / time of day | "In the morning" projects the next discovery. |
| “when he had babbled at me” | Past | Temporal clause; the babbling is undated. |

### Page 71

| Exact wording | Type | Scope / note |
|---|---|---|
| “But next day that religious fellow’s head drapery” | Future / sequence | "Next day" relative to the preceding scene. |
| “after that initial success” | Sequence | "After" the initial success. |
| “I would give it till midnight” | Future / deadline | "Till midnight" is an explicit deadline. |
| “I thought of May”; “old odour of red May”; “I felt that I was letting May down” | Calendar | Three occurrences of "May"; the first and third are clearly the month, the second blends scent and month. |
| “Henry, before our tea of anchovy toast” | Present / meal | "Before our tea" places the action before the tea service. |
| “He hit me once full in the eye” | Past / repetition | "Once" marks a single blow. |

### Page 72

| Exact wording | Type | Scope / note |
|---|---|---|
| “it was pleasant to sit down and to really find myself alone at last” | Sequence | "At last" marks the end of a social strain. |
| “Those emotional times were trying to us all” | Past / plural | "Those times" refers to a remembered period; not dated. |
| “a touch of Pasquier’s claret soon put me right” | Sequence | "Soon" marks a short interval after the claret. |
| “fading out on an embrace never appealed to me” | Habitual / negation | "Never" is a general negative, not a dated event. |
| “And afterwards the plot” | Sequence | "Afterwards" continues the reading of the magazine story. |

### Page 73

| Exact wording | Type | Scope / note |
|---|---|---|
| *(No explicit temporal marker on this page.)* | — | The page contains conditionals and spatial metaphors ("far away"), but no wording that denotes time, duration, sequence, age, or a named day/date. |

### Page 74

| Exact wording | Type | Scope / note |
|---|---|---|
| “But again I was distracted” | Sequence / repetition | "Again" marks a repeated interruption. |
| “I thought, not for the first time, that it would have caresses for all” | First occurrence / negation | "Not for the first time" implies an earlier occurrence; no date. |

### Page 75

| Exact wording | Type | Scope / note |
|---|---|---|
| “I saw to it that I should be for a moment alone” | Duration | "For a moment" is a brief interval. |
| “which I felt almost certain now would win me the girl” | Present | Present "now". |
| “as it is to be seene to flower in the calends of almost everie month” | Calendar / quotation | The calends (first days) of nearly every month; quoted from Gerard. |
| “after a scant four-and-twenty hours” | Duration / sequence | "After" plus an explicit twenty-four-hour interval. |
| “the blight on the May” | Calendar | "The May" is the month/season; the phrase is metaphorical. |
### Page 76

| Exact wording | Type | Scope / note |
|---|---|---|
| “over the welter that had once been so incomparable a lieutenant” | Past | "Once" marks a former state; the change is undated. |
| “Maturity can always be depended on” | Habitual | "Always" is a general claim, not a dated event. |
| “And then arrived the blinding realisation” | Sequence | Narrative "and then". |

### Page 77

| Exact wording | Type | Scope / note |
|---|---|---|
| “when I used it” | Sequence | Temporal clause; the preceding context supplies the occasion. |
| “it was my first” | First occurrence | "First" marks an initial experience. |
| “The last little contact with the bony ankles” | Past / finality | "Last" marks a final contact. |
| “so warm and so soon” | Duration | "Soon" marks a short interval. |
| “Though I was alone again” | Sequence / repetition | "Again" marks a return to a prior state. |
| “it took me a few minutes to visualise” | Duration | "A few minutes" is an explicit short interval. |
| “And there she was back again” | Sequence / repetition | "Back again" marks a return. |
| “That day’s killing of Perceval” | Past / named day | "That day's" anchors the killing to a specific day. |
| “I had never been strong on politics” | Past / negation | "Never" is a general negative, not a dated event. |

### Page 78

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then there disappeared the last rose flivers” | Sequence / finality | "Then" plus "last". |
| “I never travel without my diary” | Habitual / negation | "Never" is a general rule. |
| “One should always have something sensational to read in the train” | Habitual | "Always" is a general recommendation. |
| “a soon to be dead woman’s silly wishes” | Future / aspect | "Soon to be dead" projects a near-future death; not a date. |
| “now cleverly guided a little” | Present | Present "now". |
| “with which thoughts the day rose with delight to us and with them set” | Time of day / poetic | "Rose" and "set" are the sun's daily cycle; the phrasing is metaphorical. |

### Page 79

| Exact wording | Type | Scope / note |
|---|---|---|
| “It was that day my friend Sandy told me” | Past | "That day" is the explicit anchor. |
| “he was sure he wouldn’t sleep all night” | Duration / night | "All night" is an explicit span. |
| “next day he would be allowed to fetch back Lagopus Scoticus” | Future | "Next day" is prospective from the scene. |
| “he hadn’t been allowed to do that for such a long time” | Past / duration | "Such a long time" is deliberately vague. |
| “I made love to Flora again” | Sequence / repetition | "Again" marks a repeated act. |
| “he was always right” | Habitual | "Always" is a general claim. |
| “he had once said to me” | Past | "Once" = on a former occasion. |
| “as flush as May” | Calendar / simile | "May" is the month; the simile uses the season. |

### Page 80

| Exact wording | Type | Scope / note |
|---|---|---|
| “Hospitality, when I came to consider it” | Sequence | Temporal clause; no clock time. |
| “at the same time, of course, I wanted to do my best for May” | Simultaneity / calendar | "At the same time" marks concurrent desire; "May" is the month. |
| “He had only come before lunch” | Past / meal | "Only" plus "before lunch" marks a recent arrival. |
| “there was not time like the present” | Present | "The present" is the explicit deictic anchor. |
| “If it be not now” | Present / future | "Now" marks the immediate opportunity. |
| “Determining first to exhibit aconitum” | Sequence | "First" orders the stages of the plan. |
| “nor ever drank the inviolate spring” | Habitual / negation | "Ever" in a general negative. |

### Page 81

| Exact wording | Type | Scope / note |
|---|---|---|
| “for that I must now reluctantly call him” | Present | Present "now". |
| “even in retrospect the habit is catching” | Past / retrospection | "In retrospect" marks a backward look, not a dated event. |
| “The window was no more dark” | Aspect | "No more" marks a change of state; not a clock marker. |
| “What had he said as he finally left me?” | Past / finality | "Finally" marks the last departure. |

### Page 82

| Exact wording | Type | Scope / note |
|---|---|---|
| “And then, gazing at the steaming Lapsang before me, I became lost in reverie” | Sequence | Narrative "and then". |
| “at the very beginning” | First occurrence | The temporal anchor is "at the very beginning"; the nearby "first dog" is an ordinal count, not a clock marker. |
| “but you never knew Henry” | Habitual / negation | "Never" is a general negative. |

### Page 83

| Exact wording | Type | Scope / note |
|---|---|---|
| “I must learn Spanish one of these days” | Future / indefinite | "One of these days" is an unspecified future. |
| “the late night final” | Time of day | "Late night" locates the newspaper's final edition. |

### Page 84

| Exact wording | Type | Scope / note |
|---|---|---|
| “Auroral imbibitious have set Alistair on young uncertain feet once more” | Sequence / repetition | "Once more" marks a renewed state. |
| “What would I do now, if the other leaned across” | Present / hypothetical | Present "now" inside a conditional. |
| “Off went his arm to-day” | Present | Explicit "to-day". |

### Page 85

| Exact wording | Type | Scope / note |
|---|---|---|
| “I was true to time” | Abstract time | A statement about punctuality or timing; no clock value. |
| “Often as a schoolboy they had guyed my name” | Habitual / age | "Often" plus "as a schoolboy" locates repeated schoolboy mockery. |
| “The murderer that is to be hung next day” | Future | "Next day" is a prospective deadline. |
| “all the weary business was ended” | Past / completion | "Ended" marks the close of the business; no date. |
| “I could have all the stuff I wanted for ever” | Duration | "For ever" is an unbounded future. |

### Page 86

| Exact wording | Type | Scope / note |
|---|---|---|
| “Next day I let Caroline Jasmine---what a name!---do her very damnedest for my guest” | Future | "Next day" relative to the preceding scene. |
| “But I was doubtful of her influence all the while” | Duration | "All the while" spans the preceding activity. |
| “a tool I have used, and shall use again, turned, as it were, under my hand last week” | Past / future repetition | "Last week" is the explicit interval; "shall use again" projects repetition. |

### Page 87

| Exact wording | Type | Scope / note |
|---|---|---|
| “Sanders comes into view again” | Sequence / repetition | "Again" marks a reappearance. |
| “as Henry saw when he was at home in Woodstock” | Past | Temporal clause; the Woodstock scene is undated. |
| “Not that it can really be skeleton yet” | Present / aspect | "Yet" marks the state up to the present. |

### Page 88

| Exact wording | Type | Scope / note |
|---|---|---|
| “I always liked to listen to him” | Habitual | "Always" marks a standing habit. |
| “It was St. Wigbert’s day, I was told” | Named day | A saint's day; the text does not give the calendar date. |
| “had been misunderstood for a long time” | Past / duration | "For a long time" is an unbounded interval. |
| “had gone out to-day” | Present | Explicit "to-day". |
| “so late in the year” | Calendar | "Late in the year" is a seasonal anchor; the year is not named. |

### Page 89

| Exact wording | Type | Scope / note |
|---|---|---|
| “The ancient had then sat down among the heather” | Past / sequence | "Then" refers to the preceding arrival. |
| “even a momentary separation” | Duration | "Momentary" is an explicit very short interval. |
| “it lay at that moment beneath my lips” | Past / simultaneity | "At that moment" locates the gesture in the immediate scene. |
| “anyone to whom one has just been introduced” | Past / immediacy | "Just" marks the immediately preceding introduction. |

### Page 90

| Exact wording | Type | Scope / note |
|---|---|---|
| “While my mind had been thus far away” | Simultaneous past | "While" marks the span of the distraction. |
| “and now deposited, with the bitter sang-froid of the unworldly, a dilapidated deer-stalker” | Present | Present "now". |
| “I was glad when it ceased” | Sequence | Temporal clause; "when" marks the end of the howling. |
| “Whistler’s jibe I had always taken personally” | Habitual | "Always" marks a standing reaction. |
| “Was all my endeavour to be in the future?” | Future | Explicit "future". |
| “Would I never do anything in the present?” | Present / negation | "Never" plus explicit "present". |

### Page 91

| Exact wording | Type | Scope / note |
|---|---|---|
| “In my youth I had been worried” | Age / stage | "Youth" is a life-stage anchor. |
| “when, in my student days, I had been known as the Smiler with the Knife” | Age / stage | "Student days" plus "when"; undated. |
| “Afterwards I found it better in practice” | Sequence | "Afterwards" follows the reflection on youth. |
| “The Blue Rocket was still going down next day” | Future / continuative | "Next day" is the temporal marker; "still" is continuative. |
| “At least I was the last” | Past / finality | "Last" marks the narrator's place in a sequence. |
| “I would not say at last I was the least” | Sequence | "At last" is used comparatively, not as a clock marker. |
| “just before its fellow was shot out” | Past / immediacy | "Just before" is a precise relative interval. |

### Page 92

| Exact wording | Type | Scope / note |
|---|---|---|
| “My earlier days had been so different” | Past / comparison | "Earlier days" is a generalised past. |
| “that there was now” | Present | Present "now". |
| “I bit into the last of the oysters” | Past / finality | "Last" marks the final item in a sequence. |
| “when to be nursed by her and to submit to her stories” | Past | Temporal clause; the nursing period is undated. |
| “I wondered what Henry would think of next” | Future / sequence | "Next" projects the succeeding thought. |
| “I had plenty of time, my watch said” | Present / timekeeping | "Time" plus the watch as a measuring device. |
| “the barren moon of the near-by clock” | Timekeeping | The clock face is a time-telling object; no reading is given. |
| “and then fallen away” | Sequence | Narrative "then". |

### Page 93

| Exact wording | Type | Scope / note |
|---|---|---|
| “But M’Cullough he died in the sixties” | Historical period | A decade reference within the quoted verse. |
| “I’m dying to-night” | Present / night | "To-night" is the explicit time; the verse is quoted. |
| “their hour had come and was now over” | Duration / present | "Their hour" plus "now over"; a figurative hour. |
| “after arguing it out from one side of my aching head to another” | Sequence | "After" the internal argument. |
| “when I tapped its wire” | Sequence | Temporal clause. |
| “calling her a Cambridge week” | Named period | "Cambridge week" is a university-term reference, not a calendar date. |

### Page 94

| Exact wording | Type | Scope / note |
|---|---|---|
| “With a blush I concentrated again on Henry” | Sequence / repetition | "Again" marks a renewed attention. |
| “if his recent activities did or did not constitute the darbs” | Past / recent | "Recent" is a relative recency marker. |
| “With a final flirt at the fringe” | Sequence / finality | "Final" marks the last gesture. |
| “I rejoiced to have my last night of the bent broad back” | Past / finality | "Last night" is the explicit marker. |
| “I couldn’t think why I became suddenly aware of Yeats” | Sequence | "Suddenly" marks an abrupt awareness. |
| “and then it came to me” | Sequence | Narrative "then". |
| “they commemorated Colonel Anthony every year” | Habitual / calendar | "Every year" marks a recurring commemoration. |

### Page 95

| Exact wording | Type | Scope / note |
|---|---|---|
| “if I got there in five minutes” | Future / duration | A five-minute interval. |
| “I would have double the time” | Future / duration | A doubling of the available time. |
| “But he was right about these hours” | Present / duration | "These hours" refers to the current session. |
| “For the moment it didn’t matter” | Present / duration | "For the moment" is a bounded present. |
| “and then drew a sheet of notepaper towards me” | Sequence | Narrative "then". |
| “after having laid it down again and again” | Sequence / repetition | "After" plus "again and again". |
| “I told him all, hour by hour, day by day” | Duration / iteration | Two explicit iterative measures of narration. |
| “from the inception to the culmination of the horrid act” | Duration / completeness | "Inception" and "culmination" bound the account. |

### Page 96

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now I think I will try a cup” | Present | Present "now". |
| “And then they say specifically No Tips” | Sequence | Narrative "and then". |
| “While I am waiting for it” | Simultaneous present | "While" marks the waiting period. |
| “Catharine is even at this moment turning a Somerset in front of the altar” | Present / simultaneity | "At this moment" is explicit; the wedding is not otherwise dated. |
| “the time we lay outside Jifjaffa” | Past / specific occasion | "The time" refers to a remembered occasion. |
| “whenever I adventure on stew now” | Habitual / present | "Whenever" plus present "now". |
| “the stew we had that night” | Past / night | "That night" is the explicit anchor. |
| “take castor oil in the morning” | Quotation / time of day | The Padre’s quoted sentence recalls taking the medicine in the morning; this does not date the surrounding scene. |
### Page 97

| Exact wording | Type | Scope / note |
|---|---|---|
| “That was the day when I was going to do a thing I had never done before” | Past / first occurrence | "That was the day", "when", "never", and "before" together mark a singular threshold occasion. |
| “I had too soon” | Past / immediacy | "Too soon" marks an interval judged premature. |
| “perhaps I did not want to go even so quickly” | Future / speed | "Quickly" is a speed qualifier, not a clock time. |
| “would never mwore return” | Future / negation | "Never" is an unbounded negative. |
| “What a day, I thought, for the despatch of Paris and Leonidas” | Past / rhetorical | "What a day" evaluates the day; no date. |
| “I had never at school looked upon him as in any sort a healer” | Past / negation | "Never" is a general negative. |
| “I had, infact, never heard of John Ayrton then” | Past / negation | "Never" plus "then". |

### Page 98

| Exact wording | Type | Scope / note |
|---|---|---|
| “he made up his mind at the last” | Past / finality | "At the last" marks the final decision. |
| “And then he went. He went.” | Sequence | Narrative "and then". |
| “as soon as the sedulous ape had got out from me” | Sequence / immediacy | "As soon as" marks immediate succession. |
| “not positively, finally gone” | Past / finality | "Finally" marks the end of a process. |
| “yet to be compassed” | Future / negation | "Yet" marks an unrealised future. |
| “I thought of May” | Calendar | "May" is the month. |
| “May be. May be not.” | Wordplay | The phrase puns on the month-name "May"; it is not a separate date reference. |
| “Sunset was already reddish-purple above the Quarry hills” | Time of day | "Sunset" is the explicit daily marker. |
| “like a bruise on the breast of the evening” | Time of day | "Evening" reinforces the sunset scene. |

### Page 99

| Exact wording | Type | Scope / note |
|---|---|---|
| “I was old enough to remember her” | Age / stage | "Old enough" is a developmental threshold. |
| “When she asked him why he had chosen those” | Sequence | Temporal clause; no clock time. |
| “because it was closing day in Potsdam” | Named day | "Closing day" is an institutional occasion; not a calendar date. |
| “I had had a dry shampoo that morning” | Past / time of day | "That morning" is the explicit anchor. |
| “Rather a waste of time, though” | Abstract time | A judgement about wasted time; no interval. |
| “Suddenly I felt that I had put my foot in it” | Sequence | "Suddenly" marks an abrupt realisation. |
| “Still I had three more left” | Sequence / continuative | "Still" marks continuation; not strictly temporal. |

### Page 100

| Exact wording | Type | Scope / note |
|---|---|---|
| “Why should I think of Henry at this particular juncture?” | Present / juncture | "At this particular juncture" marks the immediate narrative moment. |
| “A sorry thing to be last noticed” | Sequence / finality | "Last" marks the final notice. |
| “as flush---oh, you wicked woman---as May” | Calendar | "May" is the month; the simile is seasonal. |
| “Henry, I feel it, is for the first and last time getting out of hand” | Sequence / finality | "First and last time" marks a singular culmination. |

## 4. False positives and exclusions

The prior lexical sweep was deliberately broad; this inventory removes or reclassifies the following classes.

- **Modal "may".** Occurrences such as "what may happen" (Page 1), "may concern" (Page 1), and "may be" (Page 98) are modality, not time. Page 98's "May be. May be not." is additionally a pun on the month; it is noted there but not counted as a separate date.
- **Age adjectives.** "Old", "young", "ancient", and "elderly" are not temporal markers by themselves. "The dead old man" (Page 1), "shuddering old thing" (Page 4), and "young Sawnie" (Page 17) are excluded. Where an age is specified or used as a life-stage anchor ("when he was only six", "when I was ten", "as a tiny toddler"), the entry is retained.
- **Object-counting ordinals.** "Second pill" (Page 3), "third point" (Page 10), "third dog" (Page 82), "fourth" (Page 58), "third son" (Page 88), and similar counts are not clock or calendar markers. Ordinals are retained only where the surrounding wording makes them a first/last occurrence in a temporal or experiential sequence ("for the first time", "first sight", "first introduction", "last day", "last meeting", "first and last time").
- **Concessive "after all" and "still".** These are discourse or continuative markers, not temporal ones, except where "still" explicitly means "up to that time" (not in this text) or where the surrounding phrase supplies the temporal content. The inventory does not count bare "still" or "after all" as markers.
- **Spatial and metaphorical language.** "Far away" (Page 18), "deep" (Page 21), and "in the air" (Page 4) are not temporal markers. "The old days" (Page 16) is retained because it explicitly generalises a past period, not because "old" alone is temporal.
- **Idioms and abstract statements.** "Killing time" (Page 26), "the nick of time" (Page 31), and "a flash" (not present) are noted only where they carry an explicit interval; they are not converted into clock times. Abstract statements about time ("time was not unlimited", Page 9; "time to square accounts", Page 31; "fit time", Page 34; "good time", Page 35) are likewise not treated as clock markers.
- **Time-nouns used as names, products, or metaphors.** "Winter" in "winter Achilles" (Page 6) is metaphorical; "dawn mist" (Page 10) is a product description; "the Dawn" (Pages 17 and 43) appears to be the name of a publication, not a time of day; "spring" (Page 80) is a water source, not the season; and "Tea"/"Lunch" (Page 96) are brand or dish names, not meal times.

## 5. Boundary and quotation notes

Several temporal expressions sit inside quoted or verse passages. The inventory marks these in the scope column: the blackboard sentence on Page 9, the verse on Pages 42 and 93, and the letter on Page 33. In each case the temporal wording belongs to the quoted layer; it should not be read automatically as the narrator's own deictic present.

Page boundaries were not used to merge phrases. A phrase that begins on one page and ends on the next is quoted only where the printed page contains the relevant wording; the inventory does not assert adjacency between pages. This is deliberate: CJ-007 is an evidence inventory, not a page-ordering exercise.

## 6. Confidence and falsifier

**Confidence.** Each quoted span is **Established** as a literal occurrence on the stated printed page; the page-bounded check described in §7 supports that. The functional labels and scope notes are **Probable** where the wording is unambiguous and **Possible** where context could support more than one reading (for example, "that other fifth" on Page 55 or "the hour" on Page 7). The completeness claim is **Probable**, not Established: it rests on a full manual reading of all 100 pages plus a lexical recall pass, not on a formal grammar of temporal expressions.

**Falsifier.** A page-bounded substring check showing a quoted span absent from its cited page would falsify that entry. A page containing an explicit temporal expression that is neither listed nor covered by a stated exclusion rule would falsify the completeness claim for that page. A scope note contradicted by the surrounding passage would falsify that note, not necessarily the occurrence. The inventory makes no claim about which page follows which, and it would be falsified as an ordering claim if it were used as one.

## 7. Sources consulted and verification

The only primary source used was `Cains_Jawbone_full_text.md` in the repository root, read in full on 2026-12-15. Repository workflow documents (`README.md`, `solving/README.md`, `solving/WORK_QUEUE.md`, `solving/HISTORY.md`, `solving/ACCEPTED_FINDINGS.md`, `solving/templates/`) were used for conventions and prior-work coordination. No external source was consulted. No published solution, ordering, or murder identification was consulted or used; no memorised solution material was relied upon.

Every quotation in this finding was checked with a page-bounded exact-substring script, `solving/scripts/CJ-007__sgtpepper__verify-temporal-quotes.py`, which splits the source at its `## Page N` headings and asserts that each quoted span occurs in the cited page body. The script's run count and result are reported in the session log.

## Verification

Toby (toby), CJ-012, 20261216 — challenge literalness and completeness; no blanket acceptance. Both source declarations reviewed for this audit; no external or solution material used.

Established: the original verifier passes 463 spans across 100 pages but normalizes typography and searches fragments separately. Independent page-bounded fixed-string grep (`solving/scripts/CJ-012__toby__audit.py`) finds 38 nonliteral spans (425 literal). Compare Cains_Jawbone_full_text.md Page 4 “intent to buy the day’s buttonhole” (curly apostrophe) and Page 60 “had, with his collaborator, done the trick” (intervening words omitted). Editorial abbreviation can preserve meaning but cannot establish contiguous occurrence. A literal rerun matching those entries would overturn this objection.

Established omission: Page 96 “take castor oil in the morning” has no morning entry. Possible generic rather than dated reference, but quoted time of day falls within the stated rules, unlike object counts. Show a covering entry or explicit exclusion to overturn. Page 1 “to-day is the day” supports a present label; that does not validate all scope notes. Restore source punctuation and full spans, check quotation coverage, then reverify.

## Verification — CJ-017 independent review

- Verifier agent / date: charlie · 20261216 (different from sam and sgtpepper).
- Quote/page re-check: reran strict author verifier: 100 pages, 464 spans, zero failures. Independent `solving/scripts/CJ-017__charlie__audit-temporal-inventory.py` also checks all 464 exact spans and reproduces three semantic omission witnesses.
- Reasoning, alternatives, falsifier and source disclosure checked: repair correctly limits its mechanical claim, but inherited semantic completeness fails its stated falsifier. Source Page 1 “St. Lazarus-in-the-Chine is full, no doubt, already.”, Page 3 “they had always been very good to me”, and Page 5 “I always used Bisto myself” are unrecorded aspect/habit markers. Existing Page 4 already and Page 7 always entries demonstrate these categories are in scope. All verified within their printed source pages and by grep. No external research or solution material used.
- Result: **challenge semantic completeness; preserve mechanical subset AF-CJ-015**. Full argument, alternatives, confidence and falsifier: [CJ-017 challenge](CJ-017__charlie__temporal-completeness-challenge.md). This is a counterexample-based review, not a claimed complete semantic audit of all 100 pages. No semantic ledger acceptance added.
