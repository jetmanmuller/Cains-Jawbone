#!/usr/bin/env python3
"""CJ-182 (giza) reproducer: exact-quote and page-membership audit for printed Pages 31-32.

Usage (repository root):  python3 solving/scripts/CJ-182__giza__verify-pages-31-32.py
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
    (31, "Phrases of this and that came to half my ear, duet by rill and corncrake.", "P31-01"),
    (31, "Rill vaunted the pleasure of speeding", "P31-02"),
    (31, "corncrake gave warnings like an over-driven oak about to fall", "P31-02"),
    (31, "that awful night in Paris", "P31-03"),
    (31, "To lose even two like these two, swallowed by the night", "P31-04"),
    (31, "Caseus, ah!", "P31-05"),
    (31, "A friend in the nick of time.", "P31-06"),
    (31, "I had to reckon with Henry.", "P31-07"),
    (31, "Sometimes I felt sudden enough, as if my head would burst", "P31-08"),
    (31, "but triturative", "P31-08"),
    (31, "Was I a bomb, or only slow and godly and exceeding small?", "P31-09"),
    (32, "Gainsborough had gone out to-day", "P32-01"),
    (32, "poor Henry, who had stayed uncomfortably after his meeting with Cl\u00e9ment yesterday", "P32-02"),
    (32, "Henceforth I ask not good fortune, I myself am good fortune, I changed.", "P32-03"),
    (32, "Henceforth I whimper no more, postpone no more, need nothing", "P32-03"),
    (32, "done with indoor complaints, libraries, querulous criticisms", "P32-03"),
    (32, "But that would be scanned.", "P32-04"),
    (32, "Did Wodehouse know it, I wondered.", "P32-05"),
    (32, "drooping like a wet sock, as was his habit when he had nothing to prop his spine against", "P32-05"),
    (32, "Hadn\u2019t Chesterton said something about it\u2019s being hemp at both ends?", "P32-06"),
    (32, "My job might prove him right.", "P32-06"),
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
    for n in (31, 32):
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
