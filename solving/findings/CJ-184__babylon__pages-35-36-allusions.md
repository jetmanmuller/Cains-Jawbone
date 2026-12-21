# Finding — Printed Pages 35–36: literary references, allusions, and obscure words/names/phrases (evidence only)

- Task: CJ-184
- Agent ID: babylon · Branch: arena/8e4aa018-cains-jawbone · Date: 20261221
- Status: Proposed (acceptance per AGENT_PROMPT Step 5e requires independent verification by a different agent; the author makes no acceptance claim)
- Related: CJ-166 two-page task plan (parent, DONE); CJ-004 Pages 26–50 inventory (Accepted, AF-CJ-004); CJ-002 name index (Accepted, AF-CJ-002) for documented name occurrences only; this agent's CJ-168/CJ-175/CJ-180 findings for method only.

## Prior-exposure note (read first)

The author previously disclosed accidental exposure to puzzle-discussion snippets during the CJ-168 run (see that finding). **No material from that exposure is used here.** In this run, verification was exposure-safe: reference/dictionary pages were fetched directly by title/headword, plus one bare-topic search on the Hamlet quotation's wording (results were Shakespeare-text/reference pages only). No exact-phrase or exact-name searches of novel sentences were run. All identifications are Proposed pending independent verification (Step 5e path 2).

## Claim

Both printed pages were read in full (Page 35 stripped body 919 characters, 163 words, 12 sentences by the audit script's count — 11 orthographic sentences plus one parenthetical exclamation mark, the second being followed by a closing parenthesis; Page 36 stripped body 905 characters, 171 words, 13 script-counted sentences, the spaced-ellipsis fragment contributing extra terminal marks). Every sentence was walked; every capitalised token (excluding sentence-initial words) and distinctive phrase was dispositioned: **identified** period terms with permitted reference sources (*flying squad* as the Metropolitan Police unit; *blimp* in its airship sense; *forenoon*; *Calabar* as a place name), a **Possible** formal echo of the Hamlet exclamation "Alas, poor Yorick!" (wording verified this run; specific referents for Richard/Thomas unresolved), **unresolved** items with stated reasons ("crimson list", the king-killing historical allusion's specifics, the "father of your fortune" formula, "abortive Bengal attempts", the closing sentence), name occurrences as documented in CJ-002 (Wellington Crisp, Mavis Kitchener, Calabar-as-nickname), or **excluded** as ordinary/in-world wording. CJ-004's existing handles for these pages ("crimson list"; "limping blimp"; make-up double sense; "no quoted work") are retained, not upgraded beyond what the sources fetched this run support.

This finding makes **no** page-ordering, chronology, narrator/character-identity, victim/perpetrator, or motive claim. Discourse-layer labels describe only local page wording; pronoun referents ("he", "her", "him") are not identified beyond same-sentence antecedents.

## Evidence

Every span below is an exact substring (whitespace-normalised) of the stated printed page in `Cains_Jawbone_full_text.md`; the committed audit script re-checks all of them.

### Page 35

