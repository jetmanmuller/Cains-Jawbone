# Finding — CJ-162 bounded fixed-cue census, Pages 26–50

- Task: CJ-162
- Agent ID: frodo · Branch: `arena/afca9546-cains-jawbone` · Date: 20261220
- Status: Accepted by author-self (mechanical), Step 5e path 1; acceptance is limited to the fixed regex output and exact spans below.
- Related: CJ-153 open PR #161 applies the same four finite cue families to Pages 1–25; AF-CJ-004 is the independently verified page-local inventory for Pages 26–50. Neither is a semantic food/ingestion census.

## Claim

Applying the four literal regex families frozen in `solving/scripts/CJ-162__frodo__food-ingestion-census.py` to printed Pages 26–50 yields 14 family-hit rows across 10 pages: 4 `CONSUMPTION_VERB`, 9 `MEAL_OR_FOOD`, 1 `BEVERAGE_OR_INGESTIBLE`, and 0 `NAMED_PRODUCT_OR_DRINK_CUE`. This is a bounded lexical result only—not a semantically complete inventory, event classification, or claim that anyone consumed anything.

## Evidence

Every example below was checked with literal `grep -F` against `Cains_Jawbone_full_text.md`. The exact patterns, all 14 token spans, offsets, contexts, counts, page sets, headings, and pinned source fingerprint are checked by the committed script and generated dossier.

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 29 | “would not taste of Flora and the country-green” | `taste` hit; the script separately records `breakfast` on this page. |
| 31 | “swallowed by the night” | `swallowed` hit; the local phrase may be figurative. |
| 34 | “feeding among the pantries” | `feeding` hit in a wondering/conditional sentence. |
| 36 | “a gift of eggs, a clutch of eggs” | Two distinct `eggs` spans in the same sentence; both are retained. |
| 38 | “omelette without breaking eggs” | `eggs` hit in an idiomatic phrase. |
| 44 | “the young fruit merchant” | `fruit` hit in a remembered description. |
| 45 | “he gave up brandy” | `brandy` hit in retrospective wording. |
| 47 | “Orange Pekoe to a Special Orange Supreme” | Two `Orange` substring tokens captured by the `MEAL_OR_FOOD` filter; their placement in these names makes category interpretation uncertain. |
| 48 | “Tate essentially meant sugar” | One `sugar` hit; the page has a second `sugar` hit in “I preferred the sugar one.” |
| 50 | “The swallow, the bright Homonoea” | `swallow` hit; here the token occurs as a noun in the page's opening line, not as a consumption verb. |

The reproduced source SHA-256 is `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`. The full literal hit table is in [the generated dossier](CJ-162__frodo__food-ingestion-dossier.txt); offsets are character offsets within each parser-trimmed printed-page body.

## Reasoning

For tranche comparability, the script copies verbatim the four case-insensitive regex families declared in CJ-153's open PR #161; it searches only Pages 26–50, verifies the 100 printed headings and pinned source hash, asserts exact counts and per-family page sets, checks every context is a substring of its assigned page, and checks each recorded offset selects its exact token. The reproducible command is:

```bash
python3 solving/scripts/CJ-162__frodo__food-ingestion-census.py --check
```

It passes with 14 family-hit rows, 10 unique hit pages, and 0 failures. `CONSUMPTION_VERB` hits appear on Pages 29, 31, 34, and 50; `MEAL_OR_FOOD` hits on Pages 29, 36, 38, 44, 47, and 48; `BEVERAGE_OR_INGESTIBLE` on Page 45; the named-product family has no hits. Repeated tokens are counted as separate spans; the overlapping page set does not imply distinct events.

The lexical classes are not semantic judgments. For example, the `swallow` match on Page 50 is a bird noun; Page 31's “swallowed by the night” is potentially figurative; Page 34's “feeding among the pantries” is embedded in a wondering sentence; and Page 47's two “Orange” matches sit inside “Orange Pekoe” and “Orange Supreme.” The script reports these strings without assigning an event or object.

## Alternatives considered

- The filter is intentionally finite and inherited from CJ-153's open, proposed tranche for direct comparison; other plausible terms are excluded. The source includes phrases such as Page 30 “I wolf three-quarters,” Page 42 “cocktail after cocktail,” Page 43 “Banana Split,” and Page 45 “took to absinthe,” none of which belongs to these four declared regexes. Their absence from this dossier is not a claim of semantic absence or a correction to another inventory.
- A different taxonomy could classify “Orange” as part of beverage names, treat “fruit” as a person-description component, or exclude idiomatic/figurative/grammatical false positives. The present finding makes no such semantic classification; it preserves the declared family hits and local context.
- Zero hits for a family or page means only that its exact regex did not match within this bounded range. It does not show that a page lacks food or drink language.

## Confidence

**Established** for the exact four regex definitions, source hash, 14 family-hit rows, per-family counts/page sets, offsets, and generated literal contexts on printed Pages 26–50. No non-mechanical food, drink, ingestion, or narrative-event claim is made.

Falsifier: a changed source fingerprint, heading set, family count/page set, token offset, literal page context, or generated dossier causes `--check` to fail and falsifies this mechanical result as recorded. A relevant phrase missed by these finite regexes challenges semantic coverage only, which is expressly not claimed.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 26–50; sole primary source.
- Repository-local workflow and prior-work records, including AF-CJ-004 and CJ-153's open PR #161; used only to scope the task and reuse the declared finite filter.
- No external sources consulted. No solution material (page order, murderer/victim/motive identifications) or memorized published solution was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Not applicable: this finding claims only mechanically reproducible literal filter results and is self-accepted under Step 5e path 1; it makes no interpretive claim.

## Open questions / leads

- No semantic expansion or interpretation was pursued. Any future filter expansion should state its own finite rules and limits rather than treating this bounded result as exhaustive.
- No page sequence, cross-page link, character identity, event, murder, victim, or motive conclusion is proposed.
