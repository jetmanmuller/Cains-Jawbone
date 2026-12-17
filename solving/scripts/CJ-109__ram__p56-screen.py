#!/usr/bin/env python3
"""CJ-109 (ram) bounded antecedent screen for Page 56.

Question: which printed pages (if any) supply the presuppositions of the
Page 56 opening — "It was just when the girl from the Asolo silk mills
contended that morning was."?

Declared token families (case-insensitive, full printed pages; precedent
CJ-095/CJ-105/CJ-106/CJ-107/CJ-108): ASOLO, SILK MILLS (phrase "silk mills";
the singular substring "silk mill" was also censused and lands on the same
page).

Result shape: every declared family is book-unique to Page 56, so the
candidate pool (pages other than 56 carrying any family) is empty. The
printed predecessor Page 55 was read in full as the control. This script
asserts the censuses, the empty pool, and every literal span displayed in
the attempt/finding. It makes no predecessor-absence or exhaustiveness
claim beyond the declared families, and identifies no person.

Read-only. `--check` prints census/assertion summary; exits 1 on any failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "Cains_Jawbone_full_text.md"

FAIL = []
NCHECK = 0


def check(ok, detail):
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)


parts = re.split(r"^## Page (\d+)$", TEXT.read_text(encoding="utf-8"), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
assert len(pages) == 100, len(pages)

FAMS = {
    "ASOLO": r"asolo",
    "SILK MILLS": r"silk mills",
    "SILK MILL (singular substring)": r"silk mill",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")
    check(census[name] == [56], f"{name} occurs only on Page 56")

pool = sorted({p for hits in census.values() for p in hits} - {56})
check(pool == [], f"candidate pool (other pages carrying any family) = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (56, "It was just when the girl from the Asolo silk mills contended that morning was."),
    (55, "It had been a pretty smell."),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[55].endswith("It had been a pretty smell."),
      "printed Page 55 ends 'It had been a pretty smell.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
