#!/usr/bin/env python3
"""CJ-107 (ram) bounded antecedent screen for Page 76.

Question: which printed pages (if any) supply the presuppositions of the
Page 76 opening — "Looking over at the sly sideways smile which seemed to
fill all the foreground opposite me, I could not help recalling old Lord
Pentarry and his minion."?

Declared token families (case-insensitive, full printed pages; precedent
CJ-095/CJ-105/CJ-106): PENTARRY, MINION, SIDEWAYS SMILE (phrase "sideways
smile"), BILLHOOK (secondary, from the opening's second sentence), FOREGROUND
OPPOSITE (phrase "foreground opposite").

Result shape: every declared family is book-unique to Page 76, so the
candidate pool (pages other than 76 carrying any family) is empty. The
printed predecessor Page 75 was read in full as the control. This script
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
    "PENTARRY": r"pentarry",
    "MINION": r"minion",
    "SIDEWAYS SMILE": r"sideways smile",
    "BILLHOOK": r"billhook",
    "FOREGROUND OPPOSITE": r"foreground opposite",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")
    check(census[name] == [76], f"{name} occurs only on Page 76")

pool = sorted({p for hits in census.values() for p in hits} - {76})
check(pool == [], f"candidate pool (other pages carrying any family) = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (76, "Looking over at the sly sideways smile which seemed to fill all the foreground opposite me, I could not help recalling old Lord Pentarry and his minion."),
    (75, "the blight on the May, or on the delight that is as wide-eyed as a marigold"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[75].endswith("as wide-eyed as a marigold."),
      "printed Page 75 ends 'as wide-eyed as a marigold.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
