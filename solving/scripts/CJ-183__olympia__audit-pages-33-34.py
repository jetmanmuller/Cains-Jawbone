#!/usr/bin/env python3
"""CJ-183 audit: verify every quote displayed in the Pages 33-34 findings
occurs literally on its stated printed page of Cains_Jawbone_full_text.md.

Mechanical check only: asserts nothing about literary identification,
ordering, or identity. Exit 0 = all checks pass; exit 1 = failure(s).
Note span 5 preserves the source's truncated "it sai," exactly as printed
in the repository text; the source is never edited.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

SPANS = [
    (33, "He was picking round among all she had left behind and found a box with his name on it."),
    (33, "Also it said, for he read it, I always pay my debts."),
    (33, "Unwrapped, it seemed to be a hundred box of Gourdoulis."),
    (33, "He started reading a letter from a woman, dead the same day."),
    (33, "I had yours but yesterday, it sai, though dated the third of February, in which you suppose me to be dead and buried."),
    (33, "I have already let you know I am still alive, he went on, but to say truth, I look upon my present circumstances to be exactly the same with those of departed spirits."),
    (33, "I had never seen him so moved."),
    (33, "Happily I was behind the armchair."),
    (33, "There were little bits of stuff like black pineapple on the carpet."),
    (33, "my gray hairs would go down in sorrow to the grave."),
    (34, "It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it."),
    (34, "I hope you have not been leading a double life, pretending to be wicked and being really good all the time."),
    (34, "That would be hypocrisy."),
    (34, "I wondered if he had ever been an innocent child feeding among the pantries."),
    (34, "Bills should always be met squarely."),
    (34, "He had always spoken as if his throat were full of jelly."),
    (34, "Now with a leer, he emitted sounds through this quag which shaped themselves into hints at some perpetual reward for valuable services rendered."),
    (34, "a bad workman who could not play one tool against another."),
]


def parse_pages(text):
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def main():
    failures = []
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PINNED_SHA256:
        failures.append(f"source SHA-256 mismatch: {digest} != pinned {PINNED_SHA256}")
    pages = parse_pages(raw.decode("utf-8"))
    if sorted(pages) != list(range(1, 101)):
        failures.append(f"page headings not contiguous 1-100 (n={len(pages)})")
    for page in (33, 34):
        if not pages.get(page, "").strip():
            failures.append(f"Page {page} missing/empty")
    if pages.get(33, "").count("I had never seen him so moved.") != 2:
        failures.append("Page 33: repeated sentence 'I had never seen him so moved.' count != 2")
    for page, span in SPANS:
        if span not in pages.get(page, ""):
            failures.append(f"Page {page}: span NOT found literally: {span!r}")
    for page in (33, 34):
        n_open = pages.get(page, "").count("\u201c")
        if n_open != 0:
            failures.append(f"Page {page}: expected 0 opening curly double-quotes, found {n_open}")
    print(f"source SHA-256: {digest}")
    print(f"pages parsed: {len(pages)}")
    print(f"spans checked: {len(SPANS)} across printed Pages 33-34")
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: all quote/page spans literal on stated page (incl. verbatim repetition count=2 on Page 33); headings 1-100; pinned SHA-256 matches; curly-quote census (0 on each page) matches finding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
