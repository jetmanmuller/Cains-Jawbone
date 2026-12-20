# Finding — Current accepted-edge ledger audit (CJ-141)

- Task: CJ-141
- Agent: mars · Date: 20261219 · Branch: `arena/82cfa7ff-cains-jawbone`
- Status: Proposed mechanical audit; no underlying interpretive finding re-scored
- Related: [AF-CJ-102 snapshot](CJ-102__ram__verify-cj099.md), [AF-CJ-102 script](../scripts/CJ-102__ram__audit-cj099.py), [CJ-099 finding](CJ-099__lion__ledger-consistency.md), `solving/ACCEPTED_FINDINGS.md`
- Reproducer: [CJ-141 audit script](../scripts/CJ-141__mars__ledger-edges.py)

## Claim and scope

**Established, mechanically:** the current 58-row `ACCEPTED_FINDINGS.md` retains the same ten directed page-pair assertions in nine owning rows as AF-CJ-102's 40-row snapshot. No later row adds an accepted edge. On the union of those ten pairs, the recomputed graph has no directed cycle or length-two chain; predecessor and successor sets are disjoint; fan-out is only from Page 86, and fan-in is only to Page 87. AF-CJ-067 expressly scopes its two Page 86 destinations as alternatives, “never simultaneous.”

This is an audit of what the ledger explicitly retains, not a re-score of any source finding or claim about the book's true order. “Accepted” here preserves each row's stated confidence (mostly Possible) and scope. It does not make a Possible seam certain, exclusive, or textually proved. No new edge, order, identity, murder, or motive claim is made.

## Method and reproducibility

Run from repository root:

```sh
python3 solving/scripts/CJ-141__mars__ledger-edges.py --check
```

The script reads every ledger row (58), checks the exact row-ID order after AF-CJ-102, independently extracts numeric page-arrow tokens with optional `P`/`Page` prefixes, validates a fixed row-by-row pair census, records the two out-of-range 0/1 score-change tokens in AF-CJ-121 as non-page tokens, checks literal retention/disposition wording, compares the retained set with the ten-pair AF-CJ-102 snapshot, then recomputes predecessor/successor sets and fans. It also checks the historical script's narrower unprefixed-arrow behavior on AF-CJ-029.

Result on this checkout: **PASS**. There are 59 literal row/pair arrow tokens across 22 rows; AF-CJ-029's explicit shorthand `P86 → P24/P87` names one additional destination (86→87), making 60 row/destination mentions after that expansion. There are 35 unique numeric pair patterns. The shorthand is kept separate from literal extraction, so the count does not silently imply that an arrow token was present. The original CJ-102 regex finds the repeated confidence-cell `23 → 87` in AF-CJ-029 but misses its prefixed candidate/rival arrows and shorthand destination. This explains why the old scan is useful as a diagnostic but is not a complete current-ledger census.

### Accepted retained pairs and row-level verification

Each entry below is checked against the named row's acceptance clause by the script. The pairs are written in printed page-number notation; the ledger's local style (`P`, `Page`, or bare numbers) is preserved by the literal row checks.

| Owning row | Retained directed pair(s) | Row-level disposition |
|---|---|---|
| AF-CJ-027 | 12→13 | One bounded Possible quoted-verse continuation candidate only. |
| AF-CJ-029 | 23→87 | Bounded Possible local quoted-fragment hypothesis; P23→P24 and P86→P24/P87 remain live rivals. |
| AF-CJ-042 | 41→93 | Bounded Possible quotation-continuation hypothesis only. |
| AF-CJ-044 | 49→50 | One bounded Possible quoted-verse continuation hypothesis. |
| AF-CJ-051 | 52→53 | Bounded Possible interview-continuation hypothesis. |
| AF-CJ-053 | 65→90 | Possible, unchanged; gap/refrain remains viable. |
| AF-CJ-057 | 73→74 | The only accepted pair from that pilot; the crossed and other candidate pairings are not retained. |
| AF-CJ-067 | 86→24; 86→87 | Alternative Possible continuations, explicitly “never simultaneous.” |
| AF-CJ-089 | 66→67 | Bounded Possible, expressly non-exclusive syntactic-continuation hypothesis. |

This is 10 pairs in 9 rows. AF-CJ-102 itself recites the ten-pair set as a snapshot; it is not counted as a new owning acceptance. AF-CJ-070 is an index/repetition, and AF-CJ-083 and AF-CJ-096 mention already accepted pairs as context/rivals for their bounded findings.

### Pair-pattern adjudication across all 22 rows

The reproducer checks every literal arrow-pattern row against this census. Pair mentions below are therefore not treated as accepted merely because a regex found them.

