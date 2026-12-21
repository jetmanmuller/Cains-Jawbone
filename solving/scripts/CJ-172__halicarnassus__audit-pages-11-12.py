#!/usr/bin/env python3
"""CJ-172 quote/page audit for printed Pages 11-12.

Verifies, against Cains_Jawbone_full_text.md (sole primary source, never
edited):
  * printed Pages 11 and 12 exist in the page sequence;
  * every short quote listed below occurs, after whitespace normalisation,
    on its stated printed page (and not merely somewhere in the book);
  * every listed quote is displayed in at least one CJ-172 halicarnassus
    finding file (so the audit covers the displayed text, not a private list).

Whitespace is normalised because the source sets the two verse lines on
Page 12 on separate indented lines; word order and punctuation are not
normalised.  Run with --check for a pass/fail audit (exit 0 = 0 failures).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-172__halicarnassus__*.md"))

# (printed page, exact short quote as displayed in the findings)
QUOTES = [
    (11, "tuned and broken at the capstan bar"),
    (11, "waited in Orchard"),
    (11, "it ran through my head, where he cast up blinded that night"),
    (11, "my true friend Ravager"),
    (11, "since we was almost pups, and never minded of my short legs"),
    (11, "just at the end of the second dog"),
    (11, "the Grundy Sapphic of yesterday had described a more universal taking off in Ireland"),
    (11, "Grundy Sapphic"),
    (11, "I did not quite agree with de Quincey that murders in Ireland did not count"),
    (11, "when the queer old Dean was alive"),
    (11, "If Henry had been there"),
    (12, "massaged my temples with pronated finger-tips"),
    (12, "I fumbled two aspirin tablets into my mouth"),
    (12, "Noel Coward’s King Charles’s Head"),
    (12, "I had a very bad head"),
    (12, "My vis-à-vis hadn’t a bad head"),
    (12, "to read a private cigarette case"),
    (12, "I became a trifle abstracted"),
    (12, "What, I wondered, would he have said about an abstracted will?"),
    (12, "the man who sang"),
    (12, "Ah, are you digging on my grave?"),
    (12, "On velvet, yes, on velvet I would have trusted him"),
    (12, "but not on cinders, by no means on cinders"),
    (12, "small topaz searchlights"),
    (12, "But then I suddenly remembered the words of the poet"),
    (12, "The golden one is gone from the banquets,"),
    (12, "She, beloved of Atimetus,"),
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
        print("usage: audit-pages-11-12.py [--check]", file=sys.stderr)
        return 2
    failures = []
    text = SOURCE.read_text(encoding="utf-8")
    pg = pages(text)
    for n in (11, 12):
        if n not in pg or not pg[n].strip():
            failures.append(f"Page {n}: missing or empty in source")
    norm_pages = {n: norm(body) for n, body in pg.items()}

    findings_text = ""
    for f in FINDINGS:
        findings_text += norm(f.read_text(encoding="utf-8")) + "\n"
    if not FINDINGS:
        failures.append("no CJ-172 halicarnassus finding files found under solving/findings/")

    for page, quote in QUOTES:
        q = norm(quote)
        if q not in norm_pages.get(page, ""):
            failures.append(f"Page {page}: quote not on stated page: {quote!r}")
        if q not in findings_text:
            failures.append(f"Page {page}: quote not displayed in findings: {quote!r}")

    words = {n: len(norm_pages[n].split()) for n in (11, 12) if n in norm_pages}
    print(f"source pages 11-12 present; normalised word counts: {words}")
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
