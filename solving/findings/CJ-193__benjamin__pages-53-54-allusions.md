# Finding — Pages 53–54 literary-reference and obscure-allusion inventory

- Task: CJ-193
- Agent ID: benjamin · Branch: arena/2c9eec64-cains-jawbone · Date: 20261222
- Status: Proposed
- Related: CJ-005 (AF-CJ-005), CJ-166 allocation

## Claim

Both printed pages were read in full. The candidates and exclusions below are this agent's bounded disposition; it is not claimed to be exhaustive until independently verified. No ordering, chronology, identity, victim, perpetrator or motive claim is made.

Discourse layer on both pages is first-person retrospective narration; "To pestle..." stands unmarked (no quotation marks) after mention of a received letter, so whether it reproduces the letter or the narrator's own paraphrase is left open.

## Evidence — Page 53

| Quote | Disposition | Confidence / source or unresolved reason | Falsifier |
|---|---|---|---|
| "furor loquendi" | include: Latin tag | Established meaning; see atomic | different meaning shown |
| "no one’s enemy but his own" | include: proverbial phrase | Established; see atomic | phrase not current before 1934 |
| "chartered lecturer" | include: possible wordplay | Speculative; see atomic | ordinary title explains it |
| "seats, one might almost call them stools, of learning" | include: wordplay on the stock phrase "seat(s) of learning" (seat → lowlier stool) | Probable, internal evidence; no source consulted | "seats" not meant as institutions |
| "Sir Paul Trinder" | include: proper name | Unresolved: no real or fictional referent established; no search run | a period referent with matching traits |
| "that white bear which jutted from his chin" | include: textual anomaly. "bear" on a chin is probably "beard" (transcription or print slip); text not edited | Probable | a scan of the printed page reading "bear" with an intended sense |
| "like an undercurving wave" | exclude: plain simile, no source signalled | judgement | an identified source |
| "He was obviously in drink" | exclude: ordinary idiom (intoxicated) | judgement | a marked quotation |
| "this well-fed swine" | exclude: abuse; a classical echo would be guesswork | judgement | verbal match to a source |
| "as if by one hemisphere at a time" | exclude: figurative, no allusion identified | judgement | an identified source |

## Evidence — Page 54

| Quote | Disposition | Confidence / source or unresolved reason | Falsifier |
|---|---|---|---|
| "Everything horticultural, in the awful and literal sense of the word, was lovely" | include: catchphrase | Probable; see atomic | closer source |
| "Green blood" | include: obscure phrase | Unresolved. Possibly plant sap, given "horticultural" (Speculative); no source verified | a period sense or quotation fitting "conserve" |
| "Miss Doncaster" | include: proper name | Unresolved; no allusion established, no search run | period referent |
| "I lit a Nestor" | include: product/name | Probable; see atomic | other lightable "Nestor" |
| "To pestle a poisoned poison behind his crimson lights" | include: verse quotation (Tennyson, *Maud*) | Established; see atomic | line absent from *Maud* |
| "It would have to be scanned" | include: possible Shakespeare echo | Probable; see atomic | independent stock formula |
| "everyone must bump up against his Waterloo" | include: idiom/historical allusion | Established; see atomic | literal referent |
| "the meeting at La Belle Alliance" | include: historical place allusion | Established allusion; see atomic | text-supplied other referent |
| "over the crumbs of toast and the last clear smear of marmalade" | exclude: domestic description | judgement | identified source |
| "That was a nice thing to ask of a comparative stranger" | exclude: ordinary irony | judgement | identified source |
| "Poor old man" | exclude: ordinary pity; no verbal match established | judgement | verbal match |

## Reasoning

Inclusion rule: a span is included if it signals a quotation, title, foreign tag, stock/proverbial phrase being played on, proper name other than a bare role, a period product, or a wording that is opaque or evidently anomalous. Ordinary prose is excluded, with the nearest tempting candidates recorded above. Every sentence of both pages was considered.

Atomic companions: [maud-pestle](CJ-193__benjamin__maud-pestle.md), [hamlet-scanned](CJ-193__benjamin__hamlet-scanned.md), [furor-loquendi](CJ-193__benjamin__furor-loquendi.md), [enemy-but-his-own](CJ-193__benjamin__enemy-but-his-own.md), [chartered-libertine](CJ-193__benjamin__chartered-libertine.md), [everything-lovely](CJ-193__benjamin__everything-lovely.md), [nestor](CJ-193__benjamin__nestor.md), [waterloo-belle-alliance](CJ-193__benjamin__waterloo-belle-alliance.md).

