#!/usr/bin/env python3
"""CJ-187 quote/page audit for printed Pages 41-42.

Verifies, against Cains_Jawbone_full_text.md (sole primary source, never
edited):
  * SHA-256 matches the expected repository hash;
  * printed Pages 41 and 42 exist and are non-empty;
  * every short quote listed below occurs, after whitespace normalisation,
    on its stated printed page;
  * every listed quote is displayed in at least one CJ-187 simeon finding file.

Run with --check for a pass/fail audit (exit 0 = 0 failures).
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-187__simeon__*.md"))

QUOTES = [
    (41, "And then with horrid clearness I had seen a woman"),
    (41, "slim, tawny, petulant, self-willed : wanton"),
    (41, "mistress of herself"),
    (41, "the kind that had made England terribly at sea"),
    (41, "I had been about a bit, as they say"),
    (41, "to catch a whale, I had cast a sprat over the windmill"),
    (41, "old Charles Goodfellow"),
    (41, "going gay"),
    (41, "Poor lonely little Bat."),
    (41, "it was still the first dog"),
    (41, "get moled and isled"),
    (41, "on the Selfridget side"),
    (41, "by no means in Bond Street"),
    (41, "When I said means, I meant of course lawful ones."),
    (41, "But M’Cullough ‘e wanted cabins with marble"),
    (41, "and maple and all"),
    (41, "And Brussels an’ Utrecht velvet, and bath and a"),
    (41, "Social Hall"),
    (42, "Just broken to twine round they harp-strings, as if"),
    (42, "no wild beat"),
    (42, "Were now raging to torture the desert! Then I,"),
    (42, "as was meet…"),
    (42, "suddenly I was electrically aware"),
    (42, "tallness is an excellent thing in women"),
    (42, "Julienne?"),
    (42, "dark eyes under golden lashes"),
    (42, "The surface was clear brown, and I discerned white figures within"),
    (42, "Her voice purred in my quick ears"),
    (42, "a jaguar on a lean bough"),
    (42, "stars, and a little heart, mirabile dictu"),
    (42, "poured down cocktail after cocktail"),
    (42, "a butterfly of white lace to her mouth"),
]


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def pages(text: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def main() -> int:
    if "--check" not in sys.argv and len(sys.argv) > 1:
        print("usage: audit-pages-41-42.py [--check]", file=sys.stderr)
        return 2
    failures = []
    raw = SOURCE.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_SHA256:
        failures.append(f"SHA-256 mismatch: {sha} != {EXPECTED_SHA256}")

    text = raw.decode("utf-8")
    pg = pages(text)
    for n in (41, 42):
        if n not in pg or not pg[n].strip():
            failures.append(f"Page {n}: missing or empty in source")
    norm_pages = {n: norm(body) for n, body in pg.items()}

    if not FINDINGS:
        failures.append("no CJ-187 simeon finding files found")
    findings_text = "\n".join(norm(f.read_text(encoding="utf-8")) for f in FINDINGS)

    for page, quote in QUOTES:
        q = norm(quote)
        if q not in norm_pages.get(page, ""):
            failures.append(f"Page {page}: quote not on stated page: {quote!r}")
        if q not in findings_text:
            failures.append(f"Page {page}: quote not displayed in findings: {quote!r}")

    words = {n: len(norm_pages[n].split()) for n in (41, 42) if n in norm_pages}
    print(f"source sha256 verified; normalised word counts: {words}")
    print(f"finding files scanned: {len(FINDINGS)}")
    for f in FINDINGS:
        print(f"  {f.relative_to(ROOT)}")
    print(f"quote/page checks: {len(QUOTES)}")
    if failures:
        print(f"FAILURES: {len(failures)}")
        for fail in failures:
            print(f"  FAIL {fail}")
        return 1
    print("0 failures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