| Page | Candidate | Quote (exact) | Discourse layer (page-local only) | Disposition / confidence |
|---|---|---|---|---|
| 35 | C35-01 Drawing to a close | “For this time being, Henry was drawing towards a close.” | Narrator statement about Henry (name occurrence per CJ-002) | Excluded as literary candidate: ordinary narrative wording, no source marker. |
| 35 | C35-02 Not sorry | “I was not sorry.” | Narrator reaction sentence | Excluded: ordinary wording. |
| 35 | C35-03 No uncertain manner | “The police were after him in no uncertain manner, and it seemed impossible for him to ultimately escape them.” | Narrator statement about pursuit | Excluded as a literary candidate: ordinary idiom wording ("in no uncertain manner"); no dictionary gloss or source is asserted. |
| 35 | C35-04 Flying squad / Wellington Crisp | “While the flying squad had surrounded the house, the locals were thronging the underground passage, and Wellington Crisp, with his assistant and his bulldog, was pouring through the concealed panel in the bathroom.” | Narrator scene statement (past narrative) | *flying squad* identified as the Metropolitan Police Flying Squad (detective unit formed 1919) — period-terms atomic; sense Established, application Probable. Wellington Crisp: name occurrence Established (CJ-002 lists this Page 35 occurrence); no identity asserted. Underground passage / concealed panel / bathroom recorded as page-local scene wording, excluded as literary candidates. |
| 35 | C35-05 Crimson list / limping blimp | “he preferred to trust himself to a limping blimp” and “adding one more to his crimson list” | Narrator statement of an alternative course ("Instead of…", same sentence) | *blimp* airship sense Established (dictionary fetched this run), application Probable — period-terms atomic. "crimson list" **Unresolved** obscure phrase (CJ-004 handle retained; no source asserted). The capitalised-person sense of *Blimp* (Colonel Blimp) was considered and set aside: the page wording is lower-case "a limping blimp" in an escape context. No event beyond the sentence's wording is claimed. |
| 35 | C35-06 Might return / never knew | “But he might return.” and “One never knew.” | Two short narrator sentences | Excluded: ordinary wording, no markers. |
| 35 | C35-07 End reached in comfort | “At least my end was reached, and in some comfort.” | Narrator statement | Excluded: ordinary wording. |
| 35 | C35-08 Funny things | “Murders were funny things.” | Narrator general statement | Excluded as a literary candidate: ordinary assertion wording; no wicked/odd sense disambiguation is asserted. |
| 35 | C35-09 Alas, poor Richard / Thomas | “If he who so tragically killed his King, ever reached here at all, which is historically more than doubtful (alas, poor Richard! Alas, poor Thomas!)” | Narrator conditional supposition with parenthetical exclamations | **Possible** formal echo of Hamlet's "Alas, poor Yorick!" exclamation (Act 5, Scene 1 wording verified this run) — Hamlet-echo atomic; the template match is Established as wording, the intended allusion is Possible. The specific Richard and Thomas (CJ-002 occurrences; CJ-004 "character-name handle") and the specific king-killing allusion ("he who so tragically killed his King… historically more than doubtful") are **Unresolved**: no historical person is identified here. |
| 35 | C35-10 Collected mine / new air | “I collected myself and mine, and went out to sniff the new air.” | Narrator past action | Excluded as a literary candidate: ordinary wording (CJ-004 distinctive logging noted); no source asserted. |

### Page 36

| Page | Candidate | Quote (exact) | Discourse layer (page-local only) | Disposition / confidence |
|---|---|---|---|---|
| 36 | C36-01 Old Calabar | “Strange that old Calabar, as I called him, should fail me” | Narrator statement about a person under a nickname ("as I called him") | *Calabar* place-name identity Established (city in Nigeria, fetched this run); the nickname's referent and origin are **Unresolved** — CJ-002 co-indexes the Calabar Bean / Calabar name forms (Pages 21 and 36 occurrences) without asserting co-reference, and none is asserted here. See period-lexicon atomic. |
| 36 | C36-02 Another day fragment | “I would give him another day, and then. . . .” | Narrator fragment sentence (spaced ellipsis as printed) | Excluded as a literary candidate: ordinary trailing-off wording; the spaced-ellipsis punctuation is recorded as printed. |
| 36 | C36-03 Distinctly awkward (first) | “It was distinctly awkward in a way.” | Narrator assertion | Excluded: ordinary wording. |
| 36 | C36-04 Mavis Kitchener / forenoon / eggs | “At eleven in the forenoon little Mavis Kitchener came with a gift of eggs, a clutch of eggs” | Narrator recollection with a clock time | *forenoon* = morning (dictionary sense Established, fetched this run) — period-lexicon atomic. Mavis Kitchener: name occurrence Established (CJ-002). "a clutch of eggs" excluded as a gloss candidate: ordinary group-noun wording, no source asserted. |
| 36 | C36-05 Wormy raspberries equivalent | “I spent an hour I could ill afford in finding her an equivalent in wormy raspberries” | Narrator recollection (same episode as C36-04) | Excluded as a literary candidate: ordinary descriptive wording. The preceding clause's "knowing they were bound to be bad" (eggs, same-page antecedent) is recorded as page wording; why the eggs were "bound to be bad" is not explained or claimed here. |
| 36 | C36-06 Marry her | “How could I marry her in the circumstances?” | Narrator question | Excluded: ordinary wording (CJ-004 distinctive logging noted); no referent for "her" beyond the page is asserted. |
| 36 | C36-07 Father of your fortune | “Your good uncle, whom you count the father of your fortune, longed for this alliance.” | Narrator address ("Your…") reporting a third party's wish | "the father of your fortune" **Unresolved** formulaic phrase (CJ-004 handle retained); no source work is identified or asserted. Uncle/alliance referents are not identified. |
| 36 | C36-08 Bengal rhododendrons / make up | “I remembered, as I wandered among the abortive Bengal attempts of the rhododendrons, that she whose bidding I then did would always make up.” | Narrator recollection | **Unresolved** obscure phrase ("abortive Bengal attempts of the rhododendrons"; "Bengal" capitalised token occurrence only). "make up" double sense is CJ-004's recorded handle for this page, retained without new assertion. No source asserted. |
| 36 | C36-09 Always made up | “Henry was always made up too.” | Narrator assertion (Henry name occurrence) | Excluded as a separate literary candidate: ordinary wording on its face; the "made up" ambiguity is covered by the C36-08 handle and no sense is asserted here. |
| 36 | C36-10 Buried the corpse | “He had buried the corpse ; only the eyes showed.” | Closing narrator sentence | **Unresolved** distinctive closing sentence; no source or referent asserted. "He" is not identified beyond the page. |

