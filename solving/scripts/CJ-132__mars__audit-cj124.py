#!/usr/bin/env python3
"""Independent reproduction of the fixed, bounded CJ-124 Page 85 cue scan.

This deliberately does not invoke or import the CJ-124 or CJ-060 scripts.
It parses printed headings from the source, scans exactly the six declared
regexes against each non-seed page's first 300 stripped-body characters,
checks hit pages and all displayed text spans, then exits nonzero on drift.
It does not claim semantic exhaustiveness or score page order.

Run from repository root:
    python3 solving/scripts/CJ-132__mars__audit-cj124.py --check
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
WINDOW = 300
PATTERNS = {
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
EXPECTED_PAGES = {
    "DOG_WORD": (),
    "VOCALIZATION": (),
    "ROOM_LOCATION": (19,),
    "HENRY_SEPARATION": (26,),
    "STUFF_POSSESSION": (),
    "FOR_EVER": (),
}
QUOTES = (
    (85, "I drove Henry home, and left him."),
    (85, "A dog barked and mourned from the next room"),
    (85, "I could have all the stuff I wanted for ever."),
    (19, "He twiddled the polished knob and Mr. Hall came into the room again."),
    (26, "The girl had left Henry by this time, thank God."),
)
OPENING_QUOTES = (
    (19, "He twiddled the polished knob and Mr. Hall came into the room again."),
    (26, "The girl had left Henry by this time, thank God."),
)
P85_SUFFIX = (
    "I drove Henry home, and left him. A dog barked and mourned from the next room, "
    "but I could have all the stuff I wanted for ever."
)


def pages_from_source(text: str) -> dict[int, str]:
    headings = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    result: dict[int, str] = {}
    for index, heading in enumerate(headings):
        page_number = int(heading.group(1))
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        if page_number in result:
            raise AssertionError(f"duplicate printed heading Page {page_number}")
        result[page_number] = text[heading.end():end].strip()
    if tuple(sorted(result)) != tuple(range(1, 101)):
        raise AssertionError(f"expected printed Pages 1–100; got {sorted(result)}")
    return result


def main() -> None:
    bodies = pages_from_source(SOURCE.read_text(encoding="utf-8"))
    observed: dict[str, tuple[int, ...]] = {}
    counts: dict[str, dict[int, int]] = {}
    for label, pattern in PATTERNS.items():
        rx = re.compile(pattern, re.IGNORECASE | re.DOTALL)
        counts[label] = {}
        for number, body in bodies.items():
            if number == 85:
                continue
            matches = list(rx.finditer(body[:WINDOW]))
            if matches:
                counts[label][number] = len(matches)
        observed[label] = tuple(sorted(counts[label]))
        if observed[label] != EXPECTED_PAGES[label]:
            raise AssertionError(f"{label}: expected {EXPECTED_PAGES[label]}, got {observed[label]}")

    pool = tuple(sorted({page for pageset in observed.values() for page in pageset}))
    if pool != (19, 26):
        raise AssertionError(f"expected union pool (19, 26), got {pool}")

    checks = 1  # 100 unique printed-page headings validated as one structure check.
    for page, quote in QUOTES:
        if quote not in bodies[page]:
            raise AssertionError(f"quote not found on printed Page {page}: {quote!r}")
        checks += 1
    for page, quote in OPENING_QUOTES:
        if quote not in bodies[page][:WINDOW]:
            raise AssertionError(f"opening quote outside first {WINDOW} chars on Page {page}: {quote!r}")
        checks += 1
    if not bodies[85].endswith(P85_SUFFIX):
        raise AssertionError("Page 85 terminal suffix differs from the cited passage")
    checks += 1
    checks += len(PATTERNS) + 1  # one exact page-set check per family + union pool

    print("100 unique printed pages; six fixed case-insensitive regexes; first 300 stripped-body characters; seed Page 85 excluded")
    for family in PATTERNS:
        print(f"{family}: pages={list(observed[family])}; occurrences={counts[family]}")
    print(f"Union pool: {list(pool)}")
    print(f"PASS {checks} independent structural, census, quote, window, and suffix assertions")


if __name__ == "__main__":
    main()
