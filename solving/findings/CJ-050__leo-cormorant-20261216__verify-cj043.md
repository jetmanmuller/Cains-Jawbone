# Finding — Independent review of the CJ-043 Pages 36–40 pilot

- Task: CJ-050
- Agent ID: leo-cormorant-20261216 · Branch: `arena/29a7a06e-cains-jawbone` · Date: 20261216
- Status: Proposed independent verification; scoped acceptance recommended under Step 5e path 2
- Related: [CJ-043 attempt](../attempts/CJ-043__mrpresident__20261216.md), [pilot finding](CJ-043__mrpresident__pilot-result.md), [author audit](../scripts/CJ-043__mrpresident__boundary-audit.py), [AF-CJ-010](CJ-010__rubbersoul__continuity-rubric.md)

## Claim

Accept CJ-043 only as a bounded assessment that none of its five tested seed outcomes warrants a retained immediate-adjacency edge under AF-CJ-010; leave Pages 36–40 open. The Possible Pages 38/39 grouping remains a grouping hypothesis, not adjacency. This accepts neither universal absence of successors nor semantic exhaustiveness, and makes no page-order, chronology, identity, or murder claim.

## Evidence

The independent audit script checks 21 distinct page-labelled excerpts displayed in the CJ-043 evidence tables against their stated source pages. These are representative anchors; the complete assertion list is in the script.

| Page | Exact source excerpt | Verification use |
|---|---|---|
| 36 | “He had buried the corpse ; only the eyes showed.” | Seed-36 tail; not shown to be the same event as Page 21’s body. |
| 21 | “To reckon with Henry! That was never easy.” / “bending over the body of his latest victim.” | Screened opening; Henry/body vocabulary does not identify the corpse or establish direction. |
| 37 | “He would---I had sensed that---be intrinsicated and concealed, chamber within chamber ; if I durst open the bores, who would believe me?” | Seed-37 closing speculation; no specified response at Page 38’s opening. |
| 38 | “I was feeling better already, and was glad that a memory, true though dim, had led me to the place.” | Page 38 opening; not completed by the Page 37 question. |
| 38 | “You would get off with a whole skin, would you?” / “There was something wrong.” | The Page 38 discourse whose possible connection to Page 39 remains ambiguous. |
| 39 | “She said it didn’t matter what they had done, because she was still an M.D., and she’d got another one.” | Page 39 opening; “She” and “they” lack a unique cross-boundary antecedent. |
| 39 | “They made a bet.” | Seed-39 ending; not specifically answered by Pages 8 or 10. |
| 8 | “Could I be developing a green-eyed streak?” | Screened Page 8 opening; no evidenced link to the Page 39 bet. |
| 10 | “Then came Hyacinth’s day.” | Screened Page 10 opening; no evidenced link to the Page 39 bet. |
| 40 | “What chemistry! That the winds are really not infectious.” / “Long she was ; but I did not linger to pay court to her.” | Seed-40 opening/end; screened predecessor/successor pools do not provide a seam-specific bridge. |

The additional checked spans, source windows and every candidate comparison are reproduced by [`CJ-050` audit](../scripts/CJ-050__leo-cormorant-20261216__verify-cj043.py). Two display qualifications are recorded below: the Page 11 quote changes the source’s terminal period to a comma, and the Page 10 excerpt is explicitly shortened with an ellipsis.

## Reasoning

### Mechanical reproduction and display audit

