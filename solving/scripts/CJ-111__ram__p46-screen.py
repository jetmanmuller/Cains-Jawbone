#!/usr/bin/env python3
"""CJ-111 (ram) bounded antecedent screen for Page 46.

Question: which printed pages (if any) supply the presuppositions of the
Page 46 opening — "I was glad they were married... stickler for purity in
family life... scandalous rumour of a Maltese landing... ancestress of mine...
detested being called Hal. It was she that did it."?

Declared token families (case-insensitive, full printed pages; precedent
CJ-095/CJ-105/CJ-106/CJ-107/CJ-108/CJ-109/CJ-110): MALTESE, ANCESTRESS,
WERE MARRIED (phrase "were married"), HAL (word-boundary), PURITY.

Result shape: every declared family is book-unique to Page 46, so the
candidate pool (pages other than 46 carrying any family) is empty. The
printed predecessor Page 45 was read in full as the control. This script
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
    "MALTESE": r"maltese",
    "ANCESTRESS": r"ancestress",
    "WERE MARRIED": r"were married",
    "HAL": r"\bhal\b",
    "PURITY": r"purity",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")
    check(census[name] == [46], f"{name} occurs only on Page 46")

pool = sorted({p for hits in census.values() for p in hits} - {46})
check(pool == [], f"candidate pool (other pages carrying any family) = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (46, "I was glad they were married. I had always been rather a stickler for purity in family life."),
    (46, "That scandalous rumour of a Maltese landing on our island and seducing an ancestress of mine"),
    (45, "I was glad I had not given up stealing at the doors"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[45].endswith("stealing at the doors."),
      "printed Page 45 ends 'stealing at the doors.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
