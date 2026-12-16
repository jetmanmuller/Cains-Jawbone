#!/usr/bin/env python3
"""Independently audit CJ-005 quote/page membership and section structure.

Run from the repository root:
    python3 solving/scripts/CJ-013__fitzwallace__verify-cj005.py

This checks only the documented evidence inventory, not its exhaustiveness or
any interpretation/order/identity claim.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving/findings/CJ-005__white__pages-51-75.md"


def sections(text: str, pattern: str) -> dict[int, str]:
    headings = list(re.finditer(pattern, text, re.MULTILINE))
    result = {}
    for index, heading in enumerate(headings):
        number = int(heading.group(1))
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        result[number] = text[heading.end():end]
    return result


def normalize(text: str) -> str:
    return "".join(text.split())


def main() -> int:
    source_pages = sections(SOURCE.read_text(encoding="utf-8"), r"^## Page (\d+)\s*$")
    finding_text = FINDING.read_text(encoding="utf-8")
    evidence_start = finding_text.index("## Evidence")
    evidence_end = finding_text.index("## Reasoning", evidence_start)
    finding_pages = sections(finding_text[evidence_start:evidence_end], r"^### Page (\d+)\s*$")
    expected = set(range(51, 76))
    errors = []
    if set(finding_pages) != expected:
        errors.append(f"finding page headings differ from 51–75: {sorted(finding_pages)}")

    quote_count = 0
    required_categories = ("Voice / distinctive", "Names / setting", "Time", "Echoes / references")
    for page, body in finding_pages.items():
        if page not in source_pages:
            errors.append(f"Page {page}: absent from source")
            continue
        for category in required_categories:
            if f"**{category}:**" not in body:
                errors.append(f"Page {page}: missing category {category!r}")
        for quote in re.findall("“([^”]+)”", body):
            quote_count += 1
            if normalize(quote) not in normalize(source_pages[page]):
                errors.append(f"Page {page}: quote not found on cited page: {quote!r}")

    if quote_count != 419:
        errors.append(f"expected 419 quoted excerpts, found {quote_count}")
    if errors:
        print(f"FAIL: {len(errors)} issue(s); checked {quote_count} quoted excerpts")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: Pages 51–75 all present; four inventory categories per page; "
          "419 quoted excerpts occur on their stated page; 0 mismatches.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
