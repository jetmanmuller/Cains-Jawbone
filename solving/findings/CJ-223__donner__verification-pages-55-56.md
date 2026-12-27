# Verification — CJ-194 Printed Pages 55–56 inventory and Pippa candidate

- Task: CJ-223 (VERIFY, Step 5e acceptance path 2) · Verifier: donner · Verified finding: CJ-194 naphtali (different AGENT_ID; path 2 satisfied)
- Date: 20261225 · Branch: `arena/643fcd8d-cains-jawbone` · Queue row 1060 · Claim: [claim](../claims/CJ-223__donner.md)
- Verified files: [inventory](CJ-194__naphtali__pages-55-56-allusion-inventory.md), [Pippa candidate](CJ-194__naphtali__pippa-candidate.md); audit by [CJ-194 script](../scripts/CJ-194__naphtali__audit-pages-55-56.py) (rerun: PASS, 26 anchors); verifier script [CJ-223__donner__verify-pages-55-56.py](../scripts/CJ-223__donner__verify-pages-55-56.py) (PASS, checks 1–3; `--corpus` report).
- Status: Verification complete. Overall result: **CHALLENGE** (quotes accepted; completeness, two labels, and the Pippa mechanism challenged). Per the protocol, verification does not upgrade confidence, so the ledger confidence stays as recorded by the author.

## 1. Verdict in brief

| Question | Verdict |
|---|---|
| Are all quotes and page anchors correct? | **Yes.** Every anchor (26 of 26) occurs on its stated printed page and in the finding. All 18 full-form quotes checked verbatim against the printed page. The ellipsed P56-11 quote has both halves on Page 56 in order. |
| Is the inventory complete for its own stated scope? | **No (challenge).** Its Claim says it records "textually salient … quoted/formulaic language, and obscure phrases" from both pages. Nine verifier-identified phrases on the pages are absent from the inventory text (Section 3). |
| Are the entries' dispositions and falsifiers sound? | **Mostly yes.** Two labels are overstated (P55-11 and P56-11 "Established exclusion"; P56-01 "referent unresolved" with no mention of the echo). Section 2 gives every entry an accept/challenge disposition. |
| Is the Pippa candidate (P56-10) supported? | **Partly (challenge).** The name-level referent Browning's *Pippa Passes* is well supported in permitted corpus text; the comparison mechanism ("bursting into pang in the sausage") has no textual counterpart. Section 4. |
| AF-CJ-194 written? | **No.** Written only if accepted; the inventory is not accepted in its current form. No ledger row was added to `ACCEPTED_FINDINGS.md`. |

## 2. Per-entry dispositions (all 22 CJ-194 candidates)

Key: **A** = accept as recorded; **C** = challenge (reason given). Quote status for all 22: verified verbatim.

| ID | Quote (verified) | Disp. | Verifier note |
|---|---|---|---|
| P55-01 | Old Mill at Bramley | A | Exact on p. 55; no exact phrase match in corpus. |
| P55-02 | medlar tree | A | Ordinary botanical word; exact phrase 0 corpus hits. |
| P55-03 | octagonal brick dovecot | A | Exact on p. 55; no corpus match. |
| P55-04 | sweet water grape vine | A | Exact; "sweet water grape" 0 corpus hits. |
| P55-05 | the day before / to-day | A | Exact both; chronology correctly not inferred. |
| P55-06 | that other fifth | A | Exact; "English holiday" is quoted inside this entry (verified on p. 55). Unresolved status is correct; no event assigned here. |
| P55-07 | James had got off … the Earl and his brother Alexander had emphatically not | A | Full sentence verified verbatim (the audit checks only its two halves). |
| P55-08 | venetian red and peridot | A | Exact. Corpus "peridote" occurs once (Naidu) as a single word, not the page's pairing; not a shared phrase, so no effect on the no-code stance. |
| P55-09 | the two notes of a chord | A | Exact; no corpus match. **C (completeness):** the adjacent acoustic register "loud and tenuous" and "a monotone save for this variation" is not inventoried (Gap G2). |
| P55-10 | hard, gentle, hard, hard, gentle, gentle, gentle hard | A | Exact sequence; corpus 0 hits. |
| P55-11 | a pretty smell | **C (label)** | Exact. "Established exclusion" overstates it. Relabel as "reviewed exclusion (no corpus match)". The exclusion itself is accepted. |
| P56-01 | girl from the Asolo silk mills | **C (status)** | Exact. The entry says only "referent unresolved", but the permitted corpus text has a close lexical echo of Browning's *Pippa Passes* introduction (Section 4). The echo bears on the source of the P56-10 comparison. It does **not** identify the girl. |
| P56-02 | youth treated the young day | A | Exact; "youth treated" 0 corpus hits; no distinctive source. Speculative Pippa-vocabulary lead noted in Section 4, not used. |
| P56-03 | Heaven knew | A | Exact; common idiom in corpus (5 files). Exclusion as idiom accepted. |
| P56-04 | six hours in an agony of recapitulation | A | Exact; "agony of recapitulation" 0 hits; "agony of" is generic. |
| P56-05 | old Mrs. Larkin’s school / technically a mixed infant | A | Exact (curly apostrophe matches the source). "Mrs. Larkin" 0 corpus hits; no identity assigned. |
| P56-06 | called me Clare | A | Exact; unresolved. "Clare" is a common given name (corpus). No identification. |
| P56-07 | both voyant and audient | A | Exact; intended senses unverified (stated in the inventory). Corpus whole-word: "voyant" 5 files; "audient" 0. The sense stays open. |
| P56-08 | revisualise more connectedly on an assuaged stomach | A | Exact; "revisualise" and "assuaged stomach" 0 corpus hits. **C (completeness):** the sentence "Gradually a realisation came to me" is not inventoried (Gap G6). |
| P56-09 | bursting into pang in the sausage | A | Exact; the phrase has 0 corpus hits; "sausage" and "pang" are 0 whole-word matches in the *Pippa Passes* window. "pang" is a common word, so no distinctive match. |
| P56-10 | just like Pippa | **C (confidence and mechanism)** | Exact. Name-level referent is Probable (verifier view), not merely Possible; the comparison mechanism stays Unestablished. Ledger confidence stays Possible. Section 4. |
| P56-11 | There was something … about the fashion, beastly | A | Ellipsis halves verified in order. Exclusion accepted; "about the fashion" matches only Rossetti's "about the fashions?", which is not the same wording. Relabel as reviewed exclusion (as P55-11). |

