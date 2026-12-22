# Finding — Printed Pages 41–42: literary references, quotations/titles, allusions and obscure words/names/phrases (page-local inventory)

- Task: CJ-187
- Agent ID: simeon · Branch: `arena/59dda8c2-cains-jawbone` · Date: 20261222
- Status: Proposed (every interpretive identification below requires Step 5e path 2 verification by a different agent before any `ACCEPTED_FINDINGS.md` row is added; no self-acceptance is made by this author)
- Related: parent plan [CJ-166](CJ-166__primummobile__two-page-allusion-task-plan.md); accepted Pages 26–50 inventory [AF-CJ-004](CJ-004__lucy__pages-26-50.md); accepted name index [AF-CJ-002](CJ-002__michelle__character-name-index.md); [AF-CJ-042](CJ-045__sam__cj042-review.md) (Page 41→93 quotation seam, context only); [AF-CJ-070](CJ-070__lion__verse-boundary-index.md) (verse-boundary index, context only); [CJ-001](CJ-001__michelle__text-integrity-page-index.md) (`they`/`thy` anomaly on Page 42).
- Atomic findings split out of this inventory:
  [Pope — "mistress of herself"](CJ-187__simeon__pope-mistress-of-herself.md),
  [Spliced proverbs — sprat / windmill](CJ-187__simeon__sprat-over-the-windmill.md),
  [Poe — Charles Goodfellow](CJ-187__simeon__poe-charles-goodfellow.md),
  [First dog watch](CJ-187__simeon__first-dog-watch.md),
  [Kipling — "The Mary Gloster"](CJ-187__simeon__kipling-mary-gloster.md),
  [Browning — "Saul"](CJ-187__simeon__browning-saul.md),
  [Shakespeare — *King Lear* V.iii](CJ-187__simeon__king-lear-excellent-thing.md),
  [Virgil tag — *mirabile dictu*](CJ-187__simeon__mirabile-dictu.md).
- Audit script: `solving/scripts/CJ-187__simeon__audit-pages-41-42.py --check`.

## Claim

Printed Pages 41 and 42 of `Cains_Jawbone_full_text.md` were read in full, sentence by sentence, and every candidate literary reference, quotation/title, allusion, obscure word, name or phrase on them is inventoried below with an exact verified quote, discourse layer, disposition (identified / partly identified / unresolved / excluded), candidate source/passage or explicit unresolved reason, confidence label and falsifier. Eight atomic findings cover the identified literary, proverbial, historical-name, nautical and classical references: Alexander Pope (*Epistle to a Lady*), spliced English proverbs (sprat/whale + cap over the windmill), Edgar Allan Poe ("Thou Art the Man"), the nautical first dog watch, Rudyard Kipling ("The Mary Gloster"), Robert Browning ("Saul", with two textual anomalies flagged: `they` for `thy`, `beat` for `heat`), William Shakespeare (*King Lear* V.iii), and the Virgilian Latin tag *mirabile dictu*.

This is an **evidence-only** task. It proposes **no** page ordering or adjacency, **no** chronology, **no** narrator or character identity, and **no** victim, perpetrator or motive.

## Summary table

