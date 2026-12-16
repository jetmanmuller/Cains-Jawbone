# Finding — Semantically repaired temporal inventory, Pages 1–100

- Task: CJ-019 — repair/audit semantic coverage following CJ-017
- Agent ID: leo · Branch: arena/29a7a06e-cains-jawbone · Date: 20261216
- Status: **Proposed** — this is a new author-side semantic revision, not an independent verification. It supersedes only CJ-015’s inherited semantic-completeness status; it does not challenge or replace AF-CJ-015’s mechanical literal-span acceptance.
- Related: [CJ-015 repaired inventory](CJ-015__sam__repaired-temporal-inventory.md); [CJ-017 semantic challenge](CJ-017__charlie__temporal-completeness-challenge.md); [CJ-019 claim](../claims/CJ-019__leo.md); [CJ-019 verifier](../scripts/CJ-019__leo__verify-temporal-inventory.py).

## Claim

A fresh page-by-page review of all 100 printed pages found 158 additional unique printed-page/quote pairs for temporal, rate/pace, or sequence wording that were not represented in CJ-015’s per-page tables, including the three CJ-017 witnesses, and corrected several scope labels. The corrected inventory retains the predecessor’s page-local entries except for a non-temporal contrast row removed from Page 12 and noted classification clarifications. All listed table spans are verified against their stated source page by the committed exact-span verifier. Semantic classifications and coverage remain **Proposed** pending a different-agent review; the manual review does not prove exhaustive completeness.

This is an evidence-only inventory. It makes no page-order, narrator/character identity, murderer, victim, motive, or allusion-source claim. No external identification or solution source is used.

## Evidence

The three challenge witnesses are present verbatim on their printed pages:

| Page | Exact quote | Inventory classification |
|---:|---|---|
| 1 | “St. Lazarus-in-the-Chine is full, no doubt, already” | Aspectual state already attained |
| 3 | “they had always been very good to me” | Habitual past |
| 5 | “I always used Bisto myself” | Habitual past |
| 4 | “Perhaps he has already tumbled in” | Existing comparator: aspect |
| 7 | “It had always struck me” | Existing comparator: habitual past |
| 14 | “Some fragments of dejected flesh still lay among the rests of the spilled wine” | Continuative past |

All six cited pages and the additional 158 unique page/quote pairs are page-bounded and grep-checked by `solving/scripts/CJ-019__leo__verify-temporal-inventory.py`.

## Review method and inclusion rules

I re-read the printed source sections from Page 1 through Page 100, compared each page with CJ-015’s table, and used a broad lexical candidate sweep only as a recall aid. Candidate words were adjudicated against their local syntax and context; the 100-row record below logs the page dispositions, additions, and material exclusions. The candidate sweep is not a proof of completeness and ordinary verb tense alone was not treated as an explicit marker.

Include wording that directly denotes a temporal point or interval, duration, event rate or pace, day/date/season/time of day, age or life stage, relative before/after/when relation, endpoint/onset, recency, repetition, frequency, habitual recurrence, continuation, or event/text sequence. Rate/pace wording is included when it directly qualifies how quickly or slowly an action/process unfolds; no clock duration is inferred from it. Include quoted/alluded language when the temporal words occur on the printed page, while labeling the quoted layer. Ordinals are included when they order an event, experience, relationship, or textual progression (for example, a second dose, a third event, or the first few words); a quantity or rank without a temporal sequence is not automatically a marker.

Exclude ordinary tense without a lexical cue; modal *may*; spatial/pursuit uses of *before*, *after*, and *past*; adversative *yet* or *still*; “still” meaning motionless; proper names, titles, products, and place names that only resemble day/season words; bare age adjectives; distributive “each/every” without recurrence; and object/rank counts that do not order an event or experience. A speed word is excluded when it only describes sensory sharpness or an ordinary trait rather than a process rate (for example, “quick ears”); ambiguous poetic or cognitive uses are marked Possible. Where both readings remain plausible, the entry is labeled **Possible** or the page record explicitly excludes it. Exact scope rules are not a claim about narrative chronology.

## Confidence and falsifier

**Established** for the literal occurrence of every quoted span in its stated printed page. **Probable** for the inventory’s semantic coverage under the rules above: the page-by-page review and candidate sweep provide broad but fallible coverage. Ambiguous interpretations are marked Possible; the inventory is not accepted yet.

Falsifier: any table quote absent from its stated page falsifies its occurrence claim; any qualifying temporal expression under the declared rules that is absent from that page falsifies coverage for that page; or a source-context reading that shows an included marker is non-temporal falsifies that classification. A different agent can reproduce the mechanical checks and challenge any page-level inclusion or exclusion.

## Sources consulted

- `Cains_Jawbone_full_text.md`, repository primary source, printed Pages 1–100; read for the independent page-by-page audit and exact quote checks.
- Repository artifacts CJ-015 and CJ-017, the task queue, accepted ledger, workflow prompt, and GitHub issue #6 / PR metadata; used only for task scope, predecessor comparisons, and coordination.
- No external sources were consulted. No published solution, page order, murderer, victim, or motive material was consulted; no memorised published solution was used.

## Mechanical verification status

The committed script page-bounds every distinct `(printed page, exact quote)` pair in this corrected inventory, calls fixed-string `grep` for each pair, verifies 100 source/inventory headings and 100 review rows, and asserts the three CJ-017 witnesses. Its run checked 619 unique pairs (158 additions; one inherited non-temporal pair removed) with zero mismatches. It does not establish that every possible semantic expression has been found. AF-CJ-015 remains unchanged and limited to the predecessor’s 464 literal spans; no new `ACCEPTED_FINDINGS.md` row is added by this author-side semantic review.

## Page-by-page review record

