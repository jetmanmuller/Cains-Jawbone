#!/usr/bin/env python3
"""Strictly verify literal quotes in the repaired CJ-007 temporal inventory.

Run from the repository root. Unlike the earlier CJ-007 verifier, this script
performs no punctuation, whitespace, or ellipsis normalization: every quoted
table span must occur literally in the page section named by its heading.
"""
import re
from pathlib import Path

SOURCE = Path("Cains_Jawbone_full_text.md")
FINDING = Path("solving/findings/CJ-015__sam__repaired-temporal-inventory.md")


def page_map(text: str, heading: str) -> dict[int, str]:
    parts = re.split(rf"^{re.escape(heading)} (\d+)\s*$", text, flags=re.M)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    expected = list(range(1, 101))
    if sorted(pages) != expected:
        raise AssertionError(f"{heading}: expected headings 1–100; got {sorted(pages)}")
    return pages


def main() -> None:
    source = SOURCE.read_text()
    finding = FINDING.read_text()
    source_pages = page_map(source, "## Page")
    inventory_pages = page_map(finding, "### Page")
    checked = 0
    failures = []

    for page_no, inventory in inventory_pages.items():
        page = source_pages[page_no]
        for line_no, line in enumerate(inventory.splitlines(), start=1):
            if not line.startswith("| “"):
                continue
            for quoted in re.findall(r"“([^”]+)”", line):
                checked += 1
                if quoted not in page:
                    failures.append((page_no, line_no, quoted))

    expected_morning = "take castor oil in the morning"
    if expected_morning not in source_pages[96]:
        failures.append((96, "source assertion", expected_morning))
    if not any(
        line.startswith("| “take castor oil in the morning” |")
        for line in inventory_pages[96].splitlines()
    ):
        failures.append((96, "inventory assertion", expected_morning))

    print(f"Source pages checked: {len(source_pages)}")
    print(f"Inventory pages checked: {len(inventory_pages)}")
    print(f"Quoted table spans checked literally: {checked}")
    print(f"Page 96 morning phrase present in source and inventory: {not any(f[0] == 96 and f[1] in ('source assertion', 'inventory assertion') for f in failures)}")
    print(f"Failures: {len(failures)}")
    for page_no, line_no, quoted in failures:
        print(f"Page {page_no}, {line_no}: {quoted!r}")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
