#!/usr/bin/env python3
"""Audit script for CJ-198 (posh): verify every displayed quote in the
Pages 63-64 allusion inventory and its atomic findings occurs literally
on its stated printed page in Cains_Jawbone_full_text.md.

Usage:  python3 solving/scripts/CJ-198__posh__audit-pages-63-64.py
Exits 0 if every (page, quote) pair is found, 1 otherwise.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

# (printed page, exact quote as displayed in the finding files)
CHECKS = [
    # Page 63
    (63, "I cannot help, even with this supreme distraction, thinking of my Babbie’s---dare I say my Babbie’s---hair as I last saw it, tiger-coloured, and all like the little springs of a fairy’s sofa."),
    (63, "O toison, moutonnant jusque sur l’encolure! O boucles! O parfum charge de nonchaloir! Extase! If you take my meaning."),
    (63, "She, at least, shows herself delightfully interested in Henry."),
    (63, "I have always hated that these writers should be anonymous."),
    (63, "What a tribe of them there has been, to be sure!"),
    (63, "But I have called them all by their names."),
    (63, "Is it a foolish ecstasy to thrill when I see her long warm fingers taking off Henry’s cap and putting it on again, and trying him out on the table?"),
    (63, "My dear guest accepts a Rainbow."),
    (63, "I clamour for it, and it comes."),
    (63, "She explains, and her throat dimples, that she will take it because Lent is over."),
    (63, "She never, she adds, will have a second Sundae in Lent."),
    (63, "I must be besotted, for I think this amusing."),
    # Page 64
    (64, "Needless to say I didn’t know that that was the last day."),
    (64, "Afterwards I found it terrible to look back, and realise that I hadn’t made the most of it, or rather of all the little things that went to compose it, and the thousands that had gone before."),
    (64, "I heard him read two things about a man and say that he had put in his appearance to-day."),
    (64, "The quaint, old, cruel coxcomb, one was, in his gullet should have a hook."),
    (64, "And the other called him a demure hypocrite or a blockhead."),
    (64, "He must first torture his postman, the bait, and make him carry the letters of Bellerophon."),
    (64, "But that was too big for me."),
    (64, "My people had always owned allegiance to the McLeod of that ilk, among others."),
    (64, "But until he told me about it to-day, I never knew that the Great Lexicographer had tasted Lotus with him."),
    (64, "There was that in me which needed the exercise of fealty."),
    (64, "To give all---as I had given all to him---was very bone of my bone."),
    # Atomic-finding display variants / cross-page anchor
    (61, "always been proud of my namesake, the Great Lexicographer, as we, not unnaturally, called him in"),
    (63, "thinking of my Babbie’s---dare I say my Babbie’s---hair as I last saw it, tiger-coloured"),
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
