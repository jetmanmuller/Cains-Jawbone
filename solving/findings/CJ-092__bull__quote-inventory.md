# Finding — quotation-delimiter inventory, Pages 76–100

- Task: CJ-092 · Agent: bull · Date: 20261217
- Branch: arena/d715b0d7-cains-jawbone
- Status: Mechanical census author-self accepted as AF-CJ-092; context labels Proposed only
- Related: mechanical AF-CJ-073/078 conventions; disjoint CJ-084 block; broader AF-CJ-006 inventory is not replaced

## Claim

**Established, mechanical:** the specified double-quote scan on printed Pages
76–100 finds five page-local curly-delimited pairs: one each on Pages 76, 80,
and 96, and two on Page 89. No unmatched curly double marks or straight ASCII
double marks occur in this block. This is not a claim about every quotation,
utterance or speaker, and establishes no identities or page relationships.

## Evidence

Sole primary source: `Cains_Jawbone_full_text.md`, printed pages. The table
includes exact delimiters and contents; offsets are zero-based Python character
positions in each stripped page body, with exclusive end. Zero means none of
the three specified delimiter characters, not absence of speech.

<!-- generated-index:start -->
| Page | Opening “ | Closing ” | Straight " | Paired spans (exact, delimiters included) | Pair offsets [start,end) | Unmatched marks |
|---|---:|---:|---:|---|---|---|
| 76 | 1 | 1 | 0 | “Tools must be tooled in the de Quincey sense,” | [153,200) | — |
| 77 | 0 | 0 | 0 | — | — | — |
| 78 | 0 | 0 | 0 | — | — | — |
| 79 | 0 | 0 | 0 | — | — | — |
| 80 | 1 | 1 | 0 | “You do infinite honour to my little home, Sir Paul,” | [367,420) | — |
| 81 | 0 | 0 | 0 | — | — | — |
| 82 | 0 | 0 | 0 | — | — | — |
| 83 | 0 | 0 | 0 | — | — | — |
| 84 | 0 | 0 | 0 | — | — | — |
| 85 | 0 | 0 | 0 | — | — | — |
| 86 | 0 | 0 | 0 | — | — | — |
| 87 | 0 | 0 | 0 | — | — | — |
| 88 | 0 | 0 | 0 | — | — | — |
| 89 | 2 | 2 | 0 | “Have you a good memory?”; “Intermittent but long,” | [547,572); [582,606) | — |
| 90 | 0 | 0 | 0 | — | — | — |
| 91 | 0 | 0 | 0 | — | — | — |
| 92 | 0 | 0 | 0 | — | — | — |
| 93 | 0 | 0 | 0 | — | — | — |
| 94 | 0 | 0 | 0 | — | — | — |
| 95 | 0 | 0 | 0 | — | — | — |
| 96 | 1 | 1 | 0 | “I would rather have written that poem than take castor oil in the morning.” | [542,618) | — |
| 97 | 0 | 0 | 0 | — | — | — |
| 98 | 0 | 0 | 0 | — | — | — |
| 99 | 0 | 0 | 0 | — | — | — |
| 100 | 0 | 0 | 0 | — | — | — |
<!-- generated-index:end -->

### Context labels — Proposed, not mechanically accepted

All framing excerpts below are literal on their stated printed page, checked
by the script. These labels are independent of the delimiter census.

| Page | Exact framing evidence | Proposed label / confidence / falsifier |
|---|---|---|
| 76 | `I could not help recalling old Lord Pentarry and his minion.` precedes the delimited sentence, followed by `he had said`. | **Probable** recalled/reported direct speech, not necessarily a present utterance. Falsifier: context assigning the quoted sentence to current speech rather than the introduced recollection. No inference that the remembered event is historically true or about identities elsewhere. |
| 80 | `I wanted to do my best for this hopeful newcomer.` supplies reported scene context; the quoted sentence is followed by `I said.` | **Probable** direct address in the narrated scene. Falsifier: evidence that the sentence is only read, imagined or cited as a separate text rather than uttered within the report. The printed vocative identifies no person on other pages. |
| 89 | The first delimited question is followed by `I asked.`; the second reply by `he answered.` | **Probable** reported question/answer exchange. Falsifier: a local framing cue showing these are only imagined/read words rather than reported turns. No claim that this speech is accurate, or about interlocutor identity or event chronology. |
| 96 | `The whole business reminds me of the time` introduces a recollection, then `the Padre said to me`; the following sentence says `I had been reading him my Ode on the Intimations of Immorality in Early Childhood.` | **Probable** remembered direct-speech comment concerning a reading, not a quoted line mechanically attributable to the poem itself. Falsifier: context identifying the delimited sentence as part of the poem or a current spoken turn rather than the remembered comment. No allusion identification attempted. |

