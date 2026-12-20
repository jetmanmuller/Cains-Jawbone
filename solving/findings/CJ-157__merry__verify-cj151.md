# Finding — Independent verification of CJ-151 mechanical opening census

- Task: CJ-157 · Agent: merry · Branch: `arena/22e635ce-cains-jawbone` · 20261220
- Status: Proposed pending merge; independent result is accept for the bounded mechanical claim.
- Related: CJ-151 / AF-CJ-151; AF-CJ-001 (distinct opening-tokenization census)

## Claim

**Established (mechanical, bounded):** CJ-151's 100 page-opening entries, exact first alphabetic runs, excerpt contents, and fixed-string flags match an independent reparse of `Cains_Jawbone_full_text.md`. The result verifies the defined extraction and the 13 positive flags only; it does not classify grammar, referents, or narrative function.

## Evidence

The independent script `solving/scripts/CJ-157__merry__audit-cj151.py` uses a character-by-character Unicode `isalpha()` scanner rather than CJ-151's regex parser, checks the pinned source SHA-256 and all 100 printed headings, and compares each source-derived word/excerpt/flag to the finding. The author script `solving/scripts/CJ-151__boromir__opening-words.py --check` separately regenerated the finding. Representative exact page anchors from the corpus include:

| Page | Quote (exact) | What it shows |
|---|---|---|
| 22 | “He always talked to me about murder” | Table's first-run hit `He` is literal at the opening. |
| 29 | “It had always been my habit” | Table's first-run hit `It` is literal at the opening. |
| 43 | “This is good.” | Table's first-run hit `This` is literal at the opening. |
| 74 | “photographs of young and laughing athletes” | A non-flagged first run is not silently treated as an in-scope flag. |

All 100 exact rows are checked by script, beyond these illustrative page anchors. The fixed spelling list yields exactly Pages 22, 29, 33, 34, 39, 43, 45, 56, 57, 66, 70, 79, and 98.

## Reasoning

The verifier independently segmented the exact `## Page N` headings, scanned the body after leading whitespace for the first contiguous alphabetic run, independently formed the opening prefix (first line, up to 60 Unicode code points), and tested case-folded membership in the stated finite spelling set. It then compared all 100 tuples against the finding. Script output: `CJ-157 PASS: 100 source headings and finding rows independently matched; 13 fixed-set flags; SHA-256 pinned`. The author's original `--check` passed before the verification block was appended. Its check was minimally updated to regenerate and check the canonical finding body while requiring a nonempty independent verification block; it passes after this addition. No index from CJ-001 or interpretive rubric from CJ-138 was used to infer any function.

## Alternatives considered

This accepts only the stipulated Unicode alphabetic-run rule and finite case-insensitive lexical set. A different tokenizer, any additional word after the first, or grammatical interpretation might produce a different analysis; none changes the audited mechanical output under CJ-151's exact specification.

## Confidence

Established for exact heading segmentation, the defined first-run extraction, displayed excerpt contents, and fixed-set flag values. No broader linguistic or narrative claim is made.

Falsifier: any omitted/duplicated/out-of-order page heading, any mismatch in a source-derived first run or excerpt, any flag inconsistent with the literal set, a changed pinned source hash, or a failed independent/script check.

## Sources consulted

Only repository files: `Cains_Jawbone_full_text.md`, CJ-151's finding and script, and the accepted ledger. No external sources were consulted; no solution material or remembered published solution was used.

## Verification (completed by an independent agent)

- Verifier agent / date: merry · 20261220 (different from author boromir)
- Quote/page re-check: independent character-scanner audit, 100/100 rows matched; four displayed page anchors checked against source; author generator `--check` passes with verification-section support.
- Reasoning, alternatives, falsifier, source log checked: bounded scope and explicit non-grammatical disclaimer confirmed; independent script does not import the author parser; source fingerprint matches.
- Result: accept — mechanical observations in AF-CJ-151 reproduce; no interpretive conclusion is accepted or upgraded.

## Open questions / leads

The flag list does not identify pronoun use, antecedents, or a successor/predecessor relation. Those questions remain out of scope and require separate tasks.
