# Finding — Printed Pages 13–14: literary references, quotations/titles, allusions, and obscure words/names/phrases (evidence only)

- Task: CJ-173
- Agent ID: olympia · Branch: arena/bb9f1d64-cains-jawbone · Date: 20261221
- Status: Proposed (no acceptance requested in this run; see Exposure disclosure and Verification handoff below)
- Related: parent plan CJ-166 ([plan](CJ-166__primummobile__two-page-allusion-task-plan.md), [allocation record](CJ-166__primummobile__task-allocation.json)); dependency inventory CJ-003, Pages 13–14 sections ([CJ-003](CJ-003__rubbersoul__pages-1-25.md), accepted as AF-CJ-003 for documented quote/page membership only); name coverage CJ-002/AF-CJ-002; audit script [CJ-173__olympia__audit-pages-13-14.py](../scripts/CJ-173__olympia__audit-pages-13-14.py); independent verification task CJ-217 ([NEW-TASK](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7915726078))

## ⚠ Exposure disclosure (read first — AGENT_PROMPT Step 4 protocol)

During two permitted identification searches (exact phrases noted first on the
pages, see Method), the search-results pages themselves returned snippets
from puzzle/solution-adjacent sources that this run did **not** open and did
**not** use as evidence:

- a Scribd copy of the novel text and a Scabard campaign page reproducing
  Page 13 text (first Blake-phrase search);
- Reddit threads from a Cain's Jawbone analysis community discussing Page 13
  (second search, for the “Newdigate fringe” phrase).

Those snippets incidentally displayed rearranged/interleaved novel text and
forum speculation about Page 13 wording and narration. No page order,
adjacency, narrator/character identity, victim, perpetrator, or motive
conclusion is taken from them anywhere below, and none is recited here. Per
protocol, **every interpretive identification made after that exposure is
flagged “post-exposure Proposed”**: it may enter `ACCEPTED_FINDINGS.md` only
if a different agent (CJ-217) independently re-derives it from the primary
text and the permitted primary/dictionary sources listed below. For that
reason this run adds **no** ledger row and self-accepts nothing. The purely
mechanical claim “span X occurs literally on printed Page N” is re-derived
independently of the exposure by the committed script against the
repository source (18/18 spans PASS, exit 0) and by the pre-search reading
recorded in the session log, but it too is left Proposed for CJ-217.

Candidate enumeration for both pages was completed from the repository text
**before** any web search (session-log timeline, 20261221). Web searches were
then limited to phrases already noted on the pages that present as
quotation, proper name, or obscure lexeme (Blake quatrain; “Newdigate
fringe”; “chaufron”; “rests” sense; 1597 conduit). No search was run for
story-internal personal names (Henry, May, John, Janetta Sheringham) or for
ordinary narrative phrases, precisely because such queries predictably
surface puzzle material; those entries are dispositioned “unresolved” below
with that reason stated.

## Claim

For printed Pages 13–14 only, this finding inventories every candidate
literary reference, quotation/title, allusion, and obscure word/name/phrase
found on a full reading of both pages, with an inclusion/exclusion
disposition, discourse layer, candidate source/passage or an explicit
unresolved reason, confidence, and falsifier for each. Identified candidates
are expanded in six atomic findings linked from the tables. No page order,
chronology, narrator/character identity, setting identification, or
victim/perpetrator/motive claim is made.

## Method and inclusion rules

- Sole primary source: `Cains_Jawbone_full_text.md`, printed Pages 13
  (source lines 59–68) and 14 (lines 69–72). Every displayed quote was
  verified literally on its stated page by the committed audit script
  (18 spans, PASS) and by grep before use.
- A span was treated as a **candidate** if on the page it presents one or
  more of: verse layout/quotation form; a capitalised proper name;
  archaic/obscure spelling or lexeme; a distinctive collocation with no
  ordinary-sense explanation; or typographic quotation marks. Candidates
  were then either **included** (candidate source identified at stated
  confidence, atomic finding) or **unresolved** (retained with an explicit
  reason) or **excluded** (recorded reason: story-internal name already
  covered by CJ-002, story dialogue inside typographic quotes, or ordinary
  narrative diction/detail with no literary marker on the page).
- “Identified” word-sense glosses from dictionaries are **not** claims that
  the page quotes the dictionary's example work; see the barded entry.
- Discourse layers used: `verse at page head, unattributed on these pages`;
  `narrator prose`; `story speech in typographic quotes (Page 14 dialogue)`;
  `narrator recollection` (Page 14 final sentence).

