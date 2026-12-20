# Finding — Independent audit of CJ-134 narrator self-attribute index

- Task: CJ-136 — VERIFY CJ-134 narrator self-attribute index
- Agent ID: frodo · Branch: `arena/30622b43-cains-jawbone` · Date: 20261220
- Status: Proposed verification finding; result is **challenge** (no AF-CJ-134 acceptance)
- Related: CJ-134 finding `solving/findings/CJ-134__jupiter__narrator-attribute-index.md`, data `solving/findings/CJ-134__jupiter__narrator-index-data.json`, author checker `solving/scripts/CJ-134__jupiter__narrator-index.py`, independent audit `solving/scripts/CJ-136__frodo__audit-cj134.py`.

## Claim

The mechanical core of CJ-134 reproduces, but the index is not ready for bounded acceptance as a complete, accurately classified narrator self-attribute index. Two scope/category defects are directly evidenced: (1) several `QUOTE-I` rows do not identify first-person wording belonging to another speaker or quotation, and (2) an apparent embedded-verse first-person cue on Page 60 is absent from the page index. A further clear third-party inclusion appears under `BODY` on Page 44. These are counterexamples to the finding's claimed complete 100-page index and its stated category definitions; I therefore challenge CJ-134 and do not add an AF-CJ-134 ledger row.

## Audit method and reproducibility

1. Re-ran `python3 solving/scripts/CJ-134__jupiter__narrator-index.py --check`: **2557 assertions, 0 failures; 516 entries over 100 pages**.
2. Independently parsed `Cains_Jawbone_full_text.md` by its printed `## Page N` headings and the JSON data without importing the author checker. The committed audit `solving/scripts/CJ-136__frodo__audit-cj134.py` independently checks all 100 headings and data sections, every entry's literal page membership, category/layer/strength vocabulary, source fingerprint, and entry count: **2884 assertions, 0 failures; 516 entries over 100 pages**. Source SHA-256 matches the data metadata: `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`.
3. Read all 100 printed page bodies against the index entries and page-level tense/frame claims, with attention to exclusions, `QUOTE-I` tags, layer assignment, strength/category labels, and the finding's open questions and source disclosure. Literal quote validity is established mechanically; semantic completeness is a manual-review judgment and is not asserted by the checker.

## Evidence and reasoning

### 1. `QUOTE-I` classification includes narrator introductions and non-first-person excerpts

The author data defines `QUOTE-I` as “first-person wording that belongs to an embedded quotation or another speaker, not to the narrator.” Yet the following rows categorize narrator-authored quotation introductions as `QUOTE-I`:

- `Cains_Jawbone_full_text.md, Page 41`: “Then I remembered Henry’s favourite quotation :” is the narrator's first-person act of introducing a quotation. The page then begins the verse; this quoted span itself is not the poem's first-person wording.
- `Cains_Jawbone_full_text.md, Page 49`: “I echoed the words of the poet :” is likewise the narrator's own first-person introduction, not wording by the poet. The `QUOTE-I` row gives this exact introductory clause as its quote.
- `Cains_Jawbone_full_text.md, Page 86`: “I found myself thinking with a strange weakness of the poet’s lines :” is the narrator's first-person introduction, not the poem's voice.

There are also `QUOTE-I` rows whose cited words contain no first-person expression in the cited passage:

- `Cains_Jawbone_full_text.md, Page 36`: “Your good uncle, whom you count the father of your fortune, longed for this alliance.” addresses a second-person “you”; it does not state first-person wording. It is itself tentatively tagged as quotation, but its `QUOTE-I` category is inconsistent with the category definition.
- `Cains_Jawbone_full_text.md, Page 65`: “All women become like their mothers. That is their tragedy. No man does. That’s his.” is third-person wording, not first-person wording.
- `Cains_Jawbone_full_text.md, Page 87`: “Of the old bold mate of Henry Morgan.” is a verse tail with no first-person wording in the cited words.

