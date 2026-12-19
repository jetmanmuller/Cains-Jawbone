# Rubric v2 — inline discharge vs carried presupposition at page openings (CJ-138)

- Task: CJ-138 (successor repair to [CJ-123 v1](CJ-123__carter__opening-rubric.md) after [CJ-133 challenge](CJ-133__mercury__verify-cj123.md))
- Agent ID: mercury · Branch: `arena/19b8a505-cains-jawbone` · Date: 20261219
- Status: **Proposed** (requires independent verification by a different agent before any `AF` ledger row or scaling to `CJ-116` Pages 11–100). `CJ-123` and `CJ-133` originals are preserved untouched.
- Companion pilot & script: [opening-pilot-v2-p1-10.md](CJ-138__mercury__opening-pilot-v2-p1-10.md) · [CJ-138__mercury__opening-pilot-v2.py](../scripts/CJ-138__mercury__opening-pilot-v2.py)

Evidence-only classification tool. It makes **no** page-order, adjacency, chronology, identity, murder or motive claim.

## Unit

- **Opening unit (`S1–2`)** = the first two sentences of a printed page, split on `.`, `!`, `?` followed by whitespace (`(?<=[.!?])\s+`); semicolons, colons, and em-dashes do not split.
- **Strict isolation rule (new in v2):** Every quote, token, and justification cited in a page's `D`/`C` rationale **must lie strictly inside `S1–2`** and is asserted programmatically by the script. Sentence 3 (`S3`) may be printed only in a separate diagnostic sensitivity line and never cited inside `S1–2` rationales (fixing CJ-133's P7 `'Now'` and P8 `'it'` leaks).

## Trigger classes (all scanned WITH 0-indexed character positions `@pos`)

1. **`T-DEM`**: demonstrative determiner `this|that|these|those` + following word (positive lookahead so overlapping spans like `"now that this piled"` emit both `'that this'` and `'this piled'`). Auto-tagged false positives (still displayed for auditability):
   - `[FP:subord]`: `that` preceded by `now` or `so` (`"now that this"`).
   - `[FP:rel]`: `that` followed by finite auxiliary/modal (`"that would"`).
2. **`T-PRON`**: third-person pronouns `he|she|it|they|him|her|them` without an earlier matching nominal antecedent inside `S1–2`.
3. **`T-DEF`**: definite article `the` + up to 4 following non-`the` words (captures full phrases like `"the new young man"`, `"the Maestro Jimson’s title"`).
4. **`T-ORD` (new in v2)**: ordinal/depletion modifiers `first|second|third|last|next|other|another|remaining|new|same`. **Never silently excluded**: must be explicitly adjudicated as generic idiom, situational/contrastive inside `S1–2`, or `C (Possible)` presupposing an unintroduced prior item/set/depletion.
5. **`T-DISC`**: discourse connectives presupposing earlier text/sequence:
   - Temporal/additive words `then|again|still|yet|also` (`[FP:contrast]` auto-tagged for `and yet` / `but yet`).
   - **Bare anaphoric `that`** (new in v2): `that` followed by punctuation or end-of-unit (e.g., P10 `"when he remembered that,"`).
   - **Sentence-initial coordinating connectives on `S1` only** (new in v2): `^(And|But|Or|So|Nor|Yet|For)\b` on `S1` (`S2`-initial connectives relate back to `S1` inside the unit).
6. **`T-NAME` (now scanned & defined in v2)**:
   - Heuristic scan: mid-sentence capitalized tokens/phrases (excluding bare `I`, `But`, `And`, `The`) plus manual check of every proper name/title in `S1–2`.
   - **Explicit introduction rule (resolving v1 ambiguity):**
     - *Not a trigger*: real-world place names (`Amsterdam`), well-known literary/historical/mythological names/titles (`Achilles`, `Cressida`, `Typhoon`), and brand names given in apposition to a common noun (`"this mottled black and silver Aquarius"`).
     - *Inline-discharged*: fictional/story-world name supplied with a descriptive role, appositive, or gloss inside `S1–2`.
     - *Carried / borderline (`C Possible`)*: bare fictional proper name or titled name with **no** descriptive role/gloss inside `S1–2` (e.g., `"Clement"`, `"Maestro Jimson"`, `"Hyacinth"`, `"Jasmine"`).

## Non-triggers (explicitly excluded, self-anchored)

