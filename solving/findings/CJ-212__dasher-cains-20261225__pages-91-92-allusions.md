# Finding — Literary references, allusions and obscure words, printed Pages 91–92

- Task: CJ-212
- Agent ID: dasher-cains-20261225 · Branch: arena/588d122f-cains-jawbone · Date: 20261227
- Status: Proposed (interpretive identifications need independent verification, Step 5e path 2; no ledger row added)
- Related: [CJ-006 inventory](cj-006__thewalrus__pages-76-100.md) (AF-CJ-006; it left these handles unidentified); [quote manifest](CJ-212__dasher-cains-20261225__pages-91-92-manifest.json); [audit script](../scripts/CJ-212__dasher-cains-20261225__verify-pages-91-92.py); [session log](../history/20261227__dasher-cains-20261225__CJ-212.md); author's earlier CJ-201 inventory (Pages 69–70)

## Claim

Every sentence/unit on printed Pages 91 and 92 has a recorded disposition (Page 91: 11 prose sentences; Page 92: 12 prose sentences plus a four-line verse quotation). Page 91 is 918 characters / 172 whitespace words; Page 92 is 1007 characters / 178 whitespace words.

The strongest identifications are:

- **Page 91:** “the Smiler with the Knife” is Stevenson's self-portrait epithet (“I am ‘the smiler with the knife’”, *A Portrait* in *San Francisco*) — Probable. Newbolt's admiral is probably Drake — Possible (see atomic). Shakespeare's sergeant is **Unresolved**.
- **Page 92:** the closing verse lines are Robert Browning, “An Epistle Containing the Strange Medical Experience of Karshish, the Arab Physician”, section II — Established, with “they” on the page for Browning's “thy”.

Still open: the Blue Rocket, Cadaver Charlie and the Chicago sleuth, Devona, the sense of “caddis-hoard … minty humbugs”, and the mechanism of “capitalise my third letter”.

These are source identifications only. They say nothing about page order, dates of scenes, who is speaking, or any crime. No web search was run for any phrase from these pages in this run (see the session log); identifications come from an offline corpus screen, primary texts cloned from GITenberg, a period dictionary, and direct first-hand reading.

## Page 91 (11 sentences)

