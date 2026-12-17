#!/usr/bin/env python3
"""CJ-108 (ram) bounded antecedent screen for Page 16.

Question: which printed pages (if any) supply the presuppositions of the
Page 16 opening — "One's eyebrows were one's own, I always thought. Though I
did remember a case---Aunt Mary's, to be precise---when it was not so. She
had met him after the explosion, of course..."?

Declared token families (case-insensitive, full printed pages; precedent
CJ-095/CJ-105/CJ-106/CJ-107): EYEBROW, EXPLOSION, AUNT MARY (phrase
"aunt mary").

Result shape: every declared family is book-unique to Page 16, so the
candidate pool (pages other than 16 carrying any family) is empty. The
printed predecessor Page 15 was read in full as the control. This script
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
    "EYEBROW": r"eyebrow",
    "EXPLOSION": r"explosion",
    "AUNT MARY": r"aunt mary",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")
    check(census[name] == [16], f"{name} occurs only on Page 16")

pool = sorted({p for hits in census.values() for p in hits} - {16})
check(pool == [], f"candidate pool (other pages carrying any family) = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (16, "One’s eyebrows were one’s own, I always thought. Though I did remember a case---Aunt Mary’s, to be precise---when it was not so. She had met him after the explosion, of course"),
    (15, "Sarah’s left eye was injured, and there appeared a black spot on her breast"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[15].endswith("but not the least sign of life was found in either."),
      "printed Page 15 ends 'but not the least sign of life was found in either.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
