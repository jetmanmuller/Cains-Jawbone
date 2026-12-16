#!/usr/bin/env python3
"""Independently check the displayed CJ-025 evidence table against source pages.

Run from the repository root:
    python3 solving/scripts/CJ-025__mattsantos__verify-display.py

The audit parses the actual five table rows, validates each printed-page label,
and requires every backtick-delimited displayed evidence span to occur literally
and in display order on that printed page. It does not score or infer adjacency.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-025__toby__20261216.md"
EXPECTED_PAIRS = [(6, 90), (7, 91), (8, 19), (9, 86), (10, 99)]
EXPECTED_SPANS_PER_PAGE = {6: 1, 90: 1, 7: 1, 91: 1, 8: 1, 19: 2, 9: 2, 86: 1, 10: 1, 99: 1}


def page_sections(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    result = {}
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        result[int(head.group(1))] = text[head.end():end]
    return result


def main() -> int:
    pages = page_sections(SOURCE.read_text(encoding="utf-8"))
    attempt = ATTEMPT.read_text(encoding="utf-8")
    start = attempt.index("## Evidence per link")
    end = attempt.index("## Proposed murder identifications", start)
    rows = [line for line in attempt[start:end].splitlines() if line.startswith("| Page ")]
    errors = []
    if len(rows) != len(EXPECTED_PAIRS):
        errors.append(f"expected five displayed candidate rows, found {len(rows)}")

    checked = 0
    for i, row in enumerate(rows):
        cells = row.split("|")
        if len(cells) != 5:
            errors.append(f"row {i + 1}: expected five pipe-delimited fields, got {len(cells) - 2}")
            continue
        left, right = cells[1].strip(), cells[2].strip()
        expected = EXPECTED_PAIRS[i] if i < len(EXPECTED_PAIRS) else None
        if expected is None:
            continue
        for cell, page in zip((left, right), expected):
            match = re.fullmatch(rf"Page {page}:\s*(.*)", cell)
            if not match:
                errors.append(f"row {i + 1}: expected Page {page} field, got {cell!r}")
                continue
            spans = re.findall(r"`([^`]+)`", match.group(1))
            expected_span_count = EXPECTED_SPANS_PER_PAGE[page]
            if len(spans) != expected_span_count:
                errors.append(f"row {i + 1}, Page {page}: expected {expected_span_count} displayed quote span(s), found {len(spans)}")
            if not spans:
                errors.append(f"row {i + 1}, Page {page}: no displayed backtick quote spans")
                continue
            if page not in pages:
                errors.append(f"Page {page}: absent from primary source")
                continue
            page_text = pages[page]
            cursor = 0
            for span in spans:
                checked += 1
                position = page_text.find(span, cursor)
                if position < 0:
                    errors.append(f"Page {page}: displayed span not found literally/in order: {span!r}")
                else:
                    cursor = position + len(span)

    if checked != 12:
        errors.append(f"expected 12 displayed quote spans, checked {checked}")
    if errors:
        print(f"FAIL: {len(errors)} issue(s), {checked} spans checked")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: five candidate rows and all 12 displayed quote spans occur literally "
          "in order on their cited printed pages; no quote/page mismatch.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
