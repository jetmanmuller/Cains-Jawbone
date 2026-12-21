#!/usr/bin/env python3
"""CJ-185 quote/page audit for printed Pages 37-38.

Verifies, against Cains_Jawbone_full_text.md (sole primary source, never
edited):
  * printed Pages 37 and 38 exist in the page sequence;
  * every short quote listed below occurs, after whitespace normalisation,
    on its stated printed page;
  * every listed quote is displayed in at least one CJ-185 halicarnassus
    finding file (so the audit covers the displayed text, not a private list).

Whitespace is normalised only; word order and punctuation are not.
Run with --check for a pass/fail audit (exit 0 = 0 failures).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-185__halicarnassus__*.md"))

# (printed page, exact short quote as displayed in the findings)
QUOTES = [
    (37, "Death’s clumsy fingered"),
    (37, "the place of Hotspur’s death"),
    (37, "the great brimming bowl of yellow jasmine"),
    (37, "young Alexander had sent him up"),
    (37, "an invitation to a private view"),
    (37, "Paulo Post Avorticists"),
    (37, "the rococo mirror on my left"),
    (37, "I met Ronald Firbank"),
    (37, "be intrinsicated and concealed, chamber within chamber"),
    (37, "if I durst open the bores"),
    (38, "Video meliora proboque"),
    (38, "the fossettes of the elbows"),
    (38, "like Sonia Gordon’s"),
    (38, "Poor Sonia Gordon"),
    (38, "you couldn’t have an omelette without breaking eggs"),
    (38, "get off with a whole skin"),
    (38, "skinny old Marat in his slipper bath"),
    (38, "the stealthy tread of Charlotte Brontë with the undulled blade"),
]


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def pages(text):
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    out = {}
    for i in range(1, len(parts), 2):
        out[int(parts[i])] = parts[i + 1]
    return out


def main():
    if "--check" not in sys.argv and len(sys.argv) > 1:
        print("usage: audit-pages-37-38.py [--check]", file=sys.stderr)
        return 2
    failures = []
    text = SOURCE.read_text(encoding="utf-8")
    pg = pages(text)
    for n in (37, 38):
        if n not in pg or not pg[n].strip():
            failures.append(f"Page {n}: missing or empty in source")
    norm_pages = {n: norm(body) for n, body in pg.items()}

    findings_text = ""
    for f in FINDINGS:
        findings_text += norm(f.read_text(encoding="utf-8")) + "\n"
    if not FINDINGS:
        failures.append("no CJ-185 halicarnassus finding files found under solving/findings/")

    for page, quote in QUOTES:
        q = norm(quote)
        if q not in norm_pages.get(page, ""):
            failures.append(f"Page {page}: quote not on stated page: {quote!r}")
        if q not in findings_text:
            failures.append(f"Page {page}: quote not displayed in findings: {quote!r}")

    words = {n: len(norm_pages[n].split()) for n in (37, 38) if n in norm_pages}
    print(f"source pages 37-38 present; normalised word counts: {words}")
    print(f"finding files scanned: {len(FINDINGS)}")
    for f in FINDINGS:
        print(f"  {f.relative_to(ROOT)}")
    print(f"quote/page checks: {len(QUOTES)}")
    if failures:
        print(f"FAILURES: {len(failures)}")
        for f in failures:
            print(f"  FAIL {f}")
        return 1
    print("0 failures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