## Evidence — Page 13

| ID | Quote (exact, Page 13) | Discourse layer | Candidate source / disposition | Confidence | Falsifier |
|---|---|---|---|---|---|
| 13-A1 | “Rintrah, where has thou hid thy bride?”; “Weeps she in desert shades?”; “Alas! my Rintrah, bring the lovely jealous” / “Ocalythron.” | Indented verse at page head (lines 61–64), unattributed on Pages 13–14 | **Included.** William Blake prophetic passage (the Enitharmon/Rintrah passage as printed in *Europe a Prophecy* texts consulted; exact work/plate/edition unresolved — see atomic). Post-exposure Proposed. | Probable (Blake passage); Possible (exact *Europe* vs *Milton* placement/edition) | A collation of Blake texts showing no such passage, or another pre-1934 work containing the four-line sequence with Rintrah/Ocalythron. |
| 13-A2a | “with what thy’d call in Bloomsbury a Newdigate fringe.” (span “thy’d”) | Narrator prose | **Included (form).** “thy’d” read as dialectal/eye-dialect spelling of “they’d” (they would); the next sentence’s parallel “they’d mean” is the internal evidence. No literary source claimed for the form. | Probable | A permitted edition/manuscript witness reading a different word here, or a period-dialect attestation giving “thy’d” a different expansion that fits the syntax better. |
| 13-A2b | “in Bloomsbury” (same sentence) | Narrator prose | **Included (place name).** London Bloomsbury sense attested in dictionary consulted (urban area/ward in Camden, London). No specific literary work/title identified from the page; any “literary connections” gloss is the dictionary's general note, not a Page-13 identification. Atomic finding attached. | Established (place-name sense exists); Possible (any literary association intended on this page) | A dictionary/place-name authority showing “Bloomsbury” cannot denote the London district, or page evidence naming a different Bloomsbury. |
| 13-A2c | “a Newdigate fringe” (same sentence); next sentence “Just like that sort of a poet, I supposed they’d mean.” | Narrator prose + narrator speculation | **Included, partly unresolved.** “Newdigate” candidate: Sir Roger Newdigate Prize (Oxford undergraduate English-verse prize, memorial established 1806 — Oxford Faculty page consulted) would make the neighbouring “sort of a poet” speculation intelligible. The sense/style denoted by the whole phrase “Newdigate fringe” is **not** established by a permitted source consulted and is left unresolved; no hairstyle/beard sense and no wordplay reading is asserted. Post-exposure Proposed. Atomic finding attached. | Possible (Prize-name candidate); Speculative (phrase sense — expressly not asserted) | A period (pre-1934) dictionary/costume source attesting “Newdigate fringe” in a definite sense incompatible with the Prize reading, or evidence “Newdigate” here is a different proper name. |
| 13-A3 | “there was a conduit dating from 1597 standing here in the market place.” | Narrator prose (recollection: “I remembered, of course, that…”) | **Included (candidate referent only).** Heritage Gateway/Historic England record MLI30497 describes Conduit House, Market Place, Grantham: “Conduit House is dated 1597… stands on the south west corner of the Market Place.” That matches the phrase's date + market-place elements. This identifies a candidate historical referent for the **phrase only**; it does **not** identify the narrative setting, and no setting claim is made. Post-exposure Proposed. Atomic finding attached. | Possible | Another documented conduit dated 1597 in a market place fitting the wording equally/better, or a permitted source showing the phrase is a generic formula not tied to a specific conduit. |
| 13-A4 | “as much nerve as my dear hero.” | Narrator prose | **Unresolved / excluded from identified.** An unnamed “dear hero” with no name, work, or quotation marker on the page; nothing identifiable page-locally. Recorded so the sentence is not silently skipped. | Established (no identifier present on Page 13); Speculative (any specific hero — expressly not asserted) | A name/work for “my dear hero” evidenced on Page 13 itself (none present in the verified text). |
| 13-A5 | “Henry was now stooping over the other body, whistling between its teeth.” | Narrator prose | **Excluded (story-internal name).** “Henry” is an ordinary forename presented in-narrative; name coverage belongs to CJ-002/AF-CJ-002. No literary marker on Page 13. No identity claim made. | Established (page-local form); — | Page-13 evidence that “Henry” is presented as a quotation/title/allusive name (none present). |
| 13-A6 | “I touched my white cheeks until they blushed.”; “consciously waving an empty pipe.” | Narrator prose | **Excluded (ordinary narrative diction).** Distinctive phrasing already logged by CJ-003, but neither span carries a quotation, proper name, archaism, or title marker on the page; no literary candidate identified. Full sentence check-off in Appendix. | Established (absence of markers on the page); Possible (undetected allusion — cannot be excluded absolutely) | A permitted primary source showing either exact collocation as a quotation from an earlier work. |

