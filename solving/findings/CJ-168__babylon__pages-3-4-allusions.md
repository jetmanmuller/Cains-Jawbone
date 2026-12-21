# Finding — Printed Pages 3–4: literary references, allusions, and obscure words/names/phrases (evidence only)

- Task: CJ-168
- Agent ID: babylon · Branch: arena/fb40931d-cains-jawbone · Date: 20261221
- Status: Proposed (acceptance per AGENT_PROMPT Step 5e requires independent verification by a different agent; the author makes no acceptance claim — see Exposure disclosure)
- Related: CJ-166 two-page task plan (parent, DONE); CJ-003 Pages 1–25 inventory (Accepted, AF-CJ-003); CJ-002 name index (Accepted, AF-CJ-002) for documented name occurrences only. Atomic companions listed under Claim.

## Exposure disclosure (read first)

On 20261221, during permitted phrase-identification searches, search-result snippets returned material from puzzle-discussion and solution-guide sites, and earlier from full-text PDF sites reproducing the novel text. Those pages were **not opened**, and no snippet material is used or quoted in this finding. In categorical terms only: the snippets speculated about Page 4 readings, narrator identity, and cross-page links, and one displayed novel text in rearranged form. No ordered page list and no murderer/victim/motive identification was extracted, and none is asserted here. **All external searching stopped at that point.** Every interpretive identification below is therefore Proposed and flagged for independent re-derivation by a verifier (Step 5e path 2); identifications whose primary/reference sources were fetched *before* the exposure are identified as such in the source log, and the two dictionary items returned in the same search batch as the contaminated results are explicitly flagged. No `ACCEPTED_FINDINGS.md` row is added by the author for any interpretive claim in this task.

## Claim

Both printed pages were read in full (Page 3 stripped body 930 characters; Page 4 stripped body 929 characters, as extracted by the audit script). Walking sentence by sentence, every capitalised string and every distinctive phrase was either (a) identified as a literary reference/allusion or period lexeme with a permitted primary/reference source, (b) dispositioned as unresolved with a stated reason, or (c) excluded as an ordinary/in-world item with the reason recorded. Identified references (atomic companion findings):

