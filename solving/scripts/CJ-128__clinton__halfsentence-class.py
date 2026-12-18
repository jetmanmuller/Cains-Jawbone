#!/usr/bin/env python3
"""CJ-128 (clinton) supporting census for the 66/73 x 67/74 half-sentence class.

STATUS OF THE RESULT: the syntax 2 x 2 is NOT new. AF-CJ-057 and AF-CJ-089
already accept Page 73 -> 74 and Page 66 -> 67 as Possible, explicitly
non-exclusive seams, and AF-CJ-057 states that syntax "narrows the matching to
a 2 x 2 but does not choose within it". This script reproduces that accepted
census mechanically and adds only the two *content* discriminators that no
accepted row analyses (object-fit and the Head-gloss asymmetry). It adds no
ledger row and changes no accepted finding.

Boundary text (verified literal, see SPANS below):

  Page 66 ends: "... I remembered the clanging fives courts, and the solemn
                 old Hall, hung round with"
  Page 67 begins: "the darker works of Beardsley and Felicien Rops, and ringing
                 with the gloat curses of the Head, as we called him,
                 lubriciously gasping in the grip of ether."

  Page 73 ends: "... I remembered the place of my initiation behind the old
                 Port at Marseille, the furtive plush, the little airless
                 secret rooms hung round with"
  Page 74 begins: "photographs of young and laughing athletes, lads who had
                 profited and gone on, and ringing with those words of the Head,
                 as we called him, that one by one the touch of life has turned
                 to truth."

This script asserts only mechanical facts: the class membership of the two
boundary phrases, the uniqueness of the four content phrases, the boundary
surface forms (lowercase openers, preposition-final tails), and every displayed
span. It makes no pairing claim; the content-discriminator reading is a scoring
judgment recorded in the finding, and it leaves the accepted 2 x 2 unresolved.

Read-only. `--check` prints the census/assertion summary; exits 1 on failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "Cains_Jawbone_full_text.md"

FAIL = []
NCHECK = 0


def check(ok, detail):
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)


parts = re.split(r"^## Page (\d+)$", TEXT.read_text(encoding="utf-8"), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
check(len(pages) == 100, f"printed pages parsed = {len(pages)}")


def hits(pat):
    return [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]


tail_phrase = hits(r"hung round with")
head_phrase = hits(r"and ringing with")
head_formula = hits(r"the Head, as we called him")
initiation = hits(r"place of my initiation")
print(f"'hung round with': {tail_phrase}")
print(f"'and ringing with': {head_phrase}")
print(f"'the Head, as we called him': {head_formula}")
print(f"'place of my initiation': {initiation}")

# Class membership: exactly the two mid-sentence tails and the two lowercase heads.
check(tail_phrase == [66, 73], "'hung round with' occurs on Pages 66 and 73 only")
check(head_phrase == [67, 74], "'and ringing with' occurs on Pages 67 and 74 only")
check(head_formula == [67, 74], "'the Head, as we called him' occurs on Pages 67 and 74 only")
check(initiation == [66, 73], "'place of my initiation' occurs on Pages 66 and 73 only")

# The boundary surface forms.
check(pages[66].endswith("hung round with"), "Page 66 ends on the preposition 'with'")
check(pages[73].endswith("hung round with"), "Page 73 ends on the preposition 'with'")
check(pages[67].startswith("the darker works of Beardsley and Felicien Rops"),
      "Page 67 opens lowercase with the object of 'with'")
check(pages[74].startswith("photographs of young and laughing athletes"),
      "Page 74 opens lowercase with the object of 'with'")
check(pages[66][-1] not in ".!?”", "Page 66 tail has no terminal punctuation")
check(pages[73][-1] not in ".!?”", "Page 73 tail has no terminal punctuation")
check(pages[67][0].islower(), "Page 67 first character is lowercase")
check(pages[74][0].islower(), "Page 74 first character is lowercase")

# Content phrases that discriminate the two candidate crossings.
discriminators = {
    "BEARDSLEY": (r"beardsley", [67]),
    "FELICIEN ROPS": (r"felicien rops", [67]),
    "LUBRICIOUSLY GASPING / ETHER": (r"lubriciously", [67]),
    "PHOTOGRAPHS OF YOUNG AND LAUGHING": (r"photographs of young and laughing", [74]),
    "TOUCH OF LIFE HAS TURNED TO TRUTH": (r"touch of life has turned to truth", [74]),
    "ROLL THE THUNDER OF THE VOICE": (r"roll the thunder of the voice", [73]),
    "SCHOOL COLOURS": (r"school colours", [66]),
    "FIVES COURTS": (r"fives courts", [66]),
    "OLD PORT AT MARSEILLE": (r"old Port at Marseille", [73]),
    "FURTIVE PLUSH / AIRLESS SECRET ROOMS": (r"furtive plush", [73]),
}
for name, (pat, expect) in discriminators.items():
    got = hits(pat)
    print(f"{name}: {got}")
    check(got == expect, f"{name} occurs on Pages {expect} only")

# The Head is glossed only in Page 66, never in Page 73.
check(re.search(r"the find old Head, as we called him, had quipped it", pages[66]) is not None,
      "Page 66 glosses 'the Head, as we called him' (printed 'find old Head' recorded as-is)")
check(re.search(r"\bHead\b", pages[73]) is None, "Page 73 contains no 'Head'")

# Displayed spans (must be literal in the named pages).
SPANS = [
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
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}")

print(f"\n--check: {NCHECK} assertions; failures={len(FAIL)}")
if FAIL:
    for f in FAIL:
        print("  FAILED:", f)
sys.exit(1 if FAIL else 0)
