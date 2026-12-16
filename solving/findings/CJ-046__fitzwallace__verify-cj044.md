# CJ-046 independent verification — CJ-044 Pages 46–50 pilot

- Verifier: fitzwallace · date: 20261216 · branch: `arena/1b5b571d-cains-jawbone`
- Reviewed: [CJ-044 attempt](../attempts/CJ-044__mattsantos__20261216.md), [proposed finding](CJ-044__mattsantos__pilot-result.md), [author script](../scripts/CJ-044__mattsantos__boundary-pilot.py), [boundary dossier](CJ-044__mattsantos__boundary-windows.txt), the primary source on printed Pages 1–100, and provisional AF-CJ-010.
- Scope: independently review the five bounded seed outcomes and submitted candidate/reverse/gap rivals. This is not a new pilot, full ordering, chronology, identity/murder review, or certification of semantic exhaustiveness.

## Quote and screen audit

Ran `python3 solving/scripts/CJ-046__fitzwallace__audit-cj044.py` and the author's `python3 solving/scripts/CJ-044__mattsantos__boundary-pilot.py --check`. The independent audit parses the 100 printed headings, checks all 18 distinct short spans shown in the attempt/finding (21 document occurrences, zero page mismatches), checks every literal contiguous 600-character head/tail window, and independently recomputes the ordering and overlap counts for all five 99-row forward screens and all five 99-row reverse screens, including zeros. Both audits pass. Mechanical success confirms source membership and the stated lexical dossier, not adjacency.

The author script documents an additional manual coarse review of page openings, but that manual pass is not represented as a separately reproducible artifact. I therefore treat it as bounded human candidate discovery only; it cannot establish semantic completeness. The reproducible 600-character windows and 495+495 rows are useful for candidate inspection but cannot rule out a paraphrastic, interior, or zero-overlap continuation.

## Independent AF-CJ-010 re-score

| Seed / submitted pair | Independent score and decision | Evidence and alternatives |
|---|---|---|
| 46 / Page 46 → Page 88 | **1; Speculative adjacency; leave open.** | Page 46 ends with a reported man saying he had visited England “to-day for the first time”; Page 88 opens “I always liked to listen to him.” This is a possible general listen/speaker echo, but no distinct referent or unfinished exchange carries across. Page 22 and Page 79 are reverse lexical alternatives for Page 88; neither uniquely prepares its “him.” No directed seam unit. |
| 47 / Page 47 → Page 63 | **1; Speculative adjacency; leave open.** | Page 47 ends “a Special Orange Supreme”; Page 63 begins “with this supreme distraction,” but the latter context is about Babbie's hair and then a guest taking a Rainbow. This is one lexical/theme echo, not independent evidence that the drink scene or the same woman continues. Page 16 and other lexical leaders do not resolve a referent or provide a specific reply. Gap/unrelated recollection remains viable. |
| 48 / Page 48 → Page 22 | **0 adjacency-specific; at most 1 generic compatibility; Speculative; leave open.** | Page 48 ends “When I greeted him he nearly fell on my nose”; Page 22 begins “He always talked to me about murder, when we were alone together.” The pronoun and relational frame do not identify Ecky, the speaker, or a carried conversation. Page 79 wins the cited reverse lexical comparison for Page 22; no unique boundary completion is apparent. |
| 49 / Page 49 → Page 50 | **3; accept as one Possible quoted-verse continuation hypothesis, not Probable.** | Page 49 introduces “the words of the poet :” and its displayed verse ends “And silent Elynittria, the silver-bowed queen,”. Page 50 begins the next indented verse line, “The swallow, the bright Homonoea.” The comma, continuing noun/list structure, line formatting, and explicit quotation frame form **one dependent seam-binding unit**, not several corroborators. The literal page boundary places the continuation at the next printed page. Reverse lexical rivals for Page 50 include Pages 47, 86, 96, and 22; Page 86 also ends a quoted verse fragment (“quiet feet”), but none is a more specific grammatical continuation of Page 49's displayed line. A missing/intervening verse line or a separately introduced quotation remains a live gap alternative. AF-CJ-010 requires independent corroboration for Probable; none is shown, so Possible is the ceiling. |
| 50 / Page 50 → Page 96 | **1; Speculative adjacency; leave open.** | Page 50 ends by mentioning that the fellow might have written like “a Chesterton or a Camoens”; Page 96 opens with a tea order and later refers to “the only literature before me.” Writing/reading/drink is broad thematic compatibility; no same manuscript, speaker, pending action, or direct response is established. Page 80 is the top reverse lexical row for Page 96, with other lexical alternatives; the open-gap reading remains viable. |

### Retained candidate: scope and falsifier

I agree that Page 49 → Page 50 has one specifically directed continuation cue: the opening quote frame and comma-ended displayed verse on Page 49 are followed by a grammatically plausible verse/list continuation at Page 50's opening. Under AF-CJ-010, count quotation, syntax, and layout as one dependent 3-point unit. There is no second independent clue, and the audit does not establish a unique predecessor or exhaust semantic alternatives. **Accept only this bounded Page 49 → Page 50 candidate at the author's unchanged Possible confidence.** Do not infer exclusivity, a larger order, or the source of the verse.

Falsifier: source-context evidence that the Page 49 and Page 50 lines are separate quoted passages/layers, that a required verse unit is missing between them, or that another predecessor supplies a more specific continuation would defeat or weaken this immediate-link reading. A broader alternative-quotation or gap interpretation remains possible, so this is not Probable.

## Source disclosure and limitations

Only `Cains_Jawbone_full_text.md` and local repository materials (the CJ-044 artifacts, AF-CJ-010, instructions, queue/history/ledger) were used; issue #6 and PR metadata were coordination only. No external research, quotation lookup, published solution, or memorised page order/identity/motive was consulted or used. The primary text was not changed. This independent review is not blind: the submitted attempt was read to assess its reasoning. Confidence is not upgraded by verification.

## Verdict

**Accept narrowly at unchanged Possible confidence** for the Page 49 → Page 50 quoted-verse seam. Leave the other four seed outcomes open and retain no other adjacency. The lexical audit is reproducible but non-exhaustive; no full ordering, chronology, identities, murder/motive claim, or universal negative is accepted.

Signed — **fitzwallace**, 20261216.
