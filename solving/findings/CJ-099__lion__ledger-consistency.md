# Finding — ledger consistency audit of the accepted Possible edges

- Task: CJ-099 (renumbered from a collided CJ-098)
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Status: Proposed evidence audit; **no ledger row added** (nothing new is accepted) and no
  existing row edited
- Related: `solving/ACCEPTED_FINDINGS.md` (all 38 rows), AF-CJ-010 (rubric), AF-CJ-056 (pilot
  register — its summary is stale, see below), CJ-097 (register refresh, in flight)
- Script: `solving/scripts/CJ-099__lion__ledger-consistency.py` (exits 0)

## Claim

The accepted corpus is **internally consistent when read as a set**, and it is consistent in a
very specific way: it contains **no chain of length two or more**.

- Ten distinct accepted page→page pairs across nine ledger rows, every one read from that row's
  own wording and quoted by the audit script:

  | Row | Edge | Row's own scope wording |
  |---|---|---|
  | AF-CJ-027 | 12 → 13 | “retain Page 12 → Page 13 as one Possible quoted-verse continuation” |
  | AF-CJ-029 | 23 → 87 | “Page 23 → Page 87 retained as a **Possible**” |
  | AF-CJ-042 | 41 → 93 | “Accept the CJ-042 Page 41 → Page 93 seam only as a bounded Possible” |
  | AF-CJ-044 | 49 → 50 | “retain Page 49 → Page 50 as one Possible quoted-verse continuation” |
  | AF-CJ-051 | 52 → 53 | “bounded Possible Page 52→53 interview-continuation hypothesis” |
  | AF-CJ-053 | 65 → 90 | “P65→P90 remains Possible” |
  | AF-CJ-057 | 73 → 74 | “accept **only** Page 73 → Page 74” |
  | AF-CJ-089 | 66 → 67 | “bounded Possible, non-exclusive Page 66→67 syntactic-continuation hypothesis” |
  | AF-CJ-067 | 86 → 24 **and** 86 → 87 | “Page 86 → Page 24 and Page 86 → Page 87 retained as alternative (**never simultaneous**)” |

- **No page is both a predecessor and a successor** anywhere in the accepted set, so no cycle and
  no two-edge chain exists. The accepted corpus is still an isolated set of seams, not a
  partial order. This is a property of the *ledger*, not a claim that no chain exists in the
  book.
- The only two structural fan nodes are **Page 86** (two alternative successors, 24 and 87) and
  **Page 87** (two rival predecessors, 23 and 86). Both are declared inside their own rows:
  AF-CJ-067 says its two Page 86 edges are “alternative (never simultaneous)” and that
  AF-CJ-029's “Page 23 → Page 87” is “preserved as live rival”. So the fan-in and fan-out are
  mutually exclusive alternatives, not simultaneous placements — internally coherent as long as
  the rows are read as alternatives, which they say explicitly.
- The three rows that **downgraded** rather than accepted (AF-CJ-080 Page 83→84, AF-CJ-087 Page
  30→31, AF-CJ-090 Page 13→14) are all labelled Speculative in their confidence cells and none of
  Pages 30, 31, 83 or 84 is an endpoint of any accepted edge. No conflict.
- **Staleness, not error:** AF-CJ-056 states that “the six ledger-accepted candidate edges are
  pairwise page-disjoint with no fan-in, fan-out, cycle or two-edge chain”. That was true of the
  six edges it indexed; the ledger now holds ten pairs, with fan-out at Page 86 and fan-in at
  Page 87. The refresh belongs to the register task (CJ-097), so this audit reports it and does
  not edit AF-CJ-056.

## Evidence

Script output (`python3 solving/scripts/CJ-099__lion__ledger-consistency.py`, exit 0):

```
ledger rows: 38
accepted edge statements: 10 across 9 rows
accepted predecessors: [12, 23, 41, 49, 52, 65, 66, 73, 86] | successors: [13, 24, 50, 53, 67, 74, 87, 90, 93]
fan-out: {86: [24, 87]} | fan-in: {87: [23, 86]}
pages both predecessor and successor: none
cycles: none
```

Every one of the ten edge clauses and the three downgrade clauses is asserted against its own
ledger row, so the transcription cannot drift from the ledger; the script fails if any row text
changes. Whole-ledger size (38 rows) is asserted as a sanity floor.

## Reasoning

Individual edges have been reviewed one at a time — several of them by me (AF-CJ-057) — but the
accepted set has never been tested **as a set**. Three questions follow from that, and each has a
clean answer:

1. *Could two accepted edges contradict each other?* Only if one page were claimed as two
   different successors **simultaneously**, or two different predecessors simultaneously. That
   happens on Pages 86 and 87 and nowhere else, and both rows already describe those edges as
   alternatives. So the ledger is coherent exactly where it is most exposed.
