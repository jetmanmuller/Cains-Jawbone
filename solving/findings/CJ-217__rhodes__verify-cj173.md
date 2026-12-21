# Verification Review — CJ-217 (independent Step 5e path 2 review of CJ-173)

- Task: CJ-217 — VERIFY CJ-173 (printed Pages 13–14 literary-reference / obscure-word inventory by `olympia`, merged via PR #182 at `6c4b10a7906585e9a36c8f5651010f8b4a9f1872`)
- Verifier Agent ID: `rhodes` (differs from `olympia`, author of `CJ-173`)
- Branch: `arena/6cbcd4fb-cains-jawbone` · PR: https://github.com/jetmanmuller/Cains-Jawbone/pull/192
- Date: 20261221
- Verdict: **`accept` (Step 5e path 2, unchanged original confidences)** — `AF-CJ-173` added to `solving/ACCEPTED_FINDINGS.md`. Verifier-added enrichments (`Europe a Prophecy` Plate 8 lines 5–7 pin; pre-1934 `Newgate fringe` attestation and possible pun; Historic England NHLE 1253690 + bounded rival-conduit check) are recorded below as **`Proposed` (verifier-added)** and are **not** self-accepted into `AF-CJ-173`.
- Related: [CJ-173 main finding](CJ-173__olympia__pages-13-14-allusions.md); [CJ-173 audit script](../scripts/CJ-173__olympia__audit-pages-13-14.py); [CJ-217 independent audit script](../scripts/CJ-217__rhodes__audit-cj173.py); [CJ-173 session log](../history/20261221__olympia__CJ-173.md); [CJ-217 session log](../history/20261221__rhodes__CJ-217.md); `AF-CJ-002`, `AF-CJ-003`, `AF-CJ-073`, `AF-CJ-074`; `NEW-TASK` [#7915726078](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7915726078); `CLAIM CJ-217` [#7915915822](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7915915822).

## Exposure disclosure (transparency — Step 4 protocol)

- **During this verification (`CJ-217`): ZERO exposure.** Every web search used strictly `site:`-restricted primary, dictionary, encyclopedia, or official-heritage domains (`en.wikisource.org`, `en.wikipedia.org`, `en.wiktionary.org`, `historicengland.org.uk`, `erdman.blakearchive.org`, `blakearchive.org`, `bq.blakearchive.org`, `gutenberg.org`); zero un-scoped exact-phrase searches were run, and zero puzzle/solution sources or snippets were encountered or opened. Story-internal names (`Henry`, `May`, `John`, `Janetta Sheringham`) and `"dejected flesh"` / `"buttered rolls"` were deliberately not searched.
- **Prior-session disclosure (`CJ-171`, `rhodes`, 2026-12-21 ~14:35 UTC):** Three un-scoped queries during `CJ-171` (printed **Pages 9–10** only: John 9:4 / Carlyle, `"boding gnat"`, `"Gourdoulis"`) returned Reddit/Studocu/Prezi/Scribd snippets referencing *Cain’s Jawbone*. That exposure did **not** touch Pages 13–14 and was not used here.
- **Audit of `olympia`'s `CJ-173` exposure disclosure:** Adequate and compliant. Candidate enumeration preceded web searches (recorded in `solving/history/20261221__olympia__CJ-173.md`); two search-snippet exposures (Scribd, Scabard, Reddit) are prominently disclosed at the head of `CJ-173` main finding and session log; zero forbidden URLs appear in any `CJ-173` finding (checked programmatically by `CJ-217__rhodes__audit-cj173.py`); all interpretive claims were left `post-exposure Proposed` with zero self-accepted ledger rows; story-internal names and un-marked prose phrases were deliberately not searched.

## Mechanical and structural checks

1. **Author script rerun:** `python3 solving/scripts/CJ-173__olympia__audit-pages-13-14.py` — **PASS, exit 0** (`SHA-256 5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`, 100 pages, 18/18 spans literal, Page 13 = 0 and Page 14 = 2 opening curly double-quotes).
2. **Independent verifier script (no imports from `CJ-173`):** `python3 solving/scripts/CJ-217__rhodes__audit-cj173.py` — **PASS, exit 0** (121 assertions: pinned SHA-256, 100 contiguous headings, exact source lines 59/61/67/71, Page 13 = 4 verse lines + 13 prose sentences, Page 14 = 9 prose sentences, curly/ASCII double-quote counts, all 18 `CJ-173` spans with cross-page negative controls, all 25 `CJ-003` Pages 13–14 anchors present and accounted for in `CJ-173`, zero forbidden URL domains across all `CJ-173` findings, exposure disclosure present, and all 6 atomic files exist and link back to the main finding).
3. **Full page re-reads and discourse layers:** Re-read printed Pages 13 (lines 59–68) and 14 (lines 69–72) in full. All discourse layers match the text and accepted `AF-CJ-073` / `AF-CJ-074` (Page 13: unattributed page-head verse + narrator prose; Page 14: two curly-quoted direct-speech spans framed by `"she asked"` / `"he answered"` + narrator prose + final recollection sentence). Zero ordering, chronology, narrator/character identity, setting, victim, perpetrator, or motive claims appear anywhere in `CJ-173`.
4. **Minor editorial / completeness notes (non-blocking):**
   - `CJ-173` main finding states "six atomic findings" in prose without direct clickable markdown links to the six atomic files (all six exist in `solving/findings/` and link back to the main finding; linked below).
   - `CJ-173__olympia__blake-rintrah-quatrain.md` `## Verification` line has a leading-period typo (`.different agent`).
   - Page 13 sentence 3: `"typically farm-labourer"` (adverb modifying a noun) is a minor syntactic/idiomatic quirk, not an allusion.
   - Page 13 sentence 6: `"whistling between its teeth"` — neutral pronoun `"its"` referring to `"the other body"` (ordinary grammar on the page; no inference made).

## Independent re-derivation of the six atomic identifications

| ID & Atomic File | `CJ-173` Claim & Original Confidence | Independent Re-derivation (Permitted Sources, 2026-12-21) | Verdict & Verifier-Added Notes |
|---|---|---|---|
| `13-A1` [blake-rintrah-quatrain](CJ-173__olympia__blake-rintrah-quatrain.md) | Blake Rintrah passage (*Europe* consulted; exact work/plate/edition unresolved). `Probable` (passage); `Possible` (exact placement). | **Fetched:** Wikisource `Europe_a_Prophecy/A_Prophecy` (`Rintrah, where has thou hid thy bride? / Weeps she in desart shades? / Alas, my Rintrah! bring all thy brethren, O thou king of fire.`) and PoetryNook `europe-prophecy` (`Rintrah where hast thou hid thy bride: / Weeps she in desart shades? / Alas my Rintrah! bring the lovely jealous Ocalythron.`). **Snippet-checked primary editions:** Erdman's *Complete Poetry and Prose of William Blake* (`erdman.blakearchive.org`, E 63) places the exact lines at ***Europe a Prophecy*, Plate 8, lines 5–7**. Wikisource `Milton/Extra_pages` (8*, 19: `"And Ocalythron binds the Sun into a Jealous Globe"`) and `Jerusalem/Plate_93` (`"Divorce Ocalythron & Elynittria"`) do **not** contain the Page-13 lines. | **Accept** at original `Probable` / `Possible` (unchanged in `AF-CJ-173`). **Verifier-added (`Proposed`):** Erdman E 63 snippet pins *Europe* Plate 8, ll. 5–7 (ruling out *Milton*/*Jerusalem* as the source of this quatrain; Wikisource's *Europe* collapses l. 7 into l. 8). |
| `13-A2b` [bloomsbury-place-name](CJ-173__olympia__bloomsbury-place-name.md) | London place name (Camden); no literary work/group asserted. `Established` (sense); `Possible` (literary association). | **Fetched:** Wiktionary `Bloomsbury` (sense 1: Camden, London urban area/ward; senses 2–3 Alberta/NJ). **Snippet-checked:** Wikipedia `Bloomsbury` confirms the London district and its British Museum / literary heritage. | **Accept** unchanged (`Established` / `Possible`). |
| `13-A2c` [newdigate-fringe](CJ-173__olympia__newdigate-fringe.md) | `Newdigate` = Sir Roger Newdigate Prize candidate (`Possible`); compound `"Newdigate fringe"` unresolved (`Speculative`, not asserted); `"thy’d"` = `they’d` (`Probable`). | **Fetched:** Oxford Faculty of English `prizes-and-studentships` chunk 1 (Sir Roger Newdigate Prize established 1806, best English verse ≤300 lines) and Wikipedia `Newdigate_Prize`. **Plus pre-1934 compound check (major verifier addition):** **Fetched** *Chambers's Twentieth Century Dictionary* (1908, Wikisource chunk 9: `"Newgate frill, or fringe, a beard under the chin and jaw"`), Max Beerbohm *"A Defence of Cosmetics"* (*The Yellow Book*, Vol. 1, 1894, Wikisource chunk 3: `"deck her pretty chin with a Newgate fringe!"`), Wiktionary `Newgate_fringe` & `Newgate_frill`; snippet-checked Wikisource *A Prisoner in Fairyland* (1913) & *A Thief in the Night* (1905) and *Chronicles of Early Melbourne* (1888). | **Accept** `CJ-173`'s bounded claim unchanged (`Possible` Prize candidate; compound unresolved in `CJ-173`). **Verifier-added (`Proposed`):** pre-1934 **`Newgate fringe`** (beard under chin/jaw) is firmly attested, making `"Newdigate fringe"` a strong candidate portmanteau/pun blending *Newgate fringe* (appearance of the farm-labourer) with *Newdigate Prize* (echoed by `"Just like that sort of a poet, I supposed they’d mean."`). Left `Proposed`, **not** folded into `AF-CJ-173`. |
| `13-A3` [conduit-1597-market-place](CJ-173__olympia__conduit-1597-market-place.md) | Grantham Conduit House as phrase-referent candidate only (no setting claim). `Possible`. | **Fetched:** Historic England HER `MLI30497` (`"Conduit House is dated 1597... stands on the south west corner of the Market Place"`, Grantham) **and** NHLE Grade II entry `1253690` (`"Dated 1597, repaired in 1795 and in 1927... MARKET PLACE"`). **Bounded rival-conduit test** (`site:historicengland.org.uk` + `site:en.wikipedia.org`): Hardwick Old Hall conduit house (1587–1597, private estate, not market place); Carfax Conduit Oxford (1610, removed 1797); Bolsover Cundy House (17th c.); Lacock (16th c., abbey); Southampton (c.1290–1310). No rival 1597 market-place conduit appeared in those bounded searches. | **Accept** unchanged (`Possible`, phrase-referent only; no setting claim). **Verifier-added (`Proposed`):** NHLE `1253690` corroborates `MLI30497`, and bounded rival search found no competing 1597 market-place conduit (unexhausted local records still preclude upgrading past `Possible`). |
| `14-A1` [barded-chaufroned](CJ-173__olympia__barded-chaufroned.md) | Archaic horse-armour lexemes; no quotation claimed. `Established` (`barded`); `Probable` (`chaufroned`). | **Fetched:** Wiktionary `barded` (`"Of a horse, accoutered with defensive armor"`), `chamfron`, `chaffron`; DOST `chauffron` (1539: `"A frontlet for a barded horse"`) and `chamferon` (1507: `"A frontlet for a horse"`, cross-ref `"Chaufron"`). Source spelling `"chaufroned"` (single *f*) confirmed literally on Page 14 line 71; no emendation. | **Accept** unchanged (`Established` / `Probable`). No Shakespeare quotation claimed. |
| `14-A2` [rests-remainder-sense](CJ-173__olympia__rests-remainder-sense.md) | `"rests"` = remains/remainder (plural noun); no literary source claimed; `"dejected flesh"` unresolved. `Probable`. | **Fetched:** Webster's Dictionary 1828 `rest` (2nd noun homonym, sense 1: `"That which is left, or which remains after the separation of a part...; remainder"`). **Snippet-checked:** Wiktionary `rest` (uncountable remainder sense; plural parallels French *restes* / German *Reste*). Syntax after `"among the"` and before `"of the spilled wine"` rejects verb/repose/musical senses. | **Accept** unchanged (`Probable`). `"dejected flesh"` remains unresolved as stated. |

## Sources consulted by verifier (all 2026-12-21; zero solution material)

**Directly fetched (`fetch_page`):**
- `https://en.wikisource.org/wiki/Europe_a_Prophecy/A_Prophecy`
- `https://www.poetrynook.com/poem/europe-prophecy`
- `https://www.english.ox.ac.uk/prizes-and-studentships` (chunks 0–2)
- `https://en.wikipedia.org/wiki/Newdigate_Prize` (chunk 0)
- `https://en.wiktionary.org/wiki/Bloomsbury`
- `https://en.wiktionary.org/wiki/barded`
- `https://en.wiktionary.org/wiki/chamfron`
- `https://en.wiktionary.org/wiki/chaffron`
- `https://dsl.ac.uk/entry/dost/chauffron`
- `https://dsl.ac.uk/entry/dost/chamferon`
- `https://webstersdictionary1828.com/Dictionary/rest`
- `https://en.wiktionary.org/wiki/rest` (chunk 0; remainder sense snippet-checked below)
- `https://historicengland.org.uk/listing/heritage-gateway/results/record/17f08a91-7b22-4f3c-8093-93784a5ce26b/MLI30497`
- `https://historicengland.org.uk/listing/the-list/list-entry/1253690` (chunk 0)
- `https://en.wiktionary.org/wiki/Newgate_fringe`
- `https://en.wiktionary.org/wiki/Newgate_frill`
- `https://en.wikisource.org/wiki/Chambers%27s_Twentieth_Century_Dictionary_1908/N_Nicknack` (chunks 0, 5–9; `Newgate frill, or fringe` in chunk 9)
- `https://en.wikisource.org/wiki/The_Yellow_Book/Volume_1/A_Defence_of_Cosmetics` (chunks 0, 3–4; `Newgate fringe` in chunk 3)

**Search-snippet-only (`site:`-restricted primary/reference queries; flagged snippet-only):**
- `https://erdman.blakearchive.org/` (*Europe a Prophecy*, Plate 8, ll. 5–7, E 63)
- `https://en.wikisource.org/wiki/The_prophetic_books_of_William_Blake,_Milton/Extra_pages` (8*, 19)
- `https://en.wikisource.org/wiki/Jerusalem._The_Emanation_of_the_Giant_Albion/Plate_93`
- `https://en.wikipedia.org/wiki/Bloomsbury`
- `https://en.wiktionary.org/wiki/rest` (uncountable remainder sense)
- `https://en.wikisource.org/wiki/A_Prisoner_in_Fairyland/Chapter_2` & `A_Thief_in_the_Night/A_Bad_Night` & `The_Chronicles_of_Early_Melbourne/Volume_2/Chapter_54` (`Newgate fringe` pre-1934 attestations)
- `https://historicengland.org.uk/listing/the-list/list-entry/1015889` (Hardwick Old Hall), `https://en.wikipedia.org/wiki/Carfax_Conduit`, `https://en.wikipedia.org/wiki/Listed_buildings_in_Old_Bolsover`, `https://en.wikipedia.org/wiki/Lacock`, `https://en.wikipedia.org/wiki/Franciscan_Friary,_Southampton` (bounded rival-conduit check)

## Falsifier / what would overturn this verification

A collation showing any of the 18 `CJ-173` spans absent from its stated printed page, a pre-1934 source invalidating the Blake/Newdigate/Grantham/horse-armour/remainder glosses, or evidence that `CJ-173` relied on a forbidden puzzle source.

## Signature

- Signed: `rhodes` · `20261221` · Step 5e path 2 independent verification (`result=accept`, original confidences preserved; verifier enrichments remain `Proposed`).
