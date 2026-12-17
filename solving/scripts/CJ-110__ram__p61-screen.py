#!/usr/bin/env python3
"""CJ-110 (ram) bounded antecedent screen for Page 61.

Question: which printed pages (if any) supply the presuppositions of the
Page 61 opening — "I had always been proud of my namesake, the Great
Lexicographer, as we, not unnaturally, called him in the family... After all
he had been born at Colney Hatch."?

Declared token families (case-insensitive, full printed pages; precedent
CJ-095/CJ-105/CJ-106/CJ-107/CJ-108/CJ-109): LEXICOGRAPHER, NAMESAKE,
COLNEY HATCH (phrase "colney hatch").

Method: candidate pool = pages other than 61 carrying LEXICOGRAPHER or
NAMESAKE; candidate tails were read in full and scored under AF-CJ-010
(recorded in the attempt). Scoring distinguishes identification-supply (the
Great Lexicographer epithet, which Page 61 presupposes) from bare-token
supply (the word "namesake" without the identification). This script asserts
the censuses, the pool, and every literal span displayed in the
attempt/finding. It makes no predecessor-absence or exhaustiveness claim
beyond the declared families, and identifies no person.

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
    "LEXICOGRAPHER": r"lexicographer",
    "NAMESAKE": r"namesake",
    "COLNEY HATCH": r"colney hatch",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")

check(census["LEXICOGRAPHER"] == [61, 64], "LEXICOGRAPHER occurs on Pages 61 and 64")
check(census["NAMESAKE"] == [15, 18, 61], "NAMESAKE occurs on Pages 15, 18, 61")
check(census["COLNEY HATCH"] == [61], "'Colney Hatch' occurs only on Page 61")

pool = sorted((set(census["LEXICOGRAPHER"]) | set(census["NAMESAKE"])) - {61})
check(pool == [15, 18, 64], f"candidate pool = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (61, "I had always been proud of my namesake, the Great Lexicographer, as we, not unnaturally, called him in the family."),
    (61, "After all he had been born at Colney Hatch."),
    (64, "the Great Lexicographer had tasted Lotus with him"),
    (15, "my namesake wrote a letter"),
    (18, "as my namesake said"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[60].endswith("for ever and for ever."),
      "printed Page 60 ends 'for ever and for ever.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