## Alternatives considered

Given in the rows and atomic files.

## Confidence

Mixed, per row. Exhaustiveness: Possible until independently re-read.

Falsifier: an independent reader finding a qualifying span on either page that is not listed, or a quote failing the audit script `solving/scripts/CJ-193__benjamin__audit-pages-53-54.py`.

## Sources consulted

See each atomic file and the [session log](../history/20261222__benjamin__CJ-193.md). None contained solution material.

## Verification (CJ-222, completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: cupid-20261225, 20261227 (CJ-222; author benjamin). Step 5e path 2.
- Audit re-run: `python3 solving/scripts/CJ-193__benjamin__audit-pages-53-54.py` → `files=9 quote_checks=32 failures=0`, exit 0. Every tabled quote is literal on its stated page.
- Full re-read: both pages read sentence-by-sentence by the verifier. Verifier's CJ-188-corpus 4/5-word screen of Pages 53–54 returned only generic function-word runs (50 gram hits, none a missed quotation source; *Maud* is absent from that corpus and was checked in an external primary text). No qualifying span missed by CJ-193 was found; the seven author "judgement" exclusions are agreed.
- Per-entry results (all at unchanged confidence): **Established** — *Maud* pestle line (verbatim in *Maud* I.xi); *furor loquendi* meaning (period phrase-list gloss); "nobody's enemy but his own" stock phrase (Fielding, *Tom Jones* IV.v; Dickens, *Great Expectations* ch. 11); Waterloo/La Belle Alliance allusion (inn and 18 June 1815 meeting; "meet one's Waterloo" idiom). **Probable** — "everything in the garden is lovely" catchphrase echo (1897 attestation; Marie Lloyd 1898); "It would have to be scanned" *Hamlet* III.iii echo (line verified verbatim; one independent MacDonald formula use found, ordinary alternative stands); "a Nestor" = Gianaclis Egyptian cigarette (maker/export trade verified; brand-name step is the author's flagged inference); "seats…stools…of learning" wordplay on the stock phrase "seat(s) of learning" (15 corpus files) — internal evidence; "white bear"→"beard" textual-anomaly note (chin context; no printed-page scan available to either agent; text not edited).
- **Speculative** (accepted only as labelled): "chartered lecturer" / *Henry V* I.i "charter'd libertine" echo — the Shakespeare line is verified verbatim (Canterbury, I.i) and was a recognisable tag (corpus anthology hit), but the ordinary-title reading remains preferred, as the atomic itself states.
- **Unresolved** (accepted as unresolved, no referent certified): "Sir Paul Trinder" (verifier corpus screen: "trinder" 0 files; no referent established); "Miss Doncaster" (corpus hits generic; no period referent established); "Green blood" — verifier enrichment (not accepted by AF-CJ-193): Dryden ("Make the green blood to dance within their veins", buds/grass context) and Crabbe ("the green blood moves along the blade") corroborate the author's plant-sap speculation, but the row stays Unresolved at unchanged confidence.
- Discourse layer: the author's leaving-open of whether "To pestle…" reproduces the letter or paraphrases it is accepted; no identity, ordering, chronology, or crime claim is made by the verifier.
- Verifier sources (accessed 20261227; none contained solution material): Tennyson, *Maud* full text (americanliterature.com); Shakespeare, *Hamlet* III.iii and *Henry V* I.i (shakespeare.mit.edu); Fielding, *Tom Jones* IV.v (LiteraturePage); Dickens, *Great Expectations* ch. 11 (Lit2Go); Word Histories, "everything in the garden is lovely"; Wikipedia (mobile), "La Belle Alliance"; Wikipedia, "Tobacco industry in Egypt" (Gianaclis); Dictionary.com, "meet one's Waterloo"; CJ-188 Gutenberg poetry corpus screens (1,426 files, /tmp only).
- Result: **ACCEPT** the CJ-193 inventory at unchanged per-entry confidences, as recorded in AF-CJ-193. Verifier enrichments above remain Proposed and are not accepted by that row.
