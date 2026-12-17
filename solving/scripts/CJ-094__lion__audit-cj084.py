#!/usr/bin/env python3
"""CJ-094 independent audit of the merged CJ-084 (Pages 51-75) quotation census.

Written from the primary source; the CJ-084 script is not imported.

Checks, under a re-implemented pairing convention:
  * per-page counts of U+201C / U+201D / ASCII '"' for printed Pages 51-75 match the
    table in solving/findings/CJ-084__fish__quote-inventory.md;
  * the ten page-local paired spans the finding displays occur exactly, on the pages it
    assigns them to, and no other page in 51-75 carries a paired span;
  * no unpaired curly mark and no straight ASCII double quote anywhere in the 25 pages;
  * block cross-check: whole-file totals are balanced and split 4 (Pages 1-25) / 3 (26-50)
    / 10 (51-75) / 5 (76-100), so the block inventory accounts for every mark in the file.

Usage (repository root): python3 solving/scripts/CJ-094__lion__audit-cj084.py
Exit 0 means the census, all displayed spans and the balance cross-check reproduce.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving" / "findings" / "CJ-084__fish__quote-inventory.md"

OPEN, CLOSE, ASCII = "\u201c", "\u201d", '"'

# The finding's generated table, transcribed: page -> (opens, closes, ascii).
DECLARED_COUNTS = {66: (1, 1, 0), 71: (2, 2, 0), 73: (1, 1, 0), 74: (6, 6, 0)}

# The ten paired spans the finding displays, in page order.
DECLARED_SPANS = [
    (66, "“I don’t call that very terrible,”"),
    (71, "“I will,”"),
    (71, "“express my duty in his eye.”"),
    (73, "“The Mumpers.”"),
    (74, "“Will anyone know about them?”"),
    (74, "“There is no danger of that,”"),
    (74, "“I bought them secretly in Leningrad from a little humpbacked fellow, a "
         "double-faced Quasimodo of the Ogpu.”"),
    (74, "“From the secret police?”"),
    (74, "“Goodness gracious!”"),
    (74, "“But it so seldom is,”"),
]

BLOCKS = [(1, 25), (26, 50), (51, 75), (76, 100)]
EXPECTED_BLOCK_SPANS = {1: 4, 26: 3, 51: 10, 76: 5}

failures: list[str] = []


def check(ok: bool, msg: str) -> None:
    if not ok:
        failures.append(msg)


def load_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(list(pages) == list(range(1, 101)), f"page headings not 1-100 (got {len(pages)})")
    return pages


def page_spans(body: str) -> tuple[list[str], list[str]]:
    """Pair each curly open with the next curly close on the same page."""
    spans, unpaired = [], []
    i = 0
    while True:
        a = body.find(OPEN, i)
        if a < 0:
            break
        b = body.find(CLOSE, a + 1)
        if b < 0:
            unpaired.append(body[a:a + 40])
            break
        spans.append(body[a:b + 1])
        i = b + 1
    # a close before the first open, or a stray close after the last span
    if body.count(CLOSE) > len(spans):
        unpaired.append("extra closing marks")
    if spans and body.find(CLOSE) < body.find(OPEN):
        unpaired.append("closing mark before first opening mark")
    return spans, unpaired


def main() -> int:
    pages = load_pages()

    # 1. per-page counts 51-75 against the finding's table
    all_counts = {}
    for n in range(51, 76):
        body = pages[n]
        counts = (body.count(OPEN), body.count(CLOSE), body.count(ASCII))
        all_counts[n] = counts
        declared = DECLARED_COUNTS.get(n, (0, 0, 0))
        check(counts == declared, f"Page {n}: counts {counts} != displayed {declared}")
        if n not in DECLARED_COUNTS:
            check(counts == (0, 0, 0), f"Page {n}: undeclared marks {counts}")

    # 2. spans, exactly as displayed
    found: list[tuple[int, str]] = []
    for n in range(51, 76):
        spans, unpaired = page_spans(pages[n])
        check(not unpaired, f"Page {n}: unpaired marks {unpaired}")
        found.extend((n, s) for s in spans)
        check(pages[n].count(ASCII) == 0, f"Page {n}: straight ASCII double quote present")
    check(found == DECLARED_SPANS, "recovered spans differ from the ten displayed spans")

    # 3. block cross-check over the whole file
    totals = {"open": 0, "close": 0, "ascii": 0, "spans": 0}
    per_block: dict[int, int] = {}
    for lo, hi in BLOCKS:
        block_spans = 0
        for n in range(lo, hi + 1):
            body = pages[n]
            totals["open"] += body.count(OPEN)
            totals["close"] += body.count(CLOSE)
            totals["ascii"] += body.count(ASCII)
            block_spans += len(page_spans(body)[0])
        per_block[lo] = block_spans
        totals["spans"] += block_spans
        check(block_spans == EXPECTED_BLOCK_SPANS[lo],
              f"block {lo}-{hi}: {block_spans} spans != expected {EXPECTED_BLOCK_SPANS[lo]}")
    check(totals["open"] == totals["close"], f"whole file unbalanced: {totals}")
    check(totals["open"] == totals["spans"], f"whole file has marks outside page-local pairs: {totals}")
    check(totals["ascii"] == 0, f"whole file carries {totals['ascii']} straight double quotes")

    print("Pages 51-75 with marks:", {n: c for n, c in all_counts.items() if any(c)})
    print("spans recovered:", len(found), "| displayed:", len(DECLARED_SPANS))
    print("block spans (1-25 / 26-50 / 51-75 / 76-100):",
          [per_block[b[0]] for b in BLOCKS])
    print("whole-file totals:", totals)

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: per-page counts, all ten displayed spans, and the block balance all reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
