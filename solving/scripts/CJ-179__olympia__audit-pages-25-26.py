#!/usr/bin/env python3
"""CJ-179 audit: verify every quote displayed in the Pages 25-26 findings
occurs literally on its stated printed page of Cains_Jawbone_full_text.md.

Mechanical check only: asserts nothing about literary identification,
ordering, or identity. Exit 0 = all checks pass; exit 1 = failure(s).
Note span 12 preserves the source's missing space ("timewouldn't")
exactly as printed in the repository text; the source is never edited.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

SPANS = [
    (25, "After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue."),
    (25, "they had, in the words of the old song, gone the same way home."),
    (25, "Why, to-day, if I mistook not."),
    (25, "the ages continued henceforward."),
    (25, "Have you dreaded these earth beetles?"),
    (25, "Not Dolittle but Didlittle."),
    (25, "What was a did little?"),
    (25, "Didling, perhaps, or didlet."),
    (26, "She was an obvious whey-face."),
    (26, "like a bee with a sore bonnet."),
    (26, "Killing time, yes. I was doing that."),
    (26, "Killing timewouldn\u2019t be so good."),
    (26, "that I liked a good murder."),
    (26, "He had a wen, and scratched his left whisker."),
    (26, "He asked me about Ben Wade, hitherto merely mutely unemployed"),
    (26, "But Hodge, once settled, wasn\u2019t in the least like a singer."),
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
    for page in (25, 26):
        if not pages.get(page, "").strip():
            failures.append(f"Page {page} missing/empty")
    for page, span in SPANS:
        if span not in pages.get(page, ""):
            failures.append(f"Page {page}: span NOT found literally: {span!r}")
    for page in (25, 26):
        n_open = pages.get(page, "").count("\u201c")
        if n_open != 0:
            failures.append(f"Page {page}: expected 0 opening curly double-quotes, found {n_open}")
    print(f"source SHA-256: {digest}")
    print(f"pages parsed: {len(pages)}")
    print(f"spans checked: {len(SPANS)} across printed Pages 25-26")
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: all quote/page spans literal on stated page; headings 1-100; pinned SHA-256 matches; curly-quote census (0 on each page) matches finding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
