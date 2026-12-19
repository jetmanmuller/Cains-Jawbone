#!/usr/bin/env python3
"""Independent, read-only audit of the bounded CJ-128 66/73 × 67/74 addendum.

This parser and fixture list are independently written; the audit does not
import or execute the author's CJ-128 script. It checks printed-page parsing,
the declared bounded phrase censuses, the 14 displayed exact spans, and the
literal boundary surfaces used in the 2 × 2 comparison. It does not score or
establish any adjacency, and does not search beyond the declared phrases.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
text = SOURCE.read_text(encoding="utf-8")
# Independent page parser: capture each heading and all text up to the next heading.
matches = list(re.finditer(r"(?m)^## Page ([0-9]+)\s*$", text))
pages = {
    int(m.group(1)): text[m.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)].strip()
    for i, m in enumerate(matches)
}
checks = []

def check(label, passed):
    checks.append((label, bool(passed)))

check("100 distinct printed headings in exact 1..100 range", sorted(pages) == list(range(1, 101)) and len(matches) == 100)

def page_hits(phrase, *, word=False):
    if word:
        rx = re.compile(r"\b" + re.escape(phrase) + r"\b", re.I)
        return [p for p, body in pages.items() if rx.search(body)]
    needle = phrase.casefold()
    return [p for p, body in pages.items() if needle in body.casefold()]

# Reproduce the author's declared literal/page-family censuses, independently.
expected = {
    "hung round with": [66, 73],
    "and ringing with": [67, 74],
    "the Head, as we called him": [67, 74],
    "place of my initiation": [66, 73],
    "Beardsley": [67],
    "Felicien Rops": [67],
    "lubriciously": [67],
    "photographs of young and laughing": [74],
    "touch of life has turned to truth": [74],
    "roll the thunder of the voice": [73],
    "school colours": [66],
    "fives courts": [66],
    "old Port at Marseille": [73],
    "furtive plush": [73],
}
for phrase, want in expected.items():
    check(f"declared phrase census {phrase!r} -> {want}", page_hits(phrase) == want)

# Boundary morphology: the pages themselves supply all four syntactic objects.
check("P66 tail is exact phrase hung round with", pages[66].endswith("hung round with"))
check("P73 tail is exact phrase hung round with", pages[73].endswith("hung round with"))
check("P67 begins with the declared Beardsley/Rops object", pages[67].startswith("the darker works of Beardsley and Felicien Rops"))
check("P74 begins with the declared athletes' photographs object", pages[74].startswith("photographs of young and laughing athletes"))
check("P66 and P73 tails lack terminal sentence punctuation", pages[66][-1] not in ".!?\u201d\"" and pages[73][-1] not in ".!?\u201d\"")
check("P67 and P74 first characters are lowercase", pages[67][0].islower() and pages[74][0].islower())

# Head formula: P66 contains the earlier gloss, while P73 has no word-boundary Head.
check("P66 printed Head gloss is literal (including transcription 'find')", "the find old Head, as we called him, had quipped it" in pages[66])
check("P73 has no word-boundary Head", not re.search(r"\bHead\b", pages[73]))
check("P67 and P74 each contain the repeated Head formula", all("the Head, as we called him" in pages[p] for p in (67, 74)))

# Every displayed source span from CJ-128's finding: exact, page-bounded membership.
spans = [
    (66, "It was neither the sheerest hell nor uttermost heaven thus to affront the dead"),
    (66, "Green and white and rose, grit, wisdom and reliability"),
    (66, "I remembered the place of my initiation into so much that was glowing and splendid"),
    (66, "I remembered the clanging fives courts, and the solemn old Hall, hung round with"),
    (67, "the darker works of Beardsley and Felicien Rops, and ringing with the gloat curses of the Head, as we called him, lubriciously gasping in the grip of ether."),
    (67, "I took the first blink of the light at the place of the Whympers."),
    (67, "In the end I carried on as usual."),
    (73, "gabled and venerable, unmodernised and unambitious"),
    (73, "O the orator’s joys!"),
    (73, "to roll the thunder of the voice out from the ribs and throat"),
    (73, "I remembered the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms hung round with"),
    (74, "photographs of young and laughing athletes, lads who had profited and gone on, and ringing with those words of the Head, as we called him, that one by one the touch of life has turned to truth."),
    (74, "A hanging man? A countess?"),
    (74, "came the wise old reply."),
]
for page, quote in spans:
    check(f"exact displayed span on printed Page {page}: {quote[:46]!r}", quote in pages[page])

failures = [label for label, passed in checks if not passed]
print(f"CJ-137 independent audit: {len(checks)} assertions; {len(failures)} failures")
for label, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {label}")
if failures:
    sys.exit(1)
