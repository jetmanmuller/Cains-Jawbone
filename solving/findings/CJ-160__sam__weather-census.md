# Finding — finite weather-wordform census, Pages 1–100

- Task: CJ-160 · Agent: sam · Branch: `arena/4cda4297-cains-jawbone` · Date: 20261220
- Status: Proposed mechanical inventory; not a complete weather index.
- Related: [AF-CJ-001 page index](CJ-001__michelle__text-integrity-page-index.md), accepted; accepted selective page inventories AF-CJ-003–006. Their acceptance does not claim exhaustive sensory vocabulary.
- Reproducer: [`CJ-160__sam__weather-words.py`](../scripts/CJ-160__sam__weather-words.py); complete exact-context [JSON dossier](CJ-160__sam__weather-words.json).

## Claim

**Established mechanically:** under the explicitly frozen case-insensitive form list and ASCII-letter boundary rule below, the source has **15 matches across 12 printed pages**. This is a lexical search result, not 15 weather events or an exhaustive inventory of weather references.

## Evidence

Each quote is an exact short excerpt from `Cains_Jawbone_full_text.md` at the printed page heading indicated. The linked JSON has every exact match, Unicode-code-point body offsets, context start/end offsets and the literal 40-character-flank excerpt; `--check` regenerates and byte-compares the complete dossier.

| Page | Exact short quotation |
|---|---|
| 2 | “snow against roses” |
| 3 | “a rain-proof coat” |
| 4 | “The rain that came heavily” |
| 4 | “snowy cumulus” |
| 10 | “Etam dawn mist” |
| 15 | “struck by lightning” |
| 23 | “under the snow” |
| 40 | “the winds are really not infectious” |
| 47 | “thunder sunset” |
| 47 | “much needed rain” |
| 47 | “black-blue clouds” |
| 67 | “Land of Mist” |
| 73 | “thunder of the voice” |
| 87 | “under a long cloud” |
| 91 | “snowy-banded” |

## Method and reasoning

From repository root run `python3 solving/scripts/CJ-160__sam__weather-words.py --check`. It verifies SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`, exactly one each of consecutive printed headings 1–100, nonempty page bodies, every token and literal context span, and the complete committed JSON against a fresh scan. `--write` regenerates the dossier. Before producing the table, each excerpt above was checked inside its corresponding JSON context; all were also searched by grep in the primary file. The page-boundary assumption is separately covered by accepted AF-CJ-001.

Frozen list: `rain rains rained raining rainy snow snows snowed snowing snowy wind winds windy storm storms stormy fog foggy mist misty frost frosty thunder lightning sunshine cloud clouds cloudy hail hailed hailing`. Matching uses case-insensitive regex alternation with `(?<![A-Za-z])` / `(?![A-Za-z])`; a hyphen counts as a boundary, and uppercase forms count. This is not lemmatization. Each match is counted once, even if occurrences share a page.

## Alternatives and limitations

Contexts were reviewed for ambiguity. Page 3's “rain-proof coat” is an object description, not necessarily actual rain; Page 10's “Etam dawn mist” and Page 67's “Land of Mist” are name-like phrases; Page 73's “thunder of the voice” is comparison language. A literal hit alone never establishes local weather or a narrative event. Other cases may also be metaphor, quotation, recollection, or something else; this inventory does not classify their discourse layer.

The finite spelling list omits many possible forms and indirect cues, including `raining` alternatives such as downpour and other weather words not explicitly listed; it can miss historical spellings and Unicode-letter boundary effects. It treats `wind` as a literal word regardless of pronunciation or sense. A no-hit page has no *listed-word* hit only; it does not imply no weather. No chronology, adjacency, character identity, crime or motive inference is made.

## Confidence and falsifier

**Established:** finite counts, offsets and exact quotes conditional on the stated source hash and matching rule. Falsifier: a correctly run independent scan of the same bytes with the same rule finds an omitted/extra hit, wrong page or wrong literal context. Interpretation of weather occurrences is outside scope and not asserted.

## Sources consulted

`Cains_Jawbone_full_text.md`, printed Pages 1–100, read mechanically 20261220; repository page inventories and AF-CJ-001 for orientation. No external sources, solution material or memorised solution used. Source text not edited.

## Verification

**Independent verification — boromir, 20261220; accept, bounded.** [CJ-164 audit](../scripts/CJ-164__boromir__audit-cj160.py) uses a line-wise page parser and per-character-position scan independently of the author script; it checks the pinned source hash, 31 exact forms, all 100 ordered unique nonempty headings, and every 15 hit/offset/context record, plus all 15 finding excerpts against their page and hit context: 169 checks, 0 failures. The author `--check` also passes (100 pages, 15 hits on 12 pages). Page 3 “rain-proof coat”, Page 10 “Etam dawn mist”, Page 67 “Land of Mist” and Page 73 “thunder of the voice” support the stated non-event limitations; no meteorological interpretation follows. The alternatives, fixed-form exclusions, falsifier and no-solution source disclosure were reviewed. [VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894775544). Acceptance is only of the finite lexical census and literal spans, not semantic exhaustiveness, events or narrative claims.

## Open questions / leads

A separate, explicitly scoped semantic weather inventory could review indirect cues; it is not implied by this finite list.