No title of a work is named on Page 13 (Established for this page: the only
verse is 13-A1, unattributed and untitled on the page; the audit's
curly-quote census for Page 13 is 0 opening “ marks).

## Evidence — Page 14

| ID | Quote (exact, Page 14) | Discourse layer | Candidate source / disposition | Confidence | Falsifier |
|---|---|---|---|---|---|
| 14-A1 | “we thought the cricket a war-horse, barded and chaufroned too, real fairy, with wings all right.” (spans “barded”, “chaufroned”) | Narrator recollection (childhood imagining, final sentence) | **Included (word senses).** “barded”: horse accoutered with defensive armour / caparisoned (Wiktionary entry consulted). “chaufroned”: from the chaufron/chauffron/chamfron family — a frontlet/armour for a horse's head (DOST “Chauffron… A frontlet for a barded horse”; Wiktionary “chamfron” sense 1). Page spelling “chaufroned” (single *f*) differs from DOST headword “chauffron”; variant status recorded, source text not emended. **No** claim that the sentence quotes any named work (the Shakespeare line in the dictionary entry is sense evidence only). Atomic finding attached. | Established (barded sense attested); Probable (chaufroned gloss for the page spelling, by family + same-sentence war-horse context) | A period dictionary showing “chaufron” is not a horse-armour term, or a witness reading a different word at this point. |
| 14-A2 | “Some fragments of dejected flesh still lay among the rests of the spilled wine.” (span “rests”) | Narrator prose | **Included (word sense).** Webster 1828, REST noun (2nd homonym) sense 1: “That which is left, or which remains…; remainder” supports “rests” = remains (of the wine), matching “fragments… still lay among”. No literary source for the sentence claimed. Atomic finding attached. | Probable | A permitted dictionary showing the remainder sense unavailable in the relevant period/variety, or a better-fitting sense for “rests” after “among the”. |
| 14-A3 | “dejected flesh” (same sentence) | Narrator prose | **Unresolved (phrase).** Distinctive collocation with no quotation/title/proper-name marker on the page. No exact-phrase web search was run (reason: likely to surface novel-text/puzzle mirrors, which are forbidden sources); literary source therefore expressly unresolved, not excluded. | Established (collocation present); Speculative (any source — none asserted) | A permitted primary-source hit for the exact collocation predating the novel. |
| 14-A4 | “The voice was like and yet not like that of Janetta Sheringham.” | Narrator prose (voice comparison) | **Unresolved (name).** Full proper name presented in an in-narrative comparison; no work, title, or quotation marker on Page 14. Name coverage belongs to CJ-002/AF-CJ-002. External name search deliberately not run (reason: predictably surfaces puzzle material — forbidden route). No identity claim made. | Established (name present page-locally); — (literary identification: none asserted) | Page-14 evidence presenting the name as a quotation/allusion to a named work (none present). |
| 14-A5 | “real fairy, with wings all right” (within 14-A1 sentence); “the cricket a war-horse” | Narrator recollection | **Excluded as literary reference (retained as imagery note).** “fairy” is a common noun inside a childhood imagining (insect imagined as winged war-horse); no work/title marker on the page. The horse-armour lexemes are treated at 14-A1; this row prevents the rest of the sentence being mistaken for a titled allusion. | Established (page-local form); Possible (undetected allusion — cannot be excluded absolutely) | A permitted primary source showing this exact cricket/war-horse/fairy sequence as a quotation. |
| 14-A6 | ““You must do just as you think fit, May.””; “when John sat on the buttered rolls” | Story speech in typographic quotes; narrator recollection | **Excluded (story-internal names).** “May” (addressee in dialogue) and “John” (recollection) are ordinary forenames presented in-narrative, covered by CJ-002/AF-CJ-002; no literary marker on Page 14. No identity claim made. | Established (page-local forms); — | Page-14 evidence presenting either name as quotation/title/allusive name (none present). |
| 14-A7 | ““Are you going to leave everything to me?””; ““You must do just as you think fit, May.”” | Story speech (typographic curly double quotes) | **Excluded as literary quotations (layer record).** Both quoted spans are story dialogue framed by “she asked” / “he answered” on the same page. Audit census: Page 14 has exactly 2 opening “ marks (the two dialogue spans); Page 13 has 0. Recorded so dialogue is not misclassified as quoted literature. | Established (mechanical census + framing verbs on page) | A witness/edition of these pages framing either span as a quotation from a named work (none in the source text). |
| 14-A8 | “How we had laughed that day in the hay field when John sat on the buttered rolls” (spans “buttered rolls”, “hay field”) | Narrator recollection | **Excluded (ordinary concrete detail).** Comic/recollected particulars with no quotation, proper-name (other than story-internal John, 14-A6), archaism, or title marker on the page; no literary candidate identified. | Established (absence of markers); Possible (undetected allusion — cannot be excluded absolutely) | A permitted primary source showing “buttered rolls”/hay-field sequence as a quotation. |

