#!/usr/bin/env python3
"""CJ-105 (ram) bounded antecedent screen for Page 6.

Question: which printed pages (if any) supply the presuppositions of the
Page 6 opening — "I considered that venerable whose winter Achilles thought
to take from the lips of Cressida. Why not? I set fire to one end of him..."?

Declared token families (case-insensitive, full printed pages, Page 6 excluded
from pools): ACHILLES, CRESSIDA, VENERABLE, SET FIRE ("set fire"), WINTER,
OLD MAN ("old man", secondary family for the venerable-as-person reading).

Method: census each family over all 100 pages; candidate pool = pages other
than 6 carrying VENERABLE or OLD MAN; candidate tails were read in full and
scored under AF-CJ-010 (recorded in the attempt). This script asserts the
censuses, the candidate pool, and every literal span displayed in the
attempt/finding. It makes no predecessor-absence or exhaustiveness claim
beyond the declared families.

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
    "ACHILLES": r"achilles",
    "CRESSIDA": r"cressida",
    "VENERABLE": r"venerable",
    "SET FIRE": r"set fire",
    "WINTER": r"winter",
    "OLD MAN": r"old man",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")

check(census["ACHILLES"] == [6], "ACHILLES occurs only on Page 6")
check(census["CRESSIDA"] == [6], "CRESSIDA occurs only on Page 6")
check(census["VENERABLE"] == [6, 73], "VENERABLE occurs on Pages 6 and 73")
check(census["SET FIRE"] == [6], "'set fire' occurs only on Page 6")
check(census["WINTER"] == [6], "WINTER occurs only on Page 6")
check(census["OLD MAN"] == [1, 43, 45, 54, 68, 69, 74, 83],
      "OLD MAN pool is Pages 1, 43, 45, 54, 68, 69, 74, 83")

pool = sorted((set(census["VENERABLE"]) | set(census["OLD MAN"])) - {6})
check(pool == [1, 43, 45, 54, 68, 69, 73, 74, 83], f"candidate pool = {pool}")

# Displayed spans (must be literal in the named pages).
SPANS = [
    (6, "I considered that venerable whose winter Achilles thought to take from the lips of Cressida."),
    (6, "I set fire to one end of him, gloatingly, and my nerves benefited."),
    (73, "gabled and venerable, unmodernised and unambitious"),
    (1, "flew so nimbly for the dead old man"),
    (43, "has disappeared in the Dawn"),
    (45, "leading the old man up the garden"),
    (54, "Poor old man ; but everyone must bump up against his Waterloo"),
    (68, "my last crucial meeting with the old man"),
    (69, "poor old man done slowly to death before my eyes"),
    (74, "came the wise old reply"),
    (83, "the old man dropped some metallic object"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[73].endswith("hung round with"), "Page 73 ends 'hung round with' (AF-CJ-057 seam)")
check(pages[68].endswith("It distracted."), "Page 68 ends 'It distracted.'")
check(pages[69].endswith("done slowly to death before my eyes."),
      "Page 69 ends on the completed old-man death")
check(pages[5].endswith("that irritated me beyond endurance."),
      "printed Page 5 ends on the Henry irritation (control: no venerable supply)")

print(f"\n--check: {NCHECK} displayed assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
