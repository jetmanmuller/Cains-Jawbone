#!/usr/bin/env python3
"""CJ-181 quote/page audit for printed Pages 29-30.

Verifies, against Cains_Jawbone_full_text.md (sole primary source, never
edited):
  * printed Pages 29 and 30 exist in the page sequence;
  * every short quote listed below occurs, after whitespace normalisation,
    on its stated printed page;
  * every listed quote is displayed in at least one CJ-181 halicarnassus
    finding file (so the audit covers the displayed text, not a private list).

Whitespace is normalised only; word order and punctuation are not.
Run with --check for a pass/fail audit (exit 0 = 0 failures).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-181__halicarnassus__*.md"))

# (printed page, exact short quote as displayed in the findings)
QUOTES = [
    (29, "It had always been my habit to rise with the lark"),
    (29, "A confirmed botulist"),
    (29, "arranged with Flora that there should be seven of the long stout shapes rosily bursting from the exquisite, taut but not too elastic brown"),
    (29, "taste of Flora and the country-green"),
    (29, "If the West African ordeal beans had proved a disappointment"),
    (29, "I discarded my useless physostigma"),
    (29, "introduced him to my lobelia and to my pretty lords and ladies"),
    (29, "the old mineralogist"),
    (30, "old dandy has purchased Cape Jasmine"),
    (30, "It may be florida flore-pleno, double white"),
    (30, "there are also Gardener’s Garters, Phalaris arundinacea variegata"),
    (30, "our local Dame Quickly"),
    (30, "They mince at one another"),
    (30, "Yes, by James! James?"),
    (30, "Lo, how these fair immaculate women walk behind their jocund maker"),
    (30, "we see slighted De Mauves, and that far different she, Gressie, the trivial Sphinx"),
    (30, "We commiserate pass into the night from the loud banquet"),
    (30, "She urges me to the American mess"),
    (30, "I wolf three-quarters, thinking of Quebec"),
    (30, "this savours not of death, this hath a relish of eternity"),
    (30, "Excellent, my dear Watson"),
    (30, "the leopard’s eyes do not bat a blink"),
    (30, "Can she be guilty?"),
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
        print("usage: audit-pages-29-30.py [--check]", file=sys.stderr)
        return 2
    failures = []
    text = SOURCE.read_text(encoding="utf-8")
    pg = pages(text)
    for n in (29, 30):
        if n not in pg or not pg[n].strip():
            failures.append(f"Page {n}: missing or empty in source")
    norm_pages = {n: norm(body) for n, body in pg.items()}

    findings_text = ""
    for f in FINDINGS:
        findings_text += norm(f.read_text(encoding="utf-8")) + "\n"
    if not FINDINGS:
        failures.append("no CJ-181 halicarnassus finding files found under solving/findings/")

    for page, quote in QUOTES:
        q = norm(quote)
        if q not in norm_pages.get(page, ""):
            failures.append(f"Page {page}: quote not on stated page: {quote!r}")
        if q not in findings_text:
            failures.append(f"Page {page}: quote not displayed in findings: {quote!r}")

    words = {n: len(norm_pages[n].split()) for n in (29, 30) if n in norm_pages}
    print(f"source pages 29-30 present; normalised word counts: {words}")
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
