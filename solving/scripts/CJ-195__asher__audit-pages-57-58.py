#!/usr/bin/env python3
"""Audit script for CJ-195 (asher): verify every displayed quote in the
Pages 57-58 allusion inventory occurs literally on its stated printed page
in Cains_Jawbone_full_text.md.

Usage:  python3 solving/scripts/CJ-195__asher__audit-pages-57-58.py
Exits 0 if every (page, quote) pair is found, 1 otherwise.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

# (printed page, exact quote as displayed in the finding files)
CHECKS = [
    # Page 57
    (57, "Felton’s meat had been delivered at Brookesley for the first time that day"),
    (57, "we were alone again"),
    (57, "no noise here, but the toning of a tear, or a sigh of such as bring cowslips for her covering"),
    (57, "Ben’s friend had been, in point of time, like Felton’s meat"),
    (57, "Over the Westphalian ham, which I contrived to share"),
    (57, "Hilary and the Amazon, and Stella Polaris and Voltaire, and the City of Nagpur, and Vandyck, and other lovely people"),
    (57, "I knew nothing at all about boats"),
    (57, "the old Armadale Castle"),
    (57, "that wasn’t the boat that went to South Africa"),
    # Page 58
    (58, "Considering it was my name month"),
    (58, "the viscera of his third, of the old family lawyer, at his small flagstaff"),
    (58, "over-vague conversation he began to force on me"),
    (58, "the agriculturist, who had been utterly silent save for the burning question"),
    (58, "the brats who had only uttered mutually"),
    (58, "Nuts in May, how Freudian"),
    (58, "Be not a Freud ; thy help is near"),
    (58, "in desperate case"),
    (58, "short-sighted enough not to realise that I should care"),
    (58, "the cooling remains of his fourth"),
    (58, "the rash intruding charlady"),
    (58, "a horribly official knock at the little blue door"),
    (58, "(Was it Inspector Barraclough, or only some stolid-witted local?)"),
    (58, "He went on talking about Browning"),
]


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def parse_pages(text: str) -> dict[int, str]:
    pages: dict[int, str] = {}
    current = None
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^## Page (\d+)$", line)
        if m:
            if current is not None:
                pages[current] = norm(" ".join(buf))
            current = int(m.group(1))
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        pages[current] = norm(" ".join(buf))
    return pages


def main() -> int:
    if not SOURCE.exists():
        print(f"MISSING: {SOURCE}")
        return 1
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = 0
    for page, quote in CHECKS:
        body = pages.get(page)
        if body is None:
            print(f"FAIL  Page {page}: heading not found for quote {quote!r}")
            failures += 1
        elif norm(quote) not in body:
            print(f"FAIL  Page {page}: quote not found: {quote!r}")
            failures += 1
        else:
            print(f"OK    Page {page}: {quote[:60]}...")
    print(f"\n{len(CHECKS) - failures}/{len(CHECKS)} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