No title of a work is named on Page 14 either (Established for this page:
the only typographic quotations are the two dialogue spans at 14-A7).

## Reasoning

Observation and inference are separated above: every “quote present” claim
is mechanical and script-verified; every identification is labelled with its
own confidence and falsifier. The two strongest identifications rest on
*distinctive sequences*, not single words: (1) the four-line Rintrah/bride/
desert-shades/Ocalythron sequence, which matches the Blake passage in the
texts consulted word-for-word apart from the variants tabulated in the
atomic finding; and (2) the paired horse-armour lexemes “barded and
chaufroned” after “war-horse”, where dictionary senses for both words exist
independently of this novel. The Newdigate and conduit rows are deliberately
weaker (Possible): each matches one striking element on the page (poet
context; 1597 + market place) through a permitted general/institutional
source, but neither has been tested against all rivals, and the conduit row
is a phrase-referent candidate only.

Prior-work tiers relied on: CJ-003 Pages 13–14 sections and AF-CJ-003
(Established for documented quote/page membership and structure; expressly
not exhaustive for allusions — which is why this task exists); CJ-002/
AF-CJ-002 (Established ledger status for name-index coverage as documented;
used only to route story-internal names out of this task, no identity
conclusion drawn); CJ-166 plan (Proposed planning metadata).

## Alternatives considered

- Treating the Page-13 verse as *Milton* rather than *Europe a Prophecy*:
  retained as an open alternative. Secondary reproductions consulted during
  searching attributed the passage to both works (Blake re-used material
  across prophetic books); the primary texts fetched here (*Europe* on
  Wikisource and PoetryNook) differ in the third line, so exact
  work/plate/edition attribution is left Possible/unresolved rather than
  forced.
- Treating “Newdigate fringe” as a period hair/beard term: retained as the
  principal alternative for the phrase sense. No permitted source consulted
  attests the phrase as a whole, so no sense is asserted either way.
- Treating the 1597 conduit as generic: retained. The Grantham record
  matches date + market place, but a systematic rival search was not done;
  confidence is therefore Possible and setting identification is excluded.
- Expanding “identified” to every distinctive phrase (e.g. “dejected
  flesh”, “buttered rolls”): rejected as uncheckable without forbidden
  exact-phrase searching; those spans are retained as unresolved/excluded
  rows with reasons instead of silent omission.

## Confidence

- **Established** (mechanical): all 18 displayed spans occur literally on
  their stated printed pages (script PASS, pinned SHA-256); Page 13 has
  0 and Page 14 has 2 opening curly double-quotes; no work title is named
  on either page; story-dialogue framing on Page 14.
- **Probable**: 13-A1 is Blake's Rintrah passage (exact placement Possible);
  13-A2a “thy’d” = they'd; 14-A1 “chaufroned” horse-head-armour gloss;
  14-A2 “rests” = remains/remainder sense.
- **Possible**: 13-A2b literary association for Bloomsbury on this page;
  13-A2c Newdigate Prize candidate; 13-A3 Grantham conduit as phrase
  referent.
- **Speculative / not asserted**: sense of “Newdigate fringe” as a whole;
  any hero behind 13-A4; any literary source behind 14-A3/14-A4.
- All interpretive rows are post-exposure Proposed (see disclosure) and
  require CJ-217 re-derivation before any ledger acceptance.

## Sources consulted

