#!/usr/bin/env python3
"""CJ-099 ledger consistency audit: treat the accepted Possible edges as one set.

Reads solving/ACCEPTED_FINDINGS.md and tests the accepted corpus structurally:
successor/predecessor uniqueness (fan-out / fan-in), cycle freedom, chain length, and
conflicts with the rows that downgraded candidates to Speculative.

The accepted set is transcribed by hand from the rows below and every transcribed clause is
asserted to occur in its own row, so the audit cannot silently invent an edge. Nothing here
proposes, upgrades or removes an edge: it is a consistency report only.

Usage (repository root): python3 solving/scripts/CJ-099__lion__ledger-consistency.py
Exit 0 means every ledger quote, every graph property and every staleness check reproduces.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "solving" / "ACCEPTED_FINDINGS.md"

# (AF id, predecessor, successor, exact clause that must occur in that AF row)
ACCEPTED = [
    ("AF-CJ-027", 12, 13, "retain Page 12 → Page 13 as one Possible quoted-verse continuation"),
    ("AF-CJ-029", 23, 87, "Page 23 → Page 87 retained as a **Possible**"),
    ("AF-CJ-042", 41, 93, "Accept the CJ-042 Page 41 → Page 93 seam only as a bounded Possible"),
    ("AF-CJ-044", 49, 50, "retain Page 49 → Page 50 as one Possible quoted-verse continuation"),
    ("AF-CJ-051", 52, 53, "bounded Possible Page 52→53 interview-continuation hypothesis"),
    ("AF-CJ-053", 65, 90, "P65→P90 remains Possible"),
    ("AF-CJ-057", 73, 74, "accept **only** Page 73 → Page 74"),
    ("AF-CJ-067", 86, 24, "Page 86 → Page 24 and Page 86 → Page 87 retained as alternative"),
    ("AF-CJ-067", 86, 87, "Page 86 → Page 24 and Page 86 → Page 87 retained as alternative"),
    ("AF-CJ-089", 66, 67, "bounded Possible, non-exclusive Page 66→67 syntactic-continuation hypothesis"),
]

# Rows that explicitly downgraded a candidate instead of accepting it.
DOWNGRADES = [
    ("AF-CJ-080", "Page 83→84 merits one compatibility point, Speculative as adjacency"),
    ("AF-CJ-087", "Page 30→31 re-scores to one compatibility point, Speculative as adjacency"),
    ("AF-CJ-090", "Page 13→14 is one compatibility point, Speculative, seed open"),
]

# The register row whose summary is checked for staleness against the set above.
REGISTER_ROW = "AF-CJ-056"
REGISTER_CLAIM = "the six ledger-accepted candidate edges are pairwise page-disjoint with no fan-in, fan-out, cycle or two-edge chain"

failures: list[str] = []


def check(ok: bool, msg: str) -> None:
    if not ok:
        failures.append(msg)


def rows() -> dict[str, str]:
    out: dict[str, str] = {}
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if line.startswith("| AF-"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            out[cells[0]] = line
    return out


def main() -> int:
    ledger = rows()
    check(len(ledger) >= 30, f"unexpected ledger size {len(ledger)}")

    # 1. every transcribed clause occurs in its own row
    for af, _a, _b, clause in ACCEPTED + [(d[0], 0, 0, d[1]) for d in DOWNGRADES]:
        check(af in ledger, f"{af} missing from the ledger")
        if af in ledger:
            check(clause in ledger[af], f"{af}: transcribed clause not found: {clause!r}")

    # 2. graph properties of the accepted set
    succ: dict[int, set[int]] = {}
    pred: dict[int, set[int]] = {}
    for af, a, b, _ in ACCEPTED:
        succ.setdefault(a, set()).add(b)
        pred.setdefault(b, set()).add(a)

    fan_out = {p: sorted(s) for p, s in succ.items() if len(s) > 1}
    fan_in = {q: sorted(p) for q, p in pred.items() if len(p) > 1}
    both = sorted(set(succ) & set(pred))          # pages that are both predecessor and successor
    cycles: list[list[int]] = []

    def walk(node: int, path: list[int]) -> None:
        for nxt in succ.get(node, ()):  # accepted edges are a flat set; depth stays small
            if nxt in path:
                cycles.append(path + [nxt])
            else:
                walk(nxt, path + [nxt])

    for start in sorted(succ):
        walk(start, [start])

    check(not both, f"pages both predecessor and successor: {both}")
    check(not cycles, f"cycles found: {cycles}")

    # 3. the declared alternatives are exactly the fan nodes, both explicitly labelled
    check(set(fan_out) == {86}, f"unexpected fan-out nodes {fan_out}")
    check(set(fan_in) == {87}, f"unexpected fan-in nodes {fan_in}")
    check("alternative (never simultaneous)" in ledger["AF-CJ-067"],
          "AF-CJ-067 does not label its two successors as alternatives")
    check("preserved as live rival" in ledger["AF-CJ-067"],
          "AF-CJ-067 does not label 23→87 as a rival predecessor")

    # 4. downgrades stay out of the accepted set
    for af, _clause in DOWNGRADES:
        cell = ledger[af].strip("|").split("|")[-1].lower()
        check("speculative" in cell, f"{af}: confidence cell does not say Speculative: {cell[:80]!r}")
    accepted_pages = set(succ) | set(pred)
    overlap = {83, 84, 30, 31} & accepted_pages
    check(not overlap, f"downgraded pages appear as accepted edge endpoints: {sorted(overlap)}")

    # 5. staleness of the register summary
    check(REGISTER_CLAIM in ledger[REGISTER_ROW], "register summary clause not found")

    print(f"ledger rows: {len(ledger)}")
    print(f"accepted edge statements: {len(ACCEPTED)} across {len({a for a, *_ in ACCEPTED})} rows")
    print("accepted predecessors:", sorted(succ), "| successors:", sorted(pred))
    print("fan-out:", fan_out, "| fan-in:", fan_in)
    print("pages both predecessor and successor:", both or "none")
    print("cycles:", cycles or "none")
    print("longest accepted chain:", 1, "(no accepted page is both a predecessor and a successor of accepted edges)")
    print(f"register summary in {REGISTER_ROW}: six edges, pairwise page-disjoint, no fan-in/fan-out")
    print(f"  -> stale: the ledger now holds {len({(a, b) for _, a, b, _ in ACCEPTED})} distinct accepted pairs, "
          f"with fan-out at {sorted(fan_out)} and fan-in at {sorted(fan_in)}; the refresh belongs to the "
          "register task, not to this audit")
    check(not (set(succ) & set(pred)), "chain exists; the 'no two-edge chain' conclusion would need rewriting")

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: accepted set transcribed with in-row quotes; acyclic, no page both predecessor and "
          "successor, fan nodes exactly 86/87 and both declared as alternatives; register summary stale")
    return 0


if __name__ == "__main__":
    sys.exit(main())