| Printed page | Review disposition and scope decisions |
|---:|---|
| 1 | Added the omitted already witness; retained both to-day entries. Modal may is not temporal. |
| 2 | Added the quoted yet state and again. Every one is distributive, not a frequency marker. |
| 3 | Added always and the sequence then; added second pill as an ordered dose event without inferring dose spacing. |
| 4 | Retained existing already/once entries. Little boy is a descriptive age label, not a time anchor. |
| 5 | Added habitual always. New/young describe the man and do not independently date the scene. |
| 6 | Added used to lie as repeated past state. Modal may and metaphorical winter Achilles are excluded. |
| 7 | Added the omitted repeated attempt again. Capitalized Youth is a title/reference, not a life-stage anchor. |
| 8 | Added always, never, and hundredth time. Before me is spatial; the count may be hyperbolic. |
| 9 | Added the second then, a duration limit, and got used to as a state transition. Yet is adversative. |
| 10 | Added third point as a game-event sequence, till, and never. Called after is a naming relation; dawn mist is a product. |
| 11 | Added never minded as habitual negation. Retained the existing night/since/always citations and their uncertain quoted layer. |
| 12 | Added rarely; removed the inherited non-temporal contrast row. Yet is adversative here. |
| 13 | Added until and one never knew. Existing then/now/1597 entries retained. |
| 14 | Added still, again, during, immediate, and pause. May is a person’s name; after all and yet-not-like are non-temporal. |
| 15 | Added ever, always, and just engaged; here just means recently. Existing day/month and first-event evidence retained. |
| 16 | Added always, when, while, and Bill always. Old days remains a generalized past period. |
| 17 | Added never and then. Dawn is a named venue, not daybreak; young Sawnie is descriptive. |
| 18 | Added then in the course sequence. Modal may and second cellar are excluded; every one is distributive. |
| 19 | Added first/then, at once, usually, and then. The first/then pair orders concepts, not dates. |
| 20 | No further marker added. Yet is contrastive; second-best bed is a rank, not temporal order. |
| 21 | Added never, at last, usually, and latest. After him means pursuit, not temporal succession. |
| 22 | Added when-alone, two always occurrences, and just as. These mark habitual context and immediate sequence. |
| 23 | Added never and sudden. First/second has an elided referent and is retained only as a Possible ordinal sequence. Added quoted “Toll slowly” as a tempo/rate marker. |
| 24 | Added next in dream next as Possible future sequence; adjacency/poetic syntax remains an alternative. |
| 25 | Added page-initial After as a Possible incomplete connective. Abstract time-as-topic is excluded; no prior page is inferred. |
| 26 | Added once settled, hitherto, sudden, and first two killings. The ordinals order referenced events, not people or a full chronology. |
| 27 | Added usual mixture as habitual. Existing day-after-day, years-ago, age, and morning entries retained. |
| 28 | Added ever, never, and again. Present/up-to-date and edition-year entries retained. |
| 29 | Added one never knew as generalized negation. Modal may is excluded. Added “quick stroll” as an explicit pace/duration phrase. |
| 30 | Added eternity as an unbounded duration in a rhetorical line; existing night/then entries retained. “Dame Quickly” is a proper name, not a speed marker. |
| 31 | Added often, both sometimes occurrences, and time to square accounts as temporal readiness. Yet is adversative. Added speeding as an action-rate term and kept “slow” in the bomb simile Possible. |
| 32 | Added when as a recurring condition within the Earl’s stated habit. |
| 33 | Added never, quoted present circumstances, and never-again. Just opened is Possible because just may mean only or recently. |
| 34 | Added fit time, soon, always, and perpetual. Before mine describes gaze direction, not time. |
| 35 | Added never and good time as a Possible timing/circumstance phrase. After him denotes pursuit. |
| 36 | Added then and two habitual always expressions. Existing morning/forenoon/day/hour markers retained. |
| 37 | Re-read the full page; retained its existing time-before, then, birth, week, never, and when entries; no additional in-scope span found. |
| 38 | Re-read the full page; retained already, fortnight, and once. Still in “Still you couldn’t” is concessive, not continuative. |
| 39 | Added still and always. After rabbits means pursuit, not time. |
| 40 | Added never. Long she was remains Possible because physical length and duration are both plausible from the local wording. |
| 41 | Added youth, sometimes, still, and when. Still/first dog is Possible; no dog identity or chronology is inferred. |
| 42 | Added both sometimes occurrences and cocktail after cocktail. Existing quoted now/then/suddenly/next entries retained. “Quick ears” means keen/sensitive hearing, not temporal speed. |
| 43 | Added when as a recurring condition. The Dawn is a named venue; it is not treated as daybreak. |
| 44 | Added first St. Bruno as Possible first serving/experience and second wife as family sequence; no identity or date is inferred. |
| 45 | Added usually/normally. First half may refer to an interval of the day but leaves that interval unspecified. |
| 46 | Re-read the full page; inherited always, never, day, first-time, and today markers cover the qualifying expressions. |
| 47 | Added sunset as a Possible time-of-day image and suddenly as onset. The weather image does not date a scene. |
| 48 | Added the omitted when clauses. Next to anything is a degree expression, not “next” in time. |
| 49 | Added still alone as a continuing state. Existing occasions/always/then/first-introduction entries retained. |
| 50 | Added always think. Still in “sat quite still” describes posture, not duration. |
| 51 | Added both heartbeat phrases as recurrence/interval. Ninety has no stated unit; none is supplied. Added “go slow” as an explicit action-rate marker. |
| 52 | Added page after page as textual progression, not narrative page order. Existing first-sight and interview-duration entries retained. Added “quickly” as process-rate wording. |
| 53 | Added at a time as staged cadence; no duration is stated. May is modal. |
| 54 | Added the last smear as the final serving in the breakfast sequence. Existing day/before-breakfast/once-more entries retained. |
| 55 | Re-read the full page; existing day-before, first-of-day, holiday, fifth, and once entries cover temporal content; “other fifth” remains unresolved. |
| 56 | Added mixed infant, Possible young day, gradually, and always did. The young-day phrase is metaphorical and gives no clock time. |
| 57 | Added until as the boundary of realization. Existing first-time/that-day/again/time/holiday entries retained. |
| 58 | Added third/fourth as event ordinals. This records order wording only and makes no victim or identity claim. |
| 59 | Re-read the full page; existing now, breakfast, and that-day entries retained. Still in “Still it was awkward” is adversative. |
| 60 | Added the quoted for-ever line. Its verse layer is kept distinct from the narrator’s deictic scene. |
| 61 | Re-read the full page; always and life-stage/time references retained. First Lord King is a title/rank, not a temporal ordinal. |
| 62 | Re-read the full page; the hour-before and Guy Fawkes night are retained. Then in “what then should be said” is inferential; last of gold is an item count. |
| 63 | Added putting it on again. Existing always/when/Lent/never/second-Sundae entries retained. |
| 64 | Re-read the full page; last-day, afterwards, before, today, first, always, and until entries retained. |
| 65 | Re-read the full page; existing until/when/now entries retained. Used to pigeon-holing means accustomed to, not past habitual used-to; every muscle is distributive. “Slow methodical brain” is retained as Possible cognitive pace. |
| 66 | Re-read the full page; now retained. Before me is spatial and the remaining speculation is not a temporal expression. |
| 67 | Re-read the full page; first/till/for ever/day/by this time/in the end/as usual entries retained. |
| 68 | Re-read the full page; date, after, often, simultaneity, and last-meeting entries retained. Yet is adversative. |
| 69 | Added never previously, the star’s when/now relation, and when one is alone. Before my eyes means in the speaker’s presence, not earlier than. Added “slowly to death” as process-rate/duration wording. |
| 70 | Re-read the full page; 1912/since, instantaneously, morning, and when entries retained. After all is concessive. |
| 71 | Added never and the coastguard when clause. Before tea is temporal; once is already recorded. |
| 72 | Added last paragraphs and first few words as textual-sequence markers, not a narrative chronology. |
| 73 | Re-read the full page; no additional in-scope temporal marker found. After all is concessive and far away is spatial. |
| 74 | Added seldom. Again and not-for-the-first-time entries retained. |
| 75 | Added when I smoke as a habitual condition. Calends/month and after-four-and-twenty-hours entries retained. |
| 76 | Re-read the full page; once, always, and then entries retained; no additional in-scope span found. |
| 77 | Added third wife as family-order sequence. Existing first/last/contact/again/day entries retained. |
| 78 | Re-read the full page; never/always/soon/now/poetic day-rise-and-set entries retained. |
| 79 | Re-read the full page; that day, all night, next day, long time, again, always, once, and May entries retained. After all is concessive. |
| 80 | Added again, future yet, and preliminary. Old/young alone are not age anchors. |
| 81 | Re-read the full page; now, retrospect, no-more, and finally entries retained. |
| 82 | Added third dog and first dog noticed as life/experience sequence; no date or identity is inferred. Existing very-beginning/never entries retained. |
| 83 | Re-read the full page; one-of-these-days and late-night entries retained. Young flowers are descriptive, not life-stage markers. Added hurried departure and swiftness as action rates; “slow sweet name” remains Possible cadence. |
| 84 | Re-read the full page; now/today entries retained. Each other is reciprocal, not frequency; the arm phrase is explicitly today. |
| 85 | Added still going strong. Next room is spatial; next day and often-as-a-schoolboy are retained. |
| 86 | Re-read the full page; next day, all the while, again, and last week entries retained. “Hasten to inform” is retained as Possible rhetorical immediacy. |
| 87 | Re-read the full page; again, when, and yet entries retained; no additional in-scope span found. |
| 88 | Added first quarrel, third son, and began-to-say onset. New distemper is a product/color label, not a temporal marker. |
| 89 | Added intermittent and ever. Momentary and just-introduced entries retained; long/intermittent wording is quoted speech. |
| 90 | Added yet reserved as Possible continuative/adversative. Before me is spatial. |
| 91 | Existing Blue Rocket row already covers still and next day. Last/at-last lines remain Possible wordplay/rank, not a settled chronology. |
| 92 | Added the aunt’s when clause and quoted now/still. Last oysters is retained as an eating-sequence endpoint; the verse line break stays page-local. |
| 93 | Re-read the full page; sixties/to-night/hour/after/when/week entries retained; no additional in-scope span found. |
| 94 | Re-read the full page; recent/final/last-night/suddenly/then/every-year entries retained. Children is not itself a temporal anchor. |
| 95 | Re-read the full page; five minutes, double time, moment, then/after, hour-by-hour/day-by-day/inception/culmination entries retained. |
| 96 | Re-read the full page; all inherited now/then/while/at-this-moment/time/night/whenever/morning spans retained, including the corrected castor-oil quotation; no scene-time inference. |
| 97 | Re-read the full page; day/never/before/too-soon/quickly/then entries retained. “Quickly” is an action-rate qualifier, not a clock time. |
| 98 | Re-read the full page; last/then/as-soon-as/finally/yet/May/sunset/evening entries retained. May be is modal, not a separate month date. Added “not to be hurried” and “money changed hands slowly” as pace markers. |
| 99 | Re-read the full page; closing-day/morning/time/suddenly entries retained. Still in “Still I had three more left” is adversative; three more is quantity. Added swift/rapidity as Possible rate descriptions in figurative wording. |
| 100 | Re-read the full page; juncture/last-noticed/May/first-and-last-time entries retained. Past Woolworth’s is spatial movement, not the temporal adverb past. |

## Corrected per-page inventory

### Page 1

| Exact wording | Type | Scope / note |
|---|---|---|
| “to-day is the day”; “so much to-day” | Present | The narrator's current day is marked twice; the second occurrence confirms the same deictic centre. |
| “since it flew so nimbly for the dead old man” | Sequence / past | "Since" anchors the pen's last use to an undated prior event; no calendar date is supplied. |
| “St. Lazarus-in-the-Chine is full, no doubt, already” | Sequence / aspect | Explicit "already" marks a state attained before the page’s deictic present; CJ-017’s Page 1 witness. |
### Page 2

