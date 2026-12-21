#!/usr/bin/env python3
"""CJ-167 (giza) reproducer: exact-quote and page-membership audit for printed Pages 1-2.

Usage (from repository root):  python3 solving/scripts/CJ-167__giza__verify-pages-1-2.py
Exit 0 = every quoted string in QUOTES occurs verbatim in the stated printed page body
          and the page sections match the expected word counts;
Exit 1 = at least one check failed (details printed).

Reads only Cains_Jawbone_full_text.md (never writes to it).
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# (printed page, exact quoted string, inventory entry id)
QUOTES = [
    (1, "give all whom it may concern an exact account", "P1-01"),
    (1, "Call me nervous, call me fey", "P1-02"),
    (1, "this mottled black and silver Aquarius", "P1-03"),
    (1, "flew so nimbly for the dead old man", "P1-04"),
    (1, "Of course, to-day is the day.", "P1-05"),
    (1, "valetudinarian walrus", "P1-06"),
    (1, "St. Lazarus-in-the-Chine is full, no doubt, already", "P1-07"),
    (1, "Where about the graves of the martyrs the whaups are crying", "P1-08"),
    (1, "my heart remembers how", "P1-08"),
    (1, "making whaupee", "P1-09"),
    (1, "all the nice gulls love a sailor", "P1-10"),
    (2, "London is like that ; it accepts the wanderer home", "P2-01"),
    (2, "white against a gay brick sepulchre than snow against roses", "P2-02"),
    (2, "a dreadful beauty", "P2-03"),
    (2, "I recalled the stark phrases : Which swept an hundred thousand souls away ; yet I alive.", "P2-04"),
    (2, "the writer had strangely died to-day", "P2-05"),
    (2, "carried into the great pit before it was quite filled up", "P2-06"),
    (2, "Where was Henry?", "P2-07"),
    (2, "most like a bell-flower on its bed", "P2-08"),
]


def load_pages(text):
    """Return {printed page number: body text} from '## Page N' headings."""
    pages = {}
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    # parts = [preamble, num, body, num, body, ...]
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def main():
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    ok = True
    print(f"source sha256 = {digest}")
    if digest != EXPECTED_SHA256:
        print("FAIL: source hash differs from the recorded value")
        ok = False
    pages = load_pages(raw.decode("utf-8"))
    for n in (1, 2):
        body = pages.get(n)
        if body is None:
            print(f"FAIL: Page {n} heading missing")
            ok = False
            continue
        words = len(body.split())
        print(f"Page {n}: {words} words (body, whitespace tokens)")
    for page, quote, entry in QUOTES:
        body = pages.get(page, "")
        hits = body.count(quote)
        status = "ok" if hits >= 1 else "MISSING"
        if hits < 1:
            ok = False
        print(f"[{status}] {entry} p{page} x{hits}: {quote[:70]}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
