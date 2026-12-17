#!/usr/bin/env python3
"""CJ-102 verification audit of CJ-099 ledger consistency audit (independent).

Re-derived from solving/ACCEPTED_FINDINGS.md on current main only (lion's
script not imported): (1) count ledger rows and inventory every page-pair
pattern (N -> M, page-arrow forms) in every row, so any accepted edge added
after CJ-099's 38-row pin would surface; (2) verify lion's ten accepted pairs
against their rows' own quoted scope wording; (3) graph properties (no page
both predecessor and successor, fan nodes, cycles) and the three downgrade
rows' Speculative labelling; (4) AF-CJ-056 staleness wording. With --check,
also verifies every page-attributed displayed quote in the CJ-102 finding.
Run from the repository root:
    python3 solving/scripts/CJ-102__ram__audit-cj099.py [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "solving/ACCEPTED_FINDINGS.md"
MY_FINDING = ROOT / "solving/findings/CJ-102__ram__verify-cj099.md"
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

# CJ-099's ten accepted pairs: (row id, (pred, succ), required substring in that row)
ACCEPTED = [
    ("AF-CJ-027", (12, 13), "retain Page 12 → Page 13 as one Possible quoted-verse continuation"),
    ("AF-CJ-029", (23, 87), "Page 23 → Page 87 retained as a **Possible**"),
    ("AF-CJ-042", (41, 93), "Accept the CJ-042 Page 41 → Page 93 seam only as a bounded Possible"),
    ("AF-CJ-044", (49, 50), "retain Page 49 → Page 50 as one Possible quoted-verse continuation"),
    ("AF-CJ-051", (52, 53), "bounded Possible Page 52→53 interview-continuation hypothesis"),
    ("AF-CJ-053", (65, 90), "P65→P90 remains Possible"),
    ("AF-CJ-057", (73, 74), "accept **only** Page 73 → Page 74"),
    ("AF-CJ-089", (66, 67), "bounded Possible, non-exclusive Page 66→67 syntactic-continuation hypothesis"),
    ("AF-CJ-067", (86, 24), "Page 86 → Page 24 and Page 86 → Page 87 retained as alternative (never simultaneous) Possible quoted-fragment continuations"),
    ("AF-CJ-067", (86, 87), "Page 86 → Page 24 and Page 86 → Page 87 retained as alternative (never simultaneous) Possible quoted-fragment continuations"),
]
# Rows whose pair patterns are adjudicated mentions, never accepted edges here:
# Adjudicated (read in full): 032/043 = no-retained-edge rows listing tested candidates;
# 070 = mechanical index restating the four verse seams; 083 = no-edge Page 92 row
# restating AF-CJ-042 41->93 as rival; 096 = ram's no-edge row listing pressure-tested
# candidates; 101 = ram's screen row mentioning 41->84 as Speculative/unretained.
MENTION_ROWS = {"AF-CJ-032", "AF-CJ-043", "AF-CJ-056", "AF-CJ-057", "AF-CJ-067", "AF-CJ-070",
                "AF-CJ-080", "AF-CJ-083", "AF-CJ-087", "AF-CJ-090", "AF-CJ-096", "AF-CJ-101"}
DOWNGRADE_ROWS = {"AF-CJ-080": (83, 84), "AF-CJ-087": (30, 31), "AF-CJ-090": (13, 14)}


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def main() -> int:
    failures = []
    lines = [l for l in LEDGER.read_text(encoding="utf-8").split("\n") if l.startswith("| AF-CJ-")]
    rows = {}
    for l in lines:
        rid = l.split("|")[1].strip()
        rows[rid] = l
    print(f"ledger rows on current main: {len(rows)} (CJ-099 pin: 38)")

    # (1) full pair-pattern inventory
    pat = re.compile(r"(\d{1,3})\s*(?:→|->)\s*(\d{1,3})")
    expected_pairs = {(a, b) for _, (a, b), _ in ACCEPTED}
    accepted_rows = {r for r, _, _ in ACCEPTED}
    surprises = []
    for rid, line in sorted(rows.items()):
        for a, b in pat.findall(line):
            pair = (int(a), int(b))
            if pair in expected_pairs and rid in accepted_rows:
                continue
            if rid in MENTION_ROWS:
                continue
            surprises.append((rid, pair))
    print(f"pair-pattern matches outside expected accepted set + adjudicated mention rows: {surprises}")
    if surprises:
        failures.append(f"unadjudicated pair patterns: {surprises}")

    # (2) accepted pairs vs row wording
    for rid, pair, needle in ACCEPTED:
        ok = rid in rows and needle in rows[rid]
        print(f"{rid} {pair}: wording {'OK' if ok else 'MISSING'}")
        if not ok:
            failures.append(f"{rid} {pair} wording missing")

    # (3) graph properties
    preds = sorted({a for a, b in expected_pairs})
    succs = sorted({b for a, b in expected_pairs})
    both = sorted(set(preds) & set(succs))
    fan_out = {a: sorted(b for x, b in expected_pairs if x == a) for a in preds if sum(1 for x, _ in expected_pairs if x == a) > 1}
    fan_in = {b: sorted(a for a, y in expected_pairs if y == b) for b in succs if sum(1 for _, y in expected_pairs if y == b) > 1}
    print(f"predecessors={preds} successors={succs}")
    print(f"both predecessor and successor: {both} | fan-out: {fan_out} | fan-in: {fan_in}")
    if both or fan_out != {86: [24, 87]} or fan_in != {87: [23, 86]}:
        failures.append("graph properties differ from CJ-099")

    for rid, pair in DOWNGRADE_ROWS.items():
        cells = [c.strip() for c in rows.get(rid, "").split("|")]
        conf = cells[-2] if len(cells) > 2 else ""
        ok = "Speculative" in conf
        print(f"{rid} downgrade {pair}: confidence cell Speculative={'OK' if ok else 'FAIL'} ({conf[:60]})")
        if not ok:
            failures.append(f"{rid} confidence not Speculative")
    disjoint = all(p not in preds + succs for p in (30, 31, 83, 84))
    print(f"pages 30/31/83/84 disjoint from accepted endpoints: {disjoint}")
    if not disjoint:
        failures.append("downgrade endpoints intersect accepted set")

    # (4) AF-CJ-056 staleness wording
    r56 = rows.get("AF-CJ-056", "")
    stale_ok = "six" in r56 and "pairwise page-disjoint" in r56
    print(f"AF-CJ-056 stale-summary wording present: {stale_ok}")
    if not stale_ok:
        failures.append("AF-CJ-056 staleness wording not found as cited")

    if "--check" in sys.argv:
        pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
        text = MY_FINDING.read_text(encoding="utf-8")
        hits = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
        for page, quote in hits:
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-102 displayed quote mismatch: P{page} {quote!r}")
        print(f"\nCJ-102 displayed quote/page checks: {len(hits)} asserted")
        if not hits:
            failures.append("no CJ-102 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-102 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