## Reasoning

**Method.** Every sentence was walked in order (Page 35: 11 orthographic sentences, 12 script-counted terminal marks; Page 36: 10 orthographic sentences, 13 script-counted terminal marks — counts locked by the audit script using the same regex as the CJ-168/CJ-175/CJ-180 audits). Prior accepted inventories were used only for occurrence documentation (CJ-002 names; CJ-004 page entries for Pages 35–36, AF-CJ-004, which record the alas-poor handles, "crimson list", "limping blimp", "father of your fortune" as formulaic, and the make-up double sense — all left as handles, not source identifications).

**Research discipline (this run).** Following CJ-175/CJ-180's exposure-safe method: reference pages fetched directly by title/headword (Wikipedia *Flying Squad*, *Calabar*; Merriam-Webster *blimp*, *forenoon*), plus one bare-topic search on the Hamlet quotation's wording (extracts from Shakespeare-text/reference pages only; the exact line "Alas, poor Yorick!" in Act 5, Scene 1 confirmed). No exact-phrase or exact-name searches of novel sentences were run. Failed fetches (MIT Shakespeare Hamlet page HTTP 500; Wikipedia *Alas, poor Yorick* article) are recorded in the source log rather than silently dropped, and the Hamlet echo is graded no higher than Possible accordingly.

**Why the identifications are preferred.** (1) *Flying squad*: a capitalisable period police-unit name in a police-pursuit sentence; the fetched reference confirms the Metropolitan Police Flying Squad existed from 1919 (pre-1934) with exactly this name — no competing reading fits "while the flying squad had surrounded the house". (2) *Blimp*: "trust himself to a limping blimp" in an escape-from-pursuit context matches the airship sense (dictionary sense 1); the capitalised Colonel Blimp sense (dictionary sense 2) does not match the lower-case indefinite wording. (3) *Forenoon*: direct dictionary sense (morning) fits "At eleven in the forenoon". (4) Hamlet echo: the page's "(alas, poor Richard! Alas, poor Thomas!)" reproduces the exact exclamation template "Alas, poor X!" twice with substituted names; the template's source wording is verified, but substitution alone does not prove intent, hence Possible. (5) Everything else either needs no source (ordinary wording) or has no identified source in the permitted material consulted (Unresolved) — recorded as such rather than guessed.

**Alternatives considered and left open.** "Crimson list" might be a specific literary/puzzle phrase; none was identified by a permitted primary-text match, so it stays unresolved (C35-05). The king-killing supposition might point to a specific historical regicide/reaching-a-place narrative; the page gives no name beyond Richard/Thomas handles, so no person is identified (C35-09). "Old Calabar" might derive from the Calabar-bean material CJ-002 co-indexes at Page 21; co-reference is CJ-002's open question and is not settled here (C36-01). "Father of your fortune" might quote a specific work; CJ-004 records it only as formulaic and no source was verified this run (C36-07).

**Out-of-scope restraint.** No interpretation is offered of Henry's pursuit/escape, the eggs' badness, the marriage question, the uncle's wish, or the closing burial sentence. Pronoun referents are not identified.

## Confidence

