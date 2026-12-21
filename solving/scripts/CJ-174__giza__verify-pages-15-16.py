#!/usr/bin/env python3
"""CJ-174 (giza) reproducer: exact-quote and page-membership audit for printed Pages 15-16.

Usage (repository root):  python3 solving/scripts/CJ-174__giza__verify-pages-15-16.py
Exit 0 = every quoted string occurs verbatim in its stated printed page body and the
source hash matches; exit 1 otherwise. Reads Cains_Jawbone_full_text.md only.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

QUOTES = [
    (15, "in my dear Lyons it would be coming of age hours", "P15-01"),
    (15, "if the B.B.C. ever took it up", "P15-02"),
    (15, "the nursed fuse", "P15-03"),
    (15, "Bart chewing at my moccasins", "P15-04"),
    (15, "the mighty heart of England", "P15-05"),
    (15, "John Hewit and Sarah Drew", "P15-06"),
    (15, "working together in a field of barley when they were both struck by lightning", "P15-06"),
    (15, "Alexander, the only noteworthy Pope of my native land", "P15-07"),
    (15, "my namesake wrote a letter", "P15-07"),
    (15, "Sarah\u2019s left eye was injured, and there appeared a black spot on her breast", "P15-08"),
    (15, "Her lover was all over black ; but not the least sign of life was found in either.", "P15-08"),
    (16, "One\u2019s eyebrows were one\u2019s own", "P16-01"),
    (16, "Aunt Mary\u2019s", "P16-02"),
    (16, "the explosion", "P16-02"),
    (16, "the Highgate Empire", "P16-03"),
    (16, "performing quaggas", "P16-03"),
    (16, "the Russian ballet", "P16-04"),
    (16, "two fuzzy caterpillars into the clear soup", "P16-05"),
    (16, "Wilkie Bard, as Lauder did not say, sang o\u2019 his love and fondly sae did I o\u2019 mine.", "P16-06"),
    (16, "two little horrors", "P16-07"),
    (16, "two dark flapper moons", "P16-07"),
    (16, "Should I make an effort and go back to Henry?", "P16-08"),
    (16, "He was ready to love.", "P16-08"),
]


def load_pages(text):
    pages = {}
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def main():
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    ok = digest == EXPECTED_SHA256
    print(f"source sha256 = {digest} ({'match' if ok else 'MISMATCH'})")
    pages = load_pages(raw.decode("utf-8"))
    for n in (15, 16):
        if n not in pages:
            print(f"FAIL: Page {n} heading missing")
            ok = False
        else:
            print(f"Page {n}: {len(pages[n].split())} words (body, whitespace tokens)")
    for page, quote, entry in QUOTES:
        hits = pages.get(page, "").count(quote)
        if hits < 1:
            ok = False
        print(f"[{'ok' if hits else 'MISSING'}] {entry} p{page} x{hits}: {quote[:70]}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
