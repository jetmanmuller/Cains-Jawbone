#!/usr/bin/env python3
"""CJ-067 independent audit of twin's CJ-063 Pages 86-90 bounded pilot.

Re-derived from Cains_Jawbone_full_text.md only (twin's screen script is not
imported): (1) every displayed quote asserted by CJ-063's script/attempt is
checked literally on its stated printed page; (2) boundary-placement claims
(end/start fragments) are checked; (3) lexical rankings are recomputed with
CJ-063's stated token rules (600-char windows, >=4-letter ASCII words, stated
stoplist, lower page breaks ties) for seeds 86-90 forward and for reverse
targets 24, 87, 52, 33, 49, 80, 64, 37, 8, 71. Ranking agreement is a
reproduction check only; scores in the review finding are interpretive.
Run from the repository root:
    python3 solving/scripts/CJ-067__ram__audit-cj063.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

STOP = set("that this with from have were been would could should there their them they when then into about only some what your which where while".split())

# Displayed spans attributed in CJ-063 attempt/finding/script: (page, quote)
QUOTES = [
    (86, "poet’s lines"), (86, "quiet feet"),
    (24, "Of Cathleen, the daughter of Houlihan."),
    (87, "Of the old bold mate of Henry Morgan."),
    (23, "the heart’s delight"),
    (52, "the mind’s feet"), (33, "a box with his name on it"),
    (87, "a loathsome mass of detestable putrescence"),
    (49, "I always feel a bit dazed"), (80, "Hospitality, when I came to consider it"),
    (88, "mice were dancing on my little slab"), (64, "that was the last day"),
    (89, "it lay at that moment beneath my lips"), (37, "Death’s clumsy fingered"),
    (8, "Could I be developing a green-eyed streak?"),
    (90, "It all seemed so fatuous."), (71, "But next day that religious fellow’s head drapery"),
]

# Boundary-placement claims: (page, kind, fragment) kind in {start, end, interior}
PLACEMENTS = [
    (86, "end", "quiet feet"),
    (23, "end", "the heart’s delight"),
    (24, "start", "Of Cathleen, the daughter of Houlihan."),
    (87, "start", "Of the old bold mate of Henry Morgan."),
    (87, "end", "a loathsome mass of detestable putrescence."),
    (88, "end", "mice were dancing on my little slab."),
    (90, "end", "It all seemed so fatuous."),
    (89, "interior", "it lay at that moment beneath my lips"),
    (49, "start", "I always feel a bit dazed"),
    (80, "start", "Hospitality, when I came to consider it"),
    (64, "interior", "that was the last day"),
    (37, "start", "Death’s clumsy fingered"),
    (8, "start", "Could I be developing a green-eyed streak?"),
    (71, "start", "But next day that religious fellow’s head drapery"),
]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def words(s: str) -> set[str]:
    return set(re.findall(r"\b[a-z]{4,}\b", s.lower())) - STOP


def rank(pages: dict[int, str], page: int, reverse: bool = False):
    out = []
    for j in range(1, 101):
        if j == page:
            continue
        a, b = (j, page) if reverse else (page, j)
        hits = words(pages[a][-600:]) & words(pages[b][:600])
        out.append((-len(hits), j))
    return sorted(out)


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    for page, q in QUOTES:
        if q not in pages.get(page, ""):
            failures.append(f"quote/page mismatch P{page}: {q!r}")
    print(f"displayed quote/page checks: {len(QUOTES)} asserted; failures: {len([f for f in failures if f.startswith('quote')])}")

    for page, kind, frag in PLACEMENTS:
        body = pages[page].rstrip()
        ok = (body.startswith(frag) if kind == "start"
              else body.endswith(frag) if kind == "end"
              else frag in body and not body.endswith(frag))
        print(f"placement P{page} {kind}: {'OK' if ok else 'FAIL'} {frag[:55]!r}")
        if not ok:
            failures.append(f"placement P{page} {kind}: {frag!r}")

    # Context of the two lexical-top interior quotes for seed 86
    for page, q in ((52, "the mind’s feet"), (33, "a box with his name on it")):
        i = pages[page].find(q)
        print(f"context P{page} @{i}: ...{pages[page][max(0,i-60):i+len(q)+40]!r}...")

    print("\nFORWARD top-5 (score, page):")
    tops = {}
    for seed in range(86, 91):
        r = rank(pages, seed)
        tops[seed] = r
        print(f"  seed {seed}: {r[:5]}")
    f86 = tops[86]
    second_score = f86[1][0]
    tied = [p for s, p in f86 if s == second_score]
    print(f"seed 86: top={f86[0]}, #2 score={second_score} tied pages={tied} (count={len(tied)})")

    print("\nREVERSE top-5 predecessors (score, page) and rank of key seeds:")
    for target in (24, 87, 52, 33, 49, 80, 64, 37, 8, 71):
        r = rank(pages, target, reverse=True)
        pos = {page: i + 1 for i, (_, page) in enumerate(r)}
        extra = ""
        if target in (24, 87):
            extra = f" | rank(86)={pos.get(86)} rank(23)={pos.get(23)}"
        print(f"  target {target}: top5={r[:5]}{extra}")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll quote, placement and reproduction assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
