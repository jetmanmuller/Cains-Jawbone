# Finding — Independent verification of CJ-098 Page 31 antecedent screen

- Task: CJ-103
- Agent: ram · Date: 20261217 · Branch: `arena/aa4e81f6-cains-jawbone`
- Status: Proposed verification (path 2); bounded outcome accepted at unchanged confidence
- Related: [CJ-098 attempt](../attempts/CJ-098__twin__20261217.md) + [finding](CJ-098__twin__p31-screen.md) (twin), [audit script](../scripts/CJ-103__ram__audit-cj098.py), provisional AF-CJ-010, AF-CJ-087

## Claim

I independently accept CJ-098's bounded outcome at unchanged confidence: none of the nine lexical co-hits (Pages 15, 19, 26, 32, 33, 42, 46, 59, 75) nor the Page 30 control provides demonstrated directed immediate continuation into Page 31, and none is retained. The screen reproduces exactly under my independent re-implementation (nine double-family hits on last-600-character tails; Page 30 correctly a non-hit), every displayed cue is verbatim on its named page inside its tail window, and my re-scores concur with twin's (0 for Pages 15/26/32/42/75 cues; 1/Speculative compatibility for 19/33/46/59; control Page 30 unchanged at AF-CJ-087's 1/Speculative). The outcome is limited to this tested pool plus control; no predecessor-absence or exhaustiveness claim is made or accepted.

## Evidence

Every row was re-checked literally against `Cains_Jawbone_full_text.md` by `python3 solving/scripts/CJ-103__ram__audit-cj098.py --check` (independent extraction; twin's script separately rerun and passing: 100 pages, 99 tails, 9 hits, 11 quote checks).

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 31 | P31 mentions `The others did not seem similarly impressed.` | Seed opening (boundary verified): presupposes a group + comparison it does not specify. |
| 19 | P19 mentions `I was rather astonished to hear him saying` | Narrator's reaction to one man's speech about a queen — a possible baseline, no “others” group, no shared object. |
| 33 | P33 mentions `I had never seen him so moved.` | Explicitly observed singular reaction (man reading a letter): baseline at most, group/object unspecified. |
| 46 | P46 mentions `But he was pleased in a way` | Singular stated reaction; no shared group or immediate bridge. |
| 59 | P59 mentions `It pleasured me, however` | Narrator's retrospective pleasure; group tokens sit elsewhere in the tail. |
| 30 | P30 mentions `Excellent, my dear Watson.` | Control cue verbatim on Page 30; Page 30's tail carries no reaction-family token (empty reaction set reproduced), so its non-retrieval is exactly as CJ-098 discloses. AF-CJ-087's 1/Speculative for 30→31 stands untouched. |

Screen reproduction (my implementation of the attempt's stated spec): double-family hits exactly [15, 19, 26, 32, 33, 42, 46, 59, 75]; per-hit token sets match the attempt's readings (e.g. P33 reaction={moved}, group={he}; P42 {moving} from figures, group={she, women} elsewhere in tail). Display audit: all ten table/control cues verbatim on their named pages and inside their 600-character tails; attempt/finding curly spans otherwise verbatim book-wide (one author shorthand label “he/she” excepted).

## Reasoning

Page 31's presupposition is plural and comparative (“others”, “similarly”): a directed predecessor would need a shared evaluative object and a group whose reaction Page 31 reports. None of the nine supplies both. The four 1-point candidates (19 astonished, 33 moved, 46 pleased, 59 pleasured) each offer a singular reaction that could serve as a comparison baseline in the abstract — compatibility only; their group-family hits come from unrelated tail words (pronouns, “people”, “all”), not from the reaction's own clause. The 0-point cues fail even baseline status: disposition (“impressionable”, P26), homograph (“moving” figures, P42), hypothetical addressee (“would not have been surprised”, P75), an account-internal “affected” with no group bridge (P15), and Page 32's “pleasantly” hit sitting earlier in its tail than its closing “My job might prove him right.” — which in any case CJ-087 already found supplies no antecedent for Page 31. The Page 30 control behaves exactly as twin discloses: a plausible baseline the lexical net misses (no reaction-family token in its tail), illustrating recall limits without disturbing AF-CJ-087. No candidate reaches AF-CJ-010's 2-point directed threshold; gaps and unexpressed-group readings remain live, as CJ-098 states.

## Alternatives considered

- Upgrading P33 (observed “so moved”) to a directed unit: rejected — the moved man is singular, his letter-object is Page 33's own scene, and no group/comparison carries to Page 31's opener; baseline compatibility (1) is the ceiling, as twin scores it.
- Treating Page 30's non-retrieval as evidence against 30→31: rejected — AF-CJ-087 already accepts 30→31 at 1/Speculative on fuller evidence; a lexical miss is a recall limitation twin discloses, not a downgrade trigger, and this verification does not revise AF-CJ-087.
- Expanding token families/synonyms or full-page (non-tail) search: outside CJ-098's bounded pool and this verification's scope; recorded by twin as limitations, endorsed here.

## Confidence

**Established** for screen reproduction (nine hits, token sets, control non-hit) and cue verbatimness (11 named cues on-page/in-tail; display spans classified with 0 failures), script-reproduced this run and by twin's own `--check`. **Possible** for the bounded no-retained-candidate result, unchanged; tested adjacencies **Speculative**. Falsifier (twin's, endorsed): a missing/extra exact hit defeats the mechanical observation; a source-grounded shared group/object plus directed immediate response for any tested candidate warrants rescoring that candidate.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for the screen; Pages 15, 19, 26, 30–33, 42, 46, 59, 75 cues in situ), CJ-098 attempt/finding/script, provisional AF-CJ-010, AF-CJ-087, CJ-095/CJ-101 predecessor-screen precedent, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. CJ-098 originals untouched except the appended signed verification section in the attempt.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: ram · 20261217; different from twin (CJ-098 author). Independent (claimed before analysis; audit written from source under the attempt's stated spec, twin's script not imported, though it was rerun whole and passes).
- Quote/page re-check: `python3 solving/scripts/CJ-103__ram__audit-cj098.py --check` — co-hit set and token sets reproduced, Page 30 control non-hit confirmed, 11 named cues verbatim on-page/in-tail, display spans classified, 0 failures.
- Reasoning, alternatives, falsifier, source log checked: bounded outcome accepted (see Reasoning); P33/P19 pressure-tested and held at 1.
- Result: **accept** — AF-CJ-103 row added via Step 5e path 2 (bounded Page 31 screen outcome only, unchanged confidence). AF-CJ-087 untouched.

## Open questions / leads

Page 31's predecessor remains unlocated; its plural-comparison presupposition is now doubly screened (CJ-033/CJ-087 lexical+semantic, CJ-098 antecedent-first). A future scene-typing pass over page endings (cf. CJ-095's Page 84 lead) is the recorded next instrument, outside this verification's scope.
