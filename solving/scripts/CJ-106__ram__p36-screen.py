#!/usr/bin/env python3
"""CJ-106 (ram) bounded antecedent screen for Page 36.

Question: which printed pages (if any) supply the presuppositions of the
Page 36 opening — "Strange that old Calabar, as I called him, should fail me;
yet on the morning after I had introduced him to the person most concerned, I
felt certain that I could not rely on him."?

Declared token families (case-insensitive, full printed pages, Page 6-style
precedent CJ-095/CJ-105): CALABAR (defining token), INTRODUCED (secondary —
the introduction event), MOST CONCERNED (phrase), FAIL ME, RELY ON HIM.

Method: census each family over all 100 pages; candidate pool = pages other
than 36 carrying CALABAR or INTRODUCED; candidate tails were read in full and
scored under AF-CJ-010 (recorded in the attempt). This script asserts the
censuses, the pool, and every literal span displayed in the attempt/finding.
It makes no predecessor-absence or exhaustiveness claim beyond the declared
families, and identifies no person.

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
    "CALABAR": r"calabar",
    "INTRODUCED": r"introduced",
    "MOST CONCERNED": r"most concerned",
    "FAIL ME": r"fail me",
    "RELY ON HIM": r"rely on him",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")

check(census["CALABAR"] == [21, 36], "CALABAR occurs on Pages 21 and 36")
check(census["INTRODUCED"] == [29, 36, 53, 89], "INTRODUCED occurs on Pages 29, 36, 53, 89")
check(census["MOST CONCERNED"] == [36], "'most concerned' occurs only on Page 36")
check(census["FAIL ME"] == [36], "'fail me' occurs only on Page 36")
check(census["RELY ON HIM"] == [36], "'rely on him' occurs only on Page 36")

pool = sorted((set(census["CALABAR"]) | set(census["INTRODUCED"])) - {36})
check(pool == [21, 29, 53, 89], f"candidate pool = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (36, "Strange that old Calabar, as I called him, should fail me ; yet on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him."),
    (21, "my rough old friend Calabar Bean to help me"),
    (21, "in making friends with Henry"),
    (29, "introduced him to my lobelia and to my pretty lords and ladies"),
    (53, "that had just been introduced to me"),
    (89, "anyone to whom one has just been introduced is almost unbearable"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[29].endswith("but one never knew."), "Page 29 ends 'but one never knew.'")
check(pages[35].endswith("went out to sniff the new air."),
      "printed Page 35 ends 'went out to sniff the new air.' (control: no supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