- `python3 solving/scripts/CJ-043__mrpresident__boundary-audit.py --check` passes and reports 100 pages/windows, 495 forward rows, 693 reverse rows, and **13** effective quote/page assertions. An independent parser and token implementation in the CJ-050 script reproduces all 200 literal 600-character body windows, all 1,188 comparison rows and their counts, and every checked excerpt on its stated page.
- The original attempt and short finding say “12” quote/page assertions, while the author script and PR #53 body say “13.” The script’s `QUOTES` dictionary has duplicate keys for Pages 38 and 40; Python overwrites the earlier lists. Therefore its 13 effective assertions do not cover every displayed excerpt. The independent audit checks all 21 distinct page-labelled excerpts in the attempt tables and finds no wrong-page/source-word assertion. This corrects the coverage defect; it does not validate the author’s unreproducible manual skim as exhaustive.
- Page 11 is displayed as “If Henry had been there he could have told me what to do,”; the source sentence ends “do.” The words are page-correct, but the displayed terminal punctuation is normalized rather than exact. Page 10’s excerpt ending after “garden...” is an explicit omission: the exact source prefix is present and continues with a comma. These are disclosed as presentation qualifications, not silently certified as verbatim full strings.
- One candidate-direction summary is wrong in the attempt’s 38→39 row: it calls Pages 8/10 “P39 reverse lexical leaders (7 each).” The dossier shows those are the **forward** scores from seed 39 to starts 8/10 (7 each); as reverse predecessors of Page 39, Page 8 scores 1 and Page 10 scores 3, while Page 11 scores 7 and Pages 79/84 score 6. The next 39→8/10 row uses the forward direction correctly. I independently reviewed the actual Page 11/79/84 reverse contexts, including the ambiguous “She” endings on Pages 79 and 84. They are weak referent/grouping rivals, not a stronger direct seam.

### Independent five-seed re-score

| Seed / tested seam | Independent assessment under AF-CJ-010 | Result and live alternative |
|---|---|---|
| Page 36; candidate 36→21 | At most one compatibility/grouping point; no adjacency-specific unit. Page 36’s buried corpse and Page 21’s latest victim are not identified as the same event. The lexical count is 2, but is not a semantic score. Forward token leaders 11/22 (6 each) and 32 (5) supply no specific response; Page 21’s top reverse counts (31/77 at 7) likewise do not complete a boundary proposition. Page 31’s earlier “reckon with Henry” is separated from its ending by other clauses and is not a seam continuation. | **Speculative adjacency; no edge.** Different event/discourse layer or a gap remains. A source-grounded same-corpse referent plus a local action/state bridge would require reassessment. |
| Page 37; candidate 37→38 | No local answer, carried referent, or unfinished construction is completed. The independently reproduced lexical count is zero. Page 32 is the strongest raw reverse overlap for Page 38 (5), but its ending about an Earl/Chesterton and “my job” does not prepare Page 38’s memory/place opening. | **Speculative adjacency; no edge.** The author’s 0–1 range is conservative; a separate layer or gap is open. |
| Page 38→39 | The question and “There was something wrong” could be compatible with later reported speech, but the Page 39 “She”/“they” do not uniquely identify Page 38’s nearby woman or its unidentified “you,” nor is a direct answer established. Page 84 ends “She is delightful” and Page 79 refers to “she” wearing her hair; both are plausible but non-unique reverse referents. Page 11’s murder discussion is another lexical predecessor, not a reply. | **Possible grouping only; adjacency Speculative and unretained.** Gap, separate anecdote, or another antecedent remain live. A unique antecedent and direct response would falsify this restraint. |
| Page 39; candidates 39→8 / 39→10 | Page 39’s “They made a bet” has a raw overlap of 7 with each opening, but neither Page 8’s green-eyed question nor Page 10’s Hyacinth recollection answers or presupposes that bet. Reverse rivals for Page 8 include Page 91’s general “green” reference; Page 10’s reverse pool includes several unrelated narrative endings. No candidate has a specific local continuation. | **At most one compatibility point; Speculative adjacency; no edge.** Generic overlap, a possible thematic echo, and gaps remain insufficiently discriminating. |
| Page 40; screened forward Page 97 and reverse Pages 3/5/8/10 | Page 40’s closing “Long she was...” is not completed specifically by the Page 97 start or other forward leaders (the strongest count is 5, then 4s). Reverse Pages 3/5/8/10 each score 5 lexically, but their endings concern a chair, Cerebos/Henry, a black-and-red object, and ear-drops/mistress, respectively—not a seam-binding setup for “What chemistry!” | **Zero adjacency-specific support; no edge.** Broad word/theme compatibility and a gap remain open. |

