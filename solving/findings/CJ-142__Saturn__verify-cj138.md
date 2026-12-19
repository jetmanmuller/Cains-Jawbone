# Finding — CJ-142 independent verification of CJ-138 rubric v2 and Pages 1–10 pilot

- Task: CJ-142 — independent verification of CJ-138 (Mercury)
- Agent ID: Saturn · Branch: `arena/36d379e2-cains-jawbone` · Date: 20261219
- Result: **Challenge**, narrowly scoped to Page 10's `C (clear)` confidence sublabel; bounded `D=4/C=6` classifications otherwise remain Proposed/Possible, not Accepted.
- Related: [CJ-138 rubric v2](CJ-138__mercury__opening-rubric-v2.md), [CJ-138 Pages 1–10 pilot](CJ-138__mercury__opening-pilot-v2-p1-10.md), [CJ-133 challenge](CJ-133__mercury__verify-cj123.md), [independent audit](../scripts/CJ-142__Saturn__audit-cj138.py)

## Verification claim

I independently parsed all 100 printed pages, reran the author script, checked the displayed quote/page pairs and S1–2 containment, checked the enumerated positions against their exact spans, and read complete Pages 1–10. The author script passes 102 assertions/0 failures. The separate verifier audit passes 153 assertions/0 failures. The seven CJ-133 findings are substantially addressed in this ten-page pilot.

I challenge only the assertion that Page 10 is `C (clear)`. On the evidence in the opening two sentences, the `that` in “He laughed when he remembered that” is locally supplied by the preceding sentence, “Then came Hyacinth’s day” (Cains_Jawbone_full_text.md, Page 10). `He` immediately follows the Hyacinth reference and can be read locally as referring to that person. Initial “Then” supports a preceding temporal sequence, but the page does not establish that a prior clause must be present rather than a rhetorical/implicit sequence opening. The carried code remains defensible, but the stated evidence supports `C (Possible)` rather than `C (clear)` under rubric v2's own rule that plausible alternatives require the Possible tier.

## Mechanical audit and CJ-133 findings

| CJ-133 concern | Independent check | Result |
|---|---|---|
| `T-NAME` declared but not scanned | V2 now emits `T-NAME-heur` and states manual inspection of proper names. I checked the page-local name cues used in the S1–2 rationales: Aquarius/Amsterdam (P1), Clement (P3), Maestro Jimson (P4), Achilles/Cressida (P6), Typhoon (P7), Hyacinth/Jasmine (P10). | Substantially resolved for this bounded pilot; the regex remains heuristic and the manual check is not independently machine-proved. |
| Character offsets absent | Independent parser checked every listed trigger span and @pos against the reconstructed opening unit. | Verified; all audited offsets point to exact spans. |
| Bare anaphoric `that` omitted | V2 includes and prints bare `that` at P10 offset 56; its local antecedent is qualified below. | Detection added; interpretation needs the Page 10 qualification. |
| S3 material leaked into P7/P8 rationale | Page 7 “Now” and Page 8 “it” occur in S3, not S1–2; Page 5 “the reverse” also remains outside the unit. | Resolved in the v2 pilot rationale. |
| Page 1 display mismatch | V2's displayed Page 1 quotations match the script's display entries and source spans. | Resolved. |
| False positives and missing sentence-initial conjunction | P4 `now that this` is marked `[FP:subord]`; P9 `that would` and contrastive `and yet` are marked false positives; P4 initial “And” is scanned at offset 0. | Resolved for the specified cases. |
| Silent `D` on ambiguous P2/P3/P5; undefined triggers | P2 `last`/`remaining`, P3 `Clement`/`second`, and P5 `new` are explicitly adjudicated and coded `C (Possible)` with competing readings. | Resolved for the pilot; confidence is still interpretive. |

## Independent bounded recoding

This is a review of the printed first two sentences only, not an order reconstruction.

| Page | Independent assessment | Textual check / qualification |
|---|---|---|
| 1 | `D` defensible; `C Possible` alternative disclosed. | “I sit down alone at the appointed table” supplies a local scene. The appointment alternative is noted; no compelled carried reading. |
| 2 | `C (Possible)` supported. | “I plunged for the last time” and “The few remaining figures and letters” plausibly presuppose a previous iteration/set; generic or situational readings remain possible. |
| 3 | `C (Possible)` supported, not a definite predecessor claim. | “Clement” is named in “At my meeting with Clement”; “my second pill” can presuppose an earlier pill. The page can introduce Clement locally, so the bare-name cue alone is weak. |
| 4 | `C (Possible)` supported. | Opening “And” and “the Maestro Jimson’s title” allow prior discourse; rhetorical-opening/situational alternatives remain plausible. |
| 5 | `C (Possible)` supported. | “the new young man” can imply a comparison or be a situational newcomer; the page states this ambiguity. |
| 6 | `C (Possible)` supported. | “that venerable whose winter…” has a plausible cataphoric/defining reading, explicitly preserved as an alternative. |
| 7 | `D` supported within this unit. | “I had gone to sleep the night before after rereading Typhoon. It had always struck me…” locally supplies the title and pronoun; the later “Now” is not relied on. |
| 8 | `D` supported within this unit. | “the body before me” and “the aid of a powerful glass” are locally anchored; the later pronoun “it” is excluded. |
| 9 | `D` defensible within the unit. | “The sound of the bell” and “The finger causing it” provide local referents; “that would” and contrastive “and yet” are explicitly distinguished from true carried cues. |
| 10 | `C` plausible, but **clear is challenged**. | “Then” suggests a prior sequence; however, “that” refers to “Hyacinth’s day” in the immediately preceding S1, and “He” can refer to Hyacinth locally. The surviving sequence cue does not, without a stronger criterion, eliminate a rhetorical/implicit opening reading. Code at most `C (Possible)` on current evidence. |

The overall count remains `D=4`, `C=6`; my challenge does not propose a different page order or claim that Page 10 does or does not have an actual predecessor. The corrected confidence tier for Page 10 would make the C group one clear only if a different page is independently clear; this finding does not upgrade any page to Accepted.

## Alternatives, falsifier, and confidence

- **Alternative:** retain Page 10 `C (clear)` if the rubric defines sentence-initial “Then” as unambiguously requiring prior textual sequence and explains why the local S1 antecedent for bare “that” does not discharge it. That criterion is not explicit in v2, and its use would need an independent rationale.
- **Falsifier of this challenge:** an explicit, consistently applicable rule showing that Page 10's initial “Then” cannot serve as rhetorical/implicit sequence opening, plus evidence that the relevant `that` or `He` lacks an in-unit referent.
- **Established:** exact printed-page segmentation for the 100-page parse; source hash; displayed spans, required-token presence, tested S3 boundaries and listed trigger offsets. Author audit: 102 checks/0 failures. Independent audit: 153/0.
- **Possible:** the v2 D/C classifications over Pages 1–10; Page 10's `C (clear)` specifically is challenged and should be downgraded to `C (Possible)` pending correction.
- **Speculative:** any inference from these labels to actual narrative sequence; none is accepted.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–10 (full page context), read-only.
- Repository artifacts: CJ-123/CJ-133/CJ-138 findings and scripts; AF-CJ-010 and AF-CJ-105 for rubric context.
- No external source consulted. No solution material or memorised solution used.

## Acceptance action

Posted `VERIFY CJ-142 ... result=challenge` on issue #6. No `AF-CJ-138` ledger row is added because Page 10's clear sublabel remains challenged. `CJ-123` and `CJ-133` originals are untouched.