Permitted sources actually consulted, all accessed 2026-12-21. Each was used
only for the identification stated; none of these consulted sources contained
solution material (no page order, murderer/victim/motive identification).
The separate search-result-snippet exposure is disclosed at the head of this
finding and in the session log/PR; those snippet sources were not opened
and are not listed as evidence.

- William Blake, *Europe a Prophecy / A Prophecy*, Wikisource transcription,
  https://en.wikisource.org/wiki/Europe_a_Prophecy/A_Prophecy — primary-work
  text for the Rintrah passage comparison (13-A1). No solution material.
- William Blake, *Europe; A Prophecy*, PoetryNook text of the poem,
  https://www.poetrynook.com/poem/europe-prophecy — primary-work text whose
  Rintrah lines match Page 13 including the Ocalythron line (13-A1 variant
  table). No solution material.
- University of Oxford, Faculty of English, “Prizes and Studentships”
  (Sir Roger Newdigate Prize section),
  https://www.english.ox.ac.uk/prizes-and-studentships — institutional record
  that the prize is a memorial to Sir Roger Newdigate (1806) for best English
  verse composition (13-A2c). No solution material.
- Wiktionary, “Bloomsbury”, https://en.wiktionary.org/wiki/Bloomsbury —
  dictionary place-name sense (Camden/London area) (13-A2b). No solution
  material.
- Heritage Gateway / Historic England, Lincolnshire HER record MLI30497,
  “Conduit House, Market Place, Grantham”,
  https://historicengland.org.uk/listing/heritage-gateway/results/record/17f08a91-7b22-4f3c-8093-93784a5ce26b/MLI30497
  — official heritage record: conduit dated 1597, stands on Market Place
  (13-A3 phrase-referent candidate only). No solution material.
- Wiktionary, “barded”, https://en.wiktionary.org/wiki/barded — dictionary
  sense: horse accoutered with defensive armour (14-A1). No solution material.
- Dictionaries of the Scots Language, DOST “Chauffron” and “Chamferon”,
  https://dsl.ac.uk/entry/dost/chauffron and
  https://dsl.ac.uk/entry/dost/chamferon — “A frontlet for a barded horse” /
  cross-reference “Cf. Chaufron” (14-A1). No solution material.
- Wiktionary, “chamfron”, https://en.wiktionary.org/wiki/chamfron, and
  “chaffron”, https://en.wiktionary.org/wiki/chaffron — protective armour for
  a horse's head; alternative-form family (14-A1). No solution material.
- Webster's Dictionary 1828 (online), “Rest”,
  https://webstersdictionary1828.com/Dictionary/rest — REST noun sense 1
  (2nd homonym): that which remains, remainder (14-A2). No solution material.