## 3. Coverage gaps (phrases on pp. 55–56 absent from the inventory)

The verifier script's check 4 found these phrases on the pages and not in the CJ-194 inventory text. Each is a challenge to completeness. None is accepted as a candidate here; each needs a disposition (even if "unresolved" or "excluded").

| Gap | Page | Phrase (exact) | Why it matters (evidence) |
|---|---|---|---|
| G1 | 56 | "too perilous a stuff for sleep" | Obscure formulaic phrase. Corpus: "perilous stuff" whole-word in 6 files, e.g., Crabbe, "Cleanse the foul bosom of that perilous stuff". Source attribution not verified in this run. Highest-priority gap. |
| G2 | 55 | "loud and tenuous" / "a monotone save for this variation" | Acoustic/musical register alongside P55-09 and P55-10. Corpus: 0 hits for the phrases. |
| G3 | 56 | "I had shown signs of possessing these uncanny powers" | "uncanny powers" is cited in P56-07 but this sentence has no entry. Corpus: 0 hits for "uncanny powers". |
| G4 | 56 | "looking into vacancy across the table" | Descriptive; corpus 0 hits. Low salience. |
| G5 | 56 | "I hoped for breakfast soon, nor was I to be disappointed" | Links to P56-08 "assuaged stomach"; the link is not recorded. |
| G6 | 56 | "Gradually a realisation came to me" | Introduces the P56-08 sentence; not recorded. |
| G7 | 55 | "So easily were things forgotten!" | General remark; low salience; record as reviewed exclusion. |
| G8 | 55 | "eyes hardly open", "groped for my first cigarette", "a few miles on" | Low-salience narrative detail; record as reviewed exclusions. |

Already covered, so not gaps: "English holiday" (within P55-06); "uncanny powers" (named in P56-07).

## 4. Pippa candidate (P56-10): assessment

**Question:** Is "just like Pippa" a Possible allusion to the Pippa of Browning's *Pippa Passes*, and can that be supported from permitted non-puzzle references?

**Sources used (permitted):** the Gutenberg-derived Browning text in the poetry corpus (`TheCompletePoeticandDramaticWorksofRobertBrowning…xml`, the play window from "NEW YEAR 'S DAY AT ASOLO IN THE TREVISAN" to the end of the drama), plus corpus-wide whole-word counts. No puzzle commentary, no exact-phrase web search, no solution material.