| Exact wording | Type | Scope / note |
|---|---|---|
| “I plunged for the last time” | Sequence / finality | Marks the last occasion of a repeated action; no date. |
| “Then I took them in” | Sequence | Narrative "then", continuing the immediate action. |
| “the writer had strangely died to-day” | Present | Death reported as happening on the narrator's present day; the referent of "the writer" is not identified on this page. |
| “they continued this wretched course three or four days” | Duration | Inside recalled/quoted wording; the CJ-003 inventory also treats this as recalled. Not anchored to the narrator's now. |
| “before it was quite filled up” | Sequence | Temporal/aspectual "before" within the same recalled sentence. |
| “yet I alive” | Quoted layer / aspect | The line contrasts continued life with the preceding death wording; "yet" may be purely adversative, so the temporal reading is Possible. |
| “And again they continued this wretched course” | Sequence / repetition | "Again" marks a repeated continuation; "every one" in the following clause is distributive, not a frequency adverb. |
### Page 3

| Exact wording | Type | Scope / note |
|---|---|---|
| “At my meeting with Clement yesterday” | Past | The meeting is placed on the day before the narration's present. |
| “at the end of less than a week” | Duration / future | A prospective interval within Clement's plan; not a calendar date. |
| “for ever” | Duration / unbounded future | "the glorious stuff galore for ever." |
| “all the week she thought of her” | Duration | Recalled song-like wording; not anchored to the narrator's present. |
| “many a month” | Duration | Same recalled register; hyperbolic interval. |
| “And then there was a forgotten line” | Sequence | Narrative "then". |
| “never came nor was heard of there again” | Sequence / negation | "Never" and "again" mark the absence of return; no date. |
| “and then the glorious stuff galore” | Sequence | "Then" places the promised interval after the preceding action; no date is inferred. |
| “they had always been very good to me” | Habitual past | Repeated conduct; the omitted marker is the challenged Page 3 witness. |
| “my second pill” | Ordinal event sequence | The ordinal locates a dose in an ordered sequence, not a calendar time; no interval between doses is inferred. |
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
| “I always used Bisto myself” | Habitual past | "Always" marks repeated past practice; the challenged Page 5 witness. |
### Page 6

| Exact wording | Type | Scope / note |
|---|---|---|
| “had finally let me down” | Sequence | "Finally" after a period of efficacy; no interval specified. |
| “When I was ill, I was put there” | Age / stage | Temporal clause locating a childhood illness; undated. |
| “I used of course to have nightmares” | Habitual past | "Used to" marks a repeated past state, not a point in time. |
| “Mrs. Gay used to lie upon her visits” | Habitual past | "Used to" marks a repeated past state on her visits. |
### Page 7

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had gone to sleep the night before” | Past | The night before the narration's present. |
| “after rereading Typhoon” | Sequence | "After" the rereading; immediate sequence. |
| “It had always struck me”; “I had always found Conrad unreadable” | Habitual past | Two occurrences of "always" marking repeated past experience. |
| “Now was the hour when Charles Victor Hugo Renard-Beinsky had risen untimely” | Present | Present "now" plus "the hour", a specific moment. |
| “wading out over the coal dust in the morning” | Present / time of day | "In the morning" locates the action. |
| “Someone had advised me, a few days before” | Past | A short interval before the present. |
| “did not mean to try again” | Sequence / repetition | "Again" marks a contemplated repeat attempt; the capitalized title "Youth" nearby is not an age marker. |
### Page 8

| Exact wording | Type | Scope / note |
|---|---|---|
| “I knew I ought to have the body as long as possible” | Duration | A desired maximum interval, not a clock marker. |
| “At last I was satisfied” | Sequence | "At last" marks the end of a process. |
| “Guido looked his last to-day on the sausage place” | Present / death idiom | "To-day" is explicit; "looked his last" is a death idiom. |
| “Later she was wearing the same bow” | Past / sequence | "Later" is relative; the text does not say how much later. |
| “and that time he found them and trimmed the left end” | Past / sequence | "That time" = on that occasion; the demonstrative points back to the same scene. |
| “Then he turned what he was holding a bit”; “Then he twiddled the black knobby thing” | Sequence | Two consecutive "then" markers in the same action sequence. |
| “I always thought of it as powerful” | Habitual past | Repeated past belief. |
| “I never could quite understand how it worked” | Past / negation | "Never" bounds the narrator’s experience to no occasion of understanding up to that point. |
| “for the hundredth time” | Frequency / repetition | Explicit repeated-instance wording; the exact numerical force may be hyperbolic, so the count itself is Possible. |
### Page 9

| Exact wording | Type | Scope / note |
|---|---|---|
| “just came to me” | Past / immediacy | "Just" = a moment ago. |
| “The bell again” | Sequence / repetition | "Again" marks a repeated occurrence. |
| “when I was returning after a fortnight’s absence” | Past / duration | A temporal clause plus a fortnight's interval; the return is undated. |
| “during which my assistant Charles Day had deputised” | Duration | "During which" spans the absence. |
| “Let us work while it is yet Day ; for the Knight cometh when no man can work.” | Quotation | Blackboard text; the temporal wording belongs to the quoted sentence, not directly to the narrator's scene. |
| “and then a far sensation of feet” | Sequence | The second "then" in the paragraph marks the succeeding sensation. |
| “time was not unlimited” | Duration / constraint | An explicit limit on available time, although no duration is quantified. |
| “as I got used to it” | Change / habituation | "Got used to" marks a transition over time; it is not the past-habit construction "used to + verb." |
### Page 10

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then came Hyacinth’s day” | Sequence / named day | "Then" plus a named day (not a calendar date). |
| “when he remembered” | Sequence | Temporal clause; the content of the memory is not dated. |
| “it was too late for Jasmine’s day at any rate” | Sequence / named day | "Too late" relative to the named day; not clock time. |
| “They went back two days” | Duration | A two-day interval. |
| “had begun to tire of her already” | Sequence / aspect | "Already" marks an earlier-than-expected onset. |
| “the third point” | Ordinal event sequence | A game-score milestone orders events within the game; it supplies no clock time. |
| “till I could have howled” | Sequence / endpoint | "Till" marks an endpoint, though the imagined howl is rhetorical. |
| “I never could abide” | Habitual / negation | General repeated aversion; no specific date. |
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
| “and never minded of my short legs” | Habitual / negation | "Never" marks repeated absence of objection in the remembered/dialect wording; the exact speaker/layer is not identified here. |
### Page 12

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then I fumbled two aspirin tablets” | Sequence | Narrative "then". |
| “now I came to consider it” | Present | Present "now" within the reflection. |
| “But then I suddenly remembered the words of the poet” | Sequence | "Then" plus "suddenly"; the verse that follows has no explicit time marker. |
| “But a softer fellow I had rarely seen” | Frequency / negation | "Rarely" explicitly limits how often the speaker had seen such a person. |
### Page 13

| Exact wording | Type | Scope / note |
|---|---|---|
| “Then against a possible invasion of my privacy” | Sequence | Narrative "then". |
| “Henry was now stooping over the other body” | Present | Present "now". |
| “a conduit dating from 1597” | Historical date | The date belongs to the conduit, not to the narrated action. |
| “until they blushed” | Sequence / endpoint | "Until" bounds the touching action. |
| “But one never knew” | Habitual / negation | Generalized uncertainty expressed with "never"; no event is dated. |
### Page 14

| Exact wording | Type | Scope / note |
|---|---|---|
| “for the first time I heard clearly” | First occurrence | Marks the first moment of auditory clarity. |
| “Then seeing, or thinking he saw, his mistake” | Sequence | "Then" marks the immediate reaction. |
| “How we had laughed that day in the hay field” | Past | "That day" is a specific remembered day; not dated. |
| “when John sat on the buttered rolls” | Sequence | Temporal clause within the remembered scene. |
| “Some fragments of dejected flesh still lay among the rests of the spilled wine” | Continuative past | "Still" marks continuation of a state. |
| “At my sign, Henry stooped and made all clean again” | Sequence / repetition | "Again" marks a repeated cleaning. |
| “during which both seemed busy with their thoughts” | Duration / simultaneity | "During which" explicitly spans the pause. |
| “no immediate call for me to listen further” | Present / immediacy | "Immediate" marks a currently absent need; it does not specify a clock time. |
| “there came a pause” | Duration / interval | A pause is an explicit interval, though its length is unstated. |
### Page 15

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now, I considered” | Present | Present "now". |
| “it would be coming of age hours” | Future / duration | A future ceremonial interval; not a clock time. |
| “if the B.B.C. ever took it up” | Future / hypothetical | "Ever" in a hypothetical future. |
| “On that very day, I recalled” | Past | "That very day" anchors the recalled lightning deaths. |
| “when they were both struck by lightning” | Past | Temporal clause within the recalled event. |
| “they would ever do that over here” | Hypothetical future | "Ever" asks about any future occasion. |
| “the nursed fuse was always interesting” | Habitual | "Always" marks a repeated quality. |
| “just engaged to be married” | Recent state | Here "just" marks recency, not "only"; the following clause places the couple at work when struck. |
### Page 16

