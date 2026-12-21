#!/usr/bin/env python3
"""CJ-177 (giza) reproducer: exact-quote and page-membership audit for printed Pages 21-22.

Usage (repository root):  python3 solving/scripts/CJ-177__giza__verify-pages-21-22.py
Exit 0 = source hash matches and every quoted string occurs verbatim on its stated page;
exit 1 otherwise. Reads Cains_Jawbone_full_text.md only.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

QUOTES = [
    (21, "To reckon with Henry!", "P21-01"),
    (21, "Just beyond the laurels", "P21-02"),
    (21, "bending over the body of his latest victim", "P21-03"),
    (21, "my rough old friend Calabar Bean", "P21-04"),
    (21, "digitalis purpurea", "P21-05"),
    (21, "Far, far from here the Adriatic breaks in a warm bay among the green Illyrian hills", "P21-06"),
    (21, "Matthew, Mark, Luke, and John.", "P21-07"),
    (21, "Read Mark Twain and inwardly digest.", "P21-08"),
    (21, "the fountain Ponce de Leon sought, where he who drinks is deathless", "P21-09"),
    (22, "the birthday of a good one in prison", "P22-01"),
    (22, "John and Cornelius, the Dort people", "P22-02"),
    (22, "he had always been very clement to me", "P22-03"),
    (22, "that cat Jasmine", "P22-03"),
    (22, "Tusitala and Flora had both come over to our place", "P22-04"),
    (22, "nothing to make a song about", "P22-04"),
    (22, "no vibration, no hint at all, of my latter end", "P22-05"),
    (22, "I was banished", "P22-06"),
    (22, "I lowered myself and made love to Flora.", "P22-06"),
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
    for n in (21, 22):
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