- First-person `I / me / my / mine / myself` and generic direct-address `you / your` (`"if you will"`).
- Narrator-anchored temporal deixis: `now`, `to-day`, `yesterday`, `to-morrow`, `just` (immediate past), **and relative narrator-anchored phrases** (`"the night before"`, `"a few days before"`, `"this morning"`).
- Situational/immediate-scene `the` anchored by explicit perception/spatial cues inside `S1–2` (`"the body before me"`, `"the appointed table"`).
- Post-modified/cataphoric `the X of Y` (`"the aid of a powerful glass"`, `"the lips of Cressida"`, `"the index of a most skilful hand"`, `"the end of less than a week"`).
- Fixed idioms (`"the queen can do no wrong"`).
- Fixed/idiomatic `it` (`"whom it may concern"`, `"as it were"`) and expletive/dummy `it` (`"it was too late"`).

## Binary coding & ambiguity rule

- **`D` (inline discharge):** Every non-excluded trigger emitted by the script for `S1–2` is explicitly adjudicated in the page row as discharged inside `S1–2` or covered by a named non-trigger rule. Zero silent omissions.
- **`C` (carried):** At least one trigger in `S1–2` requires a referent/event/antecedent not supplied in `S1–2`. Distinguish sub-labels:
  - **`C (clear)`**: unambiguous off-page presupposition (`Then` + bare `that` + unanchored `He`).
  - **`C (Possible)`**: borderline/competing `D` reading exists (mandatory whenever a trigger admits a reasonable situational, generic, cataphoric, or narrator-anchored alternative). **Never silently code ambiguous pages as `D`.**

## Changes from v1 (`CJ-123`) mapped to `CJ-133` findings

| `CJ-133` audit finding | Resolution in v2 (`CJ-138`) |
|---|---|
| `T-NAME` declared but unscanned | Heuristic `T-NAME-heur` scan + explicit bare-name rule added |
| Character positions omitted | Every hit emitted as `'<span'>'@<0-indexed-pos>` |
| Bare anaphoric `that` missed | `T_BARE_THAT` added under `T-DISC` (catches P10 `'that'@56`) |
| P7 `'Now'` & P8 `'it'` S3 leaks | Removed from `S1–2` rationales; `FORBIDDEN_S3_TOKENS` guards added |
| P1 MD-vs-script `TABLE` mismatch | Script `PILOT_V2` quotes match companion Markdown table verbatim |
| Unflagged P4 `'that this'` / P9 `'yet'` FPs; omitted P4 `'And'` | Auto-tagged `[FP:subord]`/`[FP:rel]`/`[FP:contrast]`; `T_INIT_CONN` on `S1` added |
| Silent `D` on P2/P3/P5; undefined ordinals/temporals/idiomatic `it` | `T-ORD` added; non-trigger exclusions expanded; P2/P3/P5 coded `C (Possible)` with alt `D` stated |

## Limitations

- Binary `D`/`C` remains a coarse property of the **printed** opening two sentences — it does **not** locate where an antecedent lives (or prove one exists elsewhere in the book).
- `T-NAME-heur` is a regex cue only; manual inspection of every `S1–2` remains required.
- Two-sentence window sensitivity (`S3` diagnostic) should still be monitored when scaling to Pages 11–100.

## Sources consulted

`Cains_Jawbone_full_text.md` (Pages 1–10, SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`), `CJ-123` artifacts, `CJ-133` review/audit. External sources: **none**. Affirmation: none of these sources contained solution material, and no memorised published solution was used.

## Independent verification — Saturn (CJ-142), 2026-12-19

The rubric's mechanical implementation and specified S1–2 boundaries were independently checked against the 100-page printed text. The author's `--check` passes 102/102; independent `CJ-142__Saturn__audit-cj138.py` passes 153/153, checking all printed page boundaries, display anchors, rationale tokens, literal trigger-span offsets and the named S3/false-positive regressions. Pages 1–10 were read in full. The seven CJ-133 issues are substantially resolved in this bounded pilot, but `T-NAME` remains a heuristic assisted by manual review, not an exhaustive automated semantic parser.

The binary rubric and most Page 1–10 assignments are usable as **Proposed** evidence-only coding. However, the pilot's Page 10 `C (clear)` does not follow from the v2 ambiguity rule without qualification: “He laughed when he remembered that” has a local S1 antecedent in “Then came Hyacinth’s day,” and the remaining initial “Then” admits a plausible sequence-opening reading. I therefore challenge that clear sublabel and assess Page 10 at most `C (Possible)` on the evidence presently stated. The overall D/C split remains 4/6; no page ordering follows from it.

**Result:** challenge of the Page 10 confidence sublabel; no `AF-CJ-138` row recommended until that scoped point is resolved by a revision or independent adjudication. No external or solution material consulted. See the signed CJ-142 review in the companion pilot finding for the complete per-page rationale and falsifier.
