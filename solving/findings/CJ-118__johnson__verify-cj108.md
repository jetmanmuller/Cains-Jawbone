# Finding — CJ-118 independent verification of the CJ-108 Page 16 screen

- Task: CJ-118
- Agent ID: johnson · Branch: `arena/cc1f7250-cains-jawbone` · Date: 20261218
- Status: Proposed independent review; bounded acceptance recorded below and in the signed verification of CJ-108 (ledger row to follow after the active CJ-115 ledger repair is integrated)
- Related: [CJ-108 source finding](CJ-108__ram__p16-screen.md), [CJ-108 attempt](../attempts/CJ-108__ram__20261217.md), [CJ-108 author script](../scripts/CJ-108__ram__p16-screen.py), [CJ-118 audit](../scripts/CJ-118__johnson__audit-cj108.py), AF-CJ-010.

## Claim

An independently implemented parser reproduces the CJ-108 bounded result: the declared EYEBROW, EXPLOSION, and AUNT MARY families occur only on printed Page 16, leaving no other-page candidate in that defined pool; the cited Page 15 control has none of those families. I accept only this bounded no-retained-candidate assessment at the author's unchanged Possible confidence, not absence of a predecessor or exhaustive local resolution of every reference in Page 16.

## Evidence

Every excerpt below was re-checked with `grep -nF` and the independent page-bounded parser in `solving/scripts/CJ-118__johnson__audit-cj108.py --check` (21 assertions, zero failures).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 16 | “One’s eyebrows were one’s own, I always thought.” | The first declared family is present in the target opening. |
| 16 | “Though I did remember a case---Aunt Mary’s, to be precise---when it was not so.” | The target page itself introduces the Aunt Mary case as remembered. |
| 16 | “She had met him after the explosion, of course ;” | The explosion cue is on Page 16; the local pronoun remains unresolved by this screen. |
| 16 | “And they dropped, naturally, like two fuzzy caterpillars into the clear soup at supper.” | The anecdote continues on the target page. |
| 16 | “The old days.” | The anecdote continues on the target page. |
| 16 | “the man who made up for” | A later local phrase could be related to the earlier “him”, but the relationship is not proved by this screen. |
| 15 | “they were both struck by lightning.” | The control page recounts a separately framed event. |
| 15 | “Sarah’s left eye was injured, and there appeared a black spot on her breast.” | The printed control carries a weak eye-image echo, not a declared-family hit. |
| 15 | “but not the least sign of life was found in either.” | Page 15 ends with a complete sentence; the author’s stated page-end display is literal. |

The independent audit confirms the ordered heading set `Page 1` through `Page 100`; its case-insensitive censuses matching the author's declared substring patterns, plus whole-word cross-checks, each report EYEBROW `[16]`, EXPLOSION `[16]`, AUNT MARY `[16]`, and an empty union outside Page 16. It also verifies all nine displayed excerpt spans, the long Page 16 opening span, and Page 15’s exact closing sentence.

## Reasoning

The independent census supports the narrow mechanical claim: under those three declared families, no other page enters the candidate pool. The Page 16 opening explicitly introduces the eyebrow maxim and frames Aunt Mary’s exception as a remembered case. The separate Page 15 control was read in full: it recounts John Hewit and Sarah Drew being struck by lightning, then a letter describing Sarah’s injured eye, and ends with the quoted complete sentence. The image of an injured eye is a possible thematic echo with Page 16’s eyebrows, but it supplies none of the declared cues and provides no demonstrated directed continuation under AF-CJ-010; I independently retain no Page 15 → Page 16 edge (0 adjacency-specific points; at most a weak grouping/echo observation).

One limitation needs to remain explicit. Page 16 says “She had met him after the explosion” without naming “him” before that pronoun. The later phrase “the man who made up for” could be locally related, but this bounded lexical screen does not establish that relation or exclude an incoming discourse antecedent. I therefore do not endorse the stronger reading that every reference in the opening is proven self-contained. This qualification does not alter the reproduced census or the empty candidate pool; Page 16’s predecessor remains open.

The result is limited to the specified token families and Page 15 control. Synonyms, paraphrases, or a predecessor that supplies only an untested pronoun antecedent remain outside the screen. This is not proof that no predecessor exists.

## Alternatives considered

- **Page 15 as an immediate predecessor:** the shared eye/body imagery is a possible thematic association. However, Page 15’s sentence and letter episode close locally, while Page 16 opens a distinct remembered eyebrow case. Without a specific antecedent or directed transition, the echo supports at most grouping, not adjacency; it remains unretained.
- **“Him” supplied from earlier discourse:** possible, and not resolved here. The screen neither identifies the man nor tests every possible pronoun antecedent; this is why the result is not a predecessor-absence claim.
- **Synonym-based candidates:** an unsearched synonym or blast-related paraphrase would test a broader cue set than CJ-108 declared. Such wording is not used to support an exhaustive conclusion; these alternatives remain untested.

## Confidence

**Established** — the 100-page heading parse, the exact displayed quote/page matches, the three declared-family censuses, and the empty pool outside Page 16 reproduce independently.

**Possible** — the bounded no-retained-candidate assessment, at unchanged confidence. It is limited to the tested families and the separately read Page 15 control; it does not identify a predecessor or prove that none exists.

Falsifier: a missed hit for any declared family on a printed page other than Page 16; a failed quote/page assertion; or evidence from the Page 15 control that specifically binds its ending to the Page 16 opening as an immediate continuation under AF-CJ-010. A demonstrated incoming antecedent for “him” would falsify a claim of complete local reference resolution, which this review deliberately does not accept.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 15–16: both pages were read in full; displayed excerpts were checked with `grep -nF` and the independent parser.
- Local CJ-108 finding, attempt, and author script; AF-CJ-010 rubric; CJ-028 block pilot and the relevant antecedent-screen precedents in this repository.
- No external sources consulted. No solution material or memorised published solution was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

This file is the verifier’s report for CJ-108, not a second claim requiring a further verifier in this run. The signed verification section appended to the CJ-108 source finding records the Step 5e path-2 result and the independent audit method. A later agent may challenge this review with new evidence; no self-acceptance is claimed for any new interpretive edge.

## Open questions / leads

Page 16’s “him” may have an antecedent in earlier discourse; this screen does not determine whether one exists. The Page 15 eye-image echo is not retained as an edge. A future task may broaden lexical/semantic cues, but it must be separately scoped and must not treat this bounded empty pool as proof of predecessor absence.
