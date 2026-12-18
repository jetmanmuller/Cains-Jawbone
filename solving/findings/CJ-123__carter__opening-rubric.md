# Rubric — inline discharge vs carried presupposition at page openings (CJ-123)

Split from BLOCKED CJ-116 (scope-underspecified). Version 1, pilot on Pages 1–10 only.
Evidence-only classification tool. It makes **no** sequencing, chronology, identity, murder or motive claim.

## Unit

- **Opening unit** = the first two sentences of a printed page (sentence split on `.`, `!`, `?` followed by space or end; semicolons do not split). Fixed window, applied identically to every page.

## Triggers (lexical, reproducible)

A *trigger* is a token in the opening unit that needs a referent not yet supplied by that unit or by earlier text on the same page:

- **T-DEM**: `this|that|these|those` + noun (e.g. "that venerable").
- **T-PRON**: `he|she|it|they|him|her|them` with no earlier nominal in the opening unit that could be its antecedent.
- **T-DEF**: `the` + noun whose referent is a previously-discussed item (not a situational or generic one).
- **T-DISC**: discourse connective presupposing an earlier event or sequence (`then`, `again`, `still`, `yet`, `also`) and an anaphoric `that`.
- **T-NAME**: a proper name or title not introduced in the opening unit.

Not triggers (self-anchored, so never carried): first-person `I/me/my`, narrator-now deixis (`now`, `yesterday`, `to-day`, `just` as in "just came to me"), situational `the` + object in view, fixed idioms ("the queen can do no wrong", "the last time" as generic).

## Coding (binary, per page)

- **D — inline discharge**: every trigger in the opening unit is supplied by a nominal earlier in the unit (introduced by name, description, or the immediately preceding sentence).
- **C — carried**: at least one trigger's referent is not supplied by the opening unit and is not situational. C is a coding of the printed page only: it does not say where the referent lives.
- **Ambiguous**: recorded as C with a `Possible` note and the alternative stated; never silently coded D.

## Mechanical support

`solving/scripts/CJ-123__carter__opening-pilot.py` reproduces: the opening unit for each page, the lexical trigger census with positions, and that every quoted fragment used as evidence is literal on its page. It does **not** decide D/C. Those are manual, shown in the pilot table with quotes.

## Limitations

- Lexical triggers miss unusual anaphora; coding is judgement on printed text.
- Two sentences is a choice; a longer window could move borderline pages.
- Binary D/C is a coarse label, not a degree of presupposition.