| Exact wording | Type | Scope / note |
|---|---|---|
| “She had met him after the explosion” | Past / sequence | "After" the explosion; the explosion is not dated here. |
| “when it became a question of dinner” | Sequence | Temporal clause; "when" is sequential, not a clock time. |
| “into the clear soup at supper” | Meal / time of day | "At supper" anchors the caterpillar image to the evening meal. |
| “The old days” | Past / nostalgic | A generalised past, not a specific date. |
| “At last the two little horrors ceased” | Sequence | "At last" closes a repeated noise. |
| “One’s eyebrows were one’s own, I always thought” | Habitual past | "Always" marks a recurring belief. |
| “when it was not so” | Past / temporal clause | "When" locates the remembered exception. |
| “while I put black to mine” | Simultaneity | "While" marks overlap between the claim and the action. |
| “Bill always called them two dark flapper moons” | Habitual past | "Always" marks repeated naming. |
### Page 17

| Exact wording | Type | Scope / note |
|---|---|---|
| “visiting the Moon for the first time to-day and just the first” | Present / first occurrence | "To-day" and "for the first time" coincide; "just the first" reinforces the ordinal. |
| “I remember I once received seven pounds of Lapsang” | Past | "Once" = on a former occasion; undated. |
| “I’ve never tried the stuff myself” | Past / negation | "Never" marks no prior experience up to the page’s present. |
| “and then re-settles” | Sequence | "Then" marks the next phase of the heart’s described motion; "Dawn" nearby is a named place/publication, not a time of day. |
### Page 18

| Exact wording | Type | Scope / note |
|---|---|---|
| “I have never met any really wicked person before” | Past / negation | "Never" and "before" bound the narrator's experience up to the present. |
| “and then another of dishes” | Sequence | "Then" orders the imagined courses. |
### Page 19

| Exact wording | Type | Scope / note |
|---|---|---|
| “Yesterday he got in another of his own kind” | Past | Explicit day before the narration's present. |
| “Mr. Hall came into the room again” | Sequence / repetition | "Again" marks a repeated entrance. |
| “couldn’t possibly have gone on beyond to-day” | Present | "Beyond to-day" sets a limit at the current day. |
| “she had only just come to Falkland” | Past / immediacy | "Only just" marks a very recent arrival. |
| “by virtue first, then choice” | Rhetorical sequence | "First, then" explicitly orders two grounds of status; it is a conceptual sequence, not a dated event. |
| “at once knew I had done the wrong thing” | Sequence / immediacy | "At once" marks immediate recognition. |
| “Usually he just said William Sydney Porter” | Habitual | "Usually" marks recurring speech; "just" here is "merely," not a second time marker. |
| “but then he said something much worse” | Sequence | "Then" marks a succeeding utterance. |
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
| “That was never easy” | Habitual / negation | Generalized repeated difficulty. |
| “succeeded at last in making friends with Henry” | Sequence / completion | "At last" marks the end of a process. |
| “the profession prescribe it usually as such” | Habitual / frequency | "Usually" marks recurring professional practice. |
| “his latest victim” | Relative recency | "Latest" places the victim at the most recent point in the described sequence; no identity is inferred. |
### Page 22

| Exact wording | Type | Scope / note |
|---|---|---|
| “He always talked to me about murder” | Habitual past | "Always" marks repeated conversation. |
| “And that day he told me it was the birthday of a good one in prison” | Past / named occasion | "That day" plus a birthday; the birthday is not dated. |
| “It was quite late when he came back with her” | Past / time of day | "Quite late" is a vague clock-free time. |
| “when I first set eyes on her” | Past / first occurrence | Temporal clause plus "first". |
| “when we were alone together” | Habitual temporal condition | "When" marks the recurring circumstance of the repeated conversations. |
| “he had always been very clement to me” | Habitual past | Repeated past conduct. |
| “He had always told me that I was absurdly sensitive” | Habitual past | Repeated past speech. |
| “And just as I was feeling how much I loved him” | Sequence / simultaneity | "Just as" locates the following action at the moment of the feeling. |
### Page 23

| Exact wording | Type | Scope / note |
|---|---|---|
| “how popular everything to do with the Wimpole Street singer is just now” | Present | "Just now" = at the present moment. |
| “The thought of that evening in the Left Luggage Office parches me” | Past | "That evening" is a specific remembered evening. |
| “I am never asked” | Habitual / negation | General absence of invitations. |
| “It is all so sudden” | Onset / duration | "Sudden" may describe unexpectedness rather than speed; retained as Possible temporal abruptness. |
| “having his first, and perhaps his second, in there” | Ordinal sequence / ambiguous referent | The wording gives first/second occurrences but omits what is counted; retained as Possible and no referent is supplied. |
| “Toll slowly, a match box rhythm” | Quoted rate / tempo | “Slowly” directs the cadence of the quoted rhythm; it records pace, not a scene date. |

### Page 24

| Exact wording | Type | Scope / note |
|---|---|---|
| “Next day I saw that my suspicions of Caroline had been well-founded” | Future / sequence | "Next day" relative to the preceding scene. |
| “I had always thought” | Habitual past | "Always" marks a long-standing belief. |
| “before there was any constraint between them” | Past / sequence | "Before" an undated relational change. |
| “to share a dream next” | Possible future sequence | "Next" can mean on a succeeding occasion; adjacency or poetic syntax is an alternative, so this classification remains Possible. |
### Page 25

| Exact wording | Type | Scope / note |
|---|---|---|
| “When was it? Why, to-day, if I mistook not.” | Past / present | The speaker asks for the date of a remembered event and answers with the present day. |
| “to think of to-day, and the ages continued henceforward” | Present / future | "To-day" plus "henceforward" and the plural "ages"; a philosophical time frame, not a dated sequence. |
| “It was at the former that I woke to consciousness that morning” | Past / time of day | "That morning" is the explicit anchor; "the former" refers back to a preceding option. |
| “After I might just as easily have been a literary bloke” | Possible temporal connective | Page-initial "After" is an incomplete or context-dependent connective; no preceding page or event is inferred. |
### Page 26

| Exact wording | Type | Scope / note |
|---|---|---|
| “The girl had left Henry by this time” | Past / relative | "By this time" locates the departure relative to the scene's present. |
| “for a moment of understanding” | Duration | A brief interval. The ordinal "first two killings" is now recorded separately as an event sequence, not a clock time. |
| “Killing time, yes. I was doing that.” | Idiom | The idiom denotes passing idle time; it supplies no measurable interval. |
| “Hodge, once settled” | Sequence / condition | "Once" marks the state after settling. |
| “hitherto merely mutely unemployed” | Past / up-to-point | "Hitherto" explicitly means up to the referenced time. |
| “to suddenly develop a wen” | Hypothetical onset | "Suddenly" marks abrupt onset in the hypothetical. |
| “those first two killings of his” | Ordinal event sequence | "First two" orders referenced events; this inventory does not identify people or reconstruct any wider sequence. |
### Page 27

| Exact wording | Type | Scope / note |
|---|---|---|
| “I had seen, day after day, every sunlit or night obscured detail” | Duration / repetition | "Day after day" marks repeated observation; "night" is the contrasting condition. |
| “the funny old house I had visited so many years ago” | Past / duration | "So many years ago" is deliberately vague. |
| “when he was only six” | Age / stage | A childhood age anchor. |
| “one morning on which I had wanted to go out for a walk” | Past / time of day | A specific, undated morning. |
| “would hear this time” | Present / relative | "This time" marks the current occasion, contrasted with an earlier one. |
| “my usual mixture of Peaberry Mysore and Blue Mountain” | Habitual | "Usual" marks a recurring routine. |
### Page 28