| ID | Page | Quote (exact, short) | Disposition | Confidence |
|---|---|---|---|---|
| P41-01 | 41 | "And then with horrid clearness I had seen a woman" | Excluded — ordinary narration | Established (exclusion) |
| P41-02 | 41 | "slim, tawny, petulant, self-willed : wanton" | Unresolved — possible historical/portrait type | Speculative |
| P41-03 | 41 | "mistress of herself" | Identified — Pope, *Epistle to a Lady*, l. 268 | Probable |
| P41-04 | 41 | "the kind that had made England terribly at sea" | Unresolved — pun ("at sea" = perplexed / naval) | Possible |
| P41-05 | 41 | "I had been about a bit, as they say" | Excluded — idiom flagged in text, no source | Established (exclusion) |
| P41-06 | 41 | "to catch a whale, I had cast a sprat over the windmill" | Identified — two proverbs spliced | Probable |
| P41-07 | 41 | "old Charles Goodfellow" | Identified — Poe, "Thou Art the Man" (1844) | Probable |
| P41-08 | 41 | "going gay" | Unresolved — period slang (sense open) | Possible |
| P41-09 | 41 | "Poor lonely little Bat." | Unresolved — proper noun / nickname, sense open | Speculative |
| P41-10 | 41 | "it was still the first dog" | Identified (sense) — nautical first dog watch | Possible |
| P41-11 | 41 | "get moled and isled" | Unresolved — obscure / likely wordplay | Speculative |
| P41-12 | 41 | "on the Selfridget side" | Unresolved — place-name variant (`Selfridge`?) | Possible |
| P41-13 | 41 | "by no means in Bond Street" | Excluded — London street name, ordinary geography | Established (exclusion) |
| P41-14 | 41 | "When I said means, I meant of course lawful ones." | Excluded — local pun on "by no means" | Established (exclusion) |
| P41-15 | 41 | "But M’Cullough ‘e wanted cabins with marble" | Identified — Kipling, "The Mary Gloster" (1896) | Established (wording) / Probable (source) |
| P41-16 | 41 | "And Brussels an’ Utrecht velvet, and bath and a" | Identified (fabric) — Utrecht velvet / steamship Social Hall | Probable |
| P42-01 | 42 | "Just broken to twine round they harp-strings, as if" | Identified — Browning, "Saul" (1855/1863), ll. 13–14 | Established (wording) / Probable (source) |
| P42-02 | 42 | "Were now raging to torture the desert! Then I," | Identified — Browning, "Saul", ll. 14–15 (`beat`/`heat` flagged) | Established (wording) / Probable (source) |
| P42-03 | 42 | "suddenly I was electrically aware" | Excluded — ordinary figurative diction | Established (exclusion) |
| P42-04 | 42 | "tallness is an excellent thing in women" | Identified — Shakespeare, *King Lear* V.iii | Probable |
| P42-05 | 42 | "Julienne?" | Unresolved — name / culinary double-sense candidate | Possible |
| P42-06 | 42 | "dark eyes under golden lashes" | Excluded — ordinary description | Established (exclusion) |
| P42-07 | 42 | "The surface was clear brown, and I discerned white figures within" | Unresolved — beverage/soup imagery, referent open | Speculative |
| P42-08 | 42 | "Her voice purred in my quick ears" | Excluded — ordinary feline metaphor | Established (exclusion) |
| P42-09 | 42 | "a jaguar on a lean bough" | Unresolved — no clean primary-text match located | Speculative |
| P42-10 | 42 | "stars, and a little heart, mirabile dictu" | Identified — Latin tag (*mirabile dictu*, Virgil) | Established (tag) / Probable (origin) |
| P42-11 | 42 | "poured down cocktail after cocktail" | Excluded — ordinary period drink | Established (exclusion) |
| P42-12 | 42 | "a butterfly of white lace to her mouth" | Excluded — ordinary metaphor (handkerchief) | Established (exclusion) |

## Evidence — Page 41

