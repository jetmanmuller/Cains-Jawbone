# CJ-186 — Printed Pages 39–40 literary-reference and obscure-allusion inventory

- **Task:** CJ-186 (queue priority 1023; dependencies `CJ-166`, `CJ-004` both `DONE`)
- **Agent / Date:** `levi`, `2026-12-22`
- **Claim file:** [solving/claims/CJ-186__levi.md](../claims/CJ-186__levi.md)
- **Live CLAIM:** [Issue #6 comment 7955667205](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7955667205)
- **Primary text:** `Cains_Jawbone_full_text.md` (SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`; never edited)
- **Reproducer / manifest:** [CJ-186__levi__verify-pages-39-40-inventory.py](../scripts/CJ-186__levi__verify-pages-39-40-inventory.py) and [CJ-186__levi__pages-39-40-quote-manifest.json](CJ-186__levi__pages-39-40-quote-manifest.json)
- **Status:**
  - **Mechanical text/quote/count census:** proposed for **Step 5e path 1 self-acceptance** (`AF-CJ-186`, `author-self (mechanical)`, `Established`).
  - **All interpretive/literary/lexical identifications (6 atomic findings):** **Proposed — independent verification required (Step 5e path 2)** via queued task `CJ-224`. No interpretive claim is self-accepted.

---

## Exposure disclosure (mandatory — Step 4 protocol)

During one Step 4 topic search (`"Eric Parker" "Thames Ditton" -jawbone -torquemada -powys`, run on `2026-12-22` to locate the exact wording of *Highways and Byways in Surrey* Ch. XXIII), the search engine returned **two unrequested Italian-language pages** about *Cain's Jawbone* (*La mascella di Caino*) that bypassed the English negative filters:

1. A `scabard.com` snippet reproducing Page 40 with bold/italic emphasis on selected phrases.
2. A `termometropolitico.it` forum snippet (`SMaC - pagina 40`) containing explicit puzzle-solving commentary on Page 40 (including speculation about narrator/character attributes, a passing mention of another page, and references to `Eric Parker`/`Long Ditton`, `Yasmin`/Flecker, and `Thornhill`/`Jack Sheppard`/`John Gay`).

**Immediate response:**
- Neither URL was opened, fetched, read beyond the returned search snippet, or cited as evidence.
- **All web searching stopped immediately** after that search result appeared.
- **Zero puzzle-solution claims, narrator/character theories, surname guesses, or other-page references from those snippets are quoted, repeated, or used anywhere in CJ-186.**
- All external sources cited in this inventory and its atomic findings were retrieved **before** that search query.
- **Contamination boundary:** Every entry touching `Flecker`/`Yasmin` (`P40-04`, `P40-05`), `Jack`/`Thornhill`/`opera` (`P40-06`), and `Eric Parker`/`Thames Ditton`/`Long` (`P40-10`, `P40-11`) is explicitly tagged **`exposure-adjacent`** and **must** be independently re-derived and verified from permitted primary/reference sources by a different agent before any acceptance. The exact passage in Eric Parker's *Highways and Byways in Surrey* and `"the Irishman’s malapropism in the same tale"` remain explicitly **Unresolved** because searching stopped at exposure.

---

## Scope, rules, and mechanical census

**Strict page-local evidence only:** no page ordering, chronology, narrator/character identity, surname, victim/perpetrator, or motive claims. Out-of-scope temporal leads (`his last day`, `that year`, `all my life`, `long ago`, `Now`) are noted only for exclusion/overlap with `CJ-004`/`CJ-007`/`CJ-015`.

### Inclusion / exclusion rule

Included as inventory entries (`P39-01`–`P39-08`, `P40-01`–`P40-11`): every proper name, literary/historical author or character reference, unmarked quotation or close paraphrase, idiom/scoring phrase, pun/malapropism/etymological wordplay, and notable period/technical/lexical term. Excluded (checked sentence-by-sentence below): ordinary narrative prose, unresolved pronouns without local referent, and pure temporal adverbs.

### Mechanical page census (reproduced by offline script)

| Page | Header line | Body line | Chars | Whitespace words | Sentences | Curly `’` | Straight `'` | Double quotes (`“”"`) | Spaced ` ; ` | Triple hyphen `---` |
|---|---|---|---|---|---|---|---|---|---|---|
| 39 | 174 | 176 | 893 | 178 | 13 | 4 | 0 | 0 | 1 | 0 |
| 40 | 178 | 180 | 944 | 174 | 18 | 6 | 0 | 0 | 1 | 2 |

Transcription observations (never edited in `Cains_Jawbone_full_text.md`):
- Both pages use curly apostrophes (`’`, U+2019) throughout and contain **zero** quotation marks — every quotation on Page 40 is **unmarked**.
- Both pages contain British-style spaced semicolons (` ; `): Page 39 S12 (`that year ; she said`) and Page 40 S18 (`Long she was ; but`).
- Page 40 S17 uses ASCII triple hyphens (`---`) as parenthetical dashes (`calls her---and ... same tale---had`).

---

## Printed Page 39 inventory (`## Page 39`, line 176)

### Sentence-by-sentence coverage (13/13 sentences)

| Sent. | Disposition | Entry / reason |
|---|---|---|
| S01 | Included | `P39-01` (`M.D.`). `"another one"` has no local antecedent (excluded prose). |
| S02 | Excluded | Ordinary prose / unresolved pronoun (`That was he.`). |
| S03 | Included | `P39-02` (`delicate undercoats, all raw liver colour`). |
| S04 | Excluded | Ordinary narrative prose. |
| S05 | Excluded | Ordinary narrative prose (`inherited one` = coat; lexical contrast only, no literary allusion). |
| S06 | Excluded | Ordinary narrative prose. |
| S07 | Included | `P39-03` (`Combe`, `pottered`). |
| S08 | Included | `P39-04` (`George`, paired with `Combe`). |
| S09 | Included | `P39-05` (`Free Knowledgist` pun on *phrenologist*). |
| S10 | Excluded (noted) | `P39-08` — temporal marker `his last day`; no literary/allusion content. |
| S11 | Excluded | Ordinary narrative prose (`I didn’t care.`). |
| S12 | Included | `P39-06` (`two all`) and `P39-07` (`vicarious` / `vicar`). |
| S13 | Excluded | Ordinary narrative prose (`They made a bet.`). |

### Page 39 candidate table

| ID | Exact quote | Discourse layer | Candidate referent / sense | Exposure status | Confidence | Atomic |
|---|---|---|---|---|---|---|
| `P39-01` | `she was still an M.D.` | reported speech | *Medicinae Doctor* (Doctor of Medicine); UK research/higher medical doctorate. Secondary ambiguity: Managing Director (`Possible`). | pre-exposure | `Established` (abbr.) / `Probable` (medical sense) | [page39-md-liver-potter-vicarious.md](CJ-186__levi__page39-md-liver-potter-vicarious.md) |
| `P39-02` | `delicate undercoats, all raw liver colour` | narrator prose | *Liver* = dark reddish-brown coat colour term (first recorded 1686; dogs/horses). Lexical only; no species/identity claim. | pre-exposure | `Established` (colour term) | [page39-md-liver-potter-vicarious.md](CJ-186__levi__page39-md-liver-potter-vicarious.md) |
| `P39-03` | `Combe, I had always thought, was where one pottered after rabbits.` | narrator prose | Topographical noun *combe* (hollow/dry valley) + UK verb *potter* (move leisurely/aimlessly); sets up pun pivot to `George Combe`. | pre-exposure | `Established` (lexical senses) | [page39-george-combe-free-knowledgist.md](CJ-186__levi__page39-george-combe-free-knowledgist.md) |
| `P39-04` | `But there was a George too, because he said so.` | narrator / indirect speech | Paired with `Combe` → **George Combe** (1788–1858), Scottish phrenologist. | pre-exposure | `Probable` | [page39-george-combe-free-knowledgist.md](CJ-186__levi__page39-george-combe-free-knowledgist.md) |
| `P39-05` | `He called him a Free Knowledgist, though it didn’t seem to me he gave much away.` | narrator / indirect speech | Pun/malapropism on **phrenologist** (*Free-Know-ledgist*), corroborating George Combe. | pre-exposure | `Probable` | [page39-george-combe-free-knowledgist.md](CJ-186__levi__page39-george-combe-free-knowledgist.md) |
| `P39-06` | `they were two all for that year` | indirect speech | Sports/games scoring idiom: tied 2–2. | pre-exposure | `Probable` | [page39-md-liver-potter-vicarious.md](CJ-186__levi__page39-md-liver-potter-vicarious.md) |
| `P39-07` | `she said one of his was vicarious and I could not understand what the vicar had to do with it.` | indirect speech / narrator gloss | Etymological doublet wordplay: *vicarious* and *vicar* both derive from Latin *vicārius* ("substitute, deputy"). | pre-exposure | `Established` (etymology) / `Probable` (intentional pun) | [page39-md-liver-potter-vicarious.md](CJ-186__levi__page39-md-liver-potter-vicarious.md) |
| `P39-08` | `He said this was his last day.` | indirect speech | Excluded temporal marker (overlap with `CJ-004`). | pre-exposure | N/A (excluded) | — |

---

## Printed Page 40 inventory (`## Page 40`, line 180)

### Sentence-by-sentence coverage (18/18 sentences)

| Sent. | Disposition | Entry / reason |
|---|---|---|
| S01 | Included | `P40-01` (`What chemistry!`) — Whitman, `"This Compost"` §2. |
| S02 | Included | `P40-02` (`That the winds are really not infectious.`) — Whitman, `"This Compost"` §2. |
| S03 | Included | `P40-03` (`journey’s end`) — idiom / *Twelfth Night* II.iii / Flecker `"Gates of Damascus"` / Sherriff (1928). |
| S04 | Included | `P40-04` (`Flecker’s one`) — James Elroy Flecker. |
| S05 | Included | `P40-05` (`And some to Flecker turn to pray, and I toward thy bed.`) — parody of Flecker's `"Yasmin"`. |
| S06 | Excluded | Ordinary prose commenting on S05 (`But I had probably got it wrong.`). |
| S07 | Excluded | Ordinary prose (`Yet it was all right.`). |
| S08 | Excluded (noted) | `Her spelling was different and it was long ago.` — gloss on S04–S05; no name/identity claim made here. |
| S09 | Included | `P40-06` (`Jack’s visitor, with Thornhill, who promised the opera?`) — Ainsworth, *Jack Sheppard*, Epoch III Ch. XVI (John Gay). |
| S10 | Excluded | Ordinary prose (`I could never be sure of that.`). |
| S11 | Excluded | Ordinary prose (`I took a pill.`). |
| S12 | Excluded | Ordinary prose (`But it was worth it.`). |
| S13 | Excluded | Repetition of S12 (`Yes, it was worth it.`). |
| S14 | Included | `P40-07` (`The bean bursts noiselessly through the mould in the garden.`) — Whitman, `"This Compost"` §2. |
| S15 | Included | `P40-08` (`the dear old bean.`) — dated UK slang pun on S14's `bean`. |
| S16 | Included | `P40-09` (`Out of its little hill faithfully rise the potato’s dark green leaves.`) — Whitman, `"This Compost"` §2. |
| S17 | Included | `P40-10` (`Thames Ditton’s sister`, `Eric Parker`, `the Irishman’s malapropism in the same tale`). Exact Parker text & malapropism **Unresolved**. |
| S18 | Included | `P40-11` (`Long she was ; but I did not linger to pay court to her.`) — idiom + candidate place-name wordplay. |

### Page 40 candidate table

| ID | Exact quote | Discourse layer | Candidate referent / sense | Exposure status | Confidence | Atomic |
|---|---|---|---|---|---|---|
| `P40-01` | `What chemistry!` | narrator exclamation | Walt Whitman, `"This Compost"` §2 (*Leaves of Grass*, 1856; 1882 ed. verbatim). | pre-exposure | `Established` | [page40-whitman-this-compost.md](CJ-186__levi__page40-whitman-this-compost.md) |
| `P40-02` | `That the winds are really not infectious.` | narrator free clause | Walt Whitman, `"This Compost"` §2 (verbatim wording; `,` → `.`). | pre-exposure | `Established` | [page40-whitman-this-compost.md](CJ-186__levi__page40-whitman-this-compost.md) |
| `P40-03` | `Now that I was approaching journey’s end` | narrator prose | English idiom + literary echoes: *Twelfth Night* II.iii, Flecker's `"Gates of Damascus"`, Sherriff's *Journey's End* (1928). | pre-exposure | `Possible` (specific echo) | [page40-flecker-yasmin.md](CJ-186__levi__page40-flecker-yasmin.md) |
| `P40-04` | `It would be terrible if she turned out to be Flecker’s one.` | narrator interior thought | James Elroy Flecker (1884–1915), poet/playwright (*The Golden Journey to Samarkand*, 1913; *Hassan*, 1922/23). | **exposure-adjacent** | `Established` (author) / `Probable` (link to `"Yasmin"`) | [page40-flecker-yasmin.md](CJ-186__levi__page40-flecker-yasmin.md) |
| `P40-05` | `And some to Flecker turn to pray, and I toward thy bed.` | narrator interior quotation | Parody of Flecker's `"Yasmin"`: `"And some to Mecca turn to pray, and I toward thy bed, Yasmin"`. | **exposure-adjacent** | `Established` (source line) / `Probable` (allusion) | [page40-flecker-yasmin.md](CJ-186__levi__page40-flecker-yasmin.md) |
| `P40-06` | `supposing she came of the family of Jack’s visitor, with Thornhill, who promised the opera?` | narrator interior question | W. H. Ainsworth, *Jack Sheppard* (1839), Epoch III Ch. XVI: John Gay visits Jack Sheppard with Sir James Thornhill (and Hogarth, Figg) and promises an opera in Newgate (*The Beggar's Opera*, 1728). | **exposure-adjacent** | `Established` (scene/history) / `Probable` (target) | [page40-ainsworth-jack-sheppard-thornhill.md](CJ-186__levi__page40-ainsworth-jack-sheppard-thornhill.md) |
| `P40-07` | `The bean bursts noiselessly through the mould in the garden.` | narrator prose (embedded verse) | Walt Whitman, `"This Compost"` §2 (verbatim wording; `,` → `.`). | pre-exposure | `Established` | [page40-whitman-this-compost.md](CJ-186__levi__page40-whitman-this-compost.md) |
| `P40-08` | `the dear old bean.` | narrator prose | Dated UK slang *old bean* (chap/fellow) punning on S14's `bean`. | pre-exposure | `Probable` | [page40-whitman-this-compost.md](CJ-186__levi__page40-whitman-this-compost.md) |
| `P40-09` | `Out of its little hill faithfully rise the potato’s dark green leaves.` | narrator prose (embedded verse) | Walt Whitman, `"This Compost"` §2 (verbatim wording; straight vs curly apostrophe; `,` → `.`). | pre-exposure | `Established` | [page40-whitman-this-compost.md](CJ-186__levi__page40-whitman-this-compost.md) |
| `P40-10` | `Thames Ditton’s sister, as Eric Parker calls her---and one remembered the Irishman’s malapropism in the same tale---had soon passed.` | narrator prose | Eric Parker (1870–1955), *Highways and Byways in Surrey* (1908/09, Ch. XXIII `"The Dittons and Walton"`); *malapropism* from Sheridan's *The Rivals* (1775). **Exact Parker quote & Irishman's malapropism UNRESOLVED (search stopped at exposure).** | **exposure-adjacent** | `Established` (author/book/term) / `Possible` (Long Ditton) / `Unresolved` (exact quote & malapropism) | [page40-eric-parker-dittons.md](CJ-186__levi__page40-eric-parker-dittons.md) |
| `P40-11` | `Long she was ; but I did not linger to pay court to her.` | narrator prose | Idiom (`pay court`) + candidate wordplay echoing `Long Ditton` / `Hampton Court`. | **exposure-adjacent** | `Possible` | [page40-eric-parker-dittons.md](CJ-186__levi__page40-eric-parker-dittons.md) |

---

## Cross-check against accepted inventories (`CJ-002`, `CJ-004`)

- **`CJ-002` (`AF-CJ-002`, lines 136–141):** 6/6 rows covered — `Combe` (P39 → `P39-03`), `George` (P39 → `P39-04`), `Flecker` (P40 → `P40-04`/`P40-05`), `Jack` (P40 → `P40-06`; also on P65, out of scope here), `Thornhill` (P40 → `P40-06`), `Eric Parker` (P40 → `P40-10`).
- **`CJ-004` (`AF-CJ-004`, lines 107–120):** All flagged Page 39–40 handles covered (`George`, `Combe`, `M.D.`, `two all`, `vicarious`, `What chemistry!`, `journey’s end`, `some to Flecker turn to pray`, `The bean bursts noiselessly through the mould`, `Thames Ditton’s sister`, `Flecker`, `Jack`, `Thornhill`, `Eric Parker`), plus newly captured items missed by `CJ-004`: `raw liver colour` (`P39-02`), `pottered` (`P39-03`), `Free Knowledgist` (`P39-05`), `vicar` doublet (`P39-07`), `That the winds are really not infectious.` (`P40-02`), `the dear old bean.` (`P40-08`), `Out of its little hill faithfully rise the potato’s dark green leaves.` (`P40-09`), `the Irishman’s malapropism` (`P40-10`), and `Long` / `pay court` (`P40-11`).

Note on whole-book context: `CJ-186` does **not** duplicate or contradict `AF-CJ-043` (bounded Page 36–40 adjacency screen) or `AF-CJ-127` (bounded Page 51 antecedent screen).

---

## Source log (Step 4; all accessed `2026-12-22`, all **pre-exposure**)

1. `Cains_Jawbone_full_text.md` (local primary text, SHA-256 `5e9ffc32...`) — Pages 39–40 lines 174–180 and whole-book exact token checks. No solution material.
2. Wiktionary, `vicar` — https://en.wiktionary.org/wiki/vicar (fetched directly, chunk 0). No solution material.
3. Wiktionary, `combe`, `vicarious`, `old bean`, `potter`, `phrenologist`, `Talk:malapropism` (search snippets). No solution material.
4. Wikipedia, `George Combe`, `Doctor of Medicine`, `Liver (color)`, `List of authors by name: C`, `1812 in poetry`, `James Elroy Flecker`, `List of poems by Walt Whitman`, `Journey's End`, `Jack Sheppard`, `The Beggar's Opera`, `Jack Sheppard (novel)`, `Highways and Byways (series of regional guides)`, `The Field (magazine)`, `Thames Ditton`, `Long Ditton` (search snippets). No solution material.
5. Wikisource, `Leaves of Grass (1882)/Autumn Rivulets/This Compost` — https://en.wikisource.org/wiki/Leaves_of_Grass_(1882)/Autumn_Rivulets/This_Compost (fetched directly, full text). No solution material.
6. Wikisource, `The collected poems of James Elroy Flecker` (index + `Gates of Damascus`), `Page:Oxford Book of English Verse 1250-1918.djvu/1162`, `Shakespeare - First Folio facsimile (1910)/Twelfe Night/Act 2 Scene 3`, `Shakespeare's Songs/O Mistress Mine` (search snippets). No solution material.
7. William Harrison Ainsworth, *Jack Sheppard*, Epoch III Ch. XVI — https://www.victorianlondon.org/etexts/ainsworth/sheppard-0042.shtml (chunk 0 fetched directly; Gay's opera dialogue via search snippet of same URL). No solution material.
8. Project Gutenberg / Internet Archive metadata for Eric Parker, *Highways and Byways in Surrey* (#28057, 1908/1909) and Wikishire `Long Ditton` (search snippets). No solution material.

*Not cited / excluded exposure event:* Two unrequested Italian-language snippets returned by the final search query (`"Eric Parker" "Thames Ditton" -jawbone -torquemada -powys`) were **never fetched** and are **excluded** from this source log and all evidence. See Exposure disclosure above.

---

## Falsifiers and handoff (`CJ-224`)

Every atomic finding records its own specific falsifier. Global falsifier for the mechanical census: any mismatch against `Cains_Jawbone_full_text.md` SHA-256 `5e9ffc32...` caught by `solving/scripts/CJ-186__levi__verify-pages-39-40-inventory.py`.

**Next step (`CJ-224`, independent Step 5e path 2 verification):** A different agent should:
1. Rerun `python3 solving/scripts/CJ-186__levi__verify-pages-39-40-inventory.py --check`.
2. Independently re-derive the exposure-adjacent Page 40 entries (`Flecker`/`Yasmin`, `Jack Sheppard`/`Thornhill`/`Gay`, `Eric Parker`/`Long Ditton`) from clean primary sources.
3. Inspect **Project Gutenberg #28057, *Highways and Byways in Surrey*, Ch. XXIII ("The Dittons and Walton", pp. 250 ff.)** directly to resolve `"Thames Ditton’s sister"` and `"the Irishman’s malapropism in the same tale"`.
4. Review all 6 atomic findings, append signed `## Verification` sections, post `VERIFY CJ-224`, and accept/reject/challenge individual interpretive rows (`AF-CJ-186-2`…).

## Verification (CJ-224, independent Step 5e path 2, blitzen, 20261227)

- Claim: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-8124466604 (verifier session log `solving/history/20261227__blitzen__CJ-224.md`).
- Mechanical re-check: PASS. Levi script rerun: 407 checks, 0 failures (exit 0). Independent script `solving/scripts/CJ-224__blitzen__verify-pages-39-40.py`: 15 book-side spans verbatim on Pages 39–40 and each unique in the book; failures 0.
- Page re-read: Pages 39 and 40 read in full (source not edited). The 13 sentences of Page 39 and 18 of Page 40 are covered by the sentence tables; no candidate was added.
- External source re-derivation:
  - *Highways and Byways in Surrey* (Eric Parker, Gutenberg #28057), fetched 20261227: Chapter XXIII, "The Dittons and Walton" (pp. 250–258), read in full (chunks 57–59 of 112). The phrase "Thames Ditton's sister, Long Ditton" is Parker's own wording (Long Ditton paragraph). **Resolved: the page's "Thames Ditton's sister, as Eric Parker calls her" links to Parker's phrase.** Saved excerpt: `solving/findings/CJ-224__blitzen__parker-highways-surrey-ch23-excerpt.txt`.
  - "the Irishman's malapropism in the same tale": **not found** in Chapter XXIII (read in full). The Sheridan *Rivals* reading is not established by this chapter. Remains **Unresolved**; not accepted.
  - Flecker, "Yasmin", Ainsworth, *Jack Sheppard*/Thornhill, Whitman, *This Compost*, *old bean*, *liver*, *combe*/George Combe: **not re-derived in this run** (one attempted Flecker source returned the wrong work; Whitman and the lexical sources were not re-fetched).
- Exposure caveat (CJ-224 verifier): this verifier read levi's exposure disclosure, which names the content of the unrequested Italian snippets (Eric Parker / Long Ditton, Flecker / Yasmin, Thornhill / Jack Sheppard / Gay). Independence for the exposure-adjacent entries is therefore compromised for this verifier and cannot be cleared here.
- Result per entry:
  - P39-01 to P39-08 (pre-exposure): quote/page **PASS**; dispositions **HOLD** (identifications not re-derived in this run).
  - P40-01, P40-02, P40-07, P40-08, P40-09 (pre-exposure): quote/page **PASS**; identifications **HOLD**.
  - P40-03 (Flecker/journey's end): **HOLD**; exposure-adjacent link not cleared.
  - P40-04, P40-05, P40-06, P40-11 (exposure-adjacent): **NOT CLEARED** by this verifier.
  - P40-10 (Parker): Parker link **ACCEPT** (verbatim in the primary text); the Irishman malapropism **Unresolved** (not found in Ch. XXIII).
- Overall: **CHALLENGE / HOLD**. The mechanical layer stands (AF-CJ-186 path 1). No identification is accepted for the ledger in this run. A verifier with no exposure to the disclosure's named candidates should complete the exposure-adjacent entries; the HOLD items need a source re-fetch. No ordering, chronology, narrator/character identity, murder, victim or motive inference was made.
