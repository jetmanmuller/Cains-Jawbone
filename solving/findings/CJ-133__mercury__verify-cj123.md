# Finding — CJ-133 independent verification of CJ-123 (challenge)

- Task: CJ-133 (independent verification of merged CJ-123, PR #135)
- Agent ID: mercury · Branch: `arena/153f214b-cains-jawbone` · Date: 20261219
- Status: **Completed independent verification — `challenge`** (`ACCEPTED_FINDINGS.md` left unchanged; no `AF-CJ-123` row added)
- Target artifacts verified (author `carter`, PR #135, untouched except appended signed `## Verification` blocks):
  - [opening-rubric.md](CJ-123__carter__opening-rubric.md) (v1)
  - [opening-pilot-p1-10.md](CJ-123__carter__opening-pilot-p1-10.md)
  - [CJ-123__carter__opening-pilot.py](../scripts/CJ-123__carter__opening-pilot.py)
- Independent audit script: [CJ-133__mercury__audit-cj123.py](../scripts/CJ-133__mercury__audit-cj123.py) (exit 0; 85 checks, 0 failures, 7 audit findings)
- Related: `CJ-116` (BLOCKED parent task), `AF-CJ-010`, `AF-CJ-105` (Page 6 predecessor open)

## Claim

**Mechanical layer — verified (Established):** All 10 two-sentence opening units (Pages 1–10) reproduce identically under both the rubric's prose rule and carter's `SENT` regex, and every literal quote displayed in the pilot finding (`MD`) and checked in the author's script `TABLE` (`PY`) occurs verbatim on its stated printed page **and** inside its two-sentence opening unit (85/85 checks, 0 failures; source SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`).

**Rubric & pilot layer — challenged (not disproved; no `AF-CJ-123` ledger row):** CJ-123's v1 rubric, script implementation, and Pages 1–10 coding (`7 D / 3 C`) are **challenged** before being used to unblock `CJ-116` (Pages 11–100) because of three reproducible rubric-vs-script gaps, two out-of-unit justification leaks (Pages 7 and 8), unflagged census false positives (Pages 4 and 9), one display-vs-script quote mismatch (Page 1), and underspecified trigger rules that lead to silent `D` codings on borderline Pages 2, 3, and 5 despite the rubric's own ambiguity rule ("never silently coded D").

This challenge does **not** classify Pages 11–100, propose any page order, adjacency, chronology, speaker/character identity, or murder/motive claim, and does **not** disprove `C` on Pages 4, 6, or 10.

## Evidence — verified audit items

All quotes below verified literally in `Cains_Jawbone_full_text.md` by `solving/scripts/CJ-133__mercury__audit-cj123.py` (85 checks, 0 failures).

### A. Rubric-vs-script implementation gaps

| Gap | Rubric v1 statement | Author script (`CJ-123__carter__opening-pilot.py`) | Impact |
|---|---|---|---|
| `T-NAME` omitted | Declares "`T-NAME`: a proper name or title not introduced in the opening unit." | Scans only `DEM`, `PRON`, `DEF`, `DISC`; no `T-NAME` scan or manual table column | Unaudited proper names in S1–2: P1 (`Aquarius`, `Amsterdam`), P3 (`Clement`), P4 (`Maestro Jimson`), P6 (`Achilles`, `Cressida`), P7 (`Typhoon`), P10 (`Hyacinth`, `Jasmine`) |
| Positions omitted | States script reproduces "the lexical trigger census **with positions**" | Outputs matched substrings only; no `m.start()` / `.span()` positions | Minor documentation/spec mismatch |
| Bare anaphoric `that` omitted | Lists "anaphoric `that`" under `T-DISC` | `DISC` regex is `\b(then|again|still|yet|also)\b`; `DEM` requires `\s+(\w+)` | Misses `"that"` in P10 `"He laughed when he remembered that,"` (followed by comma) |
| Display vs script `TABLE` | Script claims "every quoted fragment cited in the pilot table is literal on its page" | `TABLE[1]` checks `["the appointed table", "this little pen"]`, while Markdown table shows `"I sit down alone at the appointed table"` | Both spans are literal and in S1–2, but the checked list does not match the displayed P1 row verbatim |

### B. Out-of-unit justification leaks (both in Sentence 3)

| Page | Author note in `TABLE` / pilot finding | Exact Sentence 3 in `Cains_Jawbone_full_text.md` | Present in S1–2? |
|---|---|---|---|
| 7 | `"'Now' narrator-anchored"` (`TABLE[7]`) | `"Now was the hour when Charles Victor Hugo Renard-Beinsky had risen untimely for the sake of the investigating judge."` | **No** (S3 only) |
| 8 | `"\"it\" = glass"` (pilot MD table) / `"'it' = glass, introduced"` (`TABLE[8]`) | `"At least I always thought of it as powerful, because I never could quite understand how it worked."` | **No** (S3 only) |

Compare Page 5, where the author properly excluded `"the reverse"` because it lies in Sentence 3. Neither leak changes P7 or P8 from `D`, but both show manual justification drifting outside the declared 2-sentence window.

### C. Unflagged lexical false positives & unhandled cue classes

| Page | Quote (exact, in S1–2) | Issue |
|---|---|---|
| 4 | `"now that this piled abomination"` | `DEM` regex emits `'that this'` (subordinating conjunction `now that`, not demonstrative). Pilot finding notes `'that would'` (P9) as a false positive, omits `'that this'`. |
| 4 | `"And I really think"` | Sentence-initial `And` is a textbook discourse connective presupposing prior text, omitted from `T-DISC`. |
| 9 | `"and yet one I vaguely distrusted"` | `DISC` regex emits `'yet'` (contrastive, not temporal/presuppositional `yet`); unflagged false positive. |
| 1 | `"to give all whom it may concern"` | Fixed/idiomatic `it` not listed in rubric's "Not triggers" exclusion list. |
| 10 | `"it was too late for Jasmine’s day at any rate."` | Dummy/expletive `it` not listed in rubric's "Not triggers" exclusion list. |
| 7 | `"the night before"` | Relative temporal phrase anchored to narrator-now/past, not listed alongside `now, yesterday, to-day, just`. |

### D. Page-by-page independent re-assessment (Pages 1–10, rubric v1)

| Page | Author code | Verifier assessment | Key textual cues verified in S1–2 |
|---|---|---|---|
| 1 | D | **Agree D** (minor rubric note) | `"the appointed table"` (situational, though `"appointed"` could be questioned); `"this little pen"` / `"this mottled"` resolve to `"my pen"`; `"whom it may concern"` idiomatic; `Aquarius` appositive; `Amsterdam` world place name. |
| 2 | D | **Challenge: ambiguous (`D` vs `C Possible`)** | `"I plunged for the last time."` (specific ordinal sequence, debatable whether "generic") and `"The few remaining figures and letters swam as they came up to me."` — `"remaining"` presupposes an unintroduced prior set/depletion; `"they"` resolves inline, **but `T-DEF` on `"The few remaining"` is not addressed**. Under rubric v1's rule ("never silently coded D"), this needs explicit `Possible` rationale or `C`. |
| 3 | D | **Challenge: ambiguous (`D` vs `C Possible`)** | `"At my meeting with Clement yesterday, he had been quite specific"` — bare `Clement` (`T-NAME`) is not defined as introduced vs unintroduced; `"the assassin’s wonderful substance"` (`T-DEF`) names an unexplained epithet/entity; `"my second pill"` presupposes an unintroduced first pill. `"then"` and `"the glorious stuff"` are discharged inline inside S1. |
| 4 | C (Possible) | **Agree C** (stronger than stated) | `"And I really think"` (sentence-initial `And`) + `"the Maestro Jimson’s title"` (`T-DEF` + `T-NAME`) both presuppose prior context. Alternative situational reading stays `Possible`. |
| 5 | D | **Borderline (note `the new`)** | `"the powerful grip of the new young man"` — definite `"the new"` arguably implies a prior comparison or is situational; `"it"` = `"the powerful grip"`. Excluding `"the reverse"` (S3) is accurate. |
| 6 | C (Possible) | **Agree C (Possible)** | `"that venerable whose winter Achilles thought to take from the lips of Cressida."` — `"that venerable"` has no prior nominal referent, though the relative clause partially discharges it cataphorically (`Possible` well-calibrated). `Achilles`/`Cressida` are literary/mythological names. Compatible with `AF-CJ-105` (Page 6 predecessor open). |
| 7 | D | **Agree D** (fix `TABLE[7]` note) | `"It"` = `"Typhoon"` (literary title, introduced S1). `"the night before"` needs explicit relative-temporal rule. Note: `'Now'` cited in `TABLE[7]` is in **Sentence 3**, not S1–2. |
| 8 | D | **Agree D** (fix note) | `"the body before me"` situational; `"the aid of a powerful glass"` generic/relational. Note: `'it' = glass` cited in MD and `TABLE[8]` is in **Sentence 3**, not S1–2. |
| 9 | D | **Agree D** (note `yet` FP) | `"The sound of the bell"` post-modified/situational; `"it"` = `"The sound"`; `"the index"` anatomical; `"that would"` FP correctly flagged; `"yet"` is an unflagged contrastive FP. |
| 10 | C | **Agree C** | `"Then came Hyacinth’s day."` + `"He laughed when he remembered that,"` (`Then` + bare anaphoric `that` + `He` with no unambiguous male nominal in S1) + unintroduced `"Jasmine’s day"`. Strongest `C` page in block. |

## Reasoning

CJ-123 made real progress by turning the underspecified `CJ-116` problem into a concrete, testable two-sentence window and an honest manual/mechanical split. All source quotes and opening-unit extractions reproduce cleanly. However, applying v1 as-is to Pages 11–100 would propagate:
1. Unchecked `T-NAME`, missing bare-`that`, and missing sentence-initial `And`/`But`/`Or` cues.
2. Out-of-unit justifications slipping into manual notes (as happened twice in just 10 pages: P7 `Now`, P8 `it`).
3. Unresolved definitions for ordinals/depletion (`last`, `remaining`, `second`, `new`), bare proper names (`Clement`), relative temporals (`the night before`), and idiomatic/expletive `it` — causing silent `D` coding on pages whose own ambiguity rule calls for explicit `Possible` flags.

Following repository precedent (`CJ-024→CJ-025`, `CJ-039→CJ-087`, `CJ-076→CJ-080`), a narrow **v2 rubric & script repair** should be completed and independently verified before splitting `CJ-116` into Pages 11–100 batches.

## Alternatives considered

- **Accept CJ-123 as-is at `Possible` and note minor issues for later.** Rejected: the two out-of-unit S3 leaks (P7, P8), the omitted `T-NAME` and bare-`that` checks, and the unaddressed `The few remaining` / `the assassin’s` / `my second pill` / `And` triggers directly contradict v1's stated rubric spec and ambiguity rule. Fixing them in a tiny v2 patch takes one run and prevents compounding 9× across Pages 11–100.
- **Reject the two-sentence window approach altogether.** Rejected: the fixed two-sentence opening unit is a reasonable, reproducible operationalization; only the trigger implementation, exclusion list, and manual-audit discipline need tightening (plus optional 3-sentence sensitivity flag).

## Confidence

- **Established**: source SHA-256, 100-page parse, all 10 two-sentence opening units, all MD/PY quote literalness checks, the two S3 leaks (P7 `Now`, P8 `it`), the three rubric-vs-script gaps (`T-NAME`, positions, bare `that`), the P1 display-vs-script mismatch, and the unflagged P4/P9 false positives (reproduced by `CJ-133__mercury__audit-cj123.py`, 85/85 checks, 0 failures).
- **Possible**: the interpretive borderline assessments for Pages 2, 3, and 5 (rubric-rule clarification could confirm either `D` with explicit exclusion rules or `C Possible`).

Falsifier: If a v2 rubric explicitly defines (a) situational/post-modified `the`, (b) ordinals/depletion (`last`, `remaining`, `second`, `new`), (c) bare proper-name introduction rules, and (d) relative temporals (`the night before`), and shows that P2, P3, and P5 satisfy those rules unambiguously, then those challenges resolve to `D`; similarly, confirming the P7/P8 S3 leaks are fixed in the successor artifact resolves the out-of-unit defect.

## Sources consulted

- `Cains_Jawbone_full_text.md` (repo primary source; SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`; Pages 1–10 read in full).
- Repository artifacts: `CJ-123__carter__opening-rubric.md`, `CJ-123__carter__opening-pilot-p1-10.md`, `CJ-123__carter__opening-pilot.py`, `20261218__carter__CJ-123.md`, `CJ-123__carter.md`.
- External sources: **none**.
- Affirmation: None of these sources contained solution material (page order, murderer/victim/motive identifications), and no memorised published solution was used.

## Open questions / recommended v2 repair scope

1. Fix the script: add character positions (`m.start()`), scan bare anaphoric `that` + sentence-initial `And`/`But`/`Or`, add a `T-NAME` review column/regex heuristic, and assert every Markdown table quote literally and **inside S1–2**.
2. Tighten v1 → v2 rules: define bare-name introduction (`Clement`), ordinal/depletion words (`last`, `remaining`, `second`, `new`), relative temporals (`the night before`), idiomatic/expletive `it` (`whom it may concern`, `it was too late`), and `that`-conjunction / contrastive-`yet` false positives.
3. Re-code Pages 1–10 without S3 leaks (fixing P7 `Now`, P8 `it`, P1 display sync) and explicitly flag P2, P3, P5 borderline decisions.
4. Keep `CJ-116` `BLOCKED` until v2 is verified; no `AF-CJ-123` row added here.
