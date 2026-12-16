# Finding — Text integrity and printed-page index

- Task: CJ-001
- Agent ID: michelle · Branch: `arena/287f9302-cains-jawbone` · Date: 20261215
- Status: Proposed (operator acceptance happens at PR merge)
- Related: Pages 1–100; no prior findings

## Claim

`Cains_Jawbone_full_text.md` contains exactly 100 nonempty printed-page sections, headed once each in strictly ascending order from `## Page 1` through `## Page 100`. Under the reproducible lexical counting rule below, the page bodies contain 17,189 words; the per-page counts and boundary words are tabulated below. Four forms are flagged only as **possible transcription anomalies**, not corrections.

## Method

The file was parsed at lines matching the exact regular expression `^## Page (\d+)\s*$`. A page body runs from the end of its heading to the start of the next page heading (or EOF for Page 100), with surrounding whitespace removed.

A “word” is a Unicode alphabetic sequence, optionally containing internal curly/straight apostrophes or single hyphens. Thus `money’s`, `One’s`, and `to-day` each count as one word; punctuation, numerals, and runs such as `---` do not count. The Python regular expression was:

```python
r"[^\W\d_]+(?:[’'][^\W\d_]+)*(?:-[^\W\d_]+(?:[’'][^\W\d_]+)*)*"
```

Source-file SHA-256 at analysis time: `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`.

## Evidence: page index

Every boundary word below was verified against `Cains_Jawbone_full_text.md`. The Page 1 body begins “I sit down” and ends “Ugh.”; the Page 100 body begins “I dimly guess” and ends “He drops awa.”

| Page | Words | First word | Last word |
|---:|---:|---|---|
| 1 | 174 | `I` | `Ugh` |
| 2 | 185 | `I` | `appreciate` |
| 3 | 180 | `At` | `chair` |
| 4 | 170 | `And` | `her` |
| 5 | 169 | `I` | `endurance` |
| 6 | 172 | `I` | `house` |
| 7 | 166 | `I` | `again` |
| 8 | 183 | `Could` | `red` |
| 9 | 173 | `The` | `work` |
| 10 | 178 | `Then` | `already` |
| 11 | 180 | `If` | `alive` |
| 12 | 166 | `I` | `Atimetus` |
| 13 | 159 | `Rintrah` | `knew` |
| 14 | 168 | `My` | `right` |
| 15 | 176 | `Now` | `either` |
| 16 | 166 | `One’s` | `obvious` |
| 17 | 166 | `I` | `air` |
| 18 | 179 | `I` | `else` |
| 19 | 174 | `Yesterday` | `worse` |
| 20 | 169 | `The` | `two` |
| 21 | 170 | `To` | `wrong` |
| 22 | 178 | `He` | `Flora` |
| 23 | 188 | `I` | `delight` |
| 24 | 175 | `Of` | `flowers` |
| 25 | 175 | `After` | `morning` |
| 26 | 168 | `The` | `thing` |
| 27 | 163 | `I` | `walk` |
| 28 | 177 | `I` | `again` |
| 29 | 167 | `It` | `knew` |
| 30 | 164 | `I` | `guilty` |
| 31 | 175 | `The` | `small` |
| 32 | 177 | `I` | `right` |
| 33 | 178 | `He` | `grave` |
| 34 | 178 | `It` | `another` |
| 35 | 162 | `For` | `air` |
| 36 | 165 | `Strange` | `showed` |
| 37 | 175 | `Death’s` | `me` |
| 38 | 167 | `I` | `wrong` |
| 39 | 178 | `She` | `bet` |
| 40 | 175 | `What` | `her` |
| 41 | 187 | `And` | `Hall` |
| 42 | 165 | `Just` | `mouth` |
| 43 | 179 | `This` | `sun` |
| 44 | 152 | `I` | `wrong` |
| 45 | 167 | `It` | `doors` |
| 46 | 169 | `In` | `time` |
| 47 | 177 | `Babs` | `Supreme` |
| 48 | 184 | `I` | `nose` |
| 49 | 160 | `I` | `queen` |
| 50 | 165 | `The` | `Camoens` |
| 51 | 175 | `As` | `friend` |
| 52 | 164 | `The` | `after` |
| 53 | 177 | `So` | `be` |
| 54 | 142 | `I` | `appropriate` |
| 55 | 169 | `The` | `smell` |
| 56 | 177 | `It` | `did` |
| 57 | 176 | `It` | `Africa` |
| 58 | 167 | `Considering` | `Browning` |
| 59 | 164 | `What` | `all` |
| 60 | 168 | `I` | `ever` |
| 61 | 173 | `I` | `sheep` |
| 62 | 167 | `What` | `bounder` |
| 63 | 170 | `I` | `amusing` |
| 64 | 177 | `Needless` | `bone` |
| 65 | 162 | `I` | `distinguished` |
| 66 | 183 | `It` | `with` |
| 67 | 196 | `the` | `usual` |
| 68 | 159 | `Out` | `distracted` |
| 69 | 166 | `I` | `eyes` |
| 70 | 174 | `It` | `in` |
| 71 | 160 | `But` | `eye` |
| 72 | 167 | `Of` | `that` |
| 73 | 182 | `All` | `with` |
| 74 | 187 | `photographs` | `reply` |
| 75 | 163 | `I` | `marigold` |
| 76 | 165 | `Looking` | `over` |
| 77 | 169 | `Compact` | `warrant` |
| 78 | 160 | `Then` | `that` |
| 79 | 183 | `It` | `done` |
| 80 | 173 | `Hospitality` | `heaven` |
| 81 | 155 | `The` | `detective` |
| 82 | 167 | `I` | `certainty` |
| 83 | 179 | `A` | `Ghent` |
| 84 | 173 | `I` | `delightful` |
| 85 | 166 | `I` | `ever` |
| 86 | 186 | `Next` | `feet` |
| 87 | 169 | `Of` | `putrescence` |
| 88 | 175 | `I` | `slab` |
| 89 | 166 | `The` | `it` |
| 90 | 179 | `While` | `fatuous` |
| 91 | 171 | `In` | `steps` |
| 92 | 178 | `My` | `blue` |
| 93 | 181 | `And` | `all` |
| 94 | 173 | `Naturally` | `me` |
| 95 | 171 | `I` | `act` |
| 96 | 177 | `Now` | `expression` |
| 97 | 174 | `To` | `Ayrton` |
| 98 | 171 | `He` | `evening` |
| 99 | 176 | `And` | `left` |
| 100 | 174 | `I` | `awa` |

