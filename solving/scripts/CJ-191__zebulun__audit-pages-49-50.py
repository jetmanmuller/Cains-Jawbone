#!/usr/bin/env python3
"""Offline primary-source audit for CJ-191 (printed Pages 49–50).

The units freeze all prose sentences/colon-introduction and physical verse lines
on the two pages. No external source is fetched by this script.
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
FINDINGS = ROOT / "solving" / "findings"
MAIN = "CJ-191__zebulun__pages-49-50-allusion-inventory.md"

# ID, printed page, layer, exact transcription unit, disposition.
UNITS = [
    ("49-01", 49, "narrator prose", "I always feel a bit dazed on these occasions, and was so then.", "ordinary/repeated narrative; excluded as a source candidate"),
    ("49-02", 49, "narrator prose", "But it was pleasant to collect oneself, and count one’s burdens---above and beneath, and to one’s hand as it were.", "burdens/above-beneath/hand: unresolved phrase; literal punctuation retained"),
    ("49-03", 49, "narrator prose", "I did so.", "ordinary narrative; excluded"),
    ("49-04", 49, "narrator prose", "Yet I felt dazed.", "ordinary/repeated narrative; excluded"),
    ("49-05", 49, "narrator prose", "As I have said, I always did.", "ordinary/repeated narrative; excluded"),
    ("49-06", 49, "narrator prose", "I was developing a bit of a yen for Henry, though this was my first introduction to him.", "yen: probable longing sense; Henry: narrative name only"),
    ("49-07", 49, "narrator prose", "I am a simple soul, and I must confess that I was rather thrilled.", "ordinary self-description; excluded"),
    ("49-08", 49, "narrator prose", "It seemed that here was a man of no ordinary fascination, with a chin cleft like the toe-cap of a satyr’s boot, and a little group of show hairs behind each ear.", "satyr: dictionary-supported mythic reference; toe-cap/show hairs: unresolved descriptive oddity"),
    ("49-09", 49, "narrator prose", "Also he was doomed to destroy, for family reasons, and to keep on destroying.", "destroy/family-reasons phrase: unresolved; no event/identity claim"),
    ("49-10", 49, "narrator prose", "And I was still alone ; I could hardly expect otherwise in the circumstances.", "ordinary narrative; excluded"),
    ("49-11", 49, "narrator introduction", "I echoed the words of the poet :", "explicit introduction to verse; poet unnamed on page"),
    ("49-12", 49, "indented verse", "Bring Palamabron, horned priest, skipping upon", "Blake Europe candidate; enjambed with 49-13"),
    ("49-13", 49, "further-indented verse", "the mountains,", "continuation of 49-12; Blake Europe candidate"),
    ("49-14", 49, "indented verse", "And silent Elynittria, the silver-bowed queen,", "Blake Europe candidate; silver-bowed vs silver bowed"),
    ("50-01", 50, "indented verse", "The swallow, the bright Homonoea.", "Homonoea/source unresolved; no inference from the prior boundary pilot"),
    ("50-02", 50, "narrator prose", "I wondered if I should succeed in hurting the girl.", "ordinary narrative; girl is unnamed"),
    ("50-03", 50, "narrator prose", "But think of her no more.", "ordinary imperative; no separate source assigned"),
    ("50-04", 50, "narrator prose", "The will was there all right.", "will: possible volition/testament ambiguity; unresolved"),
    ("50-05", 50, "narrator prose", "And the wonderful hands at the opposite side of the table were at work with a caseful of strange pens.", "hands/pens imagery: no separate source; unresolved"),
    ("50-06", 50, "narrator prose", "I sat quite still ; neither in life nor letters will I consent to jump about.", "life/letters wordplay possible; no separate source assigned"),
    ("50-07", 50, "narrator prose", "I begin at the beginning, even if you think it prosy of me to say so, and go straight through to the end.", "Carroll beginning/end candidate; probable echo, intent possible"),
    ("50-08", 50, "narrator prose", "To be born, or at any rate bred, in a handbag, whether it had handles or not, seems to me to display a contempt for the ordinary decencies of family life that reminds one of the worst excesses of the French Revolution.", "Wilde The Importance of Being Earnest; unmarked embedded quotation/adaptation"),
    ("50-09", 50, "narrator prose", "The man had certainly got into his stride at last.", "ordinary idiom; excluded"),
    ("50-10", 50, "narrator prose", "The fellow seemed absorbed.", "ordinary narrative; excluded"),
    ("50-11", 50, "narrator prose", "It is a marvellous gift, I always think.", "ordinary narrative; excluded"),
    ("50-12", 50, "narrator prose", "He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens.", "Chesterton and Camoens: named writer comparisons; no work quoted"),
]

# All short primary citations displayed in the main finding and atomic findings.
# Each item is (printed page, exact quote, finding filenames in which it appears).
ANCHORS = [
    (49, "I always feel a bit dazed", [MAIN]),
    (49, "count one’s burdens---above and beneath", [MAIN]),
    (49, "to one’s hand as it were", [MAIN]),
    (49, "I did so. Yet I felt dazed.", [MAIN]),
    (49, "As I have said, I always did.", [MAIN]),
    (49, "a bit of a yen for Henry", [MAIN, "CJ-191__zebulun__yen-lexical-sense.md"]),
    (49, "this was my first introduction to him", [MAIN]),
    (49, "I am a simple soul", [MAIN]),
    (49, "a man of no ordinary fascination", [MAIN]),
    (49, "a chin cleft like the toe-cap", [MAIN]),
    (49, "a satyr’s boot", [MAIN, "CJ-191__zebulun__satyr-reference.md"]),
    (49, "a little group of show hairs behind each ear", [MAIN]),
    (49, "doomed to destroy, for family reasons", [MAIN]),
    (49, "And I was still alone", [MAIN]),
    (49, "I echoed the words of the poet :", [MAIN, "CJ-191__zebulun__blake-europe-passage.md"]),
    (49, "Bring Palamabron, horned priest, skipping upon", [MAIN, "CJ-191__zebulun__blake-europe-passage.md"]),
    (49, "the mountains,", [MAIN, "CJ-191__zebulun__blake-europe-passage.md"]),
    (49, "And silent Elynittria, the silver-bowed queen,", [MAIN, "CJ-191__zebulun__blake-europe-passage.md"]),
    (50, "The swallow, the bright Homonoea.", [MAIN]),
    (50, "I wondered if I should succeed in hurting the girl.", [MAIN]),
    (50, "But think of her no more.", [MAIN]),
    (50, "The will was there all right.", [MAIN]),
    (50, "a caseful of strange pens", [MAIN]),
    (50, "neither in life nor letters will I consent to jump about", [MAIN]),
    (50, "I begin at the beginning", [MAIN, "CJ-191__zebulun__carroll-beginning-echo.md"]),
    (50, "go straight through to the end", [MAIN, "CJ-191__zebulun__carroll-beginning-echo.md"]),
    (50, "To be born, or at any rate bred, in a handbag", [MAIN, "CJ-191__zebulun__wilde-handbag-passage.md"]),
    (50, "the worst excesses of the French Revolution", [MAIN, "CJ-191__zebulun__wilde-handbag-passage.md"]),
    (50, "The man had certainly got into his stride at last.", [MAIN]),
    (50, "The fellow seemed absorbed.", [MAIN]),
    (50, "It is a marvellous gift, I always think.", [MAIN]),
    (50, "like a Chesterton or a Camoens", [MAIN, "CJ-191__zebulun__chesterton-name.md", "CJ-191__zebulun__camoens-name.md"]),
]

ATOMIC = {
    "CJ-191__zebulun__blake-europe-passage.md": ["49-11", "49-12", "49-13", "49-14"],
    "CJ-191__zebulun__wilde-handbag-passage.md": ["50-08"],
    "CJ-191__zebulun__carroll-beginning-echo.md": ["50-07"],
    "CJ-191__zebulun__chesterton-name.md": ["50-12"],
    "CJ-191__zebulun__camoens-name.md": ["50-12"],
    "CJ-191__zebulun__satyr-reference.md": ["49-08"],
    "CJ-191__zebulun__yen-lexical-sense.md": ["49-06"],
}


def compact(value):
    return re.sub(r"\s+", "", value)


def parse_pages(text):
    headings = list(re.finditer(r"^## Page (\d+)\s*$", text, flags=re.M))
    return {int(h.group(1)): text[h.end(): headings[i + 1].start() if i + 1 < len(headings) else len(text)] for i, h in enumerate(headings)}


def audit():
    failures = []
    checks = 0

    def require(condition, message):
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(message)

    raw = SOURCE.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == EXPECTED_SHA, "primary-source SHA-256 changed")
    pages = parse_pages(raw.decode("utf-8"))
    require(list(pages) == list(range(1, 101)), "printed headings are not 1–100 in order")
    require(len({u[0] for u in UNITS}) == len(UNITS), "duplicate unit ID")
    require(len(UNITS) == 26, "unit count differs from 26")
    require(sum(u[1] == 49 for u in UNITS) == 14, "Page 49 unit count differs from 14")
    require(sum(u[1] == 50 for u in UNITS) == 12, "Page 50 unit count differs from 12")
    require(sum(u[2].endswith("verse") for u in UNITS) == 4, "physical verse-line count differs from four")
    require(sum(u[2] == "narrator prose" for u in UNITS) == 21, "narrator prose unit count differs from 21")
    require(sum(u[2] == "narrator introduction" for u in UNITS) == 1, "verse-introduction count differs from one")
    for page in (49, 50):
        rows = [u for u in UNITS if u[1] == page]
        require(compact("".join(u[3] for u in rows)) == compact(pages[page]), f"Page {page} units do not cover its complete body contiguously")
        for _, _, _, text, _ in rows:
            require(text in pages[page], f"unit absent from Page {page}: {text!r}")
    for page, quote, files in ANCHORS:
        require(quote in pages[page], f"anchor absent from Page {page}: {quote!r}")
        for name in files:
            path = FINDINGS / name
            require(path.is_file(), f"missing finding: {name}")
            if path.is_file():
                require(quote in path.read_text(encoding="utf-8"), f"anchor absent from {name}: {quote!r}")
    for name, ids in ATOMIC.items():
        path = FINDINGS / name
        require(path.is_file(), f"missing atomic: {name}")
        if not path.is_file():
            continue
        body = path.read_text(encoding="utf-8")
        require(MAIN in body, f"atomic does not link back to main: {name}")
        for uid in ids:
            require(uid in body, f"atomic does not identify unit {uid}: {name}")
        for heading in ("## Claim", "## Evidence", "## Reasoning", "## Alternatives considered", "## Confidence", "## Sources consulted", "## Verification", "## Open questions / leads"):
            require(heading in body, f"{name} lacks {heading}")
    main = (FINDINGS / MAIN).read_text(encoding="utf-8")
    for uid, _, _, _, _ in UNITS:
        require(uid in main, f"main inventory lacks unit {uid}")
    for name in ATOMIC:
        require(name in main, f"main inventory lacks atomic link: {name}")
    return checks, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify exact primary units, anchors and linked finding artifacts (default)")
    parser.add_argument("--list", action="store_true", help="list every exact page unit and disposition")
    args = parser.parse_args()
    if args.list:
        for uid, page, layer, text, disposition in UNITS:
            print(f"{uid} | Page {page} | {layer} | {text} | {disposition}")
        return 0
    checks, failures = audit()
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
    print(f"CJ-191: {checks} checks, {len(failures)} failures; 26 exact units (14 P49, 12 P50), 4 physical verse lines, {len(ANCHORS)} short anchors, {len(ATOMIC)} atomics; primary SHA-256 {EXPECTED_SHA}.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
