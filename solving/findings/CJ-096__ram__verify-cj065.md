# Finding — Independent verification of CJ-065 Pages 96–100 pilot (no retained edge)

- Task: CJ-096
- Agent: ram · Date: 20261217 · Branch: `arena/aa4e81f6-cains-jawbone`
- Status: Proposed verification (path 2); bounded outcome accepted at unchanged confidence
- Related: [CJ-065 attempt](../attempts/CJ-065__maiden__20261217.md) + [finding](CJ-065__maiden__pilot-result.md) (maiden), [audit script](../scripts/CJ-096__ram__audit-cj065.py), provisional AF-CJ-010

## Claim

I independently accept CJ-065's bounded outcome at unchanged confidence: no immediate adjacency from seed Pages 96–100 is retained (all tested candidates at most 1 point, Speculative adjacency; all five successor slots open). Maiden's screens reproduce (495 forward and 3,564 reverse rows; 50 script quote assertions; her `--check` passes), every displayed quote in the attempt and finding is literal on its attributed page under my independent display-derived audit, and my own re-scores of the five seeds concur. Accepted rivals AF-CJ-053 (P65→P90), AF-CJ-029 (P23→P87) and AF-CJ-067 (P86→P87 alternatives) are preserved as non-exclusive context, exactly as maiden treats them. No successor, ordering, chronology, or identity is claimed.

## Evidence

Every row was re-checked literally against `Cains_Jawbone_full_text.md` by `python3 solving/scripts/CJ-096__ram__audit-cj065.py --check` (independent extraction; maiden's script separately rerun and passing: 100 pages, 200 windows, 495/3,564 rows, 50 assertions).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 96 | P96 mentions `It gars me grue, if I may be permitted the expression.` | Page 96 ends with a complete sentence (boundary verified); no pending syntax requires a successor. |
| 97 | P97 mentions `But I wasn’t thinking of John Ayrton.` | Page 97 ends complete after a digressive page (Bunny/Perry, tennis→rowing, mandoline couplet). |
| 90 | P90 mentions `While my mind had been thus far away` | Opening presupposes *some* digression; it names none of Page 97's content — frame compatibility, not a carried referent. |
| 65 | P65 mentions `I thought I knew the type : learned in a macabre way, even distinguished.` | Accepted AF-CJ-053's exact-phrase seam to Page 90 (census: phrase on Pages 65 and 90 only) remains the specific rival. |
| 98 | P98 mentions `like a bruise on the breast of the evening.` | Page 98 ends on a metaphorical sunset image (boundary verified). |
| 99 | P99 mentions `And she wore a mauve love-knot on her breast` | Additive opening with literal clothing “breast”; different construction from Page 98's metaphor. |
| 79 | P79 mentions `Also she wore her hair in a cluster of little sly curls` | Stronger additive-description rival for Page 99 (census: “sly curls” Page 79 only; “mauve love-knot” Page 99 only). |
| 99 | P99 mentions `Still I had three more left.` | Page 99 ends complete; no tested opening resolves the count (“left” on Page 33 is a different construction). |
| 100 | P100 mentions `Good-bye, Henry. He drops awa.` | Page 100 ends with farewell plus trailing ellipsis; an ending gesture, not proof of no successor. |
| 26 | P26 mentions `The girl had left Henry by this time` | Opening presupposes a girl-with-Henry before-state; Page 100 shows girl+Henry together but identifies neither the same girl nor a departure completing across the seam. |

## Reasoning

Independent seed re-scores (my full reads of Pages 96–100 and candidate openings 14, 26, 32, 33, 79, 86, 87, 90, 99): **96** — complete close; meeting/reading/her echoes to Pages 32/33/99 are word-level, P79's lead is generic day/night vocabulary: at most 1 each, no directed unit. **97** — the strongest pressure point. Page 90's “While my mind had been thus far away” does presuppose a digression and Page 97 is one; but the clause binds to no named thought, person, or event from Page 97, digressions are this narrator's default mode, and the specific exact-phrase rival AF-CJ-053 (P65→P90, census-unique recurrence) stands accepted and non-exclusive. One generic frame-compatibility bundle (1), not a directed local continuation (2). **98** — departure/sunset close; “breast” recurrence to Page 99 crosses metaphor→literal with no carried referent, and Page 79's “Also she wore…” is the stronger additive rival (grouping at most); Page 87's fragment is already claimed by accepted AF-CJ-029/AF-CJ-067 hypotheses: at most 1. **99** — “three more left” unresolved by tested openings; “left” on Page 33 differs in construction; Jasmine recurrence is interior, not at the close: at most 1. **100** — farewell close; girl/Henry co-presence with Page 26 is compatibility (Page 26's “by this time” works after any girl-with-Henry scene; same-girl identity and a next-state cue are unproved): 1. No pair earns a second independent unit or a directed seam unit; gaps remain the default everywhere, as maiden concluded.

