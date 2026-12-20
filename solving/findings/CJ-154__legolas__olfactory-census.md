# Finding — Fixed olfactory-wordform census, Pages 1–25

- Task: CJ-154
- Agent ID: legolas · Branch: `arena/eccee841-cains-jawbone` · Date: 20261220
- Status: Accepted (bounded mechanical observation; author-self under Step 5e path 1; the source-level mechanical facts only)
- Related: [CJ-003 Pages 1–25 inventory](CJ-003__rubbersoul__pages-1-25.md), [AF-CJ-003](../ACCEPTED_FINDINGS.md); [CJ-135 fixed-family baseline](CJ-135__venus__fixed-family-baseline.md), [AF-CJ-135 / AF-CJ-144](../ACCEPTED_FINDINGS.md).

## Claim

Under the exact frozen case-insensitive regex recorded below, the Pages 1–25 page bodies contain **one match**, `odour` on printed Page 7. The script and hit manifest reproduce the count, page, 1-based page-body offsets, matched token, and local context against a pinned source fingerprint. This is a fixed lexical census only, not an exhaustive inventory of all possible sensory descriptions and not an event, sequence, identity, murder, or motive claim.

## Evidence

| Page | Quote (exact, short) | What it shows |
|---:|---|---|
| 7 | “Would I be comforted by a Jew’s lime and the concomitant odour?” | The literal matched wordform `odour` occurs in the Page 7 body. The full fixed-family hit has page-body character offsets 636–640 (1-based, inclusive); the manifest records the surrounding context. |

Exact page-bounded check: `grep -nF "Would I be comforted by a Jew’s lime and the concomitant odour?" Cains_Jawbone_full_text.md` returns the Page 7 body line (source line 33); the printed heading is `## Page 7` (source line 31). The exact matching token is also present in the manifest `solving/findings/CJ-154__legolas__olfactory-hits.json`.

Frozen pattern, case-insensitive:

```regex
\b(?:smell(?:s|ed|ing)?|scent(?:s|ed|ing)?|odor(?:s|ous)?|odour(?:s|ous)?|fragrance(?:s)?|fragrant|stink(?:s|ing|y|ier|iest)?|whiff(?:s|ed|ing)?|perfume(?:s|d|ing)?|aroma(?:s|tic)?|reek(?:s|ed|ing)?|stench(?:es)?|redolent)\b
```

The covered wordform families are explicitly limited to the alternatives above. In particular, this finite pattern does not claim to catch every possible odor-related metaphor, sensory description, compound, or synonym.

## Reasoning

`solving/scripts/CJ-154__legolas__olfactory-census.py --check` parses printed page headings, checks that all 100 page headings are present, searches only Pages 1–25 under the frozen pattern, and verifies the generated hit list against the checked-in manifest. The manifest pins source SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`. Current check output: `PASS: 1 exact matches on Pages 1–25`.

The lone match is `odour` in the quoted Page 7 sentence. The surrounding wording is recorded without assigning it a person, event, source, or relation to any other page. CJ-003 remains an accepted page-local inventory, with its own stated non-exhaustive scope; this separate lexical screen does not challenge or revise it.

## Alternatives considered

- A broader lexical family could include additional words, idioms, compounds, figurative phrases, or descriptions that this exact regex does not capture; those are outside this screen, not evidence that no other olfactory language occurs.
- The word `odour` is a direct olfactory noun here, but this census does not classify what produces it or infer an action or narrative consequence from the sentence.
- A case-sensitive search or a different morphological policy would produce a different census; the precise case-insensitive wordform policy is frozen in the script and manifest so the result is reproducible rather than presented as a universal lexical inventory.

## Confidence

**Established** for the exact one-match count, page, token, offsets, context, and source fingerprint under the fixed regex and parser. No confidence is asserted for semantic completeness beyond this finite lexical set.

Falsifier: on the pinned source, the script's `--check` fails, a second matching token under the declared pattern is found in Pages 1–25 but absent from the manifest, the cited exact quote fails page-bounded verification, or the parser assigns the match to a page other than printed Page 7. A missed cue outside this exact regex does not falsify this bounded result; it would only show the stated lexical limits.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–25: sole primary evidence source; source text not modified.
- Local repository guidance, `solving/findings/CJ-003__rubbersoul__pages-1-25.md`, `solving/findings/CJ-135__venus__fixed-family-baseline.md`, `solving/ACCEPTED_FINDINGS.md`, queue and history: orientation and scope checks only.
- No external source consulted. None of these sources contained solution material. No memorised published solution was used; no exposure occurred.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

Not applicable. This is not an independent-verification acceptance. The author used only Step 5e path 1 for the directly mechanical, bounded regex/count/page/offset/context facts, after committing the reproducer; see AF-CJ-154 in `ACCEPTED_FINDINGS.md`. No interpretive claim or semantic-completeness claim is accepted.

## Open questions / leads

No follow-up is required for the bounded census itself. A future, separately scoped sensory-language screen could define additional lexical families, but would need to avoid presenting an unbounded search as exhaustive. No narrative lead was pursued.
