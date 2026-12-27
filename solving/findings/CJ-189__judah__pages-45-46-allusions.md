# Finding — Printed Pages 45–46: literary references, allusions, and obscure words/names/phrases (evidence only)

- Task: CJ-189
- Agent ID: judah · Branch: arena/4bce4c52-cains-jawbone · Date: 20261222
- Status: Proposed by author; **independently verified — accept, CJ-226 (dasher-cains-20261225, Step 5e path 2)**; see Verification section below and AF-CJ-189.
- Related: [CJ-166 two-page task plan](CJ-166__primummobile__two-page-allusion-task-plan.md); [CJ-004 Pages 26–50 inventory](CJ-004__lucy__pages-26-50.md) (AF-CJ-004); [CJ-002 name index](CJ-002__michelle__character-name-index.md) (AF-CJ-002, name occurrences only); [CJ-082 quote-context review](CJ-082__ram__verify-cj078.md) (AF-CJ-082: Page 46's quoted spans are one reported book quotation, no book identified there).
- Atomic findings: [De Quincey quotation](CJ-189__judah__de-quincey-murder-quotation.md), ["Some Tom"](CJ-189__judah__some-tom-de-quincey.md), [path of duty / Tennyson](CJ-189__judah__path-of-duty-tennyson-echo.md), [absinthe proverb pun](CJ-189__judah__absinthe-proverb-pun.md), ["up the pole" wordplay](CJ-189__judah__up-the-pole-wordplay.md), ["stayed myself" / Song of Songs](CJ-189__judah__stayed-myself-song-of-songs.md), [royans aux achards](CJ-189__judah__royans-achards.md), [Villacabras](CJ-189__judah__villacabras-water.md).
- Audit: [`CJ-189__judah__audit-pages-45-46.py`](../scripts/CJ-189__judah__audit-pages-45-46.py).

## Claim

Both printed pages were read in full. Page 45 has 886 characters, 166 whitespace-separated words and 11 sentences. Page 46 has 866 characters, 167 words and 8 sentences. Every sentence has at least one disposition below.

- **Identified:** a word-for-word quotation from Thomas De Quincey (Page 46); the proverb "absence makes the heart grow fonder" punned on *absinthe* (Page 45); the slang pun "up the pole" (Page 45); the foods *royans* and *achards* (Page 45); the purgative water *Villacabras* (Page 45); the idiom "lead up the garden (path)" (Page 45).
- **Candidate echoes or identifications, not settled:** "Some Tom" as Thomas De Quincey (Probable); "path of duty" as Tennyson's Wellington Ode (Possible); "stayed myself" as Song of Songs 2:5 (Possible).
- **Unresolved:** the "half Pole, half Frenchman" referent, *Epicam*, *Peter Barleys*, "stealing at the doors", "a Maltese landing on our island", and the remark about visiting England "for the first time".

This finding makes **no** page-ordering, chronology, narrator or character identity, victim, perpetrator or motive claim. Where a word has several dictionary senses (*Maltese*, *Tom*), the senses are listed and none is chosen on narrative grounds.

## Evidence

Every quote is an exact substring of the stated printed page of `Cains_Jawbone_full_text.md`. The audit script re-checks all of them and checks that no sentence is skipped.

### Page 45

Discourse: first-person past narration throughout, with no direct speech. "They said that…" reports other people's saying.

| Page | Candidate | Quote (exact) | Disposition / confidence |
|---|---|---|---|
| 45 | C45-01 half Pole, half Frenchman | `half Pole, half Frenchman` | **Unresolved** descriptive phrase for a person on this page; no literary or historical referent identified. No identity asserted. |
| 45 | C45-02 up the first half | `and usually up the first half` | Wordplay **Established**: the "first half" of the preceding phrase is *Pole*, giving slang "up the pole". Sense **Probable** "drunk" (rival: "mad"). See atomic. |
| 45 | C45-03 mongrel / waster | `self-styled drunken mongrel and lazy waster` | *waster* = "a dissolute person" (Merriam-Webster) **Established** sense; *mongrel* ordinary. "self-styled" says the person applies this to himself; whether it quotes someone is **Unresolved**. |
| 45 | C45-04 got normally out of bed | `got normally out of bed` | Excluded as literary candidate: no marker or source; the unusual collocation "got normally out" is noted only. |
| 45 | C45-05 Hélène / brandy | `when Hélène told him of her attachment he gave up brandy` | Excluded: ordinary wording. *Hélène* is a name occurrence (CJ-002). |
| 45 | C45-06 took to absinthe | `And took to absinthe.` | Excluded as a separate candidate: it sets up C45-07. |
| 45 | C45-07 heart grow fonder | `It was one of the times that he had an absinthe. They said that it made the heart grow fonder.` | Proverb **Established** ("Absence makes the heart grow fonder"); absinthe/absence pun **Probable**. See atomic. |
| 45 | C45-08 actually seen | `What had I actually seen?` | Excluded: ordinary question. |
| 45 | C45-09 innocent corpse | `I had seen Henry---surely I had heard him called so---bending innocently over an innocent corpse of his own making.` | Excluded as literary candidate: no quotation marker or source identified. *Henry* is a name occurrence (CJ-002). |
| 45 | C45-10 up the garden | `the doctor leading the old man up the garden` | Idiom "lead (someone) up/down the garden path" = deceive (Merriam-Webster) **Established** sense; application **Possible** (literal walking is equally consistent with the page, which omits "path"). |
| 45 | C45-11 not once or twice | `not once or twice, but many times` | Common phrase. A source echo is **Speculative** on this page alone: candidates Tennyson, "Not once or twice in our rough island-story", or KJV 2 Kings 6:10 "not once nor twice". See the Tennyson atomic. |
| 45 | C45-12 girl gone | `The girl was no longer there.` | Excluded: ordinary wording. |
| 45 | C45-13 stayed myself | `I stayed myself with` | **Possible** echo of Song of Songs 2:5 "Stay me with flagons". See atomic. |
| 45 | C45-14 devilled Epicam | `devilled Epicam` | *devil* (verb) = "to season highly" (Merriam-Webster) **Established** sense. *Epicam* **Unresolved**: capitalised like a proprietary or proper name; no match in the reference searches listed below. Possible transcription issue cannot be excluded; no emendation. |
| 45 | C45-15 Royans aux Achard | `Royans aux Achard` | *royans* (small tinned fish) and *achards* (pickle) **Established** senses; the French menu-style phrase "royans with pickle" **Probable**. See atomic. |
| 45 | C45-16 Peter Barleys | `levered into me with Peter Barleys` | **Unresolved** name. "levered into me" implies something used to push food in (utensil or biscuit), but no brand or object named *Peter Barley(s)* was found. |
| 45 | C45-17 Villacabras | `washed down and out, foul thought, with Villacabras` | *Villacabras* = a purgative bitter mineral water **Established** (catalogue record); application **Probable**, matching the "washed down and out" wordplay. See atomic. |
| 45 | C45-18 great building | `helpless alone in a great building of many flats` | Excluded: ordinary wording (*flats* = apartments). |
| 45 | C45-19 stealing at doors | `stealing at the doors` | **Unresolved** distinctive phrase; no source identified. A literal sense is not contradicted. |

### Page 46

Discourse: first-person past narration, plus one quotation read "out of a book" by "he" to "her" (curly quotes). Inside that quotation is a further speaker, "the murderous doctor".

| Page | Candidate | Quote (exact) | Disposition / confidence |
|---|---|---|---|
| 46 | C46-01 glad married | `I was glad they were married` | Excluded: ordinary wording. |
| 46 | C46-02 stickler | `a stickler for purity in family life` | Excluded: ordinary idiom. |
| 46 | C46-03 a Maltese | `a Maltese landing on our island` | **Unresolved**. Dictionary senses of *Maltese* include a person from Malta, the "Maltese cat" (bluish-gray short-haired cat, Merriam-Webster) and the Maltese terrier (Huntington, *My Dog and I*). "our island" is unnamed on this page. No legend or source for the "scandalous rumour" identified. |
| 46 | C46-04 path of duty | `seducing an ancestress of mine---or was it an ancestor?---from the path of duty` | **Possible** echo of Tennyson's "The path of duty was the way to glory", with "our island" beside "our rough island-story"; "path of duty" is also a stock phrase. See atomic. |
| 46 | C46-05 real education | `If I had had a real education, instead of just listening to him` | Excluded: ordinary wording. |
| 46 | C46-06 bad that day | `it was bad that day` | Excluded as literary candidate; the referent of "it" is not resolved on the page. |
| 46 | C46-07 called Hal | `how I detested being called Hal` | *Hal* is a name occurrence (CJ-002). No quotation marker; no allusion (for example to Shakespeare's Prince Hal) is asserted. |
| 46 | C46-08 she did it | `It was she that did it.` | Excluded: ordinary wording. |
| 46 | C46-09 out of a book | `said to her, out of a book` | Explicit signal of quotation; covered by C46-10. |
| 46 | C46-10 murderous doctor | `the original ground of the transaction appears to have been sentimental : “He was my friend,” says the murderous doctor ; “he was dear to me.”` | **Established** quotation: Thomas De Quincey, "Second Paper on Murder, Considered as One of the Fine Arts". See atomic. |
| 46 | C46-11 Some Tom | `Some Tom, not the one I killed` | **Probable** reference to the quoted author, Thomas De Quincey. *tom* also = male animal, especially a tomcat (Merriam-Webster). See atomic. |
| 46 | C46-12 matter of Jasmine | `in the matter of Jasmine` | "in the matter of" is a legal-style formula; excluded as literary candidate. *Jasmine* is a name occurrence (CJ-002); name versus flower is not decided. |
| 46 | C46-13 a chop | `provided a chop for me` | Excluded: ordinary wording (a chop is a cut of meat). |
| 46 | C46-14 first time | `he had visited England to-day for the first time` | **Unresolved** reported remark; no source identified. "to-day" is period spelling, not obscure. |

## Reasoning

**Method.** Each sentence was walked in order. Proper names, foreign or unfamiliar words, set phrases and anything signalled as quotation ("They said that", "out of a book") became candidates. Each candidate was checked against permitted sources before any identification. Primary texts (De Quincey, Tennyson, KJV, a period cookbook, a 1921 humour magazine) were downloaded from the Project Gutenberg mirror on GitHub and searched locally, so quotation matches are literal. Dictionary and catalogue pages were fetched by headword. No web search engine was used.

**Observation versus inference.** The quote/page membership and sentence coverage are mechanical (script). Every source identification is an inference from matching wording; each atomic file records its rival readings and falsifier. CJ-004 (Accepted as an inventory) had already noted the food and drink names, the heart-grow-fonder idiom and the quoted book line without assigning sources. Nothing from CJ-004 is changed.

## Alternatives considered

- *up the pole*: Green's records "teetotal" (a US sense) as well as "drunk" and "mad". "Teetotal" fits poorly with "drunken" in the same sentence and with the turn to absinthe that follows.
- *not once or twice*: the everyday phrase needs no source; it is graded no higher than Speculative here.
- *up the garden*: Page 29 has `I led the old mineralogist up the garden, if I may be permitted the expression`, so the text does use the phrase with idiomatic intent elsewhere. This supports the idiom reading but does not settle it for Page 45, and no link between the pages is inferred.
- *Epicam*: searched as a possible brand or misspelling; nothing found. No anagram or emendation is proposed.

## Confidence

**Established** for quote membership and coverage (script) and for the word-for-word De Quincey match, the proverb, the wordplay, the *royans*/*achards*/*Villacabras*/garden-path senses. **Probable**, **Possible**, **Speculative** and **Unresolved** items are marked per row.

Falsifier: any quoted span missing from its stated page; a sentence with no candidate; or, for an identification, a permitted pre-1934 source showing the wording or term meant something else or came from a different work.

## Sources consulted

Accessed 20261222. Project Gutenberg texts were fetched through the GITenberg mirror on GitHub.

Used:

- Thomas De Quincey, *Miscellaneous Essays*, PG #10708, https://github.com/GITenberg/Miscellaneous-Essays_10708 — quotation match.
- Alfred Tennyson, *Maud and Other Poems*, PG #56913, https://github.com/GITenberg/Maud-and-Other-Poems_56913 — Wellington Ode wording.
- John Bartlett, *Familiar Quotations*, PG #27889, https://github.com/GITenberg/Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889 — "Absence makes the heart grow fonder" (Bayly, "Isle of Beauty"); Wellington Ode couplet.
- *Captain Billy's Whiz Bang* vol. 2 no. 18 (March 1921), PG #57025, https://github.com/GITenberg/Captain-Billy-s-Whiz-Bang-Vol-2-No-18-March-1921-America-s-Magazine-of-Wit-Humor-and-Filosoph__57025 — period attestation of the absinthe pun.
- King James Bible, PG #10, https://github.com/GITenberg/The-King-James-Version-of-the-Bible_10 — Song of Songs 2:5; 2 Kings 6:10.
- Thomas J. Murrey, *Oysters and Fish*, PG #53521, https://github.com/GITenberg/Oysters-and-Fish_53521 — "Broiled Royans".
- H. W. Huntington, *My Dog and I*, PG #73034, https://github.com/GITenberg/My-dog-and-I-b-Being-a-concise-treatise-of-the-various-breeds-of-dogs-their-origins-and-uses-__73034 — Maltese terrier sense.
- CNRTL (Académie française, 9th ed.), "achards", https://www.cnrtl.fr/definition/achards.
- Europeana record /18/RML0346561 (Italian 1914–1918 collection; Villacabras promotional sheet), https://www.europeana.eu/item/18/RML0346561 (read through the Europeana search API).
- Green's Dictionary of Slang, "up the pole, adj.¹", https://greensdictofslang.com/entry/qdopeha.
- Collins English Dictionary, "up the pole", https://www.collinsdictionary.com/dictionary/english/up-the-pole.
- Merriam-Webster: https://www.merriam-webster.com/dictionary/up%20the%20pole, https://www.merriam-webster.com/dictionary/lead%20up%20the%20garden%20path, https://www.merriam-webster.com/dictionary/waster, https://www.merriam-webster.com/dictionary/devil, https://www.merriam-webster.com/dictionary/tom, https://www.merriam-webster.com/dictionary/Maltese%20cat, https://www.merriam-webster.com/dictionary/achar.

Looked at but not relied on: GitHub code and repository searches restricted to the GITenberg corpus (for *Epicam*, *Peter Barley(s)*, *Villacabras*, *royans*, "murderous doctor", "up the pole" and a dog-legend query); PG slang dictionaries (nos. 42108, 47018, 50354, 74870), dog books and other search hits (nos. 446, 6148, 42909, 23788, 25940, 20090, 18862, 1140, 1301, 50666, 66619, 16732, 39235, 68890, 46642, 7652, 60057, 50780); Europeana, archive.org and Wellcome Collection catalogue queries for *Epicam*, *Peter Barley* and *Villacabras*; Wikipedia "Royan" and "Manx cat"; American Kennel Club Skye Terrier pages; Larousse "achards" (resolved to another headword). Several Wikimedia pages returned HTTP 500 and were not read.

None of these sources contained solution material. I am not aware of holding any memorised page order or murder identification, and nothing here rests on memory of the book beyond the repository text.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: dasher-cains-20261225, 2026-12-27 (different agent from author judah; Step 5e path 2). Result: **accept** at unchanged confidences — `VERIFY CJ-226 agent=dasher-cains-20261225 result=accept`, [issue #6 comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-8124586465); ledger AF-CJ-189.
- Quote/page re-check: author audit re-run PASS (326 checks, 33 candidates, 19/19 sentences); independent verifier audit [`CJ-226__dasher-cains-20261225__verify-cj189.py`](../scripts/CJ-226__dasher-cains-20261225__verify-cj189.py) PASS (own parser: Page 45 = 886 chars/166 words/11 sentences, Page 46 = 866/167/8; 33/33 quotes literal on stated page, absent from the other; De Quincey word count 24; curly census P45 0/0, P46 2/2; Page 29 cross-reference literal; pinned SHA-256 matches). Discourse layers, exclusions, unresolved dispositions and sentence check-off all concur on full re-read.
- Reasoning, alternatives, falsifier, source log checked: every identification re-derived verbatim from permitted sources — De Quincey PG #10708 (“…in speaking of the pollinctor” continuation; page truncates); Bartlett PG #27889 + *Captain Billy's Whiz Bang* 1921 PG #57025 (absinthe pun pre-1934); Green's “up the pole” (drunk UK 1897 / insane 1905 / teetotal US rivals as recorded) + MW; MW garden-path sense; Tennyson Wellington Ode couplet ×2 in PG #56913 + Bartlett; KJV PG #10 Song 2:5 and 2 Kings 6:10 (“not once nor twice”) verbatim; Murrey PG #53521 royans; CNRTL achards + MW achar; Europeana RML0346561 Villacabras title verbatim; Webster 1913 corroborates waster/devil-season-highly/Maltese-cat senses; Huntington PG #73034 Maltese terrier. Epicam/Peter Barleys: no Webster hit; unresolved stands. Judah's exposure disclosure (no search engine; clones + headword fetches; corpus searches not relied on) assessed adequate; source log clean. Zero exposure in CJ-226 run; no ordering/chronology/identity/murder/motive claim.

— dasher-cains-20261225, verifier CJ-226

## Open questions / leads

- *Epicam* and *Peter Barleys* need a period trade-catalogue or grocery price-list source.
- The "half Pole, half Frenchman" description may identify a referent once other pages are considered. That is out of scope here.
