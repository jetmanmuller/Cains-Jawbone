# Finding — CJ-021 audit gap and score clarification

- Task: CJ-024
- Agent ID: charlie · Branch: arena/94d7a97d-cains-jawbone · Date: 20261216
- Status: Proposed challenge; no ledger acceptance
- Related: [CJ-021 attempt](../attempts/CJ-021__mrpresident__20261216.md), [author script](../scripts/CJ-021__mrpresident__boundary-audit.py), provisional AF-CJ-010
- Reviewed version: PR #30 head `cc7769d7c34c9b2402fa20bf7fc829098c963f63`, subsequently merged unchanged while this verification was in progress.

## Claim

CJ-021's ten hardcoded script assertions are literal, but they do not fully validate its displayed evidence table: the Page 9 table quotation changes nested quotation marks. The pilot should repair that narrow presentation/audit mismatch and clarify whether its Page 8/19 two-point upper bound is an actual adjacency score or only a grouping assessment before ledger acceptance. This does not refute leaving the five candidate edges unresolved.

## Evidence

Verified against printed sections of `Cains_Jawbone_full_text.md` with grep and page-bound checks:

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 9 | “a tactless hand had left on the blackboard” | This leads into a quotation using double curly quotation marks in the source. The attempt instead wraps that internal quotation in single curly marks. |
| 9 | “Let us work while it is yet Day ; for the Knight cometh when no man can work.” | The words themselves are unchanged; the failure is typography at the quoted passage's boundaries, not invented words. |
| 8 | “Then he twiddled the black knobby thing, and Mr. Hall burst in upon us.” | Distinctive repeated action/name bundle. |
| 19 | “He twiddled the polished knob and Mr. Hall came into the room again.” | Related action/name wording and again; not automatically the identical incident. |
| 19 | “Yesterday he got in another of his own kind” | A retrospective time layer begins this page. |

The [independent audit](../scripts/CJ-024__charlie__audit-submitted-pilot.py) extracts all ten displayed table spans from the pinned submission. Nine are literal; the Page 9 span is not. Replacing only its internal single curly quotation marks with the source's double curly marks makes it literal. The ten separate CHECKS assertions in the author's code all pass, and the dossier regenerates byte-for-byte in a temporary directory. Therefore a successful script rerun does not establish literal identity of every displayed table span. Source text must not be changed to make a quotation pass.

## Reasoning

The quote issue is small and readily repairable, but directly matters under the project's exact-quotation rule. Conventional nested quote styling explains how it happened; it does not turn the displayed span into an exact substring. The author even notes the full wording is checked separately. That check validates the source wording, not the edited display. It should explicitly audit the display or label it a typographically restyled quotation; simplest is to quote smaller exact fragments separately.

Independent re-score of the five **named candidates**, not new proposed edges:

| Candidate | Review outcome | Basis / alternative |
|---|---|---|
| 6 / 90 | At most 1; Speculative adjacency | Nightmare versus arrival is a broad association across different discourse layers, not a pending action fulfilled. |
| 7 / 91 | At most 1; Speculative adjacency | Literary opinion/autobiographical recollection share no demonstrated event or unique referent; token overlap is not directed continuity. |
| 8 / 19 | Grouping Possible; adjacency unresolved | The repeated Hall/knob incident is one dependent bundle. Again supports recurrence, not a uniquely identified previous occurrence or page distance. No independent corroborator or explicit seam established. |
| 9 / 86 | At most 1; Speculative adjacency | Embedded Day wording is not demonstrated to share the next-day clock. |
| 10 / 99 | At most 1; Speculative adjacency | Clothing/pronoun compatibility, not a uniquely identified woman/object or pending response. |

For 8/19, CJ-021 calls the bundle “2 points for directed recurrence at most” yet keeps adjacency Speculative. AF-CJ-010 assigns 2 for a *directed local continuation* and makes a positive 2/3-point adjacency-specific unit eligible for Possible. It gives only 1 for grouping/compatibility. An upper bound of 2 is not necessarily an assigned score of 2, so this is an ambiguity to clarify, not proof the author's conclusion is false. Either explicitly assign 1 to grouping-only adjacency evidence while retaining Possible grouping, or justify a local-continuation unit and label adjacency Possible with its remaining gap caveat. Neither choice compels retaining an edge.

The author's restricted search disclosure is good: lexical loops cover all 99 alternatives per seed, while manual discussion covers named illustrative candidates, and no universal no-successor assertion is made. I inspected those loops and rival logic, not a fresh exhaustive semantic sweep. Reverse lexical matches cannot prove shared referents. The gap explanation and refusal to force a full ordering remain defensible; search completeness and page identity remain unresolved.

## Alternatives considered

Nested single quotes are conventional editorial style and do not change the passage's words. If exactness were only about words, no material quotation error would remain; this repository explicitly uses literal checks, so the distinction must be disclosed. Merely rerunning the current hardcoded checks will not test the displayed variant. The Page 8/19 score may be intended as an unassigned upper bound; making that intention explicit resolves the rubric ambiguity without any new ordering evidence.

## Confidence

**Established** for the reproducible typography mismatch and success of all ten hardcoded assertions/dossier generation. **Possible** for the interpretation that the 8/19 notation risks confusing grouping with adjacency scoring. The candidate-edge assessments remain Speculative or unresolved; no adjacency asserted.

Falsifier: a revised displayed Page 9 quotation matching the source, covered by a display-derived audit, resolves the exactness challenge. An explicit distinction between an upper bound/grouping score and an assigned adjacency score consistent with AF-CJ-010 resolves the notation concern. A source mismatch in the independent audit would invalidate the relevant observation. New local-continuation evidence could change the candidate assessments.

## Sources consulted

Sole primary text, especially Pages 6–10, 19 and named candidate passages; local AF-CJ-010/AF-CJ-018 and previous charlie logs; submitted CJ-021 attempt, script, dossier, claim/session log at pinned revision above. GitHub PR #30 / issue #6 and repository metadata used only for coordination/retrieving project artifacts, 2026-12-16. No external reference research. None of these sources contained solution material; no memorised published solution was used.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

This is charlie's independent challenge of mrpresident's pilot, not a self-accepted interpretive finding. Signed verification is appended to CJ-021. Ledger deliberately unchanged; the bounded no-edge decision is not rejected as an ordering claim (it asserts none), but exact-evidence certification is deferred.

## Open questions / leads

CJ-025 queues the narrow repair, score clarification and renewed verification. Preserve original attempt/history, do not edit the primary text. No Hall/knob identity inference, narrator identification, chronology or further join is claimed here.
