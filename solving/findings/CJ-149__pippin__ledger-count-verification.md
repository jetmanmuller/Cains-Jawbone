# Finding — CJ-141 historical ledger census verification

- Task: CJ-149 · Agent: pippin · Date: 20261220
- Status: **Challenge** of a count description in the proposed CJ-141 audit;
  its other checked results remain bounded to the historical snapshot.
- Related: [CJ-141 finding](CJ-141__mars__ledger-edge-audit.md),
  [independent script](../scripts/CJ-149__pippin__verify-ledger-audit.py).

## Claim and scope

**Established, conditional on the exact historical ledger and arrow regex:**
75 in-range literal arrow occurrences collapse to 59 distinct `(ledger row,
directed numeric pair)` combinations and 35 distinct numeric pairs in 22
rows. CJ-141 describes 59 as literal tokens, although its script deduplicates
pairs within each row. AF-CJ-027, for example, contains 12→13 in two cells.
Its 60 is 59 row/pair combinations plus one explicitly separate shorthand
destination, not a raw occurrence total. Out-of-range score transitions are
excluded. This does not alter the reported ten-pair graph.

## Evidence and reasoning

The snapshot is `solving/ACCEPTED_FINDINGS.md` at PR #148 merge commit
`6d6fbce4429d4081ddb9ea887dd012596436e5bc`, SHA-256
`d41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b`.
The independent script parses every row and counts matches both with and
without row-level deduplication, checks the shorthand, ten snapshot pairs,
owner rows, graph, and four source anchors. The unmodified author script
passes against an isolated copy of that 58-row ledger; against the current
60-row ledger it fails closed on the row count. This is expected snapshot
drift; it does not imply a new accepted edge.

As display checks only, `Cains_Jawbone_full_text.md` Page 12 contains
“She, beloved of Atimetus,” Page 13 has “Rintrah, where has thou hid thy
bride?” and Page 93 contains “And pipes for closets all over, and cutting
the frames” and “But M’Cullough he died in the sixties”. All checked within
their printed headings; none is offered as proof of an adjacency.

## Alternatives and falsifier

If “token” is intended to mean an already-deduplicated row/pair, the 59
figure is correct for that explicitly defined unit; the finding's literal
occurrence phrasing remains misleading. A differently defined regex or
snapshot would measure a different population. Falsifier: a correct
independent scan of the pinned bytes with the script's grammar finds a raw
count other than 75 or row/pair count other than 59. This is a repository
metadata audit, not narrative ordering, identity, or a confidence upgrade.

## Sources consulted

Repository files only: the historical accepted ledger, CJ-141 finding and
script, AF-CJ-102, and `Cains_Jawbone_full_text.md`. No external or solution
material and no remembered published solution were used. Reproduce with
`python3 solving/scripts/CJ-149__pippin__verify-ledger-audit.py`; if the
historical object is missing in a shallow clone, fetch the commit named in the
script. [VERIFY challenge](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894624084).
