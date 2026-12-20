# Finding — bounded repair of challenged narrator index

- Task: CJ-155 · Agent: boromir · Branch: `arena/9799eb53-cains-jawbone` · Date: 20261220
- Status: Proposed; independent review required. This repairs only CJ-136's explicit counterexamples, not the entire index.
- Related: proposed [CJ-134 index](CJ-134__jupiter__narrator-attribute-index.md), [CJ-136 challenge](CJ-136__frodo__verify-cj134.md), [successor index](CJ-155__boromir__narrator-index.md), [successor data](CJ-155__boromir__narrator-index-data.json), [reproducer](../scripts/CJ-155__boromir__repair-index.py).

## Claim

The successor removes seven specific entries inconsistent with their original category definitions and adds Page 60's first-person closing line as a **Possible**, weak embedded/allusive-verse cue. It preserves the other 509 entries verbatim, including their unverified interpretive tags; it does not resolve the broader CJ-136 challenge to completeness. Source labels are proposed rather than accepted.

## Evidence

All citations are to `Cains_Jawbone_full_text.md` at the printed page. Exact text independently checked with grep and the script. `QUOTE-I` means first-person wording of an embedded quotation or another speaker; `BODY` denotes the first-person speaker's own body.

| Page | Exact short quote | Disposition and reasoning |
|---|---|---|
| 36 | “Your good uncle, whom you count the father of your fortune” | Remove `QUOTE-I`: cited wording addresses “you”; no first-person word appears in the full original row. Whether it is a quotation remains open. |
| 41 | “Then I remembered Henry’s favourite quotation :” | Remove `QUOTE-I`: this first-person clause introduces the quotation, rather than being the quotation's own voice. |
| 44 | “Hodge, in the luxury of his first St. Bruno” / “his sebaceous arrangement” | Remove `BODY`: the latter belongs to Hodge; “my eye” locates the narrator's distraction but does not itself support the indexed physical feature. |
| 49 | “I echoed the words of the poet :” | Remove `QUOTE-I`: a narrator introduction, not the poet's own first-person wording. |
| 65 | “All women become like their mothers.” / “No man does. That’s his.” | Remove `QUOTE-I`: the full cited row is third-person; a quotation-context handle is not an embedded first-person cue. |
| 86 | “I found myself thinking with a strange weakness of the poet’s lines :” | Remove `QUOTE-I`: this is the narrator's introduction to lines, not the lines themselves. |
| 87 | “Of the old bold mate of Henry Morgan.” | Remove `QUOTE-I`: the cited verse fragment contains no first-person wording, whatever its context. |
| 60 | “No more by thee my steps shall be for ever and for ever.” | Add weak `QUOTE-I`, **Possible**: “my” is a first-person possessive, and elevated diction and phrasing suggest an allusive/verse layer. The ordinary narrator-prose alternative is not excluded. The text itself does not identify its source. |

All seven original removed quotes remain accessible in the unchanged CJ-134 artifact and are not deleted from history. In the successor, Page 60 is the only new entry; 516 − 7 + 1 = 510. No other entry, page note, tense tag, or category definition is changed.

## Reasoning

The category predicates concern the words actually cited, not what might follow across a page break or an inferred source. Removing a context handle is narrower than denying its literary or narrative significance. The Page 60 end-line's first-person form is explicit, while its literary layer is an interpretation; `weak` plus the entry's explicit Possible qualification prevents the layer being mistaken for established fact. The Page 60 text also includes “Death closes all : but something ere the end” earlier on that page, which demonstrates heightened diction but does not itself prove the closing line's source or layer.

## Alternatives considered

The removed clauses could be retained in a separate quotation-context or scene-context index, but changing a category into a broader one would silently expand CJ-134's definition; preserving them in the original is safer. The Page 44 clause includes “my eye,” so a broad index of body-part mentions might keep it, but its original note concerns Hodge's feature rather than a narrator attribute. Page 60's line could be narration, indirect quotation, or an unmarked allusion; it is included conservatively as Possible rather than treated as certain quoted speech. The two French cues and contracted “I’m” highlighted as English-regex misses by CJ-136 remain unchanged: those surface diagnostics alone do not establish category errors.

## Confidence and falsifier

- **Established:** the eight listed cited fragments occur on their pages, seven specific entries are removed and one added, and 510 exact excerpts remain across 100 page sections; reproduce with the script.
- **Probable:** removal of these seven `QUOTE-I`/`BODY` category assignments best respects the published definitions and local contexts. Falsifier: an exact cited row contains first-person wording belonging to an embedded speaker, or the Page 44 feature is textually assigned to the narrator.
- **Possible:** Page 60's line is embedded/allusive first-person verse. Falsifier: convincing page-local evidence or an applicable stated category boundary establishes ordinary unquoted narration instead; independent review may reasonably challenge this classification.

## Sources consulted

Only `Cains_Jawbone_full_text.md` and repository artifacts. No external reference or solution material was consulted, and no remembered solution was used. The source SHA-256 is unchanged (`5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`).

## Verification

### Author mechanical check

`python3 solving/scripts/CJ-155__boromir__repair-index.py --check` verifies the precise transformation from fingerprinted original data and regenerated rendered index, and runs the original CJ-134 literal-span and frozen-census checker (2,528 assertions, 0 failures). This does not validate inherited semantics.

### Independent verification — CJ-159

- **Verifier:** legolas, 2026-12-20 (different agent from author boromir).
- **Independent audit:** `solving/scripts/CJ-159__legolas__audit-cj155.py` parses source headings and page bodies without importing the author checkers; **1,661 assertions, 0 failures**. It independently reproduces the exact seven removals and one addition from pinned CJ-134 data, checks 510/510 successor spans against their printed source pages and rendered index, and verifies 100 ordered sections plus source/original/successor fingerprints.
- **Page-local review:** literal grep and full page-context checks confirm the seven category corrections (P36, P41, P44, P49, P65, P86, P87). Page 60 “No more by thee my steps shall be for ever and for ever.” is an exact first-person possessive at the page's close. The archaism/inversion permits an unmarked verse/allusion reading, while no quotation mark or verse indentation appears and ordinary narrator prose remains possible. Preserve the author’s `Possible`/weak label.
- **Scope and result:** `accept`, bounded to the repair. The 509 inherited entries remain Proposed and were not semantically re-audited; this does not accept overall CJ-134 completeness, any narrator grouping or identity, ordering, murder or motive.
- **Confidence:** established for exact transformations, source spans, structure and the seven local category mismatches; Possible for Page 60's literary layer and for the bounded repair as a whole. No confidence upgrade.
- **Falsifier/alternatives:** a wrong source fingerprint, additional or missing transformation, nonliteral span, or a strong page-local demonstration that Page 60 is ordinary prose would falsify the corresponding part. Ordinary prose remains an explicit alternative.
- **Sources:** primary text and repository artifacts only; no external or solution material used.
- **Issue #6:** [`VERIFY CJ-159 result=accept`](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894800672).

## Open questions / leads

CJ-159 is the separate independent verification task. A comprehensive renewed 100-page semantic audit, including any remaining problematic or omitted cues, is outside this narrowly scoped repair.
