#!/usr/bin/env python3
"""Offline audit for CJ-189 (printed Pages 45-46). Standard library only.

Checks the pinned source file, every candidate quote on its stated page,
sentence coverage (no sentence skipped), that the finding tables match the
quotes checked here, atomic-file links, and that no artifact cites a
forbidden discussion site. It cannot check external source wording.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
FINDINGS = ROOT / "solving" / "findings"
MAIN = "CJ-189__judah__pages-45-46-allusions.md"
ATOMICS = [
    "CJ-189__judah__de-quincey-murder-quotation.md",
    "CJ-189__judah__some-tom-de-quincey.md",
    "CJ-189__judah__path-of-duty-tennyson-echo.md",
    "CJ-189__judah__absinthe-proverb-pun.md",
    "CJ-189__judah__up-the-pole-wordplay.md",
    "CJ-189__judah__stayed-myself-song-of-songs.md",
    "CJ-189__judah__royans-achards.md",
    "CJ-189__judah__villacabras-water.md",
]
# Page -> (characters, whitespace words, sentences) of the stripped page body.
SHAPE = {45: (886, 166, 11), 46: (866, 167, 8)}

# Candidate id -> (page, exact quote, 1-based sentence numbers it covers).
CANDIDATES = {
    "C45-01": (45, "half Pole, half Frenchman", [1]),
    "C45-02": (45, "and usually up the first half", [1]),
    "C45-03": (45, "self-styled drunken mongrel and lazy waster", [1]),
    "C45-04": (45, "got normally out of bed", [1]),
    "C45-05": (45, "when Hélène told him of her attachment he gave up brandy", [2]),
    "C45-06": (45, "And took to absinthe.", [3]),
    "C45-07": (45, "It was one of the times that he had an absinthe. They said "
                   "that it made the heart grow fonder.", [4, 5]),
    "C45-08": (45, "What had I actually seen?", [6]),
    "C45-09": (45, "I had seen Henry---surely I had heard him called so---"
                   "bending innocently over an innocent corpse of his own "
                   "making.", [7]),
    "C45-10": (45, "the doctor leading the old man up the garden", [8]),
    "C45-11": (45, "not once or twice, but many times", [8]),
    "C45-12": (45, "The girl was no longer there.", [9]),
    "C45-13": (45, "I stayed myself with", [10]),
    "C45-14": (45, "devilled Epicam", [10]),
    "C45-15": (45, "Royans aux Achard", [10]),
    "C45-16": (45, "levered into me with Peter Barleys", [10]),
    "C45-17": (45, "washed down and out, foul thought, with Villacabras", [10]),
    "C45-18": (45, "helpless alone in a great building of many flats", [11]),
    "C45-19": (45, "stealing at the doors", [11]),
    "C46-01": (46, "I was glad they were married", [1]),
    "C46-02": (46, "a stickler for purity in family life", [2]),
    "C46-03": (46, "a Maltese landing on our island", [3]),
    "C46-04": (46, "seducing an ancestress of mine---or was it an ancestor?---"
                   "from the path of duty", [3]),
    "C46-05": (46, "If I had had a real education, instead of just listening "
                   "to him", [4]),
    "C46-06": (46, "it was bad that day", [4]),
    "C46-07": (46, "how I detested being called Hal", [4]),
    "C46-08": (46, "It was she that did it.", [5]),
    "C46-09": (46, "said to her, out of a book", [6]),
    "C46-10": (46, "the original ground of the transaction appears to have "
                   "been sentimental : “He was my friend,” says the murderous "
                   "doctor ; “he was dear to me.”", [6]),
    "C46-11": (46, "Some Tom, not the one I killed", [7]),
    "C46-12": (46, "in the matter of Jasmine", [7]),
    "C46-13": (46, "provided a chop for me", [8]),
    "C46-14": (46, "he had visited England to-day for the first time", [8]),
}
# Usage evidence quoted from other pages in the main finding.
CROSS_REFERENCES = [
    (29, "I led the old mineralogist up the garden, if I may be permitted "
         "the expression"),
]
FORBIDDEN_HOSTS = ("reddit.", "scribd.", "studocu.", "prezi.", "fandom.",
                   "goodreads.", "tvtropes.", "youtube.", "youtu.be")

errors = []
checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)


def sentence_spans(text):
    spans, start = [], 0
    for match in re.finditer(r"(?<=[.?!])\s+|(?<=[.?!]”)\s+", text):
        spans.append((start, match.start()))
        start = match.end()
    spans.append((start, len(text)))
    return spans


def main():
    raw = SOURCE.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == SHA256, "source hash changed")
    parts = re.split(r"^## Page (\d+)\s*$", raw.decode("utf-8"), flags=re.M)
    pages = {int(parts[i]): parts[i + 1].strip()
             for i in range(1, len(parts), 2)}
    check(sorted(pages) == list(range(1, 101)), "pages 1-100 not contiguous")

    for page, (chars, words, sentences) in SHAPE.items():
        body = pages[page]
        got = (len(body), len(body.split()), len(sentence_spans(body)))
        check(got == (chars, words, sentences), f"page {page} shape {got}")

    covered = {page: set() for page in SHAPE}
    for cid, (page, quote, sentences) in CANDIDATES.items():
        body = pages[page]
        check(body.count(quote) >= 1, f"{cid}: quote not on page {page}")
        check(quote not in pages[91 - page], f"{cid}: quote also on other page")
        start = body.find(quote)
        hit = [n for n, (a, b) in enumerate(sentence_spans(body), 1)
               if start < b and start + len(quote) > a]
        check(hit == sentences, f"{cid}: covers sentences {hit}, not {sentences}")
        covered[page].update(hit)
    for page, (_, _, sentences) in SHAPE.items():
        missing = set(range(1, sentences + 1)) - covered[page]
        check(not missing, f"page {page}: sentences without candidate {missing}")

    main_text = (FINDINGS / MAIN).read_text(encoding="utf-8")
    for page, quote in CROSS_REFERENCES:
        check(quote in pages[page], f"cross-reference not on page {page}")
        check(f"Page {page}" in main_text and f"`{quote}`" in main_text,
              f"cross-reference to page {page} missing from main finding")
    rows = re.findall(
        r"^\| (45|46) \| (C4[56]-\d\d)[^|]*\| `([^`]*)` \|", main_text, re.M)
    check(sorted(cid for _, cid, _ in rows) == sorted(CANDIDATES),
          "main finding rows do not match the candidate list")
    for page, cid, quote in rows:
        if cid in CANDIDATES:
            check((int(page), quote) == CANDIDATES[cid][:2],
                  f"{cid}: finding row differs from audited quote")

    for name in ATOMICS:
        path = FINDINGS / name
        check(path.exists(), f"missing atomic finding {name}")
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        check(f"]({MAIN})" in text, f"{name}: no link to main finding")
        check(f"]({name})" in main_text, f"main finding does not link {name}")
        evidence = re.findall(r"^\| (45|46) \| `([^`]*)` \|", text, re.M)
        check(bool(evidence), f"{name}: no evidence rows")
        for page, quote in evidence:
            check(quote in pages[int(page)],
                  f"{name}: quote not on page {page}: {quote}")

    quotation = CANDIDATES["C46-10"][1]
    check(len(re.findall(r"[^\W\d_]+", quotation)) == 24,
          "De Quincey quotation word count is not 24")

    artifacts = [FINDINGS / MAIN] + [FINDINGS / n for n in ATOMICS]
    artifacts += sorted((ROOT / "solving").glob("*/*CJ-189__judah*.md"))
    for path in artifacts:
        if not path.exists():
            continue
        for url in re.findall(r"https?://[^\s)\]>]+", path.read_text("utf-8")):
            host = url.split("/")[2].lower()
            check(not any(bad in host for bad in FORBIDDEN_HOSTS),
                  f"{path.name}: forbidden site {url}")
            check("jawbone" not in url.lower()
                  or url.startswith("https://github.com/jetmanmuller/"),
                  f"{path.name}: puzzle-titled URL {url}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"FAIL: {len(errors)} of {checks} checks", file=sys.stderr)
        return 1
    print(f"PASS: {checks} checks; {len(CANDIDATES)} candidates; "
          f"all 19 sentences on Pages 45-46 covered.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