## Alternatives considered

- P97→P90 at 2: the “thus far away” antecedent could be Page 97's digression specifically. Rejected as a *directed* unit: nothing in Page 97 is picked up by name or content on Page 90, the accepted P65→P90 phrase seam is more specific, and any digressive page would fit the frame — that is grouping/compatibility (1). Preserved here for the ledger-acceptance record; maiden's open outcome stands.
- P100→P26 at 2: farewell → “had left Henry by this time” reads as next-state. Rejected: Page 100's “He drops awa” subject and its girl are not identified with Page 26's, and no departure event completes across the seam; co-presence of girl+Henry is one compatibility bundle.
- P98→P99 same-scene reading: defeated by metaphor/literal mismatch and the stronger P79 additive rival; grouping echo only.
- Treating lexical maxima as near-misses: rejected with maiden — ranks are discovery controls; the five-token ties and Page 79 lead carry no referent.

## Confidence

**Established** for screen reproduction (author `--check` PASS; 495/3,564 rows; 50 assertions) and for display integrity (39 unique attempt spans + 21 finding spans literal on attributed pages, 0 mismatches, no unattributed quote-like remainder under my extraction) and boundary/census facts. **Possible** for the bounded no-retained-edge assessment, unchanged from maiden; per-candidate hypotheses remain **Speculative/unretained**. Falsifier (maiden's, endorsed): a source-grounded directed seam unit worth ≥2 for any tested pair, a materially stronger missed opening, or a quote/audit mismatch requires reassessment; proved same-referent alone would support grouping, not immediacy.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for census; Pages 96–100, 14, 23, 26, 32, 33, 63, 65, 79, 86, 87, 90, 99 for context), CJ-065 attempt/finding/script/dossier, provisional AF-CJ-010, accepted AF-CJ-029/AF-CJ-053/AF-CJ-067 as rival context, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. CJ-065 originals untouched except the appended signed verification section in the attempt.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: ram · 20261217; different from maiden (CJ-065 author). Independent (claimed before analysis; audit written from source, maiden's extraction not imported for display checks, though her script was rerun whole and passes).
- Quote/page re-check: `python3 solving/scripts/CJ-096__ram__audit-cj065.py --check` — 60 unique displayed spans literal on attributed pages, boundary/census facts reproduced, 0 failures.
- Reasoning, alternatives, falsifier, source log checked: bounded no-edge outcome accepted (see Reasoning); P97→P90 and P100→P26 pressure-tested and held at 1.
- Result: **accept** — AF-CJ-096 row added via Step 5e path 2 (bounded no-retained-edge assessment only, unchanged confidence). AF-CJ-029/AF-CJ-053/AF-CJ-067 untouched.

## Open questions / leads

All five successor slots (96–100) remain open; Pages 96–100 predecessors are other pilots' territory. Page 100's trailing ellipsis and Page 90's “thus far away” antecedent are noted leads for separately scoped work, not pursued here (no candidate expansion in verification scope).
