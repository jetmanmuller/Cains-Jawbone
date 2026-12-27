#!/usr/bin/env python3
"""CJ-228 rival screen for the Page 52 -> Page 53 re-score (AF-CJ-051).

Screens, over the pinned repo text (printed Pages 1-100):
  A. Forward rivals: every page opening ranked against Page 52's ending
     window (lexical overlap, CJ-048 style), with mind-movement and
     "the expression" pattern flags on each opening.
  B. Reverse rivals: every page ending ranked against Page 53's opening
     window, with the same pattern flags on each ending.
  C. Book-wide censuses for the unit's key phrases/figures (genericity test).
  D. Position of the quicksands sentence inside Page 52 (interior vs seam).

Discovery aid only; scores are adjudicated manually in the attempt file.
Exit 0 always (report script); failures listed if the source changed.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECT_SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

MIND_MOVE = re.compile(
    r"\b(mind|thoughts?|soul)\b[^.]{0,60}\b(ambl\w*|mov\w*|walk\w*|creep\w*|"
    r"stagge\w*|limp\w*|wand\w*|progress\w*|go\w* through|travel\w*)\b"
    r"|\b(ambl\w*|mov\w* forward|creep\w*)\b[^.]{0,60}\b(mind|thoughts?)\b", re.I)
FEET_MIND = re.compile(r"\b(feet|foot|footsteps?)\b[^.]{0,80}\bmind\b|\bmind\b[^.]{0,80}\b(feet|foot)\b", re.I)
THE_EXPR = re.compile(r"\bthe expression\b", re.I)
SO_FAR = re.compile(r"^\s*so far\b", re.I)


def tokens(s):
    return set(re.findall(r"[a-z']+", s.lower().replace("’", "'")))


def main():
    import hashlib
    raw = SOURCE.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECT_SHA:
        print(f"SOURCE SHA MISMATCH: {sha}")
        return 1
    text = raw.decode("utf-8")
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): " ".join(parts[i + 1].split()) for i in range(1, len(parts), 2)}
    assert sorted(pages) == list(range(1, 101))

    def opening(n, chars=290):
        return pages[n][:chars]

    def ending(n, chars=600):
        return pages[n][-chars:]

    # D. position of quicksands sentence in Page 52
    p52 = pages[52]
    sents = re.split(r"(?<=[.!?])\s+", p52)
    for i, s in enumerate(sents):
        if "quicksand" in s.lower():
            print(f"D. Page 52 quicksands sentence is sentence {i+1} of {len(sents)}; "
                  f"chars from sentence start to page end: {len(p52) - p52.index(s)} of {len(p52)}")
            print(f"   sentence: {s}")

    # A. forward rivals for Page 52 (overlap with ending window)
    ref_end = tokens(ending(52, 300))
    rows = []
    for n in range(1, 101):
        if n == 52:
            continue
        op = opening(n)
        ov = len(ref_end & tokens(op))
        flags = []
        if MIND_MOVE.search(op): flags.append("MIND-MOVE")
        if FEET_MIND.search(op): flags.append("FEET-MIND")
        if THE_EXPR.search(op): flags.append("THE-EXPRESSION")
        if SO_FAR.search(op): flags.append("SO-FAR-OPEN")
        rows.append((ov, n, " ".join(flags), op[:110]))
    rows.sort(reverse=True)
    print("\nA. Forward rivals for Page 52 — top 15 openings by overlap with Page 52 ending window:")
    for ov, n, fl, op in rows[:15]:
        print(f"  overlap={ov:5.2f} Page {n:3d} {fl:34s} {op}")
    print("  any-order flag carriers (mind-move / feet-mind / the-expression / so-far-open):")
    for ov, n, fl, op in rows:
        if fl:
            print(f"  overlap={ov:5.2f} Page {n:3d} {fl:34s} {op}")

    # B. reverse rivals for Page 53 (overlap with opening window)
    ref_open = tokens(opening(53, 290))
    rows2 = []
    for n in range(1, 101):
        if n == 53:
            continue
        en = ending(n)
        ov = len(ref_open & tokens(en))
        flags = []
        if MIND_MOVE.search(en): flags.append("MIND-MOVE")
        if FEET_MIND.search(en): flags.append("FEET-MIND")
        if THE_EXPR.search(en): flags.append("THE-EXPRESSION")
        if "quicksand" in en.lower(): flags.append("QUICKSAND")
        if "hemisphere" in en.lower(): flags.append("HEMISPHERE")
        rows2.append((ov, n, " ".join(flags), en[-110:]))
    rows2.sort(reverse=True)
    print("\nB. Reverse rivals for Page 53 — top 15 endings by overlap with Page 53 opening window:")
    for ov, n, fl, en in rows2[:15]:
        print(f"  Page {n:3d} overlap={ov:3d} {fl:34s} ...{en}")
    print("  any-order flag carriers:")
    for ov, n, fl, en in rows2:
        if fl:
            print(f"  Page {n:3d} overlap={ov:3d} {fl:34s} ...{en}")
    print(f"  Page 52 ending overlap with Page 53 opening: "
          f"{len(ref_open & tokens(ending(52)))} tokens; flags: "
          f"{'MIND-MOVE ' if MIND_MOVE.search(ending(52)) else ''}"
          f"{'FEET-MIND' if FEET_MIND.search(ending(52)) else ''}"
          f"{' QUICKSAND' if 'quicksand' in ending(52).lower() else ''} (window 600 chars)")

    # C. book-wide censuses
    print("\nC. Book-wide censuses (genericity test):")
    for label, pat in [
        ("the expression", THE_EXPR),
        ("ambl*", re.compile(r"\bambl\w*", re.I)),
        ("quicksand*", re.compile(r"quicksand\w*", re.I)),
        ("hemisphere*", re.compile(r"hemisphere\w*", re.I)),
        ("ungainly", re.compile(r"ungainly", re.I)),
        ("mind + feet (same sentence)", FEET_MIND),
        ("mind-movement patterns", MIND_MOVE),
        ("moving forward", re.compile(r"moving forward", re.I)),
    ]:
        hits = [n for n in range(1, 101) if pat.search(pages[n])]
        print(f"  {label}: pages {hits}")

    # exact quote checks for the attempt file
    checks = [
        (52, "the quicksands of crime got hold of the mind’s feet"),
        (52, "From what I already knew of the man who entered"),
        (52, "Why such reckless extravagance in one so young?"),
        (52, "till the end of my interview, and even after"),
        (53, "So far the mind had been ambling, if I may dare the expression"),
        (53, "moving forward ungainly, as if by one hemisphere at a time"),
        (53, "that had just been introduced to me"),
        (53, "The old fellow’s face seemed vaguely familiar"),
    ]
    bad = [q for n, q in checks if q not in pages[n]]
    print(f"\nExact-quote checks: {len(checks) - len(bad)}/{len(checks)} literal")
    for q in bad:
        print("  MISS:", q)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