**Aggregate checks:** 100 headings; heading numbers exactly `1, 2, …, 100`; no duplicate or missing heading number; no empty page body; 17,189 words in all page bodies.

## Possible transcription anomalies (no emendation made)

These are mechanical-review candidates because each form is grammatically unexpected and three substitute `they`/`thy`. They may instead reproduce intentional dialect, quotation, parody, or the printed edition. A scan or authoritative transcription comparison would be required to classify them; none was consulted.

| Page | Exact quote | Assessment |
|---:|---|---|
| 13 | “Rintrah, where has thou hid thy bride?” | **Possible** anomaly: `has thou` is unexpected beside `thy`; could be intentional quoted/parodic wording. |
| 13 | “what thy’d call in Bloomsbury” | **Possible** anomaly: `thy’d` is unexpected in context and may represent `they’d`; intent is unverified. |
| 42 | “twine round they harp-strings” | **Possible** anomaly: `they` may represent `thy`, but verse/dialect could be intentional. |
| 92 | “On they gracious gold hair” | **Possible** anomaly: `they` may represent `thy`, but verse/dialect could be intentional. |

No Unicode replacement character (`�`) was found. Curly quotation marks, accented Latin letters, ellipses, verse indentation, and `---` sequences occur, but this audit found no internal evidence sufficient to call those transcription errors. Page 67 beginning with lowercase “the” and Page 74 beginning with lowercase “photographs” are recorded in the table but not classified as anomalies: page boundaries can intentionally divide a sentence.

## Reasoning

The heading count and numeric sequence directly establish structural completeness relative to the repository’s stated printed pagination. Parsing every nonempty interval between headings provides the table without making narrative-order assumptions. Boundary words offer a compact check that each correct section, rather than its heading or neighboring page, was counted.

The anomaly list is deliberately conservative. Grammatical oddity alone cannot distinguish transcription error from Mathers’s wordplay, dialect, or embedded quotation; accordingly, these entries are review flags rather than asserted errors.

## Alternatives considered

Whitespace-token counts and rules that split hyphenated compounds produce different totals. The stated lexical rule is preferred because it excludes punctuation and treats ordinary hyphenated forms as single words, but the count is method-dependent and must always travel with the rule.

A visual resemblance to a likely correction could justify silently normalizing the four flagged forms. That alternative was rejected because the task prohibits editing the primary source and no external facsimile was consulted.

## Confidence

- **Established** — the file has 100 nonempty sections, uniquely and sequentially headed Pages 1–100. Falsifier: a parser or direct inspection finding a missing, duplicate, out-of-order, or empty exact page-heading section.
- **Established** — the table and 17,189 total follow from the stated regex against the recorded SHA-256 version. Falsifier: rerunning that exact rule on that exact byte content and obtaining a different boundary or count.
- **Possible** — the four forms are transcription anomalies. Falsifier: a facsimile showing the same forms as intentional print, or identification of source/dialect wording establishing them as deliberate.

## Sources consulted

No external sources were consulted. The sole source was `Cains_Jawbone_full_text.md` in this repository. No solution material was consulted, and no memorised published solution was used.

## Open questions / leads

A future operator-approved integrity check against a publication facsimile could resolve the four possible anomalies. Such comparison was outside this text-only task and could enter a research grey area, so it was not attempted.

## Verification

Toby (toby), CJ-012, 20261216 — accept mechanical index only, Established.
Independent audit `solving/scripts/CJ-012__toby__audit.py` checked consecutive headings and every row against Cains_Jawbone_full_text.md using alphabetic runs joined by any single allowed connector. All 100 nonempty bodies agree (17,189 tokens; Page 1 “I sit down”, Page 100 “He drops awa.”). Splitting hyphenated words changes the convention, not this result; any row mismatch under the stated rule would reverse acceptance. All four anomaly excerpts match, but deliberate wording remains possible. Original source declaration checked; no external or solution sources used.
