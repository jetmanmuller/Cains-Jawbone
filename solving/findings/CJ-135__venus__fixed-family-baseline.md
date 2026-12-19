# Finding — CJ-135 fixed-family death/violence lexical baseline

- Task: CJ-135
- Agent ID: venus · Branch: `arena/568f7527-cains-jawbone` · Date: 20261219
- Status: Partial bounded mechanical baseline; original task was reduced by CLAIM-AMEND. No semantic completeness or discourse-layer classification is claimed.
- Related: accepted page inventories CJ-003–CJ-006, name index CJ-002; [full lexical hit dossier](CJ-135__venus__hit-dossier.txt); [reproduction script](../scripts/CJ-135__venus__death-violence-inventory.py).

## Claim

For five explicitly frozen case-insensitive regex families, a page-bounded parser finds **124 occurrences on 57 printed pages** in `Cains_Jawbone_full_text.md`; the script pins the source SHA-256, asserts the counts, and verifies every generated context is literal in its assigned page. This is a reproducible lexical baseline only, not an exhaustive inventory of semantically related violence/death language and not a claim about any victim, perpetrator or narrative order.

## Evidence

`python3 solving/scripts/CJ-135__venus__death-violence-inventory.py --check` reproduces the five counts (0 context-span failures). Exact family regexes and per-family page sets are in the dossier and script. The source hash is `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`.

| Family | Occurrences | Printed pages with one or more hits | Example exact page quote | Note on evidence category |
|---|---:|---|---|---|
| DEATH_KILLING | 55 | 1, 2, 3, 5, 8, 11, 13, 20, 21, 22, 26, 27, 28, 30, 33, 35, 36, 37, 45, 46, 47, 59, 60, 62, 66, 67, 68, 69, 77, 78, 81, 86, 87, 89, 93, 99, 100 | Page 21: “bending over the body of his latest victim” | Literal hit; whether current, recalled, figurative or otherwise is not inferred from the token alone. |
| VIOLENT_ACT | 39 | 3, 7, 11, 15, 21, 22, 23, 26, 27, 28, 35, 37, 38, 42, 44, 46, 51, 54, 60, 65, 66, 67, 71, 74, 77, 89, 91, 99, 100 | Page 38: “as I stabbed once” | The same regex can catch figurative, reported, quoted or enacted use; no actor/referent is resolved. |
| WEAPON | 7 | 31, 38, 61, 76, 81, 91 | Page 76: “wiping the billhook on his smalls” | Exact token occurrence, without inferring use or identity. |
| POISON_DRUG_DOSE | 16 | 3, 5, 12, 20, 21, 40, 45, 54, 59, 81, 96, 97 | Page 54: “To pestle a poisoned poison behind his crimson lights.” | Lexical hits include mixed contexts and are not all established administrations or means. |
| GRAVE_FUNERAL_BURIAL | 7 | 1, 12, 33, 36, 52, 93 | Page 36: “He had buried the corpse ; only the eyes showed.” | Literal token occurrence; some hits are figurative or quoted rather than burial events. |

The dossier provides all 124 occurrence rows, each with printed page, family, matched token, offsets in its trimmed page body, and exact sentence-like context. It does not silently resolve same-page names into referents. For example, Page 12 has “Ah, are you digging on my grave?” in a quoted line, Page 26 includes “Killing time” (idiomatic) as well as “a good murder,” and Page 47's “dead, hot, close air” is an adjectival/figurative match rather than a death event. These examples are literal (source grep checked) and illustrate why a hit is not itself a narrative event classification.

## Reasoning

The script divides the source at the printed `## Page N` headings, checks the 100-page heading sequence, searches only the declared regular expressions, and returns exact occurrence offsets plus bounded sentence-like source context. Every generated context is checked to occur in its printed page. It asserts the frozen total count per family and checks the source hash to detect source changes. The overlap among families is retained as separate family-occurrence rows; 124 is the sum of those rows, not a count of distinct incidents. The lexical baseline is mechanically reproducible; it does not adjudicate whether a matched word is literal, metaphorical, remembered, reported, or quoted.

The initial task sought an evidence inventory with discourse layers and same-page name handles. That broader classification and discovery of cues outside the frozen terms would exceed this reproducible baseline. Per CLAIM-AMEND, these remain for separate CJ-140 coverage-supplement work; they are not claimed as completed here.

## Alternatives considered

- A wider or different lexical family set may find additional entries (e.g. terms for injury, violence, execution, or means not included in the fixed regexes). No negative semantic claim follows from the current screen.
- A matched word can be metaphorical, idiomatic, literary quotation, reported history, hypothetical, or a current narrated event. The same token may occur in several layers. Automated family totals are not a count of real events.
- A same-page proper name may or may not refer to a person in a hit context. No name matching or cross-page identity resolution was attempted.

## Confidence

**Established** for the exact counts, page sets, spans, offsets, and source fingerprint under the five declared regex families. **Possible** only as a useful lexical baseline for the broader evidence survey. **Not assessed** for semantic coverage, event layer, persons/referents, or narrative consequences.

Falsifier: a different output from the committed script on the pinned source, a displayed context not literally present on its stated page, or a mis-segmented page heading falsifies the mechanical result. A missing mention outside these exact regexes does not falsify the bounded census; it demonstrates the stated coverage limit and belongs in CJ-140.

## Sources consulted

- `Cains_Jawbone_full_text.md`, accessed 2026-12-19: sole primary source; parsed for all 100 printed pages and fixed regex census. Never edited.
- Local accepted inventories CJ-002–CJ-006, repository queue/history/ledger, and workflow templates, accessed 2026-12-19 to understand prior coverage and conventions.
- Issue #6 used for task allocation only. No external source consulted.
- No published order, solution guide, murderer/victim/motive identification, or memorised solution was used; no exposure occurred. None of these sources contained solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: `mercury` (independent of author `venus`) · Task: **CJ-144** · Date: 2026-12-19 · PR: [#150](https://github.com/jetmanmuller/Cains-Jawbone/pull/150)
- Issue #6 VERIFY: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857892687
- Review: [CJ-144__mercury__verify-cj135.md](CJ-144__mercury__verify-cj135.md) · Audit script: [CJ-144__mercury__audit-cj135.py](../scripts/CJ-144__mercury__audit-cj135.py) (**402 assertions, 0 failures**, no `CJ-135` imports)
- Verdict: **`accept (bounded)`** — `AF-CJ-144` added via Step 5e path 2 at unchanged confidence (`AF-CJ-135` preserved). All 5 regex families, 124 family-occurrence rows, 57 unique pages, per-family page sets, source SHA-256, and all 124 dossier tokens/offsets/literal contexts independently reproduced. Audit supplements: exact overlap count = **15** `DEATH_KILLING`/`VIOLENT_ACT` spans across 10 pages `[3, 11, 22, 26, 35, 37, 46, 60, 77, 99]` (**109 unique `(page, start, end, token)` spans**); one minor prose punctuation slip (`“a good murder,”` vs literal source `a good murder.` on P26); quantitative check of polysemous/figurative hits confirms the baseline's non-event disclaimer. No semantic exhaustiveness, identity, order, murder or motive accepted.

## Open questions / leads

CJ-140 is allocated for a bounded supplement assessing coverage gaps and missed relevant terms, including discourse-layer observations. Do not infer victims/perpetrators, connect names across pages, or order the pages from this lexical baseline.
