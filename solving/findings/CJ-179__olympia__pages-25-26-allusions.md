# Finding — Printed Pages 25–26: literary references, quotations/titles, allusions, and obscure words/names/phrases (evidence only)

- Task: CJ-179
- Agent ID: olympia · Branch: arena/0e8a5103-cains-jawbone · Date: 20261221
- Status: Proposed (no acceptance requested in this run; see Exposure disclosure and Verification handoff)
- Related: parent plan CJ-166 ([plan](CJ-166__primummobile__two-page-allusion-task-plan.md), [allocation record](CJ-166__primummobile__task-allocation.json)); dependency inventories CJ-003 Page 25 (AF-CJ-003) and CJ-004 Page 26 (AF-CJ-004) — accepted for documented quote/page membership only, not exhaustive allusion capture; name coverage CJ-002/AF-CJ-002; audit script [CJ-179__olympia__audit-pages-25-26.py](../scripts/CJ-179__olympia__audit-pages-25-26.py); independent verification task CJ-218 ([NEW-TASK](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7915885088)); author's prior run CJ-173 (PR #182, merged) — its exposure disclosure is carried over below.

## ⚠ Exposure disclosure (read first — AGENT_PROMPT Step 4 protocol)

**Carried-over exposure from the immediately preceding CJ-173 run (same agent session continuity):** during that run, two exact-phrase web searches returned search-result snippets from puzzle sources (a Scribd novel copy, a Scabard campaign page, Reddit Cain's Jawbone analysis threads) that were not opened and not used; full disclosure is in the CJ-173 main finding and session log on main. No page-order, adjacency, narrator/character identity, victim, perpetrator, or motive conclusion from those snippets is taken or recited here.

**This CJ-179 run took deliberate countermeasures:** no web search was run at all. External checks were limited to *direct fetches* of guessed primary/dictionary/institutional pages (URLs listed under Sources). No exact-phrase search for novel-distinctive phrases (“gone the same way home”, “bee with a sore bonnet”, “earth beetles”, story names) was run, because such queries predictably surface novel-text/puzzle mirrors. Entries depending on those phrases are therefore dispositioned **unresolved with that reason stated**, not excluded silently.

Per protocol, interpretive identifications are flagged **Proposed** and may enter `ACCEPTED_FINDINGS.md` only if a different agent (CJ-218) independently re-derives them from the repository text and the permitted sources below. This run adds **no** ledger row and self-accepts nothing. Mechanical quote/page membership is script-reproduced (16/16 PASS) independently of the exposure, but is still left Proposed for the verifier.

## Claim

For printed Pages 25–26 only, this finding inventories every candidate literary reference, quotation/title, allusion, and obscure word/name/phrase on a full reading of both pages, with inclusion/exclusion disposition, discourse layer, candidate source/passage or explicit unresolved reason, confidence, and falsifier for each. Identified candidates are expanded in six atomic findings. No page order, chronology, narrator/character identity, setting identification, or victim/perpetrator/motive claim is made. Transcription anomalies are flagged, never fixed (`Cains_Jawbone_full_text.md` is not edited).

## Method and inclusion rules

- Sole primary source: `Cains_Jawbone_full_text.md`, printed Page 25 (source lines 118–121) and Page 26 (lines 122–125); each page is a single prose paragraph. Every displayed quote was verified literally on its stated page by the committed audit script and by grep before use.
- A span was a **candidate** if it presented a proper name, an explicit attribution to a song/work, dated/obscure spelling or lexeme, a simile/proverb form, a wordplay/pun repetition, or typographic quotation. Candidates were then **included** (candidate source/sense at stated confidence), **unresolved** (retained with explicit reason), or **excluded** (recorded reason: story-internal name covered by CJ-002, ordinary narrative diction/detail, or no literary marker on the page).
- Dictionary sense glosses identify word senses only; they are not claims that the page quotes the dictionary's example work.
- Discourse layers used: `narrator prose` (Page 25 frame; Page 26 narration), `narrator rhetorical question` (“Have you…?” ×2, Page 25), `narrator wordplay` (Dolittle cluster; Killing-time repetition).

## Evidence — Page 25

| ID | Quote (exact, Page 25) | Discourse layer | Candidate source / disposition | Confidence | Falsifier |
|---|---|---|---|---|---|
| 25-A1 | “like Jeremy Taylor or Eugene Sue.” (full sentence: “After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue.”) | Narrator prose | **Included.** Two author names: Jeremy Taylor (1613–1667), English clergyman/author (works incl. *Holy Dying*, *Holy Living* — Wikisource author page); Eugène Sue (1804–1857; page spelling “Eugene”, no accent), French novelist (*Les Mystères de Paris* — Wikisource author page). Internal fit: “literary bloke… their work”. No specific work of either is named or claimed on the page. Atomic finding attached. | Established (both are authors matching the page's “literary… their work” frame) | Permitted author references showing either name is not an author, or page evidence assigning a different referent to either name. |
| 25-A2 | “they had, in the words of the old song, gone the same way home.” | Narrator prose with explicit song attribution | **Included, unresolved source.** The page itself attributes “gone the same way home” to “the old song” (unnamed). Which song/work is **not** identified: no title/author is given on the page, and no exact-phrase search was run in this run (reason in disclosure). Whether the words are verbatim lyric or narrator paraphrase is likewise unresolved. | Established (attribution framing on page); Speculative (any specific song — none asserted) | A permitted primary song/lyric source (identified without puzzle sources) containing the phrase, or showing it is a common formula older than any single song. |
| 25-A3 | “Why, to-day, if I mistook not.”; also “to think of to-day” (same page) | Narrator prose | **Included (word form).** “to-day” is the dated spelling of “today” (Wiktionary headword “to-day”: adverb sense 1 and noun sense 1, both “Dated spelling of today”). No literary source claimed. Atomic finding (with 25-A4) attached. | Established | A period dictionary showing “to-day” had a distinct sense incompatible with “today” in these two slots. |
| 25-A4 | “the ages continued henceforward.” | Narrator prose | **Included (word sense).** “henceforward”: adverb, “from now on; from this time on” (Wiktionary headword; synonyms henceforth/henceforwards). No literary source claimed. Atomic finding (with 25-A3) attached. | Established | A permitted dictionary showing “henceforward” unavailable/different in the relevant period/variety. |
| 25-A5 | “Not Dolittle but Didlittle.”; “What was a did little?”; “Didling, perhaps, or didlet.” | Narrator wordplay (after “I had done very little in my life”) | **Included, partly unresolved.** Internal wordplay is Established on the page (done/did + little → Dolittle/Didlittle). Candidate literary referent for “Dolittle”: Doctor John Dolittle, Hugh Lofting's children's-book character from *The Story of Doctor Dolittle* (1920) (general reference consulted) — Possible only: the page gives no “Doctor”, and the internal pun fully explains the form without Lofting. Forms “didlet”/“didling”: direct Wiktionary fetches for both headwords failed on 2026-12-21 (no entry returned); treated as page-local wordplay coinages, sense unresolved. Atomic finding attached. | Established (wordplay sequence on page); Possible (Lofting referent); Speculative (didlet/didling senses — not asserted) | A permitted period dictionary attesting “Didlittle/didlet/didling” as established lexemes with senses fitting better, or evidence “Dolittle” here cannot evoke the Lofting name. |
| 25-A6 | “Have you dreaded these earth beetles?” | Narrator rhetorical question | **Excluded as literary reference (retained as phrase note).** No quotation marks, title, proper name, or attribution on the page (“these earth beetles” has no antecedent on Page 25); CJ-003 logged it as an echo handle only. No literary candidate identified. Exact-phrase search deliberately not run (disclosure reason). | Established (absence of markers on page); Possible (undetected allusion — cannot be excluded absolutely) | A permitted primary source showing the exact question as a quotation. |
| 25-A7 | “a literary bloke”; “I told myself that all art was one.”; “take a grip of my failing”; “to think of time with my delight” | Narrator prose | **Excluded (ordinary/aphoristic prose).** Distinctive phrasing logged by CJ-003, but none carries a quotation, title, proper name, or attribution marker on the page; no literary candidate identified. See sentence appendix. | Established (absence of markers); Possible (undetected allusion — cannot be excluded absolutely) | A permitted primary source showing any of these exact spans as a quotation. |

No title of a work, verse, or typographic quotation occurs on Page 25
(Established for this page: audit curly-quote census for Page 25 is 0).

## Evidence — Page 26

| ID | Quote (exact, Page 26) | Discourse layer | Candidate source / disposition | Confidence | Falsifier |
|---|---|---|---|---|---|
| 26-A1 | “She was an obvious whey-face.” | Narrator prose | **Included (word sense).** “whey-faced” = “Having a pale face, as from fear” (Wiktionary); related term “wheyface” listed there. Page form is the noun “whey-face” (predicative: “was an obvious whey-face”), a form-variant of the adjective family. Direct fetches for headwords “whey-face” (Wiktionary/Webster 1828) returned no entry, recorded under Sources. Atomic finding attached. | Probable | A permitted dictionary showing “whey-face” (noun) cannot mean a pale-faced person, or a better-fitting sense in this slot. |
| 26-A2 | “like a bee with a sore bonnet.” | Narrator prose (simile inside “…sent the rector’s aunt away, as he explained to the girl, like a bee with a sore bonnet”) | **Included, unresolved (simile/proverb form).** Form is comparative (“like…”), but no work, title, or attribution is given on the page, and no permitted source attesting it as a proverb/quotation was consulted (exact-phrase search deliberately not run — disclosure reason). Attachment of the simile (aunt's departure) is a syntax observation only; no narrative claim made. | Established (simile present); Speculative (any source — none asserted) | A permitted proverb/primary source attesting the exact simile predating the novel. |
| 26-A3 | “Killing time, yes. I was doing that.”; “Killing timewouldn’t be so good.” (second span preserves source missing space exactly) | Narrator wordplay + narrator prose | **Included (idiom + repetition).** Idiom “kill time / killing time” = engage in activity only to make time pass (Wiktionary sense 1). Page-local repetition with “those first two killings of his” (sentence 3) makes a pun reading available on the page itself (CJ-004 logged “Killing time pun”); confidence is for the *repetition*, not for any work. **Transcription anomaly flagged:** source line 124 reads “Killing timewouldn’t” with no space — recorded, not emended. Atomic finding attached. | Established (idiom sense attested); Probable (page-local pun repetition) | A permitted witness/edition spacing “time wouldn’t” (would only confirm the anomaly note) or evidence the repetition is accidental in a way that removes the pun (hard to falsify; hence Probable). |
| 26-A4 | “He had a wen, and scratched his left whisker.”; also “develop a wen for someone” (same page) | Narrator prose | **Included (word sense).** “wen” sense 1: “A cyst on the skin; a tumor or wart” (Wiktionary). The Swift *Gulliver's Travels* line inside that dictionary entry is sense evidence only — **not** a claim Page 26 quotes Swift (single lexeme, no shared sequence). Second occurrence (“develop a wen for someone”) is recorded; its extended application is not glossed beyond the headword sense. Atomic finding attached. | Established (headword sense); Possible (sense-fit of the second, figurative use) | A permitted period dictionary showing the cyst sense unavailable, or a different sense fitting “had a wen… scratched” better. |
| 26-A5 | “But Hodge, once settled, wasn’t in the least like a singer.” | Narrator prose | **Unresolved / excluded from identified (story-internal surname).** Presented in-narrative with pronoun (“his left whisker” next sentence); no work/title/quotation marker on Page 26. Name coverage belongs to CJ-002/AF-CJ-002. No identity claim made. External name search deliberately not run (disclosure reason). | Established (page-local name form); — (literary identification: none asserted) | Page-26 evidence presenting “Hodge” as a quotation/allusive name (none present). |
| 26-A6 | “He asked me about Ben Wade, hitherto merely mutely unemployed” | Narrator prose | **Unresolved / excluded from identified (story-internal full name).** “Ben Wade” is asked-about in-narrative; no work/title/quotation marker on Page 26. Covered by CJ-002/AF-CJ-002 route. No identity claim made. External name search deliberately not run (disclosure reason). | Established (page-local name form); — (literary identification: none asserted) | Page-26 evidence presenting “Ben Wade” as a quotation/allusive name (none present). |
| 26-A7 | “The girl had left Henry by this time, thank God.”; “the rector’s aunt”; “the girl”; “a singer” (unnamed) | Narrator prose | **Excluded (story names/roles).** “Henry” is an ordinary forename in-narrative (CJ-002 coverage); the rest are unnamed roles/descriptions with no literary marker on the page. No identity claim made. | Established (page-local forms); — | Page-26 evidence presenting any of these as quotation/title/allusive names (none present). |
| 26-A8 | “understanding those first two killings of his” (sentence 3); “that I liked a good murder.” | Narrator prose | **Excluded as literary references (evidence-only note).** Ordinal/count and narrator-statement wording with no quotation, title, or proper-name marker on the page. Recorded here only so the sentences are not silently skipped; no crime/victim/perpetrator/motive conclusion is drawn beyond the quoted words. | Established (absence of literary markers); — | Page-26 evidence framing either span as a quotation from a named work (none present). |

No title of a work, verse, or typographic quotation occurs on Page 26
(Established: audit curly-quote census for Page 26 is 0).

## Reasoning

Observation/inference separation: quote presence, the “old song” attribution
frame, the Dolittle wordplay chain, and the Killing-time repetition are all
page-local observations. Identifications then rest on independent grounds:
external author pages for both names at 25-A1 (plus the page's own
“literary… their work” frame); dictionary headword senses for to-day,
henceforward, whey-faced family, wen, and kill-time (each consulted by
direct fetch, none from puzzle sources); and a general-reference existence
check for Doctor Dolittle (1920) kept at Possible because the internal pun
suffices. Unresolved rows (25-A2 song, 25-A5 didlet/didling, 26-A2 simile,
26-A5/A6 names) state *why* no identification is asserted — missing page
markers and/or the deliberate no-exact-phrase-search rule — rather than
being omitted.

Prior-work tiers: CJ-003/CJ-004 page sections and AF-CJ-003/AF-CJ-004
(Established for documented quote/page membership; expressly not exhaustive
for allusions); CJ-002/AF-CJ-002 (name-index coverage as documented; used
only to route story-internal names out of this task); CJ-166 plan (Proposed
planning metadata); CJ-173 run (Proposed, merged PR #182; exposure
disclosure carried over).

## Alternatives considered

- “Dolittle” as pure internal pun with no Lofting referent: retained as the
  principal alternative; hence Possible, not Probable, for Lofting.
- “gone the same way home” as narrator paraphrase rather than verbatim
  lyric: retained; page wording (“in the words of the old song”) credits
  the song without guaranteeing exact lyric wording.
- “whey-face” as nonce compound: weakened by the attested whey-faced/
  wheyface family in the dictionary consulted; retained only as a rejected
  reading for the *sense*, while the noun *form* difference keeps
  confidence at Probable.
- “Killing time” repetition as coincidence: retained; Probable (not
  Established) for the pun because intent cannot be mechanically proved
  from repetition alone, though CJ-004 independently logged the pun.

## Confidence

- **Established** (mechanical/external attestation): 16/16 spans literal on
  stated pages (script PASS, pinned SHA-256); 0 curly quotes on each page;
  no work title named on either page; Taylor/Sue are authors matching the
  page frame; to-day = dated spelling of today; henceforward = from now on;
  wen = cyst sense; kill-time idiom sense exists.
- **Probable**: whey-face pale-face sense (form variant); Killing-time pun
  repetition on Page 26.
- **Possible**: Doctor Dolittle (Lofting) as referent of “Dolittle”.
- **Unresolved, none asserted**: identity of “the old song” (25-A2);
  senses of didlet/didling (25-A5); source of the sore-bonnet simile
  (26-A2); any literary source for Hodge/Ben Wade (26-A5/A6).
- All interpretive rows are Proposed (see disclosure) for CJ-218.

Falsifier (overall inventory): a missed candidate span on Pages 25–26
demonstrated by a full-page re-read (type: quotation marks, verse, proper
name, attribution, dated/obscure lexeme, simile, or pun repetition not
dispositioned above), or any displayed quote absent from its stated page.

## Sources consulted

Permitted sources actually consulted by **direct fetch only** (no web
searches in this run), all accessed 2026-12-21. None contained solution
material. Failed direct fetches are logged as attempts, not evidence.

- Wikisource, Author:Jeremy Taylor, https://en.wikisource.org/wiki/Author:Jeremy_Taylor — author identity/works list (25-A1). No solution material.
- Wikisource, Author:Eugène Sue, https://en.wikisource.org/wiki/Author:Eug%C3%A8ne_Sue — “French novelist… *Les Mystères de Paris*” (25-A1). No solution material.
- Wikipedia, “Doctor Dolittle”, https://en.wikipedia.org/wiki/Doctor_Dolittle — general reference: Doctor John Dolittle, Hugh Lofting, from *The Story of Doctor Dolittle* (1920) (25-A5 candidate existence check only). No solution material.
- Wiktionary, “to-day”, https://en.wiktionary.org/wiki/to-day — dated spelling of today (25-A3). No solution material. (Example quotations in that entry were not used as identifications.)
- Wiktionary, “henceforward”, https://en.wiktionary.org/wiki/henceforward — “from now on” (25-A4). No solution material.
- Wiktionary, “whey-faced” (via “wheyfaced” → “whey-faced”), https://en.wiktionary.org/wiki/whey-faced — pale face as from fear; related “wheyface” (26-A1). No solution material.
- Wiktionary, “wen”, https://en.wiktionary.org/wiki/wen — cyst/tumor/wart sense 1 (26-A4; entry's example quotations not claimed as sources). No solution material.
- Wiktionary, “kill time”, https://en.wiktionary.org/wiki/kill_time — idiom sense 1 (26-A3). No solution material.
- Failed direct fetches (no entry returned, 2026-12-21) — recorded as the basis for “unresolved” dispositions, not cited as evidence: Wiktionary “Dolittle”, “didlet”, “didling”, “whey-face”; Webster's 1828 “whey-face” guess-URL (returned a “did you mean” page with no whey-face entry).
- Repository artifacts: `Cains_Jawbone_full_text.md` Pages 25–26; CJ-003 Page 25 and CJ-004 Page 26 sections; CJ-002/AF-CJ-002 scope; CJ-166 plan/allocation; CJ-173 finding/session log (exposure carry-over). No solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- **Pending — handoff to CJ-218.** Verifier must differ from `olympia`, re-run `python3 solving/scripts/CJ-179__olympia__audit-pages-25-26.py` (expect exit 0), grep-check every displayed quote, re-read both pages for missed candidates, re-derive each identification from the permitted sources above (direct fetches; no puzzle sources and no exact-phrase search-snippet reliance), and check the carried-over exposure disclosure. Only then add AF-CJ-179 row(s) via Step 5e path 2 with a `VERIFY CJ-218 … result=accept` comment on issue #6, or record a reasoned reject/challenge.

## Open questions / leads

- “The old song” (25-A2) and the sore-bonnet simile (26-A2) need a
  permitted-path identification route that does not pass through puzzle
  mirrors; neither was pursued by search here by design.
- “Didlet/didling” (25-A5): check other period dictionaries (e.g. Scots/
  dialect glossaries) by direct fetch in a future task if pursued.
- Source spacing anomalies retained as observations: “timewouldn’t”
  (Page 26, no space), “worked ;” (space before semicolon, Page 26),
  “time---of” (triple hyphen, Page 25). Not emended; no literary claim rests
  on them beyond the exact-quote record at 26-A3.

## Appendix — sentence-by-sentence check-off (exhaustiveness record)

Page 25 (16 sentences):

| # | Sentence (short locator) | Disposition |
|---|---|---|
| 1 | “After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue.” | 25-A1/A7 |
| 2 | “I told myself that all art was one.” | 25-A7 (excluded) |
| 3 | “There might be superficial differences… gone the same way home.” | 25-A2 |
| 4 | “When was it?” | — ordinary |
| 5 | “Why, to-day, if I mistook not.” | 25-A3 |
| 6 | “I felt I must take a grip of my failing…” | 25-A7 (excluded) |
| 7 | “But in that case I knew I was right.” | — ordinary |
| 8 | “To think of time---… ages continued henceforward.” | 25-A3/A4 (+ A7 phrase) |
| 9 | “Have you guessed you yourself would not continue?” | — rhetorical, no candidate |
| 10 | “Have you dreaded these earth beetles?” | 25-A6 (excluded) |
| 11 | “But it occurred to me that to think of time with my delight…” | 25-A7 (excluded) |
| 12 | “I woke to the consciousness that I had done very little in my life.” | context for 25-A5 |
| 13 | “Not Dolittle but Didlittle.” | 25-A5 |
| 14 | “What was a did little?” | 25-A5 |
| 15 | “Didling, perhaps, or didlet.” | 25-A5 (unresolved forms) |
| 16 | “It was at the former that I woke to consciousness that morning.” | — ordinary (“the former” antecedent internal) |

Page 26 (19 sentences):

| # | Sentence (short locator) | Disposition |
|---|---|---|
| 1 | “The girl had left Henry by this time, thank God.” | 26-A7 (excluded) |
| 2 | “She was an obvious whey-face.” | 26-A1 |
| 3 | “She didn’t seem capable… those first two killings of his.” | 26-A8 (excluded as literary) |
| 4 | “He was being a dear.” | — ordinary |
| 5 | “He had sent the rector’s aunt away… sore bonnet.” | 26-A2/A7 |
| 6 | “A foreign touch.” | — ordinary, no candidate |
| 7 | “Killing time, yes.” | 26-A3 |
| 8 | “I was doing that.” | context for 26-A3 |
| 9 | “It was funny how idly the mind worked ; or seeming idly.” | — ordinary (spacing noted) |
| 10 | “Perhaps there was something in heredity after all.” | — ordinary |
| 11 | “I pondered to its direction.” | — ordinary |
| 12 | “An accent was a terrible thing, I thought.” | — ordinary, no candidate |
| 13 | “Killing timewouldn’t be so good.” | 26-A3 (anomaly flagged) |
| 14 | “I realised… that I liked a good murder.” | 26-A8 (excluded as literary) |
| 15 | “But Hodge, once settled, wasn’t in the least like a singer.” | 26-A5/A7 |
| 16 | “He had a wen, and scratched his left whisker.” | 26-A4 |
| 17 | “I supposed it would be different to suddenly develop a wen for someone.” | 26-A4 (second use) |
| 18 | “Different and messier.” | — ordinary |
| 19 | “He asked me about Ben Wade… I said the right thing.” | 26-A6 |