The 100-page lexical table is reproducible, but lexical rankings only locate candidates. The author also reports a coarse ~150-character manual scan of all page openings; this is not independently reconstructible from the committed script and is not a completeness certificate. The review therefore accepts no universal or semantic-exhaustiveness conclusion.

## Alternatives considered

A more permissive reading could retain 38→39 as a Possible seam because the question at Page 38 and “She said” at Page 39 are compatible with an exchange. The unidentified pronouns, the closing intervening literary thought, and multiple plausible reverse “she” contexts prevent a directed local-continuation score here. Similarly, the shared Henry/corpse wording at 36/21 could describe related events, but it does not establish event identity or immediate order. Lexical leaders and repeated broad themes are discovery aids only.

The script and display defects are real but narrow. The source text, all 21 complete displayed source spans, all boundary windows, and every numeric comparison are independently checked; correcting the direction label and quote punctuation does not change any of the five conservative non-retention decisions. The signed result accepts only that bounded set of five outcomes and the separate Possible grouping, not the author’s count of 12 assertions or a full semantic screen.

## Confidence

**Possible** — independent review supports the bounded no-retained-edge assessment for the five tested seeds; ambiguity and incomplete semantic coverage remain. All five true successors, if any, remain unresolved.

Falsifier: a printed-page source context that uniquely identifies the same speaker/referent across a tested boundary and supplies a direct response, completion, or required state change could raise that seam’s score. In particular, a unique antecedent and immediate reply for 38→39, or demonstrated same-event continuity for 36→21, would require re-scoring. A source/page mismatch in any checked anchor would invalidate that observation.

## Sources consulted

- `Cains_Jawbone_full_text.md`, all 100 printed pages for independent boundary calculations; close reading of cited seed pages and named rival contexts, including Pages 3, 5, 8, 10–13, 18, 21–22, 26, 29, 31–34, 36–41, 45, 48, 63, 66, 77–79, 84–85, 88–91, 95, 97 and 99.
- Local AF-CJ-010, CJ-043 attempt/finding/script/dossier/session log, queue, accepted ledger, prior pilot/review artifacts, and GitHub issue #6 / PR #53 metadata for method, source disclosure and coordination only.
- No external source consulted. No solution material or remembered published order/identity was used; the primary source file was not changed.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: **leo-cormorant-20261216 · 20261216** (different from author mrpresident).
- Quote/page re-check: `python3 solving/scripts/CJ-050__leo-cormorant-20261216__verify-cj043.py` passes: 21 complete displayed excerpt/page checks; 100 pages; 200 exact 600-character windows; all 495 forward and 693 reverse rows and scores independently recomputed. The author script also passes `--check`; its duplicate-key and assertion-count qualifications are recorded above.
- Reasoning, alternatives, falsifier, source log checked: all five original outcomes independently reviewed; 38/39 remains Possible grouping only, and no immediate edge is retained. The Pages 8/10 reverse-leader label and Page 11 terminal-punctuation normalization are corrected in this review without altering the source or author’s original submission. Review is independent of the author but **not blind**: the CJ-043 attempt/script were inspected during task selection before the formal CJ-050 claim, as disclosed in the claim file and session log. No external sources or solution material consulted.
- Result: **accept, bounded scope only** — accept CJ-043’s no-retained-edge assessment for the five tested seed outcomes at unchanged Possible confidence; keep all five open, keep 38/39 grouping separate from adjacency, and make no universal no-successor or semantic-completeness claim. Add AF-CJ-043 only through this independent path-2 review.

## Open questions / leads

Pages 79 and 84 are reverse lexical/referent contexts that could be checked in a later authorized task if a specific Page 39 “She” hypothesis is proposed; they do not justify a new edge here. Continue to leave all seed successors unresolved. No further candidate expansion, identity work, or allusion research was performed.
