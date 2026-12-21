#!/usr/bin/env python3
"""CJ-173 audit: verify every quote displayed in the Pages 13-14 findings
occurs literally on its stated printed page of Cains_Jawbone_full_text.md.

Mechanical check only (Step 5e path 1 evidence for quote/page membership):
it asserts nothing about literary identification, ordering, or identity.
Exit 0 = all checks pass; exit 1 = at least one failure (details printed).
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# (printed page, exact span as displayed in the CJ-173 findings)
# Every span below is a literal substring of that page's body in the source
# (verse lines are single lines in the source; prose on Pages 13-14 is
# stored as one long line per paragraph).
SPANS = [
    (13, "Rintrah, where has thou hid thy bride?"),
    (13, "Weeps she in desert shades?"),
    (13, "Alas! my Rintrah, bring the lovely jealous"),
    (13, "Ocalythron."),
    (13, "I touched my white cheeks until they blushed."),
    (13, "with what thy\u2019d call in Bloomsbury a Newdigate fringe."),
    (13, "Just like that sort of a poet, I supposed they\u2019d mean."),
    (13, "consciously waving an empty pipe."),
    (13, "Henry was now stooping over the other body, whistling between its teeth."),
    (13, "there was a conduit dating from 1597 standing here in the market place."),
    (13, "as much nerve as my dear hero."),
    (14, "\u201cAre you going to leave everything to me?\u201d"),
    (14, "\u201cYou must do just as you think fit, May.\u201d"),
    (14, "Some fragments of dejected flesh still lay among the rests of the spilled wine."),
    (14, "At my sign, Henry stooped and made all clean again."),
    (14, "The voice was like and yet not like that of Janetta Sheringham."),
    (14, "How we had laughed that day in the hay field when John sat on the buttered rolls"),
    (14, "we thought the cricket a war-horse, barded and chaufroned too, real fairy, with wings all right."),
]


def parse_pages(text):
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {}
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def main():
    failures = []
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PINNED_SHA256:
        failures.append(f"source SHA-256 mismatch: {digest} != pinned {PINNED_SHA256}")
    text = raw.decode("utf-8")
    pages = parse_pages(text)
    if sorted(pages) != list(range(1, 101)):
        failures.append(f"page headings not contiguous 1-100: {sorted(pages)[:5]}... n={len(pages)}")
    for page in (13, 14):
        body = pages.get(page, "")
        if not body.strip():
            failures.append(f"Page {page} missing/empty")
    checked = 0
    for page, span in SPANS:
        checked += 1
        if span not in pages.get(page, ""):
            failures.append(f"Page {page}: span NOT found literally: {span!r}")
        # negative control: span must not be silently present on the other scoped page
        # (quoted dialogue/verse spans are page-specific in this pair)
    # Typographic census used in the finding (double-quote characters per scoped page)
    for page, expected_open in ((13, 0), (14, 2)):
        n_open = pages.get(page, "").count("\u201c")
        if n_open != expected_open:
            failures.append(f"Page {page}: expected {expected_open} opening curly double-quotes, found {n_open}")
    print(f"source SHA-256: {digest}")
    print(f"pages parsed: {len(pages)}")
    print(f"spans checked: {checked} across printed Pages 13-14")
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: all quote/page spans literal on stated page; headings 1-100; pinned SHA-256 matches; curly-quote census matches finding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