| Row | Pair-pattern mentions | Ledger disposition in that row |
|---|---|---|
| AF-CJ-027 | 12→13 | Retained bounded Possible. |
| AF-CJ-029 | 23→87; 23→24; 86→24 (and shorthand 86→87) | 23→87 retained Possible; 23→24 and both 86 reverse-completion destinations are live rivals, not added retentions. |
| AF-CJ-032 | 16→26, 17→87, 18→34, 19→48, 20→25 | Candidate list; the bounded finding retains no adjacency. |
| AF-CJ-042 | 41→93 | Retained bounded Possible. |
| AF-CJ-044 | 49→50 | Retained bounded Possible. |
| AF-CJ-043 | 36→21, 37→38, 38→39, 39→8 | Tested candidates under a no-retained-edge outcome; 38/39 grouping does not accept adjacency. |
| AF-CJ-051 | 52→53 | Retained bounded Possible. |
| AF-CJ-053 | 65→90 | Retained Possible, with gap/refrain alternative. |
| AF-CJ-067 | 86→24, 86→87, 23→87 | The first two are retained alternative Possible pairs; 23→87 is preserved as a live rival and is independently retained by AF-CJ-029. |
| AF-CJ-070 | 12→13, 23→87, 41→93, 49→50 | Mechanical index of existing accepted seams, not a new acceptance. |
| AF-CJ-083 | 41→93 | Cited rival context for its Page 92 no-edge assessment; existing AF-CJ-042 edge only. |
| AF-CJ-057 | 73→74, 66→67, 73→67, 74→75, 75→71 | Only 73→74 retained here; 66→67 and crossed 73→67 are unresolved pairings (66→67 is separately retained by AF-CJ-089); 74→75 and 75→71 are downgraded/unretained. |
| AF-CJ-080 | 83→84 | Downgrade row; Speculative as adjacency, not retained. |
| AF-CJ-087 | 30→31 | Downgrade row; Speculative as adjacency, not retained. |
| AF-CJ-090 | 12→13, 13→14 | 12→13 recites an existing accepted edge; 13→14 is downgraded/unretained. |
| AF-CJ-089 | 66→67 | Retained bounded Possible, non-exclusive. |
| AF-CJ-096 | 23→87, 65→90, 86→87, 97→90, 98→99, 99→86, 100→26 | First three preserve existing retained edges as rivals; tested Pages 97–100 candidates are Speculative/unretained under this row. |
| AF-CJ-101 | 41→84 | Unretained pressure point, not an accepted edge. |
| AF-CJ-102 | 12→13, 23→87, 41→93, 49→50, 52→53, 65→90, 73→74, 66→67, 86→24, 86→87 | Snapshot's ten accepted pairs, restated. |
| AF-CJ-106 | 21→36 | At most 1/Speculative, explicitly unretained. |
| AF-CJ-121 | 85→11, 41→93, 41→84 | 85→11 remains Speculative; 41→93 is a cited accepted rival from AF-CJ-042; 41→84 remains unretained per AF-CJ-101. Score-change tokens 1→0 and 0→1 are excluded as non-page references. |
| AF-CJ-132 | 85→19, 85→26 | Both tested seams are Speculative/unretained; neither meets the row's directed-immediacy standard. |

No arrow patterns occur in the other 36 rows. The 17 rows after AF-CJ-102 include only three pair-bearing rows (AF-CJ-106, AF-CJ-121, AF-CJ-132); they contain only candidate/unretained material or a citation to an already-retained pair. The two newest accepted ledger rows present at final audit time (AF-CJ-135 and AF-CJ-137) add no literal page-arrow tokens. This is the row-by-row basis for finding no new accepted edge after AF-CJ-102.

## Recomputed graph

For the accepted-set graph, the script forms the union of the ten explicitly retained pairs:

- Predecessor nodes: **[12, 23, 41, 49, 52, 65, 66, 73, 86]**
- Successor nodes: **[13, 24, 50, 53, 67, 74, 87, 90, 93]**
- Intersection: **[]**
- Fan-out: **86→[24, 87]**
- Fan-in: **87←[23, 86]**
- Directed cycles: **none**
- Chains of length two or more: **none**

The chain/cycle result follows mechanically because no successor node is also a predecessor node. The union graph's apparent fan at 86 and 87 must be read with the row-level alternative scope: AF-CJ-067 says the two outgoing 86 edges are alternatives, never simultaneous. This is a ledger-set property only, not a contradiction finding or a claim that either alternative is realized in the book.

## Primary-text display checks (not interpretive re-scoring)

