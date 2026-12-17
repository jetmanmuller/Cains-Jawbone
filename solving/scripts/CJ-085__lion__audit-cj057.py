#!/usr/bin/env python3
"""CJ-085 independent audit of the merged CJ-057 (Pages 71-75) bounded pilot.

Re-implemented from the primary source; the CJ-057 script is not imported.

Checks:
  * every exact excerpt/page assertion the CJ-057 artifacts display (11 rows in the
    finding table plus 2 further ones asserted by its script: 13 in total; the finding's
    prose says "12", a documentation count that does not match either figure);
  * 100 pages, 495 forward rows (5 seeds x 99) and 2,475 reverse rows
    (25 selected targets x 99), rebuilding the pilot's target selection rule
    (top five forward lexical finalists per seed plus its manually noticed
    candidates);
  * the pilot's specific rank statements: P74 is 44th as P73's successor,
    P74 is 98th among P75's predecessors, P71 is 2nd as P75's successor.
A second, deliberately different measure is printed for robustness only.

Usage (repository root):  python3 solving/scripts/CJ-085__lion__audit-cj057.py
Exit 0 means every quote, count and rank statement reproduced.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

SEEDS = (71, 72, 73, 74, 75)
EXTRAS = {71: [], 72: [73, 74], 73: [74], 74: [75], 75: [71, 36]}

QUOTES = [
    (73, "the little airless secret rooms hung round with"),
    (74, "photographs of young and laughing athletes"),
    (66, "the solemn old Hall, hung round with"),
    (67, "the darker works of Beardsley and Felicien Rops"),
    (74, "The red rose and the white only remained"),
    (75, "Thinking kindly of those two other flowers"),
    (75, "after a scant four-and-twenty hours"),
    (75, "the blight on the May"),
    (71, "But next day"),
    (71, "I felt that I was letting May down"),
    (36, "on the morning after I had introduced him"),
    # excerpts the pilot's script also asserts but the finding table does not display
    (72, "The complete novel length looked better. It was called Savage Conqueror, and I liked that."),
    (36, "I would give him another day"),
]

failures: list[str] = []


def check(ok: bool, msg: str) -> bool:
    if not ok:
        failures.append(msg)
    return ok


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    p = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(list(p) == list(range(1, 101)), f"page headings not 1-100 (got {len(p)})")
    return p


def words_a(s: str) -> set[str]:
    """CJ-057's measure: distinct lowercase ASCII runs >= 4 letters, no stoplist."""
    return set(re.findall(r"\b[a-z]{4,}\b", s.lower()))


def words_b(s: str) -> set[str]:
    """Independent robustness measure: runs >= 5 letters, 300-char windows."""
    return set(re.findall(r"\b[a-z]{5,}\b", s.lower()))


def ranking(p: dict[int, str], seed: int, *, reverse: bool, width: int, words) -> list[tuple[int, int]]:
    rows = []
    for cand in p:
        if cand == seed:
            continue
        a, b = (cand, seed) if reverse else (seed, cand)
        rows.append((len(words(p[a][-width:]) & words(p[b][:width])), cand))
    return sorted(rows, key=lambda r: (-r[0], r[1]))


def rank_of(rows: list[tuple[int, int]], page: int) -> int:
    return next(i for i, (_, n) in enumerate(rows, 1) if n == page)


def main() -> int:
    p = pages()

    for page, quote in QUOTES:
        check(page in p, f"quote page {page} outside 1-100")
        check(norm(quote) in norm(p[page]), f"quote not on printed Page {page}: {quote!r}")

    # rebuild the pilot's selected reverse targets and row counts
    selected: set[int] = set()
    for seed in SEEDS:
        selected |= {n for _, n in ranking(p, seed, reverse=False, width=220, words=words_a)[:5]}
        selected |= set(EXTRAS[seed])
    forward_rows = sum(len([o for o in p if o != s]) for s in SEEDS)
    reverse_rows = sum(len([o for o in p if o != t]) for t in selected)
    check(forward_rows == 495, f"forward rows {forward_rows} != 495")
    check(len(selected) == 25, f"selected reverse targets {len(selected)} != 25")
    check(reverse_rows == 2475, f"reverse rows {reverse_rows} != 2475")

    f73 = ranking(p, 73, reverse=False, width=220, words=words_a)
    f75 = ranking(p, 75, reverse=False, width=220, words=words_a)
    r75 = ranking(p, 75, reverse=True, width=220, words=words_a)
    check(rank_of(f73, 74) == 44, f"P74 as P73 successor ranks {rank_of(f73, 74)}, not 44")
    check(rank_of(r75, 74) == 98, f"P74 among P75 predecessors ranks {rank_of(r75, 74)}, not 98")
    check(rank_of(f75, 71) == 2, f"P71 as P75 successor ranks {rank_of(f75, 71)}, not 2")

    # robustness: same questions under a different measure
    f73_b = ranking(p, 73, reverse=False, width=300, words=words_b)
    f75_b = ranking(p, 75, reverse=False, width=300, words=words_b)

    print("quote assertions:", len(QUOTES))
    print(f"pages=100 forward_rows={forward_rows} selected_targets={len(selected)} reverse_rows={reverse_rows}")
    print("P74 as P73 successor:", rank_of(f73, 74), "| independent measure:", rank_of(f73_b, 74))
    print("P74 among P75 predecessors:", rank_of(r75, 74))
    print("P71 as P75 successor:", rank_of(f75, 71), "| independent measure:", rank_of(f75_b, 71))
    print("P73 forward leaders:", f73[:5])
    print("P75 forward leaders:", f75[:5])

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: quotes, page counts, row counts and the pilot's rank statements reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