The independent audit reports some additional rows without English `I/me/my/mine/myself` forms (including French or contracted cases); those are diagnostic flags only. Page 73 includes French `mon âme`, Page 93 includes “I’m”, and Page 97 includes `ma/j’ai`, so absence of an English surface form alone is not treated as error. The explicit Page 36/41/49/65/86/87 examples above are distinguishable by their cited text and immediate page context.

### 2. Page 60 apparent first-person verse is unindexed

`Cains_Jawbone_full_text.md, Page 60` ends: “No more by thee my steps shall be for ever and for ever.” This is a first-person possessive (“my”) in a conspicuously verse-like closing line. The Page 60 section of the index records five entries but no entry for this line and no `QUOTE-I` entry. This is at least a **Possible** missed embedded/allusive first-person cue under the index's own aim of recording first-person wording in quotations. It does not matter which external poem, if any, the wording echoes; no source identification is claimed here.

A falsifier would be a well-supported page-local reading that the line is ordinary narrator prose rather than quoted/allusive verse, or a written task boundary excluding allusive verse from the index. The present finding's methodology records first-person wording within embedded/unmarked literary quotation (for example Pages 2, 13, 40, and 92), so absent such a boundary this is a real coverage question.

### 3. Page 44 BODY row concerns Hodge, not the narrator

The Page 44 `BODY` entry cites: “Hodge, in the luxury of his first St. Bruno, kept on exacerbating the corner of my eye by fingering his sebaceous arrangement.” The bodily feature/action (“his sebaceous arrangement”) belongs to Hodge; the narrator's “corner of my eye” is only the location of the distraction. Under the declared category `BODY` (“age, health, physical feature or bodily state of the speaker”), this is a third-party inclusion, not an attribute of the first-person speaker. The category should be removed or recast as a contextual/page-note observation, not counted as a narrator attribute.

## Alternatives considered

- **Accept with unchanged labels because all quotes are literal:** rejected. The 516 exact-span checks establish literal membership, not category correctness or semantic completeness; the cited page contexts demonstrate internal mismatch with the `QUOTE-I` / `BODY` definitions.
- **Treat the rows as harmless contextual handles:** possible for some page-level context, but this does not repair the mismatch between each entry's category and its defined meaning. The author may preserve context in another category/note if useful.
- **Accept the bounded index and leave correction as an open question:** rejected for this verification run because the falsifying examples are directly visible and one probable omitted cue exists on a page that already includes quotation evidence. A repaired successor artifact is needed before acceptance.

## Confidence and falsifiers

- **Established** — all 516 displayed quotes occur literally on their stated pages; both checker implementations reproduce 100 page sections and the declared entry count; source fingerprint matches. Reproduction: run both scripts listed above.
- **Established** — Page 41/49/86 cited phrases are narrator-authored introductions by their explicit first-person verbs (“I remembered”, “I echoed”, “I found myself thinking”); Page 36 is second-person-only in the cited phrase; Page 65's quoted sentences are third-person; Page 44's “his sebaceous arrangement” is Hodge's, not the narrator's.
- **Possible** — Page 60's “No more by thee my steps shall be for ever and for ever” is a missed first-person quotation/allusion cue; the line's exact literary status is not independently identified and is not necessary to the challenge.
- **Challenge** — the result is not accepted as a complete/accurately classified index until category contamination is repaired and the Page 60 cue is adjudicated. A revision that corrects or removes the cited misclassifications, explicitly resolves Page 60, and passes a fresh different-agent review could falsify this challenge.

## Sources consulted

- `Cains_Jawbone_full_text.md` only, printed Pages 36, 41, 44, 49, 60, 65, 86, 87 and all other pages during audit. No external sources consulted. No solution material or memorized published solution used.
- The `CJ-134` finding, data, and checker are repository artifacts under review, not external sources. Their disclosed general-knowledge identifications were not used to infer sequence or character identities.
- Affirmation: no consulted source contained solution material.

## Next step

Queue a narrowly scoped repair of CJ-134 to correct the `QUOTE-I`/third-party category entries, add or adjudicate the Page 60 first-person verse cue, and rerun independent page coverage review. Do not accept CJ-134 or make any narrator grouping, page-order, identity, murder, or motive claim in the repair.