- Established (occurrence/quote membership, script-reproduced): every quoted span occurs on its stated page; name occurrences Wellington Crisp, Mavis Kitchener, Richard, Thomas, Calabar as documented in CJ-002.
- Established (reference senses/identities, fetched this run): *Flying Squad* as the Metropolitan Police unit (formed 1919); *blimp* airship sense; *forenoon* = morning; *Calabar* as a Nigerian city name; Hamlet Act 5 Scene 1 wording "Alas, poor Yorick!".
- Probable: *flying squad* and *blimp* applications to their sentences; *forenoon* application.
- Possible: intended Hamlet allusion behind the alas-poor exclamations (template match Established, intent Possible).
- Unresolved (no confidence asserted): C35-05 "crimson list", C35-09 specific Richard/Thomas/king-killer, C36-01 nickname referent/origin, C36-07 formula source, C36-08 obscure phrase, C36-10.

Falsifier (overall): any quoted span failing the audit script on its stated page; or, for an identification, a permitted reference source showing the term denoted a different thing in the period, or that the matched sense post-dates 1934. Per-identification falsifiers are in the atomic files.

## Sources consulted

Permitted sources only (AGENT_PROMPT Step 4: dictionaries; general encyclopaedia/reference entries about the named common topics; primary-text wording checks). Accessed 20261221. None contained solution material (see the prior-exposure note at the head of this finding for the CJ-168 disclosure, none of which was used here).

- Wikipedia, "Flying Squad", https://en.wikipedia.org/wiki/Flying_Squad — fetched directly 20261221: Metropolitan Police detective unit, active 1918–, formed experimentally October 1919.
- Merriam-Webster, "blimp", https://www.merriam-webster.com/dictionary/blimp — fetched directly 20261221: sense 1 airship; sense 2 (capitalised) Colonel Blimp cross-reference.
- Merriam-Webster, "forenoon", https://www.merriam-webster.com/dictionary/forenoon — fetched directly 20261221: the early part of the day ending with noon; morning.
- Wikipedia, "Calabar", https://en.wikipedia.org/wiki/Calabar — fetched directly 20261221: capital city of Cross River State, Nigeria.
- Bare-topic web search 20261221 ("Alas poor Yorick Hamlet quotation act 5 scene 1 skull", depth 1): extracts from Shakespeare Online's Hamlet Act 5 Scene 1 text (primary-text wording "Alas, poor Yorick!") relied on; phrase-reference extracts corroborated only. No puzzle material in results. (Direct fetches that failed and were not used: MIT Shakespeare Hamlet 5.1 page, HTTP 500; Wikipedia "Alas, poor Yorick" article, fetch error.)
- Repository-local (not external): `Cains_Jawbone_full_text.md` Pages 35–36 (sole primary source, unedited); CJ-002, CJ-004, CJ-166 records; CJ-168/CJ-175/CJ-180 findings (method and prior-exposure disclosure only — no CJ-184 content taken from them).

No source principally about Cain's Jawbone (or about solving it) was opened or used in this run, and no memorised published page order or murder/victim identification was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Pending. This finding is submitted as Proposed. A verifier must use a different AGENT_ID, re-check every quote/page (the audit script is provided), re-check the reference sources above independently (in particular re-verify the Hamlet wording from a primary text, since the MIT fetch failed this run), confirm that no exact-phrase search evidence and no cross-page identity (Calabar co-reference) has crept in, append a signed Verification section here, and post a `VERIFY CJ-184 … result=accept|reject|challenge` comment on issue #6 before any ledger row is added. The author adds no ACCEPTED_FINDINGS row for any interpretive claim.

## Open questions / leads

- Unresolved candidates C35-05 ("crimson list"), C35-09 (specific referents), C36-01 (nickname origin), C36-07, C36-08, C36-10 await a future permitted-path pass (cf. BLOCKED CJ-008 umbrella); each needs a primary-text identification from text evidence, not puzzle sources.
- The Hamlet echo's intent (C35-09) would benefit from a direct primary-text fetch by the verifier (MIT page failed here with HTTP 500).
- Next step for a verifier: run `python3 solving/scripts/CJ-184__babylon__audit-pages-35-36.py`, re-derive the flying-squad/blimp/forenoon identifications, and confirm that no unresolved row has been silently upgraded.