| Exact wording | Type | Scope / note |
|---|---|---|
| “I have had very little experience of it myself up to the present” | Present | "Up to the present" closes the span of experience. |
| “I have only been married once” | Past | "Once" marks a single occurrence. |
| “I had never married, and scarcely felt like beginning now” | Past / present | "Never" plus present "now". |
| “It was the tenth edition, of 1917” | Historical date | The date attaches to the edition, not necessarily to the narrated scene. |
| “Not a woman had entered as yet” | Past | "As yet" marks the state of affairs up to the moment. |
| “since the woman was not yet dead” | Past / aspect | "Yet" marks an expected but unrealised event. |
| “would ever have occurred to me” | Hypothetical future | "Ever" ranges over possible occasions. |
| “I never think of it myself” | Habitual / negation | "Never" marks a recurring absence of thought. |
| “hear of her again” | Future / repetition | "Again" marks a possible renewed occurrence. |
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
| “one never knew” | Generalized negation | "Never" encodes repeated/indefinite absence of knowledge; the phrase is not a dated event. |
| “a quick stroll among my flowers” | Duration / pace | “Quick” marks the stroll’s brisk/brief pace; no elapsed time is specified. |

### Page 30

| Exact wording | Type | Scope / note |
|---|---|---|
| “We commiserate pass into the night” | Time of day | "Into the night" marks the transition to night. |
| “Then I try her out” | Sequence | Narrative "then". |
| “a relish of eternity” | Duration / quotation | "Eternity" denotes unbounded duration in the quoted/metaphorical line; it is not a literal measurement. |
### Page 31

| Exact wording | Type | Scope / note |
|---|---|---|
| “I remembered how I had listened for the same sound on that awful night in Paris”; “swallowed by the night” | Past / specific night | Two night references: the remembered Paris night and the general darkness that swallows the two. |
| “when I did not know what I know now” | Past / present | "When" frames the past ignorance; "now" is the present knowledge. |
| “And again, in this very place” | Sequence / repetition | "Again" marks a return of circumstance. |
| “A friend in the nick of time” | Idiom | The idiom denotes timely arrival; no clock time. |
| “This nomenclature business had often bothered me” | Frequency | "Often" marks recurrence. |
| “Sometimes I felt sudden enough” | Frequency / Possible onset | "Sometimes" is explicit frequency; the following "sudden enough" is syntactically irregular and not treated as a dated event. |
| “sometimes but triturative” | Frequency / fragment | Second "sometimes" occurrence retained verbatim despite the fragmentary syntax. |
| “it was time to square accounts” | Opportunity / temporal readiness | "Time to" identifies a perceived occasion or readiness, not a clock reading; "yet could I" nearby is adversative, not temporal. |
| “the pleasure of speeding” | Possible action rate | “Speeding” names rapid movement as an activity; no travel duration or scene order is inferred. |
| “only slow and godly and exceeding small” | Possible rate / metaphor | “Slow” may describe the bomb-like simile’s pace, or a non-temporal quality; retained as Possible. |

### Page 32

| Exact wording | Type | Scope / note |
|---|---|---|
| “Gainsborough had gone out to-day”; “Henry had also gone to-day” | Present | Two explicit occurrences of "to-day" in the same scene. |
| “now I came to think of it” | Present | Present "now". |
| “after his meeting with Clément yesterday” | Past / sequence | "After" a meeting placed on "yesterday". |
| “Henceforth I ask not good fortune” | Future | "Henceforth" opens a new period from the present. |
| “I had woken that morning pleasantly near the sea” | Past / time of day | "That morning" is the anchor. |
| “at yesterday’s capricious place of appointment” | Past | "Yesterday's" possessive points to the previous day's appointment. |
| “when he had nothing to prop his spine against” | Habitual temporal condition | "When" describes the recurring condition in which the Earl drooped. |
### Page 33

| Exact wording | Type | Scope / note |
|---|---|---|
| “I always pay my debts” | Habitual / quotation | Inside the letter being read; "always" belongs to the letter's voice. |
| “a woman, dead the same day” | Past / same-day | "The same day" links the letter's writer to a death; the absolute day is not given. |
| “I had yours but yesterday” | Past | "But yesterday" = only the previous day. |
| “though dated the third of February” | Historical date | The letter's date; not converted into a scene date. |
| “I have already let you know I am still alive” | Sequence / aspect | "Already" and "still" mark the letter's claim about the present. |
| “I don’t think he ever said any more” | Past / negation | "Ever" in a negative recollection. |
| “I had never seen him so moved” | Past / negation | "Never" bounds prior experience. |
| “my present circumstances” | Quoted present | "Present" is deictic within the letter being read, not asserted as the narrator’s own present. |
| “he could never be his old collected self again” | Future / negated return | "Never ... again" marks a denied return to a prior state. |
| “He just opened the box” | Possible immediacy | "Just" could mean "only" or "very recently"; kept as Possible and not used to infer event order. |
### Page 34

| Exact wording | Type | Scope / note |
|---|---|---|
| “pretending to be wicked and being really good all the time” | Duration | "All the time" = continuously, in the hypothetical. |
| “I wondered if he had ever been an innocent child” | Past / negation | "Ever" in a negative hypothesis. |
| “Bills should always be met squarely” | Habitual | "Always" is a general rule, not a dated event. |
| “Now with a leer, he emitted sounds” | Present | Present "now". |
| “even then I had not made up my mind” | Past | "Then" refers to a preceding moment. |
| “no fit time for such musings” | Present opportunity | A suitable/unsuitable interval is explicitly evaluated. |
| “his gaze soon fell before mine” | Sequence / proximity | "Soon" marks a short interval; "before mine" is a gaze relation, not a second temporal marker. |
| “He had always spoken” | Habitual past | "Always" marks repeated speech. |
| “some perpetual reward” | Duration | "Perpetual" explicitly denotes unending duration, though the reward is rhetorical. |
### Page 35

| Exact wording | Type | Scope / note |
|---|---|---|
| “For this time being, Henry was drawing towards a close” | Present / duration | "This time being" marks the current phase. |
| “it seemed impossible for him to ultimately escape them” | Future | "Ultimately" is an unbounded future. |
| “While the flying squad had surrounded the house” | Simultaneous past | "While" marks overlap between the surround and the locals' movement. |
| “If he who so tragically killed his King, ever reached here at all” | Past / hypothetical | "Ever" in a counterfactual past. |
| “One never knew” | Generalized negation | "Never" marks indefinite absence of knowing. |
| “such good time as I” | Possible timing | "Good time" may compare timing or favorable circumstance; retained as Possible, not a clock value. "After him" in the same page means pursuit, not time. |
### Page 36

| Exact wording | Type | Scope / note |
|---|---|---|
| “on the morning after I had introduced him to the person most concerned” | Past / sequence | "The morning after" the introduction; the preceding "yet" is contrastive, not temporal. |
| “I would give him another day” | Future / duration | "Another day" is a prospective interval. |
| “At eleven in the forenoon little Mavis Kitchener came” | Present / clock | An explicit clock time plus "forenoon". |
| “I spent an hour I could ill afford” | Duration | A one-hour interval. |
| “that she whose bidding I then did” | Past | "Then" refers to the earlier arrangement. |
| “I would give him another day, and then” | Future / sequence | "Another day" plus "then" marks a prospective interval and next step. |
| “she whose bidding I then did would always make up” | Past / habitual | "Then" locates the earlier obedience; "always" marks repeated compensation. |
| “Henry was always made up too” | Habitual past | "Always" marks repeated state. |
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
| “she was still an M.D.” | Continuative state | "Still" marks a state continuing at the relevant time. |
| “Combe, I had always thought” | Habitual past | "Always" marks a recurring belief; "after rabbits" in the same page is pursuit, not temporal. |
### Page 40

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now that I was approaching journey’s end” | Present | Present "now" plus a spatial metaphor for ending. |
| “Her spelling was different and it was long ago” | Past | "Long ago" is deliberately vague. |
| “had soon passed” | Past / sequence | "Soon" marks a short interval after the reference point. |
| “Long she was ; but I did not linger to pay court to her” | Possible duration / ambiguity | "Long" may mark duration after "had soon passed," or describe physical length; no firm temporal classification is made. |
| “I could never be sure of that” | Past / negation | "Never" marks persistent uncertainty. |
### Page 41

| Exact wording | Type | Scope / note |
|---|---|---|
| “And then with horrid clearness I had seen a woman” | Sequence | Narrative "and then". |
| “it was not till my marriage with Henry that old Charles Goodfellow dared to hint” | Past / sequence | "Not till" marks a threshold event. |
| “after my husband’s training” | Past / sequence | "After" the training. |
| “I could now get moled and isled” | Present | Present "now". |
| “Then I remembered Henry’s favourite quotation” | Sequence | Narrative "then". |
| “I looked back on my own youth” | Age / life stage | "Youth" names a life-stage period. |
| “sometimes, to catch a whale” | Frequency | "Sometimes" marks recurring occasions. |
| “it was still the first dog” | Continuative / ordinal ambiguity | "Still" marks continuation; "first dog" may be an ordered experience or a dog-category label, so the full reading is Possible. |
| “When I said means, I meant of course lawful ones” | Temporal clause | "When" locates the clarification in the speaking event. |
### Page 42

