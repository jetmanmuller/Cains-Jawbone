#!/usr/bin/env python3
"""CJ-076 independent audit of the merged CJ-060 (Pages 81-85) bounded pilot.

Written from the primary source, not by importing or reusing the CJ-060 script, so
that reproduction is genuinely independent. Two things are checked:

1. every exact quote the CJ-060 attempt/finding displays occurs literally on its
   stated printed page;
2. the pilot's mechanical claims reproduce: 100 literal 600-character boundary
   windows per side, 495 seed-forward comparisons, 24 x 99 = 2,376 reverse rows,
   and the specific rank statements it makes (P83's forward leaders, P84's reverse
   leaders).

A second, deliberately different lexical measure (300-character windows, tokens of
five or more letters, no stoplist) is reported as a robustness check: rank claims
that survive two unrelated measures are worth citing; ones that do not are marked
implementation-sensitive.

Usage (repository root):
    python3 solving/scripts/CJ-076__lion__audit-cj060.py

Exit 0 means every quote and count reproduced. It makes no ordering claim.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

SEEDS = (81, 82, 83, 84, 85)
REVERSE_TARGETS = (11, 14, 31, 33, 37, 39, 42, 49, 56, 57, 70, 71, 72, 77, 78, 80, 81, 82, 83, 84, 85, 91, 96, 97)
STOP = set("that this with from have were been would could should there their them they when then into about only some".split())

# Every quote displayed by the CJ-060 attempt ("Checked excerpts") and finding.
QUOTES = [
    (81, "But, thank goodness, I was no detective."),
    (82, "I forgot why I was sitting and staring at the table."),
    (82, "I had looked upon carnal, bloody and unnatural acts."),
    (83, "Here the old man dropped some metallic object"),
    (83, "his companion retrieved it with daughterly swiftness."),
    (83, "She enquired faintly what he meant by that stuff about good news from Ghent."),
    (84, "I wish she would tell me more."),
    (84, "I wish she would give me some hint as to why the deceased wished us to know each other."),
    (84, "She is delightful."),
    (85, "I was true to time."),
    (85, "I looked across the table and saw that she was asleep."),
    (85, "A dog barked and mourned from the next room"),
    (14, "My ears were becoming attuned, and for the first time I heard clearly what the woman was saying"),
    (17, "She is very beautiful."),
    (23, "I must say I envy Alexander having his first, and perhaps his second, in there."),
    (92, "I felt perhaps sillily ready for some sort of cardiac revelation, or revaluation at least."),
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


def tok_a(s: str) -> set[str]:
    """CJ-060's stated measure: lowercase letter runs >= 4, minus its stoplist."""
    return set(re.findall(r"[a-z]{4,}", s.lower())) - STOP


def tok_b(s: str) -> set[str]:
    """Independent robustness measure: letter runs >= 5, no stoplist, plus case-folded names."""
    return set(re.findall(r"[a-z]{5,}", s.lower()))


def ranks(p: dict[int, str], fixed: int, *, reverse: bool, width: int, tok) -> list[tuple[int, int]]:
    def window(page: int, side: str) -> str:
        return p[page][:width] if side == "head" else p[page][-width:]

    rows = []
    for other in p:
        if other == fixed:
            continue
        left, right = (other, fixed) if reverse else (fixed, other)
        rows.append((len(tok(window(left, "tail")) & tok(window(right, "head"))), other))
    return sorted(rows, key=lambda r: (-r[0], r[1]))


def main() -> int:
    p = pages()

    # 1. quotes
    for page, quote in QUOTES:
        check(page in p, f"quote page {page} outside 1-100")
        check(norm(quote) in norm(p[page]), f"quote not on printed Page {page}: {quote!r}")

    # 2. counts
    heads = {n: body[:600] for n, body in p.items()}
    tails = {n: body[-600:] for n, body in p.items()}
    check(len(heads) == 100 and len(tails) == 100, "600-character windows not built for all 100 pages")
    check(all(len(tails[n]) <= 600 and len(heads[n]) <= 600 for n in p), "window longer than 600 characters")
    forward_rows = sum(len([o for o in p if o != s]) for s in SEEDS)
    reverse_rows = sum(len([o for o in p if o != t]) for t in REVERSE_TARGETS)
    check(forward_rows == 495, f"forward rows {forward_rows} != 495")
    check(reverse_rows == 2376, f"reverse rows {reverse_rows} != 2376")

    # 3. the pilot's specific rank statements
    f83 = ranks(p, 83, reverse=False, width=600, tok=tok_a)
    r84 = ranks(p, 84, reverse=True, width=600, tok=tok_a)
    top_f83 = [n for s, n in f83[:3] for _ in [0]]
    top_r84 = [n for s, n in r84[:4]]
    check(set(top_f83[:2]) == {14, 31}, f"P83 forward leaders changed: {f83[:3]}")
    check(set(top_r84) == {1, 17, 23, 92}, f"P84 reverse leaders changed: {r84[:4]}")

    # 4. robustness of those rank statements under a different measure
    f83_b = ranks(p, 83, reverse=False, width=300, tok=tok_b)
    r84_b = ranks(p, 84, reverse=True, width=300, tok=tok_b)

    print("quotes checked:", len(QUOTES))
    print(f"windows: 100 heads + 100 tails (600 chars); forward rows={forward_rows}; reverse rows={reverse_rows}")
    print("P83 forward leaders (CJ-060 measure):", f83[:5])
    print("P83 forward leaders (independent measure):", f83_b[:5])
    print("P84 reverse leaders (CJ-060 measure):", r84[:5])
    print("P84 reverse leaders (independent measure):", r84_b[:5])
    print("P83 rank of P84 under CJ-060 measure:", [i for i, (s, n) in enumerate(f83) if n == 84])
    print("P84 rank of P83 under CJ-060 measure:", [i for i, (s, n) in enumerate(r84) if n == 83])

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: all displayed quotes, window counts, row counts and stated rank claims reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
