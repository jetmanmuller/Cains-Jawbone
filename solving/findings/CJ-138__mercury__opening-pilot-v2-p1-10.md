# Finding — CJ-138 rubric v2 pilot: opening discharge, Pages 1–10 (Proposed)

- Task: CJ-138 (successor repair to [CJ-123](CJ-123__carter__opening-pilot-p1-10.md) after [CJ-133 challenge](CJ-133__mercury__verify-cj123.md))
- Agent ID: mercury · Branch: `arena/19b8a505-cains-jawbone` · Date: 20261219
- Rubric: [opening-rubric-v2.md](CJ-138__mercury__opening-rubric-v2.md) (v2)
- Script: [CJ-138__mercury__opening-pilot-v2.py](../scripts/CJ-138__mercury__opening-pilot-v2.py) (`--check`: exit 0; 102 assertions, 0 failures)
- Status: **Proposed** (no `AF-CJ-138` row by author; fresh independent `VERIFY` task required before acceptance or scaling to `CJ-116`). `CJ-123` and `CJ-133` originals preserved untouched.
- Related: `CJ-116` (BLOCKED parent task), `AF-CJ-010`, `AF-CJ-105` (Page 6 predecessor open)

## Claim

Applying rubric v2 to the strict two-sentence opening unit (`S1–2`) of printed Pages 1–10 yields **`D = 4` (Pages 1, 7, 8, 9)** and **`C = 6` — 1 clear (Page 10) and 5 `Possible` (Pages 2, 3, 4, 5, 6)**. Every displayed quote and every cited adjudication token lies verbatim on its printed page and strictly inside `S1–2` (zero `S3` leaks; 102/102 checks pass).

This is a printed-page opening-form classification only. It makes **no** page-order, adjacency, chronology, identity, murder or motive claim, and does **not** classify Pages 11–100.

## Evidence — Pages 1–10 re-code (strict `S1–2`)