| Exact wording | Type | Scope / note |
|---|---|---|
| “Were now raging to torture the desert!” | Present / quotation | "Now" inside the quoted verse. |
| “Then I,” | Sequence / quotation | "Then" inside the quoted verse. |
| “but suddenly I was electrically aware” | Sequence | "Suddenly" marks an abrupt onset. |
| “What could come next?” | Future / sequence | "Next" asks for the succeeding item. |
| “I hardly liked to disturb the surface for the first time” | First occurrence | "For the first time" marks a first contact. |
| “sometimes, I think” | Frequency | "Sometimes" marks recurring thought. |
| “sometimes she made little dabbings” | Frequency | "Sometimes" marks repeated action. |
| “cocktail after cocktail” | Sequence / repetition | The repeated pattern "after" marks successive drinks; no amount or timing is inferred. |
### Page 43

| Exact wording | Type | Scope / note |
|---|---|---|
| “Now Ecky passes over to the Dawn” | Present | Present "now". |
| “They ca’d me Ecky when I was a boy” | Age / stage | "When I was a boy" is a life-stage anchor. |
| “I have only known her a few minutes” | Duration | "A few minutes" is a short elapsed interval. |
| “when she talks of him” | Habitual temporal condition | "When" marks the recurring circumstance of the voice change; "the Dawn" is a named venue, not daybreak. |
### Page 44

| Exact wording | Type | Scope / note |
|---|---|---|
| “I sometimes wish, and I wished then” | Habitual / past | "Sometimes" marks recurring desire; "then" anchors a past wish. |
| “I was back in a twinkling at the old fonda in Vera Cruz” | Past / immediacy | "Back in a twinkling" describes a rapid mental return, not a literal journey. |
| “his first St. Bruno” | Ordinal experience / Possible | "First" may mark the first cigar/serving in a sequence; whether first ever or first that sitting is unstated. |
| “second wife’s brother” | Relationship sequence | "Second wife" orders marriages/family stage, not a date; no identity inference. |
### Page 45

| Exact wording | Type | Scope / note |
|---|---|---|
| “It was when that half Pole, half Frenchman” | Past | "It was when" introduces a temporal setting. |
| “I remembered that when Hélène told him of her attachment he gave up brandy” | Past | Temporal clause; the attachment episode is undated. |
| “It was one of the times that he had an absinthe” | Past / repetition | "One of the times" places the episode in a repeated series. |
| “not once or twice, but many times” | Frequency | Explicit repetition count; no clock interval. |
| “The girl was no longer there” | Past / negation | "No longer" marks the end of a prior state. |
| “usually up the first half” | Habitual / ambiguous interval | "Usually" is frequency; "first half" may mean a time-of-day half but leaves its interval unstated, so that reading is Possible. |
| “got normally out of bed” | Habitual | "Normally" marks the usual recurring time/routine. |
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
| “a thunder sunset” | Time-of-day image / Possible | "Sunset" is a time-of-day image; the compound is metaphorical and does not date the scene. |
| “suddenly a birth of little silver frogs” | Onset | "Suddenly" marks abrupt onset in the image. |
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
| “when one of the other sex had preoccupied me” | Past / temporal clause | "When" locates the recurring prior circumstance. |
| “When I greeted him” | Sequence | "When" marks the occasion of greeting. |
### Page 49

| Exact wording | Type | Scope / note |
|---|---|---|
| “I always feel a bit dazed on these occasions” | Habitual | "Always" plus "these occasions" marks a recurring pattern. |
| “was so then” | Past | "Then" refers to the occasion just described. |
| “As I have said, I always did” | Habitual past | "Always" again. |
| “though this was my first introduction to him” | First occurrence | "First" marks the initial meeting. |
| “And I was still alone” | Continuative state | "Still" marks a condition continuing at that point. |
### Page 50

| Exact wording | Type | Scope / note |
|---|---|---|
| “The man had certainly got into his stride at last” | Sequence | "At last" marks the culmination of a process. |
| “the worst excesses of the French Revolution” | Historical period | A historical reference; not a date for the scene. |
| “I always think” | Habitual | "Always" marks recurring opinion. |
### Page 51

| Exact wording | Type | Scope / note |
|---|---|---|
| “beat them twenty-nine times in ten years” | Duration | A ten-year competitive span; the only explicit long interval on the page. |
| “counted a distinct ninety between each beat of my heart” | Interval / recurrence | The wording gives an interval between beats but does not name a unit; none is inferred. |
| “Each beat, I saw, puffed out of my breast like purple smoke from an exhaust” | Recurrent event | "Each" distributes over a repeated heartbeat sequence. |
| “I would have to go slow” | Rate / pace | “Go slow” describes the pace of the contemplated action; no duration is quantified. |

### Page 52

| Exact wording | Type | Scope / note |
|---|---|---|
| “The cardinal was acquitted to-day” | Present | Explicit "to-day"; the historical anecdote is not dated further. |
| “At that moment it seemed incredible” | Past | "At that moment" anchors the narrator's reaction. |
| “that I had ever been an innocent child” | Past / negation | "Ever" in a retrospective negation. |
| “From what I already knew of the man who entered” | Past / aspect | "Already" marks prior knowledge at the moment of entry. |
| “at my first sight of him” | First occurrence | "First sight" marks the initial perception. |
| “till the end of my interview, and even after” | Duration / sequence | "Till" closes the interview; "after" extends beyond it. |
| “page after page” | Sequence / repetition | The phrase orders projected commentary across successive pages of text, not novel pages. |
| “How quickly the quicksands of crime got hold of the mind’s feet” | Rate / duration | “Quickly” directly describes how rapidly a process unfolds; the phrase is metaphorical and does not date a scene. |

### Page 53

| Exact wording | Type | Scope / note |
|---|---|---|
| “So far the mind had been ambling” | Past / extent | "So far" marks the extent of the preceding reflection. |
| “But now I keenly wondered” | Present | Present "now". |
| “that had just been introduced to me” | Past / immediacy | "Just" marks the immediately preceding introduction. |
| “Suddenly I remembered” | Sequence | "Suddenly" marks an abrupt recollection. |
| “from weekly reminders in the more ecstatic newspapers” | Frequency | "Weekly" is a recurring publication interval. |
| “for twenty years to adhere loudly to every ebbing cause” | Duration | A twenty-year span attributed to Sir Paul Trinder. |
| “moving forward ungainly, as if by one hemisphere at a time” | Sequential cadence | "At a time" describes staged progression; no duration is supplied. |
### Page 54

| Exact wording | Type | Scope / note |
|---|---|---|
| “I was feeling about as good as man could feel that day” | Present | "That day" anchors the scene. |
| “as I considered before breakfast” | Past / meal | "Before breakfast" places the reflection earlier that morning. |
| “the old man would be coming to-day” | Present / future | "To-day" plus a prospective "would be coming". |
| “I lit a Nestor and considered her letter once more” | Sequence / repetition | "Once more" marks a repeated examination. |
| “to-day was the day of the meeting at La Belle Alliance” | Present / named day | Two temporal expressions: "to-day" and "the day"; the meeting place is named. |
| “the last clear smear of marmalade” | Ordinal consumption sequence | "Last" marks the final portion in the described breakfast sequence, not a date. |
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
| “when I was technically a mixed infant” | Age / life stage | "Infant" is an explicit developmental stage. |
| “the young day” | Time-of-day image / Possible | "Young day" may mean the early part of the day; it is personified and no clock time is stated. |
| “Gradually a realisation came to me” | Progression | "Gradually" marks development over an interval. |
| “as she always did” | Habitual past | "Always" marks repeated behavior. |
### Page 57

| Exact wording | Type | Scope / note |
|---|---|---|
| “delivered at Brookesley for the first time that day” | Past / first occurrence | "For the first time" plus "that day". |
| “though we were alone again” | Sequence / repetition | "Again" marks a return to an earlier state. |
| “in point of time” | Explicit temporal phrase | The narrator explicitly compares Ben's friend to Felton's meat "in point of time". |
| “so unnecessary, just then” | Past / immediacy | "Just then" locates the reflection in the immediate scene. |
| “until I realised” | Sequence / endpoint | "Until" marks the boundary of the speaker’s realization. |
### Page 58

