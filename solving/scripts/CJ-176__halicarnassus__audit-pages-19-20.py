#!/usr/bin/env python3
"""CJ-176 quote/page audit for printed Pages 19-20.

Verifies, against Cains_Jawbone_full_text.md (sole primary source, never
edited):
  * printed Pages 19 and 20 exist in the page sequence;
  * every short quote listed below occurs, after whitespace normalisation,
    on its stated printed page;
  * every listed quote is displayed in at least one CJ-176 halicarnassus
    finding file (so the audit covers the displayed text, not a private list).

Whitespace is normalised only; word order and punctuation are not.
Run with --check for a pass/fail audit (exit 0 = 0 failures).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-176__halicarnassus__*.md"))

# (printed page, exact short quote as displayed in the findings)
QUOTES = [
    (19, "the Human Comedy couldn’t possibly have gone on beyond to-day"),
    (19, "my people came from the same place as the McCrimmons"),
    (19, "that famous race of hereditary music makers"),
    (19, "someone who was by virtue first, then choice, a queen"),
    (19, "Tell me, if she were not design’d th’ eclipse and glory of her kind"),
    (19, "said it was Wotton, which I didn’t think it was"),
    (19, "she had only just come to Falkland"),
    (19, "Usually he just said William Sydney Porter"),
    (19, "Mr. Hall came into the room again"),
    (20, "link Will’s friend Ben with Will’s wife"),
    (20, "the bricklayer out of Annandale and the inheritor of the second-best bed"),
    (20, "strange bedfellows"),
    (20, "Underneath this stone, he had said, doth lie as much Beauty as could die"),
    (20, "That all happened by the Mole"),
    (20, "there was the oldest brass in England"),
    (20, "SIRE : IOHAN : DAUBERNOUN : CHIVALER : GIST : ICY : DEV : DE : SA : ALME : EYT : MERCY"),
    (20, "my waking, my strong tea, and my first pill"),
    (20, "we have arrived home again, we two"),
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
        print("usage: audit-pages-19-20.py [--check]", file=sys.stderr)
        return 2
    failures = []
    text = SOURCE.read_text(encoding="utf-8")
    pg = pages(text)
    for n in (19, 20):
        if n not in pg or not pg[n].strip():
            failures.append(f"Page {n}: missing or empty in source")
    norm_pages = {n: norm(body) for n, body in pg.items()}

    findings_text = ""
    for f in FINDINGS:
        findings_text += norm(f.read_text(encoding="utf-8")) + "\n"
    if not FINDINGS:
        failures.append("no CJ-176 halicarnassus finding files found under solving/findings/")

    for page, quote in QUOTES:
        q = norm(quote)
        if q not in norm_pages.get(page, ""):
            failures.append(f"Page {page}: quote not on stated page: {quote!r}")
        if q not in findings_text:
            failures.append(f"Page {page}: quote not displayed in findings: {quote!r}")

    words = {n: len(norm_pages[n].split()) for n in (19, 20) if n in norm_pages}
    print(f"source pages 19-20 present; normalised word counts: {words}")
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