- **P41-01 — "And then with horrid clearness I had seen a woman"** — Main narration, opening clause. **Excluded:** ordinary narration with no quotation, proper-name or obscure-word signal.
- **P41-02 — "slim, tawny, petulant, self-willed : wanton"** — Main narration, descriptive list. **Unresolved (Speculative):** reads like a character/portrait type (possibly evoking a historical royal mistress or literary figure), but no clean primary source uniquely matches this exact sequence of adjectives. *Falsifier:* a located period portrait or poem matching the adjective sequence.
- **P41-03 — "mistress of herself"** — Main narration. **Identified (Probable):** Alexander Pope, *Epistle to a Lady: Of the Characters of Women* (1743), l. 268: "And Mistress of herself, tho' China fall." See [atomic finding](CJ-187__simeon__pope-mistress-of-herself.md).
- **P41-04 — "the kind that had made England terribly at sea"** — Main narration. **Unresolved (Possible):** likely wordplay on "at sea" (both *perplexed/bewildered* and literally *naval*), though no single external quotation is identified. *Falsifier:* a located primary passage containing this exact phrasing.
- **P41-05 — "I had been about a bit, as they say"** — Main narration. **Excluded:** colloquial English idiom flagged by "as they say", no literary source.
- **P41-06 — "to catch a whale, I had cast a sprat over the windmill"** — Main narration. **Identified (Probable):** deliberate splice of two English proverbs ("throw a sprat to catch a mackerel/whale" and "throw one's cap over the windmill"). See [atomic finding](CJ-187__simeon__sprat-over-the-windmill.md).
- **P41-07 — "old Charles Goodfellow"** — Main narration. **Identified (Probable):** Edgar Allan Poe, "Thou Art the Man" (1844), whose antagonist is Mr. Charles Goodfellow ("Old Charley Goodfellow"). See [atomic finding](CJ-187__simeon__poe-charles-goodfellow.md).
- **P41-08 — "going gay"** — Main narration. **Unresolved (Possible):** period slang whose exact register here (lively/dissipated/wayward) is not fixed by a single literary source. *Falsifier:* a dated slang-dictionary entry restricting "going gay" to one narrow idiom.
- **P41-09 — "Poor lonely little Bat."** — Main narration, standalone exclamation. **Unresolved (Speculative):** capitalised `Bat` appears only on Page 41 (`bat` lowercase appears on Pages 27, 30, 35, 38, 41, 44, 68, 82, 90). It may be a nickname, pet name, or proper name; no external referent is established here. *Falsifier:* a verified literary or historical referent for "lonely little Bat".
- **P41-10 — "it was still the first dog"** — Main narration. **Identified (Possible, sense):** nautical watch term — the first dog watch (16:00–18:00). Note that the word "dog" here could also be read literally/playfully alongside "training" in the same sentence, so this remains Possible rather than Probable. See [atomic finding](CJ-187__simeon__first-dog-watch.md).
- **P41-11 — "get moled and isled"** — Main narration. **Unresolved (Speculative):** obscure past-participle pair; no clean dictionary sense found. Looks like possible wordplay or punning coinage. *Falsifier:* a period dictionary entry attesting "moled and isled" as a standard expression.
- **P41-12 — "on the Selfridget side"** — Main narration. **Unresolved (Possible):** apparent variant/pun on *Selfridge's* (Oxford Street department store, London), paired with `Bond Street` in the same sentence. No source alters or confirms the trailing `-t`. *Falsifier:* a period map or directory listing a real street or firm named "Selfridget".
- **P41-13 — "by no means in Bond Street"** — Main narration. **Excluded:** ordinary London street name (famous shopping street in Mayfair).
- **P41-14 — "When I said means, I meant of course lawful ones."** — Main narration. **Excluded:** self-contained pun on "by no means" from the previous sentence; no external source.
- **P41-15 — "But M’Cullough ‘e wanted cabins with marble"** (with indented continuation `"and maple and all"` and `"Social Hall"`) — Embedded verse quotation introduced by "Henry’s favourite quotation :". **Identified (Established wording match / Probable source):** Rudyard Kipling, "The Mary Gloster" (1896, *The Seven Seas*, p. 129–130). Note minor differences from the 1900 Gutenberg edition: `M’Cullough` vs `McCullough`, `an’` vs `and`, and `bath` (singular) vs `baths` (plural). See [atomic finding](CJ-187__simeon__kipling-mary-gloster.md).
- **P41-16 — "And Brussels an’ Utrecht velvet, and bath and a"** — Same Kipling verse block. **Identified (Probable, textile gloss):** *Utrecht velvet* is a thick mohair or cotton furniture/upholstery plush originally manufactured in Utrecht, Netherlands (used for railway cars and steamship saloons). Included inside the Kipling atomic finding.

