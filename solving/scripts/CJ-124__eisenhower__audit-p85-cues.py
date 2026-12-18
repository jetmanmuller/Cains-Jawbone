#!/usr/bin/env python3
"""CJ-124 complementary cue-coverage audit for printed Page 85.

Scope: census a predeclared set of end-state cue families in the FIRST 300
characters of each printed page other than Page 85. This is a complementary
semantic/lexical coverage check, not a rerun of CJ-060's 495 Page-85-to-start
600-character overlap rows and not a claim of semantic exhaustiveness.

Run from repository root:
    python3 solving/scripts/CJ-124__eisenhower__audit-p85-cues.py
    python3 solving/scripts/CJ-124__eisenhower__audit-p85-cues.py --check

Cue families are grounded in Page 85's printed tail and fixed before the
whole-book opening census:
  DOG_WORD: dog/dogs;
  VOCALIZATION: bark/mourn/howl/whine/yelp/cry forms;
  ROOM_LOCATION: room;
  HENRY_SEPARATION: Henry within 100 characters of leave/drive/home/back forms;
  STUFF_POSSESSION: stuff within 100 characters of want/have/possess forms;
  FOR_EVER: the phrase "for ever" or "forever".

The scanner reports the family-by-family hit pages and union pool, then
verifies the Page 85 seed phrases and manually selected candidate excerpts.
It does not score or identify a page order. Exit status is nonzero if the
source page count, hard-coded census, pool, or displayed quotes drift.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
WINDOW = 300
PRIOR_CJ060_LEADERS = {37, 42, 80, 91}

FAMILIES = {
    "DOG_WORD": r"\bdogs?\b",
    "VOCALIZATION": r"\b(?:bark\w*|mourn\w*|howl\w*|whin\w*|yelp\w*|cry\w*)\b",
    "ROOM_LOCATION": r"\broom\b",
    "HENRY_SEPARATION": (
        r"(?:\bhenry\b.{0,100}\b(?:left|leave|leaves|leaving|drove|drive|driving|home|back)\b"
        r"|\b(?:left|leave|leaves|leaving|drove|drive|driving|home|back)\b.{0,100}\bhenry\b)"
    ),
    "STUFF_POSSESSION": (
        r"(?:\bstuff\b.{0,100}\b(?:want\w*|have|has|had|possess\w*)\b"
        r"|\b(?:want\w*|have|has|had|possess\w*)\b.{0,100}\bstuff\b)"
    ),
    "FOR_EVER": r"\bfor\s+ever\b|\bforever\b",
}

# Frozen census computed from the original primary-source page bodies using
# exactly FAMILIES and WINDOW above. These make a later --check detect drift.
EXPECTED_HITS = {
    "DOG_WORD": [],
    "VOCALIZATION": [],
    "ROOM_LOCATION": [19],
    "HENRY_SEPARATION": [26],
    "STUFF_POSSESSION": [],
    "FOR_EVER": [],
}
EXPECTED_POOL: list[int] = [19, 26]

# Exact Page 85 seed phrases and the two full-context candidate cues cited in
# the finding. These checks establish phrase/page membership, not identity or
# adjacency.
QUOTE_ASSERTIONS: list[tuple[int, str]] = [
    (85, "I drove Henry home, and left him."),
    (85, "A dog barked and mourned from the next room"),
    (85, "I could have all the stuff I wanted for ever."),
    (19, "He twiddled the polished knob and Mr. Hall came into the room again."),
    (26, "The girl had left Henry by this time, thank God."),
]
OPENING_CUE_ASSERTIONS: list[tuple[int, str]] = [
    (19, "He twiddled the polished knob and Mr. Hall came into the room again."),
    (26, "The girl had left Henry by this time, thank God."),
]
PAGE_85_TAIL = (
    "I drove Henry home, and left him. A dog barked and mourned from the next room, "
    "but I could have all the stuff I wanted for ever."
)


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    pages = {
        int(m.group(1)): text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, m in enumerate(heads)
    }
    if sorted(pages) != list(range(1, 101)):
        raise SystemExit(f"expected 100 printed pages; found {sorted(pages)}")
    return pages


def census(pages: dict[int, str]) -> dict[str, list[int]]:
    result: dict[str, list[int]] = {}
    for label, pattern in FAMILIES.items():
        regex = re.compile(pattern, re.IGNORECASE | re.DOTALL)
        result[label] = [p for p in range(1, 101) if p != 85 and regex.search(pages[p][:WINDOW])]
    return result


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    opening_hits = census(pages)
    pool = sorted({p for hits in opening_hits.values() for p in hits})

    print(f"100 printed pages; cue window = first {WINDOW} characters; exclude seed Page 85")
    for label, hits in opening_hits.items():
        print(f"{label}: {hits}")
    print(f"CANDIDATE_POOL ({len(pool)}): {pool}")
    print(f"Overlap with CJ-060's four named P85 leaders {sorted(PRIOR_CJ060_LEADERS)}: {sorted(set(pool) & PRIOR_CJ060_LEADERS)}")
    print(f"Cue-hit pages outside those four named leaders ({len(set(pool) - PRIOR_CJ060_LEADERS)}): {sorted(set(pool) - PRIOR_CJ060_LEADERS)}")

    if EXPECTED_HITS:
        if opening_hits != EXPECTED_HITS:
            raise SystemExit(f"cue census mismatch:\nexpected={EXPECTED_HITS}\nactual={opening_hits}")
        if pool != EXPECTED_POOL:
            raise SystemExit(f"candidate-pool mismatch: expected {EXPECTED_POOL}; actual {pool}")

    for page, quote in QUOTE_ASSERTIONS:
        if quote not in pages[page]:
            raise SystemExit(f"quote/page mismatch: Page {page}: {quote!r}")
    for page, quote in OPENING_CUE_ASSERTIONS:
        if quote not in pages[page][:WINDOW]:
            raise SystemExit(f"opening-window cue mismatch: Page {page}: {quote!r}")
    if not pages[85].endswith(PAGE_85_TAIL):
        raise SystemExit("Page 85 printed terminal-state passage mismatch")
    print(f"PASS {len(QUOTE_ASSERTIONS)} exact quote/page checks")
    print(f"PASS {len(OPENING_CUE_ASSERTIONS)} candidate-quote/opening-window checks")
    print("PASS exact Page 85 terminal-state passage check")

    if "--check" in sys.argv and not EXPECTED_HITS:
        raise SystemExit("--check requires frozen EXPECTED_HITS/EXPECTED_POOL census results")
    return 0


if __name__ == "__main__":
    sys.exit(main())