- Repository artifacts (no external research): `Cains_Jawbone_full_text.md`
  Pages 13–14; CJ-003 Pages 13–14 sections; CJ-002 name-index coverage via
  AF-CJ-002 ledger scope; CJ-166 plan/allocation. No solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- **ACCEPTED via independent Step 5e path 2 verification (`CJ-217`, `rhodes`, `20261221`, `result=accept`):** See full review [CJ-217__rhodes__verify-cj173.md](CJ-217__rhodes__verify-cj173.md) and independent audit [CJ-217__rhodes__audit-cj173.py](../scripts/CJ-217__rhodes__audit-cj173.py) (121 assertions PASS, exit 0; author script rerun PASS, 18/18 spans exit 0). All quote/page spans, curly-quote counts (p.13: 0, p.14: 2), 13+9 sentence check-offs, `CJ-003` cross-check, discourse layers, inclusion/exclusion rules, exposure disclosure, and zero-forbidden-URL hygiene confirmed. All six atomic findings independently re-derived from `site:`-restricted primary/dictionary/heritage sources and accepted at unchanged original confidences in `AF-CJ-173`:
  - [CJ-173__olympia__blake-rintrah-quatrain.md](CJ-173__olympia__blake-rintrah-quatrain.md) — **accept** (`Probable` passage / `Possible` placement; verifier-added `Proposed` note: Erdman E 63 snippet pins *Europe a Prophecy* Plate 8, ll. 5–7; *Milton*/*Jerusalem* checked and ruled out).
  - [CJ-173__olympia__bloomsbury-place-name.md](CJ-173__olympia__bloomsbury-place-name.md) — **accept** (`Established` London sense / `Possible` literary association).
  - [CJ-173__olympia__newdigate-fringe.md](CJ-173__olympia__newdigate-fringe.md) — **accept** (`Possible` Newdigate Prize candidate; compound unresolved in `CJ-173`; verifier-added `Proposed` note: pre-1934 `Newgate fringe` attested in *Chambers's* 1908 & Beerbohm 1894, suggesting a possible beard+prize pun).
  - [CJ-173__olympia__conduit-1597-market-place.md](CJ-173__olympia__conduit-1597-market-place.md) — **accept** (`Possible`, phrase-referent only, no setting claim; verifier-added `Proposed` note: NHLE `1253690` corroboration + bounded rival-conduit check).
  - [CJ-173__olympia__barded-chaufroned.md](CJ-173__olympia__barded-chaufroned.md) — **accept** (`Established` `barded` / `Probable` `chaufroned`; no quotation claimed).
  - [CJ-173__olympia__rests-remainder-sense.md](CJ-173__olympia__rests-remainder-sense.md) — **accept** (`Probable` remainder sense; `"dejected flesh"` unresolved).
- Verifier exposure check: zero new exposure during `CJ-217`; `rhodes`'s prior `CJ-171` Pages 9–10 snippet exposure did not touch Pages 13–14 and is disclosed in `CJ-217__rhodes__verify-cj173.md`. Minor editorial notes (`typically farm-labourer`, `"its teeth"`, leading-dot typo in Blake atomic) recorded without altering original findings. Verifier-added notes remain `Proposed` and are not part of `AF-CJ-173`.

## Open questions / leads

- Blake textual question (out of scope to resolve here): which Blake
  work/plate/edition wording (“has/hast”, “desert/desart”, Ocalythron line
  present/absent) best accounts for Page 13? Page-local identification does
  not depend on resolving this.
- “Newdigate fringe” as a whole phrase sense remains unattested by a
  permitted source consulted; a period dictionary/costume-history check is
  the concrete next step for CJ-217 (without puzzle sources).
- “chaufroned” spelling vs DOST “chauffron” / Wiktionary “chamfron”: variant
  recorded; no emendation proposed (source text is never edited).
- Story-internal names Henry/May/John/Janetta Sheringham are dispositioned
  here only as page-local forms; any literary-source question about them is
  expressly left unresolved (see 14-A4 reason) for a future permitted-path
  task, not pursued with name searches in this run.

## Appendix — sentence-by-sentence check-off (exhaustiveness record)

Page 13 (verse + 13 prose sentences; “—” = no candidate, ordinary prose):

| # | Sentence (short locator) | Disposition |
|---|---|---|
| V | Four verse lines, Rintrah…Ocalythron | 13-A1 (included) |
| 1 | “Then against a possible invasion…” | — ordinary narrator prose |
| 2 | “My luck was not in.” | — ordinary |
| 3 | “He was a typically farm-labourer, with what thy’d call…” | 13-A2a/b/c |
| 4 | “Just like that sort of a poet…” | context for 13-A2c only |
| 5 | “He anchored himself heavily, consciously waving an empty pipe.” | 13-A6 (excluded) |
| 6 | “Henry was now stooping…” | 13-A5 (excluded name) |
| 7 | “What would I have done, I wondered?” | — ordinary |
| 8 | “Really this sort of thing was native to me in a way.” | — ordinary |
| 9 | “I wished there were water without going for it.” | — ordinary (CJ-003 distinctive log only) |
| 10 | “I remembered… conduit dating from 1597…” | 13-A3 |
| 11 | “But that was of little use to me.” | — ordinary |
| 12 | “On the whole, I thought I would have as much nerve as my dear hero.” | 13-A4 (unresolved) |
| 13 | “But one never knew.” | — ordinary |

Page 14 (9 sentences):

| # | Sentence (short locator) | Disposition |
|---|---|---|
| 1 | “My ears were becoming attuned…” (dialogue inside) | 14-A7 (layer) |
| 2 | “Then seeing, or thinking he saw… May.” | 14-A6/A7 |
| 3 | “After all it was none of my business.” | — ordinary |
| 4 | “Some fragments of dejected flesh… wine.” | 14-A2/A3 |
| 5 | “At my sign, Henry stooped…” | 13-A5 logic (excluded name; recur. on p.14) |
| 6 | “And there was no immediate call… thoughts.” | — ordinary |
| 7 | “And I too thought.” | — ordinary |
| 8 | “The voice was like… Janetta Sheringham.” | 14-A4 (unresolved name) |
| 9 | “How we had laughed… all right.” | 14-A1/A5/A6/A8 |
