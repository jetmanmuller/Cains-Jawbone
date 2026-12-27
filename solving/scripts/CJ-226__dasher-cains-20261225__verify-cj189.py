#!/usr/bin/env python3
"""CJ-226 independent verification of CJ-189 (Pages 45-46 inventory by judah).

Own implementation (line-scan page parser + independent sentence-span
segmentation), independent of judah's CJ-189__judah__audit-pages-45-46.py
(re-run separately: PASS, 326 checks, exit 0). Verifies: pinned source
SHA-256; 100 contiguous headings; Page 45 (886 chars/166 words/11 sentences)
and Page 46 (866 chars/167 words/8 sentences) shapes as recorded by CJ-189;
all 33 candidate quotes literal on stated page and absent from the other
page; sentence coverage complete on both pages; De Quincey quotation word
count 24; curly-quote census; Page 29 cross-reference literal; unresolved
tokens present. Exit 0 = all pass.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

QUOTES = {
    45: ["half Pole, half Frenchman", "and usually up the first half",
         "self-styled drunken mongrel and lazy waster", "got normally out of bed",
         "when Hélène told him of her attachment he gave up brandy",
         "And took to absinthe.",
         "It was one of the times that he had an absinthe. They said that it made the heart grow fonder.",
         "What had I actually seen?",
         "I had seen Henry---surely I had heard him called so---bending innocently over an innocent corpse of his own making.",
         "the doctor leading the old man up the garden",
         "not once or twice, but many times", "The girl was no longer there.",
         "I stayed myself with", "devilled Epicam", "Royans aux Achard",
         "levered into me with Peter Barleys",
         "washed down and out, foul thought, with Villacabras",
         "helpless alone in a great building of many flats", "stealing at the doors"],
    46: ["I was glad they were married", "a stickler for purity in family life",
         "a Maltese landing on our island",
         "seducing an ancestress of mine---or was it an ancestor?---from the path of duty",
         "If I had had a real education, instead of just listening to him",
         "it was bad that day", "how I detested being called Hal",
         "It was she that did it.", "said to her, out of a book",
         "the original ground of the transaction appears to have been sentimental : “He was my friend,” says the murderous doctor ; “he was dear to me.”",
         "Some Tom, not the one I killed", "in the matter of Jasmine",
         "provided a chop for me", "he had visited England to-day for the first time"],
}


def parse_pages(text):
    pages, current, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^## Page (\d+)\s*$", line)
        if m:
            if current is not None:
                pages[current] = "\n".join(buf).strip()
            current, buf = int(m.group(1)), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        pages[current] = "\n".join(buf).strip()
    return pages


def sentence_spans(text):
    """Split after .?! (optionally before a closing curly quote) + space."""
    spans, start = [], 0
    for m in re.finditer(r"(?<=[.?!])\s+|(?<=[.?!]”)\s+", text):
        spans.append((start, m.start()))
        start = m.end()
    spans.append((start, len(text)))
    return [(a, b) for a, b in spans if text[a:b].strip()]


def main():
    failures, notes = [], []
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PINNED:
        failures.append(f"SHA-256 mismatch: {digest}")
    pages = parse_pages(raw.decode("utf-8"))
    if sorted(pages) != list(range(1, 101)):
        failures.append(f"headings not 1-100 contiguous (n={len(pages)})")
    shapes = {45: (886, 166, 11), 46: (866, 167, 8)}
    for pg, want in shapes.items():
        body = pages.get(pg, "")
        got = (len(body), len(body.split()), len(sentence_spans(body)))
        if got != want:
            failures.append(f"Page {pg}: shape {got} != CJ-189 recorded {want}")
        other = 46 if pg == 45 else 45
        covered = set()
        for q in QUOTES[pg]:
            if q not in body:
                failures.append(f"Page {pg}: quote NOT literal: {q[:50]!r}")
            if q in pages.get(other, ""):
                failures.append(f"Page {pg}: quote also on Page {other}: {q[:50]!r}")
            start = body.find(q)
            if start >= 0:
                for n, (a, b) in enumerate(sentence_spans(body), 1):
                    if start < b and start + len(q) > a:
                        covered.add(n)
        if covered != set(range(1, want[2] + 1)):
            failures.append(f"Page {pg}: sentence coverage {sorted(covered)} != 1..{want[2]}")
        notes.append(f"Page {pg}: curly “ x{body.count(chr(8220))}, ” x{body.count(chr(8221))}")
    dq = QUOTES[46][9]
    if len(re.findall(r"[^\W\d_]+", dq)) != 24:
        failures.append("De Quincey quotation word count != 24")
    xref = "I led the old mineralogist up the garden, if I may be permitted the expression"
    if xref not in pages.get(29, ""):
        failures.append("Page 29 cross-reference quote NOT literal")
    for tok in ("Epicam", "Peter Barleys", "Villacabras", "Royans aux Achard"):
        if tok not in pages.get(45, ""):
            failures.append(f"Page 45 unresolved token missing: {tok!r}")
    def pages_with(t):
        return sorted(p for p, b in pages.items() if t in b)
    notes.append(f"'murderous doctor' whole-book pages: {pages_with('murderous doctor')}")
    notes.append(f"'Royans aux Achard' whole-book pages: {pages_with('Royans aux Achard')}")
    notes.append(f"'path of duty' whole-book pages: {pages_with('path of duty')}")
    print(f"source SHA-256: {digest}")
    print(f"pages parsed: {len(pages)}; quotes checked: {sum(len(v) for v in QUOTES.values())}")
    for n in notes:
        print(f"note: {n}")
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: CJ-226 independent audit of CJ-189 — pinned SHA-256 matches; "
          "Page 45 (886/166/11) and Page 46 (866/167/8) shapes match CJ-189; "
          "33/33 quotes literal on stated page, absent from the other page; "
          "sentence coverage complete (11+8); De Quincey word count 24; "
          "Page 29 cross-reference literal.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
