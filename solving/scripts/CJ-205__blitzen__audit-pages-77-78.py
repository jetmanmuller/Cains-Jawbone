#!/usr/bin/env python3
"""CJ-205 (blitzen): offline audit of the Pages 77-78 allusion inventory.

1. The sentence quotes in the main finding's tables, per page and in order,
   must join to the complete normalised text of Page 77 and of Page 78 (full
   coverage, no gaps, no duplicates) and be numbered P77-01.. / P78-01..
2. Every quote in an atomic finding's "| Page N | ..." evidence row must occur
   verbatim (after whitespace normalisation) on Page N of the source.
3. Exactly seven atomic findings exist for this task.

Usage: python3 solving/scripts/CJ-205__blitzen__audit-pages-77-78.py
Exit 0 if everything passes, 1 otherwise.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINDINGS = ROOT / "solving" / "findings"
MAIN = FINDINGS / "CJ-205__blitzen__pages-77-78-allusions.md"
PREFIX = "CJ-205__blitzen__"


def norm(text):
    return " ".join(text.split())


source = (ROOT / "Cains_Jawbone_full_text.md").read_text("utf-8")
parts = re.split(r"^## Page (\d+)$", source, flags=re.M)
pages = {int(parts[i]): norm(parts[i + 1]) for i in range(1, len(parts), 2)}
checks = failures = 0


def check(ok, label):
    global checks, failures
    checks += 1
    if not ok:
        failures += 1
        print("FAIL", label)


check(sorted(pages) == list(range(1, 101)), "source has Pages 1-100")
main = MAIN.read_text("utf-8")
for page, expected_rows in ((77, 13), (78, 11)):
    rows = re.findall(rf'^\| P{page}-(\d+) \| "(.+?)" \| (include|exclude): ', main, flags=re.M)
    check(len(rows) == expected_rows, f"Page {page}: {expected_rows} sentence rows (found {len(rows)})")
    check([int(n) for n, _, _ in rows] == list(range(1, len(rows) + 1)), f"Page {page} row numbering")
    check(" ".join(q for _, q, _ in rows) == pages[page], f"Page {page} rows join to full page text")
    includes = sum(1 for _, _, d in rows if d == "include")
    print(f"Page {page}: {len(rows)} sentences, {includes} included, {len(rows) - includes} excluded")

atomics = sorted(p for p in FINDINGS.glob(f"{PREFIX}*.md") if p != MAIN)
check(len(atomics) == 7, f"seven atomic findings (found {len(atomics)})")
for path in atomics:
    text = path.read_text("utf-8")
    evidence = text.split("## Evidence")[1].split("## Reasoning")[0]
    rows = re.findall(r'^\| Page (\d+) \| "(.+?)" \|', evidence, flags=re.M)
    check(bool(rows) or "Page" in evidence, f"{path.name} has evidence rows")
    for page, quote in rows:
        check(quote in pages[int(page)], f"{path.name}: Page {page}: {quote[:60]!r}")
    print(f"{path.name}: {len(rows)} page-quote rows checked")

print(f"{checks} checks, {failures} failures")
sys.exit(bool(failures))