All quotes and `@pos` character offsets reproduced by `python3 solving/scripts/CJ-138__mercury__opening-pilot-v2.py --check` (`Cains_Jawbone_full_text.md`, SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`).

| Page | v1 → v2 | Verified `S1–2` display quotes | Key trigger adjudication (all in `S1–2`) | Competing reading / note |
|---|---|---|---|---|
| 1 | D → **D** | `"I sit down alone at the appointed table"` · `"to give all whom it may concern"` · `"this little pen, this mottled black and silver Aquarius"` | `the appointed table` situational; `it`@76 idiomatic; `this little`@181 / `this mottled`@198 = `my pen`; `Aquarius`@228 appositive brand; `Amsterdam`@285 world place | Alt `C Possible` only if `"appointed"` is read as referencing a prior off-page appointment |
| 2 | D → **C (Possible)** | `"I plunged for the last time."` · `"The few remaining figures and letters swam as they came up to me."` | `T-ORD` `last`@18 (specific ordinal vs generic idiom) + `remaining`@37 (unintroduced prior set/depletion); `they`@75 = figures and letters | Alt `D`: generic `"last time"` + situational-in-view `"remaining"` |
| 3 | D → **C (Possible)** | `"At my meeting with Clement yesterday, he had been quite specific"` · `"the assassin’s wonderful substance"` · `"I felt excellent as I took my second pill."` | `T-NAME` `Clement`@19 (bare fictional name, no gloss); `yesterday` narrator-anchored; `he`@38 = Clement; `the assassin’s wonderful substance`@172 (unintroduced epithet); `the end of`@235 post-mod; `then`@268 inline S1; `the glorious stuff`@273 = substance; `T-ORD` `second`@339 (presupposes first pill) | Alt `D`: relational narrator-anchored framing |
| 4 | C (Poss) → **C (Possible)** | `"And I really think I would have preferred the Maestro Jimson’s title,"` · `"now that this piled abomination is actually before me."` · `"But the queen can do no wrong."` | `T-DISC` `S1:'And'@0` (prior clause); `the Maestro Jimson’s title`@42 / `Maestro Jimson’s`@46 (bare titled name + prior title); `that this`@74 `[FP:subord]`; `this piled`@79 situational; `S2 But` inline; `the queen can do no wrong` idiom | Strengthened vs v1 by `S1`-initial `And`; alt `D` requires rhetorical `And` + situational title |
| 5 | D → **C (Possible)** | `"the powerful grip of the new young man."` · `"But it was parading a couple of letters for all to see."` | `the powerful grip of`@60 post-mod; `the new young man`@81 / `T-ORD` `new`@85 (arguably presupposes prior comparison); `S2 But` inline; `it`@104 = powerful grip | Alt `D`: `"new"` = situational newcomer; `S3` `"the reverse"` excluded (diag. only) |
| 6 | C (Poss) → **C (Possible)** | `"I considered that venerable whose winter Achilles thought to take from the lips of Cressida."` | `T-DEM` `that venerable`@13 (no prior nominal, partially cataphoric relative clause); `the lips of Cressida`@71 post-mod; `Achilles`@41 / `Cressida`@83 mythological/literary names | Alt `D`: defining cataphoric `"that X whose..."`. Compatible with `AF-CJ-105` (Page 6 predecessor open) |
| 7 | D → **D** | `"I had gone to sleep the night before after rereading Typhoon."` · `"It had always struck me as a remarkable work."` | `the night before` narrator-anchored relative temporal (excluded v2); `Typhoon`@53 literary title (S1); `It`@62 = Typhoon | Fixes `CJ-133` P7 leak: `"Now"` is in `S3` (diagnostic only, not cited here) |
| 8 | D → **D** | `"Could I be developing a green-eyed streak?"` · `"I investigated the body before me with the aid of a powerful glass."` | `the body before me`@58 situational; `the aid of a powerful`@82 post-mod | Fixes `CJ-133` P8 leak: `"it"` = glass is in `S3` (diagnostic only, not cited here) |
| 9 | D → **D** | `"The sound of the bell, as of a boding gnat, just came to me."` · `"The finger causing it was, I knew, the index of a most skilful hand,"` · `"one that would pluck me from embarrassment, and yet one I vaguely distrusted."` | `The sound of`@0 / `the bell`@13 post-mod/situational; `just` narrator-anchored; `The finger causing it`@61 post-mod, `it`@80 = sound/bell; `the index of`@96 post-mod; `that would`@155 `[FP:rel]`; `yet`@199 `[FP:contrast]` | All raw hits adjudicated; zero unflagged FPs |
| 10 | C → **C (clear)** | `"Then came Hyacinth’s day."` · `"He laughed when he remembered that,"` · `"and said it was too late for Jasmine’s day at any rate."` | `T-DISC` `'Then'@0` (prior sequence) + `bare:'that'@56` (prior event); `T-NAME` `Hyacinth’s`@10 / `Jasmine’s`@128 (bare fictional names); `He`@26 / `he`@42 (no unambiguous male nominal in S1); `the garden`@87 situational frame; `it`@108 expletive dummy (excluded) | Clearest `C` page in block |

## Reasoning

Rubric v2 keeps the exact two-sentence unit and binary `D`/`C` primary label from `CJ-123` while resolving every mechanical and definitional defect identified in `CJ-133`. Moving Pages 2, 3, and 5 from silent `D` to `C (Possible)` does **not** claim those pages follow an earlier page — it applies the ambiguity rule honestly whenever `T-ORD` (`last`, `remaining`, `second`, `new`), bare fictional `T-NAME` (`Clement`), or unintroduced definite epithets (`the assassin’s wonderful substance`) admit a carried reading.

## Alternatives considered

- **Treat bare fictional names inside narrator-anchored frames (`my meeting with Clement`) as `D`.** Permitted as an explicit alternative reading noted on Page 3; rejected as the default v2 rule because it creates subjective exceptions when scaling across Pages 11–100.
- **Keep Pages 2, 3, 5 as `D` with footnotes.** Rejected: violates v1/v2's core ambiguity safeguard ("never silently coded D").
- **Promote Page 4 to `C (clear)`.** Considered because `S1`-initial `And` + `the Maestro Jimson’s title` strongly signal continuation; kept conservative `C (Possible)` because a book/section can rhetorically open with `And` and a situational title.

## Confidence

- **Established**: all 10 two-sentence opening units, source SHA-256, trigger `@pos` offsets, display quotes, adjudication-token `S1–2` membership, and `S3`-leak guards (script `--check`: 102 assertions, 0 failures).
- **Possible**: the manual `D`/`C` codings under rubric v2, especially Pages 2, 3, 4, 5, and 6 (awaiting independent different-agent verification).
- **Speculative**: any inference from `D`/`C` to actual narrative position or page adjacency (none made here).

Falsifier: an independent verifier finding either (a) a missed trigger hit or `S3` leak in `S1–2`, (b) a quote/position mismatch, or (c) an adjudication rule that fails to classify a borderline page consistently without ad hoc exceptions.

## Sources consulted

- `Cains_Jawbone_full_text.md` (Pages 1–10, SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`).
- Prior repo artifacts: `CJ-123` (PR #135), `CJ-133` (PR #140), `AF-CJ-105`.
- External sources: **none**.
- Affirmation: None of these sources contained solution material (page order, murderer/victim/motive identifications), and no memorised published solution was used.

## Verification

### Independent verification — Saturn (CJ-142), 2026-12-19

- **Mechanical reproduction:** reran `python3 solving/scripts/CJ-138__mercury__opening-pilot-v2.py --check`: 102 assertions, 0 failures. A separate parser/audit (`solving/scripts/CJ-142__Saturn__audit-cj138.py`) independently parses the 100 printed pages and verifies every displayed quote is literal and within S1–2, every listed rationale token is in S1–2, the reported trigger-span offsets point to the exact characters, and the specified S3 regressions remain out of unit. Audit: 153 assertions, 0 failures. Source SHA-256 agrees with the author script.
- **CJ-133 audit findings:** all seven are substantially addressed in the bounded pilot: name cues are scanned plus manually reviewed; spans include positions; bare anaphoric `that` and sentence-initial connectives are represented; P7/P8 S3 rationale leaks are removed; P1 display now matches the script; P4 `now that` and P9 relative `that`/contrastive `yet` are tagged as false positives; P2/P3/P5 ambiguity is explicitly coded `C (Possible)` with competing `D` readings. The new scan makes heuristic cues auditable, though correctness still depends on the stated manual name review.
- **Independent reading/re-code:** read the complete printed Pages 1–10 and checked each two-sentence unit. Pages 2, 3, 4, 5, 6 and 10 have defensible carried readings; Pages 1, 7, 8 and 9 have defensible inline-discharge readings within the stated two-sentence window. The overall `D=4, C=6` split is **Possible**, not an established statement about actual page order. Pages 2/3/5/6 alternatives are explicitly acknowledged and the `C (Possible)` code is appropriately cautious.
- **Scoped challenge:** Page 10's `C (clear)` sublabel is too strong on the evidence as written. Its `T-DISC` bare `that` in “He laughed when he remembered that” (Page 10) is locally resolved by the preceding S1 “Then came Hyacinth’s day”; `He` follows immediately after that name and may likewise be locally resolved. The remaining carry cue is initial “Then,” which supports a preceding sequence but admits a plausible rhetorical/sequence-opening reading. Under rubric v2's own ambiguity rule, the defensible independent code is `C (Possible)`, not `C (clear)`, unless an explicit rule and evidence exclude that alternative. This changes the confidence sublabel, not the broad D/C count. **Falsifier:** an explicit rubric criterion that makes initial “Then” unambiguously dependent on off-page text here, together with a reason that the locally supplied S1 antecedents do not discharge “that”/“He,” would overturn this challenge.
- **Result:** `challenge` the finding as currently worded on Page 10's clear-vs-Possible sublabel; otherwise accept the mechanical work and bounded D/C classifications with that qualification. No `AF-CJ-138` row is added because the requested interpretive finding is challenged. No ordering, actual adjacency, identity, chronology, murder or motive is accepted.
- **Sources:** `Cains_Jawbone_full_text.md`, printed Pages 1–10; CJ-123/CJ-133/CJ-138 repository artifacts; AF-CJ-010/AF-CJ-105. No external source or solution material consulted; no memorised solution used.