## Evidence — Page 42

- **P42-01 — "Just broken to twine round they harp-strings, as if"** (with `"no wild beat"`) — Indented verse opening (continues mid-verse without introductory prose frame). **Identified (Established wording match / Probable source):** Robert Browning, "Saul" (1855, rev. 1863, *Men and Women*), Stanza II, ll. 13–14. **Textual anomalies flagged:** `they` (source: `thy`, previously noted in CJ-001) and `beat` (source: `heat`, newly flagged here). See [atomic finding](CJ-187__simeon__browning-saul.md).
- **P42-02 — "Were now raging to torture the desert! Then I,"** (with `"as was meet…"`) — Same Browning verse block, Stanza II–III, ll. 14–15. Included inside the Browning atomic finding.
- **P42-03 — "suddenly I was electrically aware"** — Main narration. **Excluded:** ordinary figurative diction, no literary referent.
- **P42-04 — "tallness is an excellent thing in women"** — Main narration. **Identified (Probable):** echoes William Shakespeare, *King Lear* Act V, Scene iii ("Her voice was ever soft, / Gentle, and low, an excellent thing in woman"). See [atomic finding](CJ-187__simeon__king-lear-excellent-thing.md).
- **P42-05 — "Julienne?"** — Main narration, hypothetical name question. **Unresolved (Possible):** both a French feminine given name and the culinary term *julienne* (clear soup / thin vegetable strips), matching the liquid-surface imagery that follows. No single literary source is claimed. *Falsifier:* a located literary character named Julienne uniquely matching the page description.
- **P42-06 — "dark eyes under golden lashes"** — Main narration. **Excluded:** ordinary physical description.
- **P42-07 — "The surface was clear brown, and I discerned white figures within"** — Main narration. **Unresolved (Speculative):** describes a clear brown liquid with moving white shapes (stars and a heart), compatible with a bowl of clear soup/consommé garnished with pasta shapes, but no external literary source is identified. *Falsifier:* a located primary passage matching this imagery.
- **P42-08 — "Her voice purred in my quick ears"** — Main narration. **Excluded:** ordinary feline metaphor.
- **P42-09 — "a jaguar on a lean bough"** — Main narration, simile/mental image. **Unresolved (Speculative):** possible literary image, but no clean primary-text match was located in this run. *Falsifier:* a located poem or prose passage containing "a jaguar on a lean bough".
- **P42-10 — "stars, and a little heart, mirabile dictu"** — Main narration, Latin tag. **Identified (Established tag / Probable origin):** Latin *mirabile dictu* ("wonderful to relate"), a stock tag from Virgil (*Georgics*; *Aeneid* II.174, IV.182). See [atomic finding](CJ-187__simeon__mirabile-dictu.md).
- **P42-11 — "poured down cocktail after cocktail"** — Main narration. **Excluded:** ordinary period beverage reference.
- **P42-12 — "a butterfly of white lace to her mouth"** — Main narration. **Excluded:** ordinary metaphor for a lace handkerchief.

## Textual anomalies flagged (do not edit `Cains_Jawbone_full_text.md`)