- Page 3: Austin Freeman, Oppenheim, and Mary Roberts Rinehart as named publishing authors; a near-verbatim quotation cluster from Walt Whitman's "The Sleepers" section 6, including the "red squaw" lines and a probable omission marked by "there was a forgotten line".
- Page 4: "Maestro Jimson's title" (Stevenson and Osbourne's *The Wrong Box*); "the queen can do no wrong" as a gender-adapted legal maxim; Lesurques (theatrical role in *Le Courrier de Lyon* / *The Lyons Mail*); Le Cirque d'Hiver (Paris circus venue); lexemes *mashie*, *buttonhole* (flower sense), *take one's ease*, and the dated/offensive term in the Whitman quotation.
- Page 3 "Hodder" is only a Possible publisher identification (see atomic companion); its in-page pun remains unresolved.

This finding makes **no** page-ordering, chronology, narrator/character-identity, victim/perpetrator, or motive claim. Discourse-layer labels describe only the wording's local presentation on the page (e.g. reported speech, remembered scene, narrator assertion) and identify no speaker beyond pronouns actually present.

## Evidence

Every span below is an exact substring (whitespace-normalised) of the stated printed page in `Cains_Jawbone_full_text.md`; the committed audit script re-checks all of them. Quotes are candidates/dispositions, not interpretations beyond the stated confidence.

### Page 3

| Page | Candidate | Quote (exact) | Discourse layer (page-local only) | Disposition / confidence |
|---|---|---|---|---|
| 3 | C3-01 Clement | “At my meeting with Clement yesterday, he had been quite specific” | Narrator recounting a past meeting | Excluded as literary identification: in-world person name documented in CJ-002 (AF-CJ-002); no external literary marker on this page. Occurrence Established. |
| 3 | C3-02 Specific quantity | “less than twenty thousand yards as average---seventeen thousand six hundred to be exact” | Wording reported from the past meeting | Excluded as literary-source candidate; distinctive exact quantity retained in the inventory. Occurrence Established. |
| 3 | C3-03 Substance phrase | “full ration of the assassin’s wonderful substance” | Wording reported from the past meeting | Unresolved distinctive phrase; no source identified, none asserted. |
| 3 | C3-04 Glorious-stuff phrase | “and then the glorious stuff galore for ever” | Wording reported from the past meeting | Unresolved distinctive phrase; no source identified, none asserted. |
| 3 | C3-05 Second pill | “as I took my second pill” | Narrator action | Excluded as literary candidate: ordinary action phrase, no quotation/name marker. |
| 3 | C3-06 Major half of a firm | “I had come upon the major half of a publishing firm” | Narrator recounting a past arrival | Unresolved obscure phrase ("major half"); the firm is not named in this sentence and is not identified here. |
| 3 | C3-07 Austin Freeman | “what with Austin Freeman, Oppenheim and Mary Roberts Rinehart” | Narrator listing authors in a publishing context | **Identified literary reference** (author name) — atomic finding CJ-168__babylon__austin-freeman.md. Identity Established (bibliographic sources, pre-exposure). |
| 3 | C3-08 Oppenheim | “what with Austin Freeman, Oppenheim and Mary Roberts Rinehart” | Narrator listing authors in a publishing context | **Identified literary reference** (author surname, E. Phillips Oppenheim) — atomic CJ-168__babylon__oppenheim.md. Identity Established. |
| 3 | C3-09 Mary Roberts Rinehart | “what with Austin Freeman, Oppenheim and Mary Roberts Rinehart” | Narrator listing authors in a publishing context | **Identified literary reference** (author name) — atomic CJ-168__babylon__rinehart.md. Identity Established. |
| 3 | C3-10 Mother-loath line | “O my mother was loath to have her go away” | Quoted/recalled verse wording; speaker not identified on this page alone | **Identified quotation** — atomic CJ-168__babylon__whitman-sleepers.md (Whitman, "The Sleepers" §6; novel spells "loath", Whitman text consulted reads "loth"). Identity Established by primary-text comparison (fetched pre-exposure). |
| 3 | C3-11 Thought/watched line | “all the week she thought of her, she watched for her many a month” | Quoted/recalled verse wording | **Identified quotation** (same Whitman passage; Whitman's text reads "watch'd"). Established. |
| 3 | C3-12 Forgotten line | “And then there was a forgotten line.” | Narrator comment between quoted stretches | Probable omission marker: it stands exactly where the Whitman passage has an intervening line absent from Page 3 (see atomic). Confidence Probable. |
| 3 | C3-13 Red-squaw line | “But the red squaw never came nor was heard of there again.” | Quoted/recalled verse wording | **Identified quotation** (same Whitman passage, near-verbatim). Established. The term *squaw* is glossed in the lexicon atomic as dated/offensive in modern dictionaries. |
| 3 | C3-14 Hodder (name) | “I thought it a pity that Hodder was not there” | Narrator comment | Occurrence Established (CJ-002 lists Hodder as a person-like label of uncertain referent, AF-CJ-002). Publisher identification only Possible — atomic CJ-168__babylon__hodder.md. |
| 3 | C3-15 Sweet name for a village | “what a sweet name for a village!” | Narrator wordplay comment | Unresolved: the joke/reference of this exclamation is not identified; no publisher or place identification is asserted from it. |
| 3 | C3-16 Signs sentence | “My signs are a rain-proof coat, good shoes.” | Narrator assertion | Unresolved distinctive sentence; no source identified. No exact-string web search was used for this sentence (see Reasoning). |
| 3 | C3-17 Takes his ease | “No friend of mine takes his ease in my chair.” | Narrator assertion containing an idiom | Lexeme identified: *take one's ease* = to relax / make oneself comfortable — lexicon atomic CJ-168__babylon__period-lexicon.md. Dictionary sense Established; flagged for verifier re-check (same search batch as exposure; see disclosure). |
| 3 | C3-18 No chair | “I have no chair.” | Narrator assertion | Excluded as literary candidate (ordinary sentence). Its juxtaposition with C3-17 is a textual observation only; no interpretation asserted. |

### Page 4

| Page | Candidate | Quote (exact) | Discourse layer (page-local only) | Disposition / confidence |
|---|---|---|---|---|
| 4 | C4-01 Maestro Jimson's title | “I would have preferred the Maestro Jimson’s title” | Narrator preference about a title; the same sentence continues “now that this piled abomination is actually before me” | **Identified literary reference** — atomic CJ-168__babylon__maestro-jimson.md (*The Wrong Box*, ch. X–XI). Character identity Established (primary text fetched pre-exposure); that the specific title meant is Jimson's in-fiction opera title is Probable. |
| 4 | C4-02 Piled abomination | “now that this piled abomination is actually before me” | Narrator comment on an object "before me" (object not identified on this page) | Unresolved distinctive phrase; no identification or interpretation asserted. |
| 4 | C4-03 Queen can do no wrong | “the queen can do no wrong” | Standalone narrator assertion sentence | **Identified maxim adaptation** — atomic CJ-168__babylon__queen-can-do-no-wrong.md. Maxim Established (Cornell LII, fetched pre-exposure); adaptation (king→queen) Probable. |
| 4 | C4-04 Rain drying lightly | “The rain that came heavily is drying off lightly.” | Weather observation | Excluded as literary candidate: ordinary descriptive sentence, no marker. |
| 4 | C4-05 Sir Roland Mowthalorn | “is crisp Sir Roland Mowthalorn, shuddering old thing” | Narrator describing an observed person | Name occurrence Established (CJ-002/AF-CJ-002); external literary identification **Unresolved** — no permitted source identification made; exact-name web search deliberately not used (see Reasoning). |
| 4 | C4-06 Day's buttonhole | “intent to buy the day’s buttonhole from gin-faced Annie behind the church” | Reported intent/transaction | Lexeme identified: *buttonhole* in the flower-for-the-lapel sense — lexicon atomic. Sense Established in dictionaries; application to a purchasable flower Probable. Flagged for verifier re-check (same search batch as exposure). |
| 4 | C4-07 Gin-faced Annie | “intent to buy the day’s buttonhole from gin-faced Annie behind the church” | Transaction wording; Annie is a name token | **Unresolved**: the compound "gin-faced" and any external referent for Annie are not identified; no gloss asserted. Occurrence of the name Annie Established (CJ-002). |
| 4 | C4-08 Wits about me | “perhaps because I ought to have my wits about me for another purpose” | Narrator recalling a past scene | Excluded as literary candidate: common idiom, no source marker. |
| 4 | C4-09 Sir Weedon | “Sir Roland’s father, Sir Weedon, once saw Henry” | Remembered past scene ("I remember clearly… how…") | Name occurrence Established (CJ-002; the apposition "Sir Roland's father" is the page's own wording); external identification **Unresolved**. |
| 4 | C4-10 Henry | “once saw Henry taking the part of Lesurques” | Remembered past scene | Excluded as literary identification *for the name Henry itself* (in-world name, CJ-002); the role wording is treated under C4-11. |
| 4 | C4-11 Lesurques | “saw Henry taking the part of Lesurques” | Remembered scene with role ("taking the part of") wording | **Identified theatrical role** — atomic CJ-168__babylon__lesurques.md (Joseph Lesurques in *Le Courrier de Lyon* / *The Lyons Mail*). Role identity Established (pre-exposure reference sources); that the page alludes to that play Probable. |
| 4 | C4-12 Le Cirque d'Hiver | “mixed him up with Le Cirque d’Hiver” | Remembered-scene wording ("mixed him up with") | **Identified venue** — atomic CJ-168__babylon__cirque-d-hiver.md (Paris circus, opened 1852). Venue identity Established; the precise "mixed up" mechanism is not asserted beyond the page's wording. |
| 4 | C4-13 Little boy / sea | “she points me gaily to a little boy about, she says, to tumble into the sea” | Reported speech ("she says") and gesture in a remembered/observed scene | Unresolved distinctive phrase; no identification or scene interpretation asserted. |
| 4 | C4-14 Already tumbled | “Perhaps he has already tumbled in.” | Narrator speculation continuing C4-13 | Excluded as a separate literary candidate (continuation wording; no marker). |
| 4 | C4-15 Snowy cumulus / orange / hole | “In the snowy cumulus above the orange there seems to be now a hole.” | Narrator observation | Unresolved distinctive phrase as a whole; no interpretation asserted. The single common cloud word *cumulus* is not treated as a literary candidate. |
| 4 | C4-16 Mash with a spoon | “She tells me to mash all with a spoon.” | Reported instruction ("She tells me") | Excluded as literary candidate (ordinary action wording); recorded because C4-17's conditional comment follows it on the page. |
| 4 | C4-17 Mashie | “If she had said a mashie.” | Narrator conditional comment | Lexeme identified: *mashie* = dated golf club — lexicon atomic. Dictionary sense Established (pre-exposure). A mash/mashie pun is only a Possible textual observation. |
| 4 | C4-18 Beautiful / suspect | “Can I suspect her?” | Narrator question | Excluded as literary candidate; no claim about any referred-to person is made. |

## Reasoning

**Method.** Page 3 has 10 sentences and Page 4 has 12 sentences in the extracted text. Every sentence was walked in order; every capitalised token (excluding sentence-initial words and "I") and every phrase requiring a source, gloss, or exclusion reason became a candidate row above. Prior accepted inventories were used only for occurrence documentation (CJ-002 names; CJ-003 page-local entries for Pages 3–4, AF-CJ-003) — not for source identifications, which CJ-003 expressly leaves as "handles".

**Why the identifications are preferred.** (1) Authors: the three names stand in a publishing context on the page and are the exact public names of three prolific fiction authors; bibliographic references confirm each identity independently of the novel. (2) Whitman: three Page 3 sentences match "The Sleepers" §6 near-verbatim in sequence, including the distinctive "red squaw never came nor was heard of there again", and the intervening Whitman line ("She remember'd her many a winter and many a summer") is precisely the line absent between C3-11 and C3-13 — which is what C3-12 flags. Spelling differences ("loath/watch'd" vs "loth/watched") are recorded in the atomic file and do not affect the identification. (3) Jimson: "Maestro Jimson" is the exact chapter-title collocation in *The Wrong Box* ch. XI, and that character's opera title is given in the primary text as "Orange Pekoe" Op. 17. (4) Lesurques/Cirque: the page wording "taking the part of" is role wording, and Joseph Lesurques was the title role of the widely performed *Le Courrier de Lyon* / *The Lyons Mail* (double part with Dubosc); Le Cirque d'Hiver is a documented Paris venue. (5) Queen maxim: the page sentence differs from the standard maxim *rex non potest peccare*, "the king can do no wrong", only in the sovereign's gender — an observable adaptation.

**Alternatives considered and left open.** Hodder may be an in-world person-like label (CJ-002) rather than the publisher Hodder & Stoughton; the atomic file keeps this at Possible and does not build on the village exclamation. "The queen can do no wrong" could be a free-standing commonplace rather than a deliberate maxim adaptation; the atomic file labels the adaptation Probable, not Established. Lesurques also names a historical executed man (1796) behind the play; the role wording prefers the play, labelled Probable. Sir Roland Mowthalorn, Sir Weedon, gin-faced Annie, Maestro Jimson's *specific* intended title, the signs sentence, the little-boy and cumulus phrases, and the assassin/glorious-stuff phrases remain unresolved: no permitted primary/reference source used in this run identifies them, and — for single distinctive sentences and invented-seeming names — no exact-string web search was used, because such searches return principally novel-text/puzzle material rather than the alluded-to primary works (Step 4), and all searching stopped after the exposure disclosed above in any case.

**Out-of-scope restraint.** Several Page 3–4 phrases plainly invite narrative interpretation. Per the task boundaries and the exposure disclosure, none is pursued: no interpretation of the piled abomination, the cumulus/orange/hole, the little boy, the buttonhole transaction, or any "she/her" reference is asserted.

## Confidence

- Established (occurrence/quote membership, script-reproduced): every quoted span occurs on its stated page; name occurrences as documented in CJ-002.
- Established (identity, primary/reference-sourced, pre-exposure fetches): the three author identities; Whitman passage identity; Jimson as the *Wrong Box* character; Lesurques as the *Lyons Mail* role and Le Cirque d'Hiver as the Paris venue; the *rex non potest peccare* maxim; dictionary senses of *mashie*, *squaw* (modern labelling), *buttonhole*, *take one's ease*.
- Probable: "forgotten line" as the Whitman omission marker; Jimson's specific title being the one meant on Page 4; Lesurques alluding to the play (vs. the historical man); queen-for-king adaptation; buttonhole flower sense in context; mash/mashie pun.
- Possible: Hodder = Hodder & Stoughton on Page 3.
- Unresolved (no confidence asserted): C3-03, C3-04, C3-06, C3-15, C3-16, C4-02, C4-05 (external id.), C4-07, C4-09 (external id.), C4-13, C4-15.

Falsifier (overall): any quoted span failing the audit script on its stated page; or, for an identification, a permitted primary/reference source showing the name/phrase belongs to a different work/person, or that the matched primary passage post-dates 1934 or otherwise cannot be the quoted source. Per-identification falsifiers are in the atomic files.

## Sources consulted

Permitted sources only (AGENT_PROMPT Step 4: primary works alluded to, general bibliographic/dictionary/legal reference about the named topics). Accessed 20261221. The cited permitted sources themselves contained no solution material; the separately disclosed search-result snippets (not opened, not used) are covered by the Exposure disclosure above.

- Walt Whitman, "The Sleepers" (1855), University of Pennsylvania English 88 reading page, https://www.writing.upenn.edu/~afilreis/88/sleepers.html — fetched in full; §6 compared line-by-line with Page 3 (pre-exposure).
- Whitman Archive, encyclopedia entry on Native Americans in Whitman ( corroboration that the "red squaw" passage is in the poem later titled "The Sleepers", §6), https://whitmanarchive.org/item/encyclopedia_entry34 — search-result extract consulted (pre-exposure).
- Robert Louis Stevenson and Lloyd Osbourne, *The Wrong Box*, Wikisource ch. X ("Orange Pekoe, music by Jimson… this young maestro") and ch. XI "The Maestro Jimson" ("ORANGE PEKOE. Op. 17. J. B. JIMSON."), https://en.wikisource.org/wiki/The_Wrong_Box/Chapter_10 and https://en.wikisource.org/wiki/The_Wrong_Box/Chapter_11 — fetched (pre-exposure).
- "The Story of Joseph Lesurques", *The Atlantic* (1883 archive), https://www.theatlantic.com/magazine/archive/1883/02/the-story-of-joseph-lesurques/632534/ — search-result extract; identifies *Le Courrier de Lyon*, the double part Lesurques/Dubosc, and historical background (pre-exposure).
- *The Lyons Mail* (play) reference summary, https://en.wikipedia.org/wiki/The_Lyons_Mail_(play) — general encyclopaedia entry about the play itself; Henry Irving's Lesurques/Dubosc roles (pre-exposure).
- Circopedia, "Cirque d'Hiver", https://www.circopedia.org/Cirque_d'Hiver — Paris venue history, opened 1852, present name from 1873 (pre-exposure).
- Cornell Legal Information Institute, Wex definition "rex non potest peccare", https://www.law.cornell.edu/wex/rex_non_potest_peccare — fetched in full (pre-exposure).
- Encyclopaedia Britannica, "E. Phillips Oppenheim", https://www.britannica.com/biography/E-Phillips-Oppenheim and "Mary Roberts Rinehart", https://www.britannica.com/biography/Mary-Roberts-Rinehart — search-result extracts (pre-exposure).
- EBSCO Research Starters, "R. Austin Freeman", https://www.ebsco.com/research-starters/literature-and-writing/r-austin-freeman/ — search-result extract (pre-exposure).
- Hachette UK, Hodder & Stoughton imprint history, https://www.hodder.co.uk/imprint/hodder/page/hs-about/ — search-result extract; founded 1868 by Matthew Henry Hodder and Thomas Wilberforce Stoughton (pre-exposure).
- Dictionary.com, "mashie", https://www.dictionary.com/browse/mashie (pre-exposure); Merriam-Webster, "squaw", https://www.merriam-webster.com/dictionary/squaw (pre-exposure); Cambridge Dictionary, "buttonhole", https://dictionary.cambridge.org/dictionary/english/buttonhole (*flagged: returned in the same parallel batch as the disclosed exposure; verifier should re-check*); The Free Dictionary, "take one's ease", https://www.thefreedictionary.com/take+one's+ease (*flagged likewise*).
- Repository-local (not external): `Cains_Jawbone_full_text.md` Pages 3–4 (sole primary source, unedited); CJ-002 and CJ-003 findings; CJ-166 plan and allocation record.

No source principally about Cain's Jawbone (or about solving it) was opened or used, and no memorised published page order or murder/victim identification was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Pending. This finding is submitted as Proposed. A verifier must use a different AGENT_ID, re-check every quote/page (the audit script is provided), re-check the primary/reference sources above **independently of the author**, pay particular attention to the flagged post-exposure items and to the pre-exposure fetch timestamps, append a signed Verification section here, and post a `VERIFY CJ-168 … result=accept|reject|challenge` comment on issue #6 before any ledger row is added. The author adds no ACCEPTED_FINDINGS row for interpretive claims.

## Open questions / leads

- Unresolved candidates C3-03, C3-04, C3-06, C3-15, C3-16, C4-02, C4-05, C4-07, C4-09, C4-13, C4-15 await a future permitted-path pass (cf. BLOCKED CJ-008 umbrella); each needs a primary/reference identification from text evidence, not puzzle sources.
- The Whitman omission structure on Page 3 (quoted lines, "forgotten line", resumed line) is recorded page-locally only; any claim about quotation practice across the book is out of scope for CJ-168.
- Next step for a verifier: run `python3 solving/scripts/CJ-168__babylon__audit-pages-3-4.py`, re-derive the Whitman and Jimson comparisons from the fetched primary texts, and confirm that no unresolved row has been silently upgraded.
