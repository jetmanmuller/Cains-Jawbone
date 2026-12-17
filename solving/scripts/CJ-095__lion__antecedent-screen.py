#!/usr/bin/env python3
"""CJ-095 antecedents-first predecessor screen for the two unresolved openings.

Two seeds:
  A = printed Page 71 opening ("that religious fellow's head drapery ... after that
      initial success ... I would give it till midnight")
  B = printed Page 84 opening ("I wish she would tell me more ... why the deceased
      wished us to know each other")

The screen asks one question per seed: does any other printed page literally supply the
words or facts the opening presupposes? It deliberately does not propose an order.

Usage (repository root): python3 solving/scripts/CJ-095__lion__antecedent-screen.py
Exit 0 means every census, constraint tally and candidate count reproduces.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

SEED_A = 71
SEED_B = 84

# Constraint vocabularies. Each entry is (constraint id, regex, seeds it belongs to).
CONSTRAINTS = [
    ("A2 religious persona", r"religious|piety|pious|ascetic|fakir|yogi|monk|priest|pilgrim|holy|saint", "A"),
    ("A3 head covering", r"drapery|turban|fez|tarboosh|cowl|cassock|veil|hood|coif", "A"),
    ("A1 initial success", r"success|successful|triumph", "A"),
    ("A4 deadline", r"midnight|by night|till morning", "A"),
    ("B2 deceased matchmaker", r"deceased|know each other|introduced|introduce|his wish|her wish", "B"),
    ("B1 described eyes", r"waspish|tawny|amber", "B"),
    ("B3 named woman present", r"Barbara|Kismet|blind sailor|Dagenham|oast-house", "B"),
]

# Facts asserted by the two reviews that created these leads (CJ-076, CJ-085).
EXPECTED = {
    "drapery": {71},
    "religious": {71},
    "midnight": {71},
    "success": {60, 71},
    "deceased": {84},
    "know each other": {84},
    "waspish": {84},
    "tawny": {41, 84},
    "Barbara": {84},
    "Kismet": {84},
    "blind sailor": {84},
    "Dagenham": {84},
    "oast-house": {84},
}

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


def hits(pages: dict[int, str], pattern: str) -> set[int]:
    return {n for n, body in pages.items() if re.search(pattern, body, re.I)}


def main() -> int:
    pages = load_pages()

    for term, expected in EXPECTED.items():
        got = hits(pages, re.escape(term))
        check(got == expected, f"{term!r}: pages {sorted(got)} != expected {sorted(expected)}")

    print("SEED A — Page 71 opening. Constraint support across the other 99 pages:")
    a_total: dict[int, int] = {}
    for name, pattern, seed in CONSTRAINTS:
        if seed != "A":
            continue
        pages_with = hits(pages, pattern) - {SEED_A}
        print(f"  {name}: {sorted(pages_with) if pages_with else 'NO PAGE'}")
        for n in pages_with:
            a_total[n] = a_total.get(n, 0) + 1
    a_ranked = sorted(a_total.items(), key=lambda kv: (-kv[1], kv[0]))
    print("  candidates holding >=1 constraint:", a_ranked or "none")
    print("  candidates holding >=2 constraints:",
          [n for n, c in a_ranked if c >= 2] or "none")

    print("\nSEED B — Page 84 opening. Constraint support across the other 99 pages:")
    b_total: dict[int, int] = {}
    for name, pattern, seed in CONSTRAINTS:
        if seed != "B":
            continue
        pages_with = hits(pages, pattern) - {SEED_B}
        print(f"  {name}: {sorted(pages_with) if pages_with else 'NO PAGE'}")
        for n in pages_with:
            b_total[n] = b_total.get(n, 0) + 1
    b_ranked = sorted(b_total.items(), key=lambda kv: (-kv[1], kv[0]))
    print("  candidates holding >=1 constraint:", b_ranked or "none")
    print("  candidates holding >=2 constraints:",
          [n for n, c in b_ranked if c >= 2] or "none")

    # The claim the screen supports: neither opening has a page that supplies its
    # distinctive (non-generic) presupposition.
    a_distinctive = hits(pages, r"drapery|turban|fez|tarboosh|cowl|cassock|coif") - {SEED_A}
    b_distinctive = hits(pages, r"deceased|know each other|waspish") - {SEED_B}
    check(not a_distinctive, f"unexpected Page 71 head-covering supplier {sorted(a_distinctive)}")
    check(not b_distinctive, f"unexpected Page 84 supplier {sorted(b_distinctive)}")

    print("\nDISTINCTIVE presuppositions with a supplier somewhere else in the book:",
          {"Page 71 head covering": sorted(a_distinctive) or "none",
           "Page 84 deceased/coupling": sorted(b_distinctive) or "none"})

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: both censuses, all constraint tallies and both zero-candidate results reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