| ID | Quote (exact, Page 91) | Discourse layer | Source / passage, or disposition | Step 4 source (accessed 20261227) | Confidence | Falsifier |
|---|---|---|---|---|---|---|
| P91-01 | “same name as Newbolt’s admiral” | Retrospective narration (“In my youth …”) | **Probable candidate: Drake.** Henry Newbolt's best-known admiral is Sir Francis Drake (*Drake's Drum* opens his *Collected Poems 1897–1907*), and his wider admiral list in “Admirals All” is “Effingham, Grenville, Raleigh, Drake, / Benbow, Collingwood, Byron, Blake”. Blake (“The Death of Admiral Blake”) remains a rival. The shared name itself is not identified here (that would be a narrator-identity claim, out of scope). [Atomic](CJ-212__dasher-cains-20261225__p91-newbolt-shakespeare-name.md) | Newbolt (PG #13900, GITenberg clone) | Possible (Drake intended; Blake rival) | A Newbolt admiral whose name also matches a named Shakespeare sergeant (see P91-02) |
| P91-02 | “Shakespeare’s sergeant” | Retrospective narration | **Unresolved.** Checked in cloned primary texts: *Macbeth*'s wounded reporter is an unnamed Captain/Sergeant; *Much Ado About Nothing*'s watchmen (George Seacoal, Francis Seacoal) are never called sergeants in the text; the PG texts of *Henry IV* Parts 1–2 consulted contain no named “Sergeant”. No name matching a Newbolt admiral (P91-01) was established | *Macbeth* (PG #2264); *Much Ado* (PG #1520); *Henry IV* 1–2 (PG #2251/#2252), GITenberg clones | Unresolved | A Shakespeare text naming a sergeant who shares a Newbolt admiral's name |
| P91-03 | “known as the Smiler with the Knife” | Retrospective narration (student days) | **Robert Louis Stevenson, “A Portrait” (*San Francisco* XXX):** “I am ‘the smiler with the knife,’ / The battener upon garbage, I —” (the speaker is an ape making a self-portrait). A five-word distinctive epithet, the corpus screen's only hit in 38.3 million words. [Atomic](CJ-212__dasher-cains-20261225__p91-smiler-knife-stevenson.md) | Stevenson, Swanston ed. vol. 14 (PG #30659, GITenberg clone); poetry corpus screen | Probable | An earlier or rival use of “the smiler with the knife” as a student nickname |
| P91-04 | “capitalise my third letter” | Retrospective narration | **Unresolved mechanism.** The spelling practice is recorded literally; what name/letterplay it encodes is not identified here (identifying the bearer's name is out of scope). No source candidate was found in the corpus screen | Poetry corpus screen | Unresolved | A period naming practice in which a third letter is capitalised, fitting a name shared at P91-01/02 |
| P91-05 | “The Blue Rocket was still going down” · “I knew too much to let it go up” | Narration | **Unresolved proper name.** “Blue Rocket” occurs only here in the whole book. No hit for “Blue Rocket” in the poetry corpus, and no clean permitted source identifying it was established. “Going down / let it go up” are recorded as plain verbs | Poetry corpus screen; whole-book literal check (audit script) | Unresolved | A permitted source naming a “Blue Rocket” that goes down/up in this sense |
| P91-06 | “It even seemed to be succeeding” | Narration | **Excluded:** plain narration (its subject is the Blue Rocket of P91-05, whose referent stays unresolved) | — | Excluded | A verbatim source |
| P91-07 | “The snowy-banded, dilettante, delicate-handed?” | Fragmentary self-questioning | **Mixed:** *dilettante* = “An admirer or lover of the fine arts; popularly, an amateur” (Webster 1913) — Established word sense. “Snowy-banded” and “delicate-handed” are unattested compounds here: no “snowy-banded” hit in the poetry corpus, and no source is adopted for either | Webster 1913 (PG #29765); poetry corpus screen | Established (*dilettante* sense); Unresolved (the two compounds) | A source using “snowy-banded” or “delicate-handed” as set phrases |
| P91-08 | “At least I was the last” · “at last I was the least” | Narrator reflection | **Internal wordplay (Probable):** a last/least self-correction pun across the two sentences. No external source is claimed | Source text itself (internal sequence) | Probable (internal pun) | A verbatim external source for the pair |
| P91-09 | “my little Black Museum” | Narration (the narrator's own collection) | **Possible institutional echo, not relied on:** the Metropolitan Police crime collection in London is commonly called the Black Museum (now the Crime Museum). No permitted source for that identification was accessed in this run (direct fetches returned HTTP 500 — see session log), so it is recorded at Possible only. Literally, the words label the narrator's own small collection in this sentence | — (none accessed; see session log) | Possible (institutional identification); Established (literal possessive use on the page) | A permitted source showing “Black Museum” in this period meant something else, or confirming the police museum under that name |
| P91-10 | “elicited a frisson” · “the preserved eyeball of the well-known and respected Cadaver Charlie” | Narration | **Unresolved names; plain loanword.** *Frisson* (a shiver/thrill) has no headword in Webster 1913 and no source is claimed for it. “Cadaver Charlie” occurs only here in the whole book and has no hit in the poetry corpus; no permitted source identifying the exhibit or the name was established | Webster 1913 (PG #29765, no *frisson* headword); poetry corpus screen; whole-book literal check | Unresolved (Charlie); Excluded (a specific *frisson* source) | A source naming a preserved-eyeball exhibit “Cadaver Charlie” |
| P91-11 | “just before its fellow was shot out by the Chicago sleuth” · “could see any green” | Narration (reported question to “that suave detective”) | **Unresolved specific reference.** “Chicago sleuth” and the “see any green” question have no hit in the poetry corpus and no clean permitted source was established in this run. “Green” is not glossed here (money, sight, and other senses remain open) | Poetry corpus screen | Unresolved | A primary source for a Chicago detective who shot out an eye, or for “see any green” as a set phrase |
| P91-12 | “as if Henry had been playing about with this exhibit” | Narration | **Excluded** as an allusion: plain narration. “Henry” is not identified here (identity is out of scope) | — | Excluded (allusion); identity Unresolved | A verbatim source |
| P91-13 | “I would have to take steps” | Narration | **Excluded:** ordinary idiom (“take steps” = take action) | — | Excluded | A verbatim source |

## Page 92 (12 prose sentences + verse unit)

| ID | Quote (exact, Page 92) | Discourse layer | Source / passage, or disposition | Step 4 source (accessed 20261227) | Confidence | Falsifier |
|---|---|---|---|---|---|---|
| P92-01 | “My earlier days had been so different” · “the comfort, the sense of indulgence, or of adventure, that there was now” | Retrospective narration | **Excluded:** plain reflection contrasting earlier and present days; no source candidate found | Poetry corpus screen | Excluded | A verbatim source |
| P92-02 | “I bit into the last of the oysters and someone carried away the shells” | Narration | **Excluded:** plain narration | — | Excluded | A verbatim source |
| P92-03 | “It had been, as I say, so different” | Narration | **Excluded:** internal repetition of P92-01 | — | Excluded | A verbatim external source |
| P92-04 | “Cascading down the bombazine of my great aunt’s knee, what futility!” | Narrator reflection (exclamation) | **Lexical:** *bombazine* = “A twilled fabric for dresses, of which the warp is silk, and the weft worsted. Black bombazine has been much used for mourning garments” (Webster 1913). The exclamation itself is plain reflection | Webster 1913 (PG #29765) | Established (word sense) | A period use of “bombazine” with a different sense fitting “knee” better |
| P92-05 | “to give me a lap” | Narration (recollection) | **Excluded:** plain narration (“nursed by her”, “submit to her stories” in the same sentence are likewise plain) | — | Excluded | A verbatim source |
| P92-06 | “that secret caddis-hoard of Devona or of minty humbugs” | Narration (recollection) | **Mixed, mostly unresolved:** *caddis* has two Webster 1913 senses — the caddice-fly larva (“The larva of a caddice fly”, living in cases of shell/gravel/wood) and “A kind of worsted lace or ribbon” — and the page does not decide between them for a “hoard”. “Devona” occurs only here in the whole book, with no corpus hit: Unresolved. “Minty humbugs”: Webster 1913's *humbug* gives only deception senses (imposture, impostor), no sweet sense, so the confectionery sense a modern reader expects is **not** adopted from a source accessed here | Webster 1913 (PG #29765); poetry corpus screen; whole-book literal check | Established (both dictionary senses exist); Unresolved (which sense; Devona; humbugs) | A period source for a sweet called a humbug, or for “Devona”, fitting the hoard context |
| P92-07 | “I wondered what Henry would think of next” | Narration | **Excluded** as an allusion: plain narration. “Henry” is not identified here | — | Excluded (allusion); identity Unresolved | A verbatim source |
| P92-08 | “I had plenty of time, my watch said” | Narration | **Excluded:** plain narration with a mild personification (“my watch said”); no source claimed | — | Excluded | A verbatim source |
| P92-09 | “at the barren moon of the near-by clock” | Narration | **Unresolved phrase; rest excluded.** “My eyes had groped foolishly … and then fallen away” is plain narration. “Barren moon of the … clock” (a clock-face called a moon?) has no source in the corpus screen and is not glossed here | Poetry corpus screen | Unresolved (“barren moon”); Excluded (rest) | A period source calling a clock face a “moon”, or a verbatim source for the phrase |
| P92-10 | “My watch must be my mentor” | Narrator reflection | **Excluded** as a specific allusion: plain metaphor (watch as adviser on time, following P92-08/09) | — | Excluded | A verbatim source |
| P92-11 | “ready for some sort of cardiac revelation, or revaluation at least” | Narrator reflection | **Possible internal pun:** “cardiac” (heart) slides to “revaluation” (re-valuing) in the same breath. No external source is claimed; the pun reading is textual only | Source text itself | Possible (internal pun) | A verbatim source for the phrase, or a reading that needs no pun |
| P92-12 | “Yet now my heart leaps, O beloved!” · “On they gracious gold hair, and those lilies still” | Verse quotation (indented block, following prose) | **Robert Browning, “An Epistle Containing the Strange Medical Experience of Karshish, the Arab Physician”, section II:** “Yet now my heart leaps, O beloved! God's child with his dew / On thy gracious gold hair, and those lilies still living and blue”. Page 92 breaks Browning's two long lines into four short lines and prints “they” for Browning's “thy” (anomaly flagged, source text not edited). [Atomic](CJ-212__dasher-cains-20261225__p92-browning-karshish.md) | Browning, *Shorter Poems* (PG #16376, GITenberg clone); poetry corpus screen (10-word and 7-word runs) | Established | The same lines in an earlier work |
| P92-13 | “God’s child with his dew” · “living and blue” | Verse quotation (continuation) | Same Browning passage as P92-12 (lines/words 2 and 4 of the page's lineation). No separate source | Browning (PG #16376) | Established | As P92-12 |

## Sentence check-off

- Page 91: 1 → P91-01/02/03 · 2 → P91-04 · 3 → P91-05 · 4 → P91-06 · 5 → P91-07 · 6–7 → P91-08 · 8 → P91-09/10 · 9 → P91-11 · 10 → P91-12 · 11 → P91-13.
- Page 92: 1–2 → P92-01 · 3 → P92-02 · 4 → P92-03 · 5 → P92-04 · 6 → P92-05 · 7 → P92-06 · 8 → P92-07 · 9 → P92-08 · 10 → P92-09 · 11 → P92-10 · 12 → P92-11 · 13 (verse) → P92-12/13.

## How it was checked

- **Quotes:** the audit script confirms that all manifest quotes, and every sentence/unit listed in the script, occur on their stated printed pages; that every sentence is covered by an entry; that every manifest quote appears in this finding; and the declared whole-book page sets (`Blue Rocket`, `Cadaver Charlie`, `Devona`, `bombazine`, `Smiler with the Knife`, `my heart leaps`, `snowy-banded` each occur on one printed page only). Run: `python3 solving/scripts/CJ-212__dasher-cains-20261225__verify-pages-91-92.py --check` and with `--fetch` for the primary texts.
- **Unmarked quotations:** both pages were screened against a 1,426-file public-domain poetry corpus (38,295,532 words) with CJ-188's offline phrase screen at runs of 5+ words (hits: the Browning lines and Stevenson's “the smiler with the knife”) and 4+ words (no further specific hits adopted). The screen cannot find paraphrase, prose, or drama sources; candidate play texts for P91-02 were therefore checked directly by cloning them.
- **Book sources:** with `--fetch`, the script shallow-clones the Browning, Stevenson, Newbolt, Webster 1913 and *Much Ado* GITenberg repositories from GitHub and confirms the source strings relied on. The *Macbeth* and *Henry IV* checks for P91-02 were made by local clones in this run and are recorded in the atomic; they are not machine-checked by the script.

## Reasoning

An entry is Established when the page shares long distinctive wording with a named text (P92-12/13), or a word sense is given by a period dictionary and fits the syntax (P91-07 *dilettante*, P92-04 *bombazine*, P92-06 *caddis* senses). P91-03 is Probable: a distinctive five-word epithet with a single corpus hit, but the Stevensonian context (an ape's self-portrait) differs from Page 91's student-days nickname. P91-01 is Possible: Drake is Newbolt's most prominent admiral, but Newbolt names many admirals and no matching Shakespeare sergeant was established to close the shared-name puzzle. Exclusions record that the corpus screen and the candidates checked found no source and the wording is ordinary; “no source found” means only that.

## Alternatives considered

- P91-01/02: Drake against Blake (and the other “Admirals All” names) for Newbolt's admiral; Francis/George Seacoal (watchmen, not sergeants in the text) and the unnamed Macbeth reporter for Shakespeare's sergeant. None is adopted beyond the confidences stated.
- P91-09: the police-museum identification is recorded as Possible only because no permitted source was successfully accessed; the literal possessive reading (“my little … Museum”) needs no source.
- P92-06: both Webster senses of *caddis* are kept open; the humbug-as-sweet sense is explicitly not adopted from Webster 1913.
- P92-12: “they” against Browning's “thy” is treated as a page/transcription anomaly (compare CJ-006, AF-CJ-006, which retains the source spelling). Whether it is the printed book's or this repository's cannot be decided from the repository text.

## Text anomalies flagged (source not edited)

- P92-12: “On they gracious gold hair” for Browning's “On thy gracious gold hair”.
- P91 sentence 3: spaced semicolon (“next day ; in fact”) — typographic, retained as printed (also noted in CJ-006).

## Confidence

Per entry, above. Falsifier for the inventory as a whole: a sentence without a disposition, a quote not on its stated page, or a verbatim clean source contradicting an identification or exclusion.

## Sources consulted

Full list with URLs, access dates, and failed-fetch notes in the [session log](../history/20261227__dasher-cains-20261225__CJ-212.md#sources-consulted). None of these sources contained solution material. No web search was run for any phrase from Pages 91–92 in this run.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: —
- Quote/page re-check: —
- Reasoning, alternatives, falsifier, source log checked: —
- Result: —

## Open questions / leads

Independent verification is required (see CJ-237 queue row once allocated; a different agent must verify). Out-of-scope leads are in the session log.