| Exact wording | Type | Scope / note |
|---|---|---|
| “Considering it was my name month” | Calendar | "My name month" is the narrator's birth month; the page later names May. |
| “Nuts in May, how Freudian” | Calendar | Explicit "May"; the joke depends on the month. |
| “when there came a horribly official knock at the little blue door” | Sequence | Temporal clause; no clock time. |
| “to fly the viscera of his third” | Ordinal event sequence | "Third" numbers a referenced event in an ordered series; no person is identified beyond the text. |
| “over the cooling remains of his fourth” | Ordinal event sequence | "Fourth" likewise numbers an event; no wider chronology or identity is inferred. |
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
| “No more by thee my steps shall be for ever and for ever” | Quoted duration | "For ever" marks unbounded duration in the verse; quotation layer is retained. |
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
| “putting it on again” | Sequence / repetition | "Again" marks a repeated action. |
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
| “a slow methodical brain” | Possible cognitive rate | “Slow” may describe the brain’s processing pace; it could also be a general trait, so no timing is inferred. |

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
| “I had never previously deceived myself” | Past / negation | "Never previously" bounds prior experience. |
| “when yon same star, that’s westward from the pole, had made his course to illume that part of heaven where now it burns” | Past-to-present relation | The "when" clause and "now" explicitly contrast a prior course with the star’s described present; no clock time is inferred. |
| “when one is alone” | General temporal condition | "When" introduces a recurring circumstance, not a dated episode. |
| “done slowly to death” | Rate / duration | “Slowly” describes the time-course of the death process; no duration is quantified. |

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
| “I was never a stinter” | Habitual / negation | "Never" marks a general repeated disposition. |
| “when the young coastguard had tried to prove to her his direct descent from Herebald the Drake” | Past / temporal clause | "When" locates the remembered attempt. |
### Page 72

| Exact wording | Type | Scope / note |
|---|---|---|
| “it was pleasant to sit down and to really find myself alone at last” | Sequence | "At last" marks the end of a social strain. |
| “Those emotional times were trying to us all” | Past / plural | "Those times" refers to a remembered period; not dated. |
| “a touch of Pasquier’s claret soon put me right” | Sequence | "Soon" marks a short interval after the claret. |
| “fading out on an embrace never appealed to me” | Habitual / negation | "Never" is a general negative, not a dated event. |
| “And afterwards the plot” | Sequence | "Afterwards" continues the reading of the magazine story. |
| “through the last paragraphs of the short stories” | Textual sequence | "Last" identifies a final segment in the written sequence, not a narrative page order. |
| “occurred in the first few words” | Textual sequence | "First" identifies the beginning of the text sequence, not a narrative chronology. |
### Page 73

| Exact wording | Type | Scope / note |
|---|---|---|
| *(No explicit temporal marker on this page.)* | — | The page contains conditionals and spatial metaphors ("far away"), but no wording that denotes time, duration, sequence, age, or a named day/date. |

### Page 74

| Exact wording | Type | Scope / note |
|---|---|---|
| “But again I was distracted” | Sequence / repetition | "Again" marks a repeated interruption. |
| “I thought, not for the first time, that it would have caresses for all” | First occurrence / negation | "Not for the first time" implies an earlier occurrence; no date. |
| “it so seldom is” | Frequency | "Seldom" explicitly marks low frequency in the quoted exchange. |
### Page 75

| Exact wording | Type | Scope / note |
|---|---|---|
| “I saw to it that I should be for a moment alone” | Duration | "For a moment" is a brief interval. |
| “which I felt almost certain now would win me the girl” | Present | Present "now". |
| “as it is to be seene to flower in the calends of almost everie month” | Calendar / quotation | The calends (first days) of nearly every month; quoted from Gerard. |
| “after a scant four-and-twenty hours” | Duration / sequence | "After" plus an explicit twenty-four-hour interval. |
| “the blight on the May” | Calendar | "The May" is the month/season; the phrase is metaphorical. |
| “when I smoke” | Habitual temporal condition | "When" marks a recurring circumstance. |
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
| “his third wife” | Relationship sequence | "Third" orders a marriage/family stage without giving dates or identifying anyone. |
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
| “An old fellow who would be young again” | Return / repetition | "Again" marks a return to a former state; "old/young" alone is not counted as an age anchor. |
| “yet it will be” | Future / continuative | In this contrast, "yet" means that the event remains to come, not merely "however." |
| “a preliminary glass of sherry” | Sequence / prior stage | "Preliminary" places the drink before the planned next action; no elapsed time is inferred. |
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
| “at the very beginning” | First occurrence | The temporal anchor is "at the very beginning"; "first dog" is now recorded as a separate experiential sequence. |
| “but you never knew Henry” | Habitual / negation | "Never" is a general negative. |
| “He was the third dog I had had in London” | Ordinal life sequence | The ordinal locates an owned dog in a sequence over the speaker’s life; no date is given. |
| “It was the first dog I noticed” | First experience | "First" marks an experiential sequence, followed by "at the very beginning." |
### Page 83

| Exact wording | Type | Scope / note |
|---|---|---|
| “I must learn Spanish one of these days” | Future / indefinite | "One of these days" is an unspecified future. |
| “the late night final” | Time of day | "Late night" locates the newspaper's final edition. |
| “hurried away perforce without gaining her point” | Rate / sequence | “Hurried away” describes a rapid departure, not the page’s position in any chronology. |
| “daughterly swiftness” | Rate / pace | “Swiftness” directly qualifies the retrieval’s pace; it does not establish a scene duration. |
| “that slow sweet name” | Possible rate / cadence | “Slow” may describe a prolonged sound/cadence, but could be purely evaluative; retained as Possible. |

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
| “I was still going strong” | Continuative state | "Still" marks continuation; "next room" nearby is spatial. |
### Page 86

| Exact wording | Type | Scope / note |
|---|---|---|
| “Next day I let Caroline Jasmine---what a name!---do her very damnedest for my guest” | Future | "Next day" relative to the preceding scene. |
| “But I was doubtful of her influence all the while” | Duration | "All the while" spans the preceding activity. |
| “a tool I have used, and shall use again, turned, as it were, under my hand last week” | Past / future repetition | "Last week" is the explicit interval; "shall use again" projects repetition. |
| “I hasten to inform him or her” | Possible immediacy / pace | “Hasten” can denote prompt communication, though here it may be a rhetorical transition; no chronology follows. |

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
| “their first quarrel” | First event | "First" orders a quarrel in the relationship’s sequence. |
| “his third son” | Family-order sequence | "Third" gives birth/order position, not a date. |
| “began to say things” | Onset | "Began" explicitly marks the start of the repeated speech/action. |
### Page 89

| Exact wording | Type | Scope / note |
|---|---|---|
| “The ancient had then sat down among the heather” | Past / sequence | "Then" refers to the preceding arrival. |
| “even a momentary separation” | Duration | "Momentary" is an explicit very short interval. |
| “it lay at that moment beneath my lips” | Past / simultaneity | "At that moment" locates the gesture in the immediate scene. |
| “anyone to whom one has just been introduced” | Past / immediacy | "Just" marks the immediately preceding introduction. |
| “without ever having been satisfied with it” | Past / negation | "Ever" ranges over possible prior occasions. |
| “Intermittent but long” | Frequency / duration | "Intermittent" marks repeated separated occurrences and "long" marks duration; both are quoted speech. |
### Page 90

| Exact wording | Type | Scope / note |
|---|---|---|
| “While my mind had been thus far away” | Simultaneous past | "While" marks the span of the distraction. |
| “and now deposited, with the bitter sang-froid of the unworldly, a dilapidated deer-stalker” | Present | Present "now". |
| “I was glad when it ceased” | Sequence | Temporal clause; "when" marks the end of the howling. |
| “Whistler’s jibe I had always taken personally” | Habitual | "Always" marks a standing reaction. |
| “Was all my endeavour to be in the future?” | Future | Explicit "future". |
| “Would I never do anything in the present?” | Present / negation | "Never" plus explicit "present". |
| “and who yet reserved a thousand chariots in full force” | Possible continuative | "Yet" may mean "still" (temporal continuation) or "nevertheless" (adversative); retained as Possible with both readings open. |
### Page 91

| Exact wording | Type | Scope / note |
|---|---|---|
| “In my youth I had been worried” | Age / stage | "Youth" is a life-stage anchor. |
| “when, in my student days, I had been known as the Smiler with the Knife” | Age / stage | "Student days" plus "when"; undated. |
| “Afterwards I found it better in practice” | Sequence | "Afterwards" follows the reflection on youth. |
| “The Blue Rocket was still going down next day” | Future / continuative | "Next day" is the temporal marker; "still" is continuative. |
| “At least I was the last” | Possible sequence / rank | "Last" may mark a final position in a sequence or a rank; the sequence is unspecified, so no chronology is inferred. |
| “I would not say at last I was the least” | Possible sequence / wordplay | "At last" can mark an endpoint, while the phrasing also plays on "at least"; the temporal force is left Possible. |
| “just before its fellow was shot out” | Past / immediacy | "Just before" is a precise relative interval. |

### Page 92