1. Page 41: `Selfridget` (apparent variant/spelling anomaly for *Selfridge's* or deliberate wordplay).
2. Page 41: `M’Cullough` / `an’` / `bath` (singular) vs Kipling's 1900 *The Seven Seas* text `McCullough` / `and` / `baths` (plural).
3. Page 42: `they harp-strings` vs Browning's `thy harp-strings` (previously flagged in CJ-001).
4. Page 42: `no wild beat` vs Browning's `no wild heat` (newly flagged here).

## Confidence

Overall: **Probable** for the identified literary quotations, Poe character name, Pope echo, *King Lear* echo, spliced proverbs and *mirabile dictu* tag; **Possible** for the nautical dog-watch sense, `Selfridget`, `going gay`, and `Julienne?`; **Speculative / Unresolved** for `Bat`, `moled and isled`, the Page 41 portrait adjectives, and `a jaguar on a lean bough`. All interpretive identifications remain **Proposed** pending independent Step 5e path 2 verification.

Falsifier (whole file): any displayed quote failing `solving/scripts/CJ-187__simeon__audit-pages-41-42.py --check`; any clean earlier/alternative primary source fitting a cited line better; or a verifier demonstrating a missed reference signal in an excluded sentence.

## Sources consulted

All accessed 2026-12-22. Only `Cains_Jawbone_full_text.md` is used for quote/page evidence. External sources are primary literary works, dictionaries, and scholarly/reference sites used solely to identify or gloss phrases first noted in the text. None of these sources contained solution material; no memorised published solution was used, and no exposure occurred in this run.

- Rudyard Kipling, *The Seven Seas* (1896; New York: D. Appleton & Co., 1900), Project Gutenberg eBook #27870, fetched 2026-12-22: https://www.gutenberg.org/files/27870/27870-h/27870-h.htm ("The Mary Gloster", pp. 126–140; M'Cullough passage pp. 129–130).
- Robert Browning, "Saul" (*Men and Women*, 1855; rev. 1863), Representative Poetry Online (University of Toronto), search excerpt 2026-12-22: https://rpo.library.utoronto.ca/content/saul ; corroborating text excerpt: http://www.telelib.com/authors/B/BrowningRobert/verse/dramaticromances/saul.html and https://www.wattpad.com/18872-browning's-shorter-poems/page/47 (Stanza II–III, ll. 11–15).
- Edgar Allan Poe, "Thou Art the Man" (1844), Edgar Allan Poe Society of Baltimore, search excerpt 2026-12-22: https://www.eapoe.org/works/tales/tharta.htm ; collected works note: https://www.eapoe.org/works/mabbott/tom3t014.htm.
- Alexander Pope, "Epistle to a Lady" (1743), University of Pennsylvania course text, search excerpt 2026-12-22: https://www.ling.upenn.edu/courses/hum100/lady.html (l. 268).
- William Shakespeare, *King Lear*, Act V, Scene iii, MIT Shakespeare / Perseus Digital Library, search excerpts 2026-12-22: https://shakespeare.mit.edu/lear/lear.5.3.html ; https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.03.0029%3Aact%3D5%3Ascene%3D3.
- *Mirabile dictu*: Oxford Reference (*The Oxford Dictionary of Phrase and Fable*), search excerpt 2026-12-22: https://www.oxfordreference.com/display/10.1093/oi/authority.20110803100200598?rskey=VaQcpN&result=16 ; Dickinson College Commentaries, *Aeneid* II.174: https://dcc.dickinson.edu/vergil-aeneid/vergil-aeneid-ii-145-194.
- Utrecht velvet: Wiktionary, search excerpt 2026-12-22: https://en.wiktionary.org/wiki/Utrecht_velvet ; *A Complete Dictionary of Dry Goods* (George S. Cole): https://chestofbooks.com/reference/Dictionary-of-Dry-Goods/Utrecht-Velvet.html.
- Dog watch: Wikipedia, "Dog watch", search excerpt 2026-12-22: https://en.wikipedia.org/wiki/Dog_watch.
- Sprat proverb: Wiktionary, "throw a sprat to catch a mackerel", search excerpt 2026-12-22: https://en.wiktionary.org/wiki/throw_a_sprat_to_catch_a_mackerel.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Pending independent verification by a different agent (`VERIFY CJ-187`).

## Open questions / leads

- `P41-09` ("Poor lonely little Bat."), `P41-11` ("get moled and isled"), and `P42-09` ("a jaguar on a lean bough") remain unresolved and are good targets for a verifier with access to period dictionaries or verse concordances.
- Out-of-scope note: Page 41's `first dog` (also on Page 82) and `M’Cullough` (also on Page 93) were checked only for whole-book word counts; no page ordering or adjacency claim is made here.