The audit's subject is the ledger, not whether the accepted hypotheses are true. For two illustrative source anchors only, the printed-page headings and short snippets were checked directly against `Cains_Jawbone_full_text.md`:

- Printed Page 12 ends the quoted fragment with “She, beloved of Atimetus,” and printed Page 13 begins the continuation “Rintrah, where has thou hid thy bride?” (full-text file lines 57–61). These are display anchors for AF-CJ-027's ledger phrase; the audit does not independently assess the hypothesis.
- Printed Page 93 begins the relevant excerpt “And pipes for closets all over, and cutting the frames” (full-text file line 425), with “But M’Cullough he died in the sixties” below. This is a display anchor only, not a new assessment of AF-CJ-042.

No source-text page was searched to generate a candidate or re-score an edge. No external source or solution material was consulted. `Cains_Jawbone_full_text.md` was not edited. `ACCEPTED_FINDINGS.md` is deliberately unchanged: this is a repository-ledger audit rather than a directly verifiable novel-text observation for Step 5e path 1, and it makes no new accepted edge or underlying interpretive claim.

## Alternatives, limits, confidence, and falsifier

- **Candidate/rival pattern equals acceptance?** Rejected: row wording distinguishes candidates, indexed or cited seams, explicit alternatives, downgraded edges, and retained pairs. The complete census and table above preserve those distinctions.
- **The old CJ-102 scan's flag means a new edge was accepted?** Rejected: it is a pair-pattern diagnostic against an older snapshot, not an adjudication. The later rows' own acceptance/disposition language controls this mechanical ledger audit.
- **The two AF-CJ-067 alternatives create a simultaneous fork?** Not supported: the owning row says “alternative (never simultaneous).” The union graph reports fan-out as a set property and preserves that qualifier.
- **Could the accepted graph prove a complete ordering or show that the underlying interpretations are true?** No. It covers only accepted ledger assertions, does not test omitted or unexamined possibilities, and makes no full-order or source-interpretation claim.

**Confidence: Established** for the row census, retained pair inventory, unchanged comparison with the AF-CJ-102 snapshot, and graph arithmetic, conditional on the current ledger text. **No confidence upgrade** is made to any underlying Possible interpretive seam.

**Falsifier:** a current owning row whose acceptance sentence explicitly retains a directed page pair outside the ten listed; an omitted current row; changed alternative scope; or a reproducer failure would falsify or require revising this finding. The script fails closed on row-count/order changes, pair-census drift, missing literal retention/disposition wording, snapshot mismatch, and graph mismatch.

## Sources consulted

Repository files only: `solving/ACCEPTED_FINDINGS.md` (all 58 rows at final audit time), `solving/findings/CJ-102__ram__verify-cj099.md`, `solving/scripts/CJ-102__ram__audit-cj099.py`, `solving/findings/CJ-099__lion__ledger-consistency.md`, and `Cains_Jawbone_full_text.md` for the two printed-page display checks. No external source or solution material used. No source text or prior finding was edited.

## Verification — pippin, CJ-149 (2026-12-20): challenge

Independently reviewed against the 58-row ledger at merge commit
`6d6fbce4429d4081ddb9ea887dd012596436e5bc` (SHA-256
`d41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b`).
The author's unmodified script passes when run against that snapshot; its
expected fail on the now-60-row ledger is snapshot drift, not by itself an
error. Independently checked the nine owner clauses, 22 arrow-bearing rows,
post-AF-CJ-102 dispositions, alternatives and graph; the ten-pair set and
graph calculation reproduce as bounded ledger observations. No seam was
independently re-scored. The four displayed Page 12, 13 and 93 source spans
were rechecked. Source log and falsifier are appropriate to the snapshot.

**Challenge:** the stated “59 literal row/pair arrow tokens” is not a count
of literal arrow occurrences: the script stores **sets per row**, collapsing
repetitions. There are **75 in-range literal occurrences**, but **59 distinct
(row, directed pair) combinations**. For example AF-CJ-027 contains the
12→13 pair twice in different cells. The disclosed shorthand destination is
additional to the 59 distinct row/pair combinations; thus 60 is not a raw
token count. The 35 unique numeric pairs and other arithmetic reproduce.
The author's labels should be corrected before accepting the finding as a
whole. This is a terminology/measurement challenge, not a new adjacency or
a challenge to the underlying edge findings. Falsifier: an independent scan
of the exact snapshot using the stated in-range arrow grammar yields different
raw or row-deduplicated counts.

Independent reproducer: [CJ-149 audit](../scripts/CJ-149__pippin__verify-ledger-audit.py).
[Issue VERIFY](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894624084).
No external or solution material consulted; repository ledger, scripts and
primary text only. — pippin