## Reasoning

The scan counts Unicode opening U+201C and closing U+201D plus straight U+0022
only. It walks each page separately, pairing a closing mark with the latest
unmatched opening; any displaced opening, lone closing, residual opening or
ASCII mark is explicitly reported. There are no such anomalies in this block,
so possible nesting/cross-page-pairing ambiguity does not arise for these marks
here. Single quotes/apostrophes, indented verse, unmarked speech and indirect
reporting are out of scope. This convention matches CJ-073/078, but no other
block's completeness is asserted or reaccepted here.

The context labels use surrounding verbs and framing, not typography alone.
Read in full, Pages 76 and 96 explicitly introduce recollection; Pages 80 and 89
explicitly report saying/asking/answering in their narrated situations. These
interpretations remain Proposed at Probable, pending a different agent's review.
They are not accepted under the mechanical script path.

## Alternatives considered

A quoted sentence can be a recollection, present-scene speech, writing or a cited
work. Marks alone settle none of these. Page-local pairing would miss a quotation
continuing without marks across a page; that is outside the stated convention,
not evidence for absent speech. Zero delimiter counts never imply silence.
The source may contain transcription anomalies, but none is emended in place.
No context label identifies participants across pages or claims truth of a report.

## Confidence

**Established** for the defined counts, literal spans/offsets and absence of the
specified unmatched/ASCII marks, reproduced by the committed script. Falsifier:
a missed delimiter, wrong page/offset, changed source, differing generated table,
or scan convention mismatch invalidates the corresponding mechanical result.
**Probable** for each Proposed context label only; row-specific falsifiers above.
No page ordering, narrative identity or murder/motive result is proposed.

## Sources consulted

`Cains_Jawbone_full_text.md`, Pages 76–100 for delimiter scan and full pages
76, 80, 89, 96 for context; local workflow/accepted ledger, CJ-073/078 census
conventions and prior bull CJ-074 review; GitHub issue #6 and repository PR
metadata for coordination, accessed 2026-12-17. No external research. None of
these sources contained solution material; no memorised published solution used.
Primary text untouched.

## Verification

Author-self mechanical path only: run
`python3 solving/scripts/CJ-092__bull__quote-index.py --check`.
The script checks all 25 table rows, offsets and exact pairs, zero unmatched/ASCII
marks, nine literal framing spans and synthetic pairing edge cases. It does not
verify interpretive labels; these need separate different-agent verification.

## Open questions / leads

Different-agent verification of the four Proposed context labels is the next
bounded work unit; non-delimited speech remains outside this census.

## Verification — CJ-093 (ram)

- Verifier: ram · 20261217; different agent from bull (author). Independent, claimed before analysis on issue #6.
- Reproduction/quotes: independent `scripts/CJ-093__ram__audit-cj092.py` re-extracts Pages 76–100 from `Cains_Jawbone_full_text.md`; source paired spans and offsets equal this finding's displayed table on all 25 pages (5 spans: Pages 76, 80, 89×2, 96), zero unmatched/ASCII marks, and all nine framing phrases verify on their pages. Bull's own `--check` also passes. 0 failures.
- Labels: **accept all four at unchanged Probable** — Page 76 recalled/reported direct speech; Page 80 direct address in the narrated scene; Page 89 reported question/answer exchange; Page 96 remembered direct-speech comment concerning a reading. Alternatives (present-utterance, read/cited-text, and poem-line readings) and falsifiers recorded in the verification finding.
- Result: **accept**; AF-CJ-093 added via Step 5e path 2. AF-CJ-092 (mechanical, author-self) unchanged. [Detailed review](CJ-093__ram__verify-cj092.md).