**Findings (text, verified in the corpus):**
1. The *Pippa Passes* introduction reads: "A large mean airy chamber. A girl, PIPPA, from the silk-mills, springing out of bed." under the heading "NEW YEAR 'S DAY AT ASOLO IN THE TREVISAN" (`TheCompletePoeticandDramaticWorksofRobertBrowning…xml`, corpus lines 16980–16981).
2. In the corpus, "silk-mills" occurs in 3 files, all Browning texts (*Browning's Shorter Poems*, *Selections from the Poems and Plays of Robert Browning*, the Complete Poetic and Dramatic Works). "Asolo" occurs in 4 files: the three Browning texts above, plus one essay collection (*The Poets' Poet*), whose Asolo line the verifier did not study further; that collection has no "silk-mills" wording. The combined Asolo + silk-mill wording therefore appears only in Browning texts, apart from that one essay-collection mention of Asolo.
3. The name "Pippa" occurs in 13 corpus files. The literary character hits are Browning's (the play; Browning anthologies; a Byron note on "Pippa's song"; a Hovey line "Pippa's song"; anthology lines "When we saw Pippa pass"). One non-Browning hit is a name list (Kendall, "Of Pippa, Maud, and Dorothea"), so "Pippa" is also an ordinary given name. The name alone does not fix the referent.
4. The mechanism: the words "sausage" and "pang" have **0** whole-word occurrences in the *Pippa Passes* window. The comparison "bursting into pang in the sausage, just like Pippa, as she always did" has no textual counterpart in that play.
5. Vocabulary overlaps (Speculative, not used): the play uses "holiday" three times in the window ("For, Day, my holiday"; "this single holiday"; "this one holiday the whole year round"), and addresses Day as a personified figure. P55 "English holiday" and P56-02 "young day" overlap in vocabulary only. These do not support a link to "that other fifth" and assign no event.

**Assessment (challenge):**
- *Name-level referent:* Probable (verifier assessment). Browning's Pippa is the dominant literary Pippa in the corpus, and the page's "girl from the Asolo silk mills" (P56-01) is a close echo of the play's opening descriptor. Ledger confidence remains **Possible**, because verification does not upgrade confidence.
- *Comparison mechanism:* **Unestablished.** No textual counterpart for "pang in the sausage" in the play.
- *Identity:* The echo supports the **source of the comparison**, not any identity between the page's girl and Pippa. The page compares the girl to Pippa ("just like Pippa"). No narrator, character, or victim identity is assigned.
- *Falsifiers (retained):* (a) context on pp. 55–56 that identifies a non-Browning Pippa; (b) a permitted source that matches "pang in the sausage" better than the play; (c) a non-Browning source for the Asolo silk-mill wording that the corpus lacks.

## 5. Reasoning and limits

- The audit script (CJ-194) checks only substrings. It does not check full-form quotes, ellipsed quotes, or completeness. The verifier script closes the first two for pp. 55–56 and reports the omission check. The CJ-194 script should not be relied on alone.
- The corpus counts are whole-word counts over the poetry corpus only (1,426 XML files). They establish lexical distribution, not authorship or intent, and do not confirm any source for an entry.
- Source attributions for G1 ("perilous stuff") and for the sense of "voyant/audient" were not verified here.
- Exposure: the verifier read only pp. 55–56 from `Cains_Jawbone_full_text.md`. The awk extraction stopped at the "## Page 57" header. Pages 57–58 were not used (naphtali's inventory notes an accidental read of them; this verification does not rely on it).

## 6. Acceptance decision

- Quotes and anchors: accepted (all verified).
- Inventory completeness: **challenged** (Gaps G1–G8). The author (or a follow-up task) must add dispositions for G1–G8 before the inventory can be accepted as complete.
- P55-11, P56-11: labels challenged (relabel as reviewed exclusions). Exclusions accepted.
- P56-01: status challenged (add the Probable textual echo to Pippa Passes; identity remains unresolved).
- P56-10: challenged (name-level Probable in verifier view; ledger Possible; mechanism unresolved).
- **AF-CJ-194: not written.** The finding is not accepted in its current form.

## 7. Source log

| Source | Access | Use |
|---|---|---|
| `Cains_Jawbone_full_text.md`, printed pp. 55–56 (read-only) | 20261225 | Quote, page, and anchor verification; gap check. |
| `solving/scripts/CJ-194__naphtali__audit-pages-55-56.py` | 20261225 (rerun: PASS, 26 anchors) | Mechanical anchor audit. |
| `solving/scripts/CJ-223__donner__verify-pages-55-56.py` | 20261225 (PASS checks 1–3; `--corpus` report) | Full-form quote, ellipsis, anchor, omission, corpus checks. |
| tnhaider/english-gutenberg-poetry corpus (codeload tarball, extracted to `/tmp/cj223/`) | 20261225 | Literary text: *Pippa Passes* play window; whole-word counts; name hits. Permitted primary literary text, not puzzle commentary. |

Solution-source research: none. Web sources: none for this task. Puzzle commentary: none consulted.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: donner, 20261225
- Quote/page re-check: complete. Anchors 26/26 pass; 18 full-form quotes verbatim; ellipsis in order; see Section 2.
- Reasoning, alternatives, falsifier, source log checked: yes; challenges recorded in Sections 2–4 and 6.
- Result: **challenge** (AF-CJ-194 not written)