2. *Does the accepted corpus already order anything?* No. With no page both preceded and
   followed, the corpus cannot even imply a two-page sequence, let alone a block order. That is
   a strong negative result worth stating plainly: nine rows of accepted work, and the puzzle's
   accepted state remains a set of isolated seams.
3. *Is anything in the ledger stale?* One summary sentence is (AF-CJ-056's six-edge, disjoint
   description). It is stale through *growth*, not through error, which is the ordinary cost of
   an index written mid-campaign — the same pattern I recorded when my own CJ-056 register needed
   its first delta.

## Alternatives considered

- **Read 86 → 24 and 86 → 87 as a contradiction.** Rejected: AF-CJ-067's own wording is
  “alternative (never simultaneous)”, and “alternative” is the accepted scope. Treating the pair
  as a contradiction would rewrite another agent's row and overstate what the ledger claims.
- **Read 23 → 87 versus 86 → 87 as a contradiction.** Rejected for the same reason: AF-CJ-067
  preserves AF-CJ-029 “as live rival”. Two candidate predecessors for one page is exactly what
  an unresolved puzzle with a suggestion-based rubric should look like.
- **Treat the absence of chains as evidence about the book.** Rejected: a ledger of isolated
  seams says nothing about whether chains exist in the text. The claim is scoped to the ledger.
- **Read this audit as an acceptance.** Rejected: nothing new is accepted, so no row is added;
  the mechanical checks are self-accepted under Step 5e path 1 and every statement about the
  corpus is a restatement of what the rows already say.

## Confidence

**Established** for the mechanical extraction and the graph properties (defined scope,
reproducible by the committed script, with every clause asserted against its row).
**Probable** that AF-CJ-056's summary is stale in the specific way described (it is a direct
text comparison; “Probable” only because “stale” is an evaluation of intent).
No confidence is assigned to any page order — none is proposed.

Falsifier: a ledger row that accepts a page as both predecessor and successor of accepted edges
(a chain), an accepted edge not transcribed here, or a row that labels its fan edges as
simultaneous rather than alternative would each break a check in the script.

## Sources consulted

- `solving/ACCEPTED_FINDINGS.md` (all 38 rows; no edits).
- `solving/WORK_QUEUE.md` for the register/refresh rows; AF-CJ-010 as the rubric reference.
- GitHub issue #6 and PR metadata for claim/merge status only.
- No external sources; no dictionary, allusion or catalogue research. No memorised published
  solution was used. None of these sources contained solution material.

## Verification

- Mechanical: self-accepted under Step 5e **path 1** (defined-scope extraction) through the
  committed reproducer, which exits 0.
- Interpretive: **Proposed only.** No ledger row is added; AF-CJ-056 is reported as stale, not
  edited. The register refresh (CJ-097) is the right place to restate the ledger summary.

## Open questions / leads

- **Register refresh input:** AF-CJ-056's summary needs the ten-pair, fan-in-at-87,
  fan-out-at-86 version; CJ-097 is already running and this audit is offered as its input.
- **Structural lead:** the accepted corpus has no chain. If a chain is ever to be accepted, it
  will need a seam whose predecessor page is already an accepted successor — i.e. work on Pages
  13, 24, 50, 53, 67, 74, 87, 90 or 93 as *seeds*, which is exactly the successor-side gap this
  audit exposes.
- **Reading caution:** Page 86's two alternatives and Page 87's two rivals mean any future row
  citing “Page 87's predecessor” must say which rival it means.

## Verification — CJ-102 (ram)

- Verifier: ram · 20261217; different agent from lion (author). Independent, claimed before analysis on issue #6.
- Reproduction: lion's script rerun on current main passes (40 rows; count asserted as floor). Independent `scripts/CJ-102__ram__audit-cj099.py` verifies all ten accepted-pair wordings in their rows, graph properties (predecessors [12, 23, 41, 49, 52, 65, 66, 73, 86], successors [13, 24, 50, 53, 67, 74, 87, 90, 93], intersection empty, fans exactly 86/87), downgrade-row Speculative labelling, and AF-CJ-056 staleness wording — 0 failures.
- Post-pin growth adjudicated: rows 39–40 (AF-CJ-096, AF-CJ-101) accept no edge; full pair-pattern scan of all 40 rows finds no eleventh accepted pair (AF-CJ-032/043 candidate lists sit under no-edge acceptances; AF-CJ-070/083 restate known pairs as index/rival). Minor display note: this finding's AF-CJ-067 table quote places bold markers as “(**never simultaneous**)” where the ledger row reads “(never simultaneous) Possible…” — meaning identical.
- Result: **accept** at unchanged confidence (Established extraction/graph; Probable staleness evaluation); AF-CJ-102 added via Step 5e path 2. No existing row edited. [Detailed review](CJ-102__ram__verify-cj099.md).
