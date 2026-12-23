#!/usr/bin/env python3
"""CJ-196 (sporty): offline audit of the Pages 59-60 allusion inventory.

1. The sentence quotes in the main finding's tables, joined in order, must
   equal the complete text of Page 59 and of Page 60 (full coverage).
2. Every quote in an atomic finding's evidence table must occur on its page.

Usage: python3 solving/scripts/CJ-196__sporty__audit-pages-59-60.py
Exit 0 if everything passes, 1 otherwise.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINDINGS = ROOT / "solving" / "findings"
MAIN = FINDINGS / "CJ-196__sporty__pages-59-60-allusions.md"


def norm(text):
    return " ".join(text.split())


parts = re.split(r"^## Page (\d+)$", (ROOT / "Cains_Jawbone_full_text.md").read_text("utf-8"), flags=re.M)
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
for page in (59, 60):
    rows = re.findall(rf'^\| P{page}-(\d+) \| "(.+?)" \| (?:include|exclude): ', main, flags=re.M)
    check([int(n) for n, _ in rows] == list(range(1, len(rows) + 1)), f"Page {page} row numbering")
    check(" ".join(q for _, q in rows) == pages[page], f"Page {page} rows equal full page text")
    print(f"Page {page}: {len(rows)} sentences")

atomics = [p for p in sorted(FINDINGS.glob("CJ-196__sporty__*.md")) if p != MAIN]
check(len(atomics) == 7, "seven atomic findings")
for path in atomics:
    evidence = path.read_text("utf-8").split("## Evidence")[1].split("## Reasoning")[0]
    rows = re.findall(r'^\| (\d+) \| "(.+?)" \|', evidence, flags=re.M)
    check(bool(rows), f"{path.name} has evidence rows")
    for page, quote in rows:
        check(quote in pages[int(page)], f"{path.name}: Page {page}: {quote!r}")

print(f"{checks} checks, {failures} failures")
sys.exit(bool(failures))