| Exact wording | Type | Scope / note |
|---|---|---|
| “My earlier days had been so different” | Past / comparison | "Earlier days" is a generalised past. |
| “that there was now” | Present | Present "now". |
| “I bit into the last of the oysters” | Ordinal consumption sequence | "Last" marks the final oyster in the described eating sequence, not a date or duration. |
| “when to be nursed by her and to submit to her stories” | Past | Temporal clause; the nursing period is undated. |
| “I wondered what Henry would think of next” | Future / sequence | "Next" projects the succeeding thought. |
| “I had plenty of time, my watch said” | Present / timekeeping | "Time" plus the watch as a measuring device. |
| “the barren moon of the near-by clock” | Timekeeping | The clock face is a time-telling object; no reading is given. |
| “and then fallen away” | Sequence | Narrative "then". |
| “When all her desire had been to give me a lap” | Past / temporal clause | "When" locates the aunt’s former desire. |
| “Yet now my heart leaps, O beloved” | Quoted present / contrast | "Now" is deictic in the verse; "yet" may be adversative. The quotation layer is explicit. |
| “those lilies still” | Quoted continuative | "Still" marks continuing life in the verse; the following printed line continues "living and blue." |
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
| “I was not to be hurried” | Pace / delay | “Hurried” describes the intended pace of the action, without specifying elapsed time. |
| “The money changed hands slowly” | Rate / duration | “Slowly” marks the transaction’s pace; no interval is quantified. |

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
| “swift-darting as the stars” | Possible rate / simile | “Swift” marks rapid movement in a simile; the image does not give a dated interval. |
| “rapidity resting on depth” | Possible rate / quality | “Rapidity” may describe speed of movement or mental action; the referent is uncertain, so no chronology is inferred. |

### Page 100

| Exact wording | Type | Scope / note |
|---|---|---|
| “Why should I think of Henry at this particular juncture?” | Present / juncture | "At this particular juncture" marks the immediate narrative moment. |
| “A sorry thing to be last noticed” | Sequence / finality | "Last" marks the final notice. |
| “as flush---oh, you wicked woman---as May” | Calendar | "May" is the month; the simile is seasonal. |
| “Henry, I feel it, is for the first and last time getting out of hand” | Sequence / finality | "First and last time" marks a singular culmination. |

## Ambiguous scope decisions and exclusions

- **Aspect vs contrast:** Page 2 “yet I alive” and Page 80 “yet it will be” are retained as Possible/temporal because a continuation reading is available; Page 9 “yet one I vaguely distrusted,” Page 12 “Yet the keen eyes…,” Page 14 “yet not like,” Page 20 “and yet,” Page 31 “Yet could I,” Page 38 “Still you couldn’t…,” Page 68 “Yet, I supposed…,” Page 88 “Yet I knew…,” and Page 99 “Still I had…” are adversative and not counted. Page 90 “who yet reserved…” remains Possible between “still” and “nevertheless.”
- **Spatial or pursuit senses:** Page 8 “before me,” Page 21 “after him,” Page 39 “after rabbits,” Page 66 “before me,” Page 69 “before my eyes,” Page 90 “before me,” and Page 100 “past Woolworth’s” are not temporal relations. The Page 25 initial “After” is retained only as a Possible incomplete connective; it does not authorize a link to another printed page.
- **Ordinals:** event/experience sequences are included where the wording supports them: Page 3 second pill, Page 10 third point, Page 23 first/second with an omitted referent (Possible), Page 26 first two killings, Page 44 first St. Bruno (Possible) and second wife, Page 54 last serving, Page 58 third/fourth, Page 72 first/last textual positions, Page 77 third wife, Page 82 third/first dog experiences, Page 88 first quarrel/third son, and Page 92 last oysters. Pure spatial rank (“second cellar”), title/rank (“first Lord King”), adjective rank (“second-best bed”), and remaining quantity (“three more left”) are excluded. No person is identified and no full sequence is inferred.
- **Ambiguous adjectives/metaphor and rate:** Page 23 “so sudden,” Page 31 “slow,” Page 33 “just opened,” Page 35 “good time,” Page 40 “Long she was,” Page 41 “still the first dog,” Page 44 “first St. Bruno,” Page 45 “first half,” Page 47 “thunder sunset,” Page 51 “distinct ninety,” Page 56 “young day,” Page 65 “slow methodical brain,” Page 83 “slow sweet name,” Page 86 “hasten to inform,” Page 90 “yet reserved,” and Page 91 “at least…last / at last…least” are marked Possible or explained in the page record. They do not support stronger chronology claims. Explicit process-rate wording is included as a rate/pace marker, not converted into a dated interval.
- **Rate and pace:** Direct speed/tempo descriptions are in scope when they qualify an action or process, including “Toll slowly,” “a quick stroll,” “go slow,” “how quickly” a process unfolded, “done slowly to death,” and “money changed hands slowly.” “Dame Quickly” is a proper name, and “quick ears” denotes sensory acuity rather than rate. Poetic, cognitive, or rhetorical rate descriptions (Pages 31, 65, 83, 86, 99) are included only as Possible. This category records tempo/rate, not elapsed time, a date, or cross-page order.
- **Names and non-temporal forms:** modal “may”; May when it is a person or part of “may be”; “Dawn” as a venue; “dawn mist” as a product; “after” meaning pursuit or being named after someone; “each” in “each other” or “every” as a distributive quantifier; and bare “old/young” descriptors are not counted without a temporal role. Page 65 “used to pigeon-holing” means accustomed to and is not the past-habit construction; Page 50 “sat quite still” describes posture.
- **Abstract time language:** include a phrase when it asserts a limit, duration, or opportunity (“time was not unlimited,” “time to square accounts,” “no fit time,” “good time” Possible, “waste of time”). Exclude “time” when it is only an abstract topic (“time factor” / “to think of time”) without a temporal relation. This is a scope choice, not a claim that the phrases are unimportant.

## Verification (completed by different agent)

- Verifier agent / date: zoe · 20261216 (independent of author)
- Quote/page re-check: Reran `solving/scripts/CJ-019__leo__verify-temporal-inventory.py`: PASS, 100 source/inventory pages, 100 review rows, 619 unique page/quote pairs, 619 fixed-string checks, zero mismatches, 158 additions including 16 rate/pace spans, one specified Page 12 removal, and all three CJ-017 witnesses. Independently checked four omitted onset phrases against their printed pages and verified they are absent from their respective page tables using `solving/scripts/CJ-026__zoe__audit-cj019-omissions.py`.
- Reasoning, alternatives, falsifier, source log checked: Reviewed the stated inclusion/exclusion criteria, all 100 page disposition notes, the listed rate/pace additions, the Possible-case policy, and source disclosure. Rate/pace items are reasonably marked where figurative or interpretively uncertain. However, the declared scope expressly includes onset, while four clear event/process onsets are missing. A narrower policy excluding onset verbs could resolve these only if the scope were amended and comparable entries reclassified; that is not the current declared scope.
- Result: challenge — mechanical quote/page membership and table structure are verified, but semantic coverage under the finding’s own rules is not complete. Do not add a semantic acceptance ledger row; AF-CJ-015 remains limited to its mechanical subset.

### Challenge evidence: omitted onset phrases

Each exact phrase occurs on the stated printed page in `Cains_Jawbone_full_text.md`, but no quoted table span on that page represents the onset. These are not ordinary tense alone: the lexical verbs *started/began* explicitly mark commencement, a category the inventory’s inclusion rules name.

| Page | Exact short quote | What is missing |
|---:|---|---|
| 33 | “He started reading a letter from a woman” | Start of the reading event; the Page 33 disposition does not mention it. |
| 40 | “I began to ask myself disconcerting questions” | Onset of the questioning process; the Page 40 disposition instead notes other additions and ambiguity. |
| 62 | “Yes, I began to understand” | Onset of understanding; the Page 62 table includes nearby “And then I thought…” but not this onset. |
| 65 | “I started to read Hardy’s exquisite production” | Start of the reading event; the Page 65 table has “until I came to the end” but omits the explicit beginning. |

The omission findings above are **Established** as source/page and table-absence observations. The conclusion that they defeat the claimed semantic coverage under its written inclusion rule is **Probable**: each is a clear onset, but a deliberately narrower convention excluding lexical event-onset verbs could be adopted if consistently stated and applied. Falsifier: demonstrate that each phrase is represented in its page table or amend the scope with a principled rule that excludes these onsets and consistently reclassifies comparable included examples.

## Open questions / handoff

Independent reviewer: first inspect the **Possible** entries and the rate/pace decisions on Pages 23–25, 31, 33–35, 40–45, 47, 51–56, 65, 83, 86, 90–92, 99; then sample the remaining pages against the inclusion/exclusion rules and rerun the committed verifier. Accept or challenge semantic coverage with specific page/quote evidence. Do not infer a page order, identity, murderer, victim, motive, or allusion source.
