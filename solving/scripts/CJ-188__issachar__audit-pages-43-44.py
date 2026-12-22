#!/usr/bin/env python3
"""CJ-188 audit for printed Pages 43-44 (agent issachar).

Standard library only, no network. Checks, against
Cains_Jawbone_full_text.md (sole primary source, never edited):

  1. the source SHA-256 and the presence of Pages 1-100;
  2. every manifest quote occurs on its stated printed page, the stated
     number of times in the whole book, and is displayed in a CJ-188 finding;
  3. every curly-quoted span in the CJ-188 findings is literal primary text
     (convention: curly quotes = Cain's Jawbone text; straight quotes or
     code spans = external sources);
  4. every sentence of both pages is listed in the main finding's check-off;
  5. the word-level collation of Page 43 against the two source passages
     (transcribed below from the cited public-domain texts);
  6. the census of King's Cross-Edinburgh station names in the book.

The collation shows how Page 43 relates to the passages as transcribed here.
A verifier must still open the cited editions to confirm the transcriptions.

Usage: python3 CJ-188__issachar__audit-pages-43-44.py [--check]
Exit 0 = 0 failures.
"""

import difflib
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
MAIN = ROOT / "solving/findings/CJ-188__issachar__pages-43-44-allusions.md"
FINDINGS = sorted((ROOT / "solving/findings").glob("CJ-188__issachar__*.md"))

# (entry id, printed page, exact quote, occurrences in the whole book)
QUOTES = [
    ("43-A", 43, "She accepts Lover’s Delight from me.", 1),
    ("43-B", 43, "a Banana Split", 1),
    ("43-C", 43, "Is there some esoteric meaning behind the titles?", 1),
    ("43-D", 43, "Now Ecky passes over to the Dawn.", 1),
    ("43-D", 43, "Ecky has disappeared in the Dawn", 1),
    ("43-F", 43, "Alexander’s my name. They ca’d me Ecky when I was a boy. "
                 "Eh, Ecky! Ye’re a awfu’ old man.", 1),
    ("43-G", 43, "The hard stuff, I mean ; but it would ruin my hand.", 1),
    ("43-H", 43, "Where would my income be if Aquarius were to turn Gemini?", 1),
    ("43-I", 43, "each word huskily lisping over that round petulant vermilion "
                 "lower lip", 1),
    ("43-J", 43, "her voice hits a pocket, just like a plane", 1),
    ("43-K", 43, "an honest station between King’s Cross and Edinburgh", 1),
    ("43-L", 43, "I hate to think she would change", 1),
    ("43-M", 43, "being’s drone pipe, whose nostril turns to blight the "
                 "strivelled stars and thicks the lusty breathing of the sun.", 1),
    ("43-N", 43, "strivelled", 1),
    ("44-A", 44, "the gift of telling, or at least of following, a story vividly", 1),
    ("44-B", 44, "Hodge, in the luxury of his first St. Bruno", 1),
    ("44-D", 44, "exacerbating the corner of my eye", 1),
    ("44-E", 44, "fingering his sebaceous arrangement", 1),
    ("44-F", 44, "Henry’s problem", 1),
    ("44-G", 44, "I was back in a twinkling", 1),
    ("44-H", 44, "the old fonda in Vera Cruz", 1),
    ("44-I", 44, "the young fruit merchant laying down his guitar and wiping "
                 "the blood off the strings", 1),
    ("44-J", 44, "a kenspeckle handkerchief", 1),
    ("44-K", 44, "the second wife’s brother had begun to suspect", 1),
    ("44-L", 44, "a half-burned marriage certificate in the incinerator ; that "
                 "was charred lines on Henry", 1),
    ("44-M", 44, "We couldn’t stop at this point", 1),
    # cross-page lexical handles (no adjacency, identity or ordering claim)
    ("43-A", 60, "that Sundae known as Lover’s Delight", 1),
    ("43-C", 96, "I study the only literature before me. What is a Loganberry Kiss?", 1),
    ("43-D", 17, "with the Moon on the one hand and the Dawn on the other", 1),
    ("43-D", 17, "Why go to pubs?", 1),
    ("43-G", 17, "I’ve never tried the stuff myself ; bad for the hand.", 1),
    ("43-H", 1, "this mottled black and silver Aquarius, with its nib", 1),
    ("43-K", 54, "a letter from Miss Doncaster", 1),
    ("43-K", 79, "my friend Sandy", 1),
    ("44-E", 26, "He had a wen", 1),
    ("44-F", 77, "Henry’s predicament", 1),
    ("44-K", 77, "his third wife", 1),
]

# Project Gutenberg #1024 (The Wrecker, ch. VI); same words in #30954.
WRECKER = ("Alexander's my name. They ca'd me Ecky when I was a boy. Eh, Ecky! "
           "ye're an awfu' auld man!")
# Project Gutenberg #1471 (New Poems, "An Anthem of Earth"); same in #41215.
ANTHEM = ("being's drone-pipe; Whose nostril turns to blight the shrivelled "
          "stars, And thicks the lusty breathing of the sun;")
EXPECTED = {
    "Wrecker": (19, [("an", "a"), ("auld", "old")]),
    "Anthem": (19, [("shrivelled", "strivelled")]),
}

# Intermediate stations on the route map of the "East Coast Main Line" article
# (accessed 2026-12-22), plus Selby, on the main line until the 1983 diversion.
STATIONS = """Finsbury Park|Harringay|Hornsey|Alexandra Palace|New Southgate|
Oakleigh Park|New Barnet|Hadley Wood|Potters Bar|Brookmans Park|Welham Green|
Hatfield|Welwyn|Knebworth|Stevenage|Hitchin|Arlesey|Biggleswade|Sandy|St Neots|
Huntingdon|Peterborough|Grantham|Newark|Retford|Doncaster|Selby|York|Thirsk|
Northallerton|Darlington|Durham|Chester-le-Street|Newcastle|Manors|Cramlington|
Morpeth|Pegswood|Widdrington|Acklington|Alnmouth|Chathill|Berwick|Reston|Dunbar|
East Linton|Drem|Longniddry|Prestonpans|Wallyford|Musselburgh"""
STATION_HITS = {"Sandy": {79: 2}, "Doncaster": {54: 1}}


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    text = text.lower().replace("’", "'")
    return re.findall(r"[a-z]+(?:'[a-z]+)*'?", text)


def load_pages():
    raw = SOURCE.read_bytes()
    parts = re.split(r"(?m)^## Page (\d+)\s*$", raw.decode("utf-8"))
    pages = {int(parts[i]): squash(parts[i + 1]) for i in range(1, len(parts), 2)}
    return hashlib.sha256(raw).hexdigest(), pages


def sentences(body):
    body = body.replace("St. Bruno", "St\0 Bruno")
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])", body)
    return [p.replace("\0", ".") for p in parts]


def collate(source, target):
    a, b = words(source), words(target)
    match = difflib.SequenceMatcher(None, a, b, autojunk=False)
    same = sum(block.size for block in match.get_matching_blocks())
    diffs = [(" ".join(a[i1:i2]), " ".join(b[j1:j2]))
             for tag, i1, i2, j1, j2 in match.get_opcodes() if tag != "equal"]
    return len(a), len(b), same, diffs


def main():
    if set(sys.argv[1:]) - {"--check"}:
        print(__doc__)
        return 2
    fails, checks = [], 0

    def check(ok, message):
        nonlocal checks
        checks += 1
        if not ok:
            fails.append(message)

    digest, pages = load_pages()
    check(digest == SHA256, f"source hash changed: {digest}")
    check(sorted(pages) == list(range(1, 101)), "pages are not 1-100")
    book = "\n".join(pages.values())
    findings = {f.name: squash(f.read_text(encoding="utf-8")) for f in FINDINGS}
    check(MAIN.name in findings, "main finding missing")
    shown = "\n".join(findings.values())

    for entry, page, quote, count in QUOTES:
        check(quote in pages[page], f"{entry}: not on Page {page}: {quote}")
        check(book.count(quote) == count,
              f"{entry}: {book.count(quote)} occurrences, expected {count}: {quote}")
        check(quote in shown, f"{entry}: not displayed in findings: {quote}")

    spans = 0
    for name, text in findings.items():
        for span in re.findall(r"“([^”]+)”", text):
            for piece in filter(None, (s.strip() for s in span.split("…"))):
                spans += 1
                check(piece in book, f"{name}: curly-quoted span not in source: {piece}")

    main_text = findings.get(MAIN.name, "")
    print("Sentence check-off:")
    for page in (43, 44):
        found = sentences(pages[page])
        print(f"  Page {page}: {len(pages[page].split())} words, {len(found)} sentences")
        for n, sentence in enumerate(found, 1):
            opening = " ".join(sentence.split()[:4])
            check(re.search(r"\| %d\.%d \| “%s" % (page, n, re.escape(opening)), main_text),
                  f"sentence {page}.{n} not in check-off: {opening}")

    quote = {e: q for e, p, q, c in QUOTES if p == 43}
    print("Collation (source words / page words / words in common):")
    for label, source, target in (("Wrecker", WRECKER, quote["43-F"]),
                                  ("Anthem", ANTHEM, quote["43-M"])):
        a, b, same, diffs = collate(source, target)
        print(f"  {label}: {a} / {b} / {same}; variants source->page: {diffs}")
        check((b, diffs) == EXPECTED[label], f"{label}: collation differs: {b} {diffs}")

    names = [s.strip() for s in STATIONS.replace("\n", "").split("|")]
    hits = {}
    for name in names:
        for page, body in pages.items():
            pattern = re.escape(name).replace(r"St\ ", r"St\.?\ ")
            n = len(re.findall(r"\b%s\b" % pattern, body))
            if n:
                hits.setdefault(name, {})[page] = n
    print(f"Station census: {len(names)} names; occurrences by page: {hits}")
    check(hits == STATION_HITS, f"station census differs: {hits}")

    print(f"Manifest quotes: {len(QUOTES)}; curly-quoted spans checked: {spans}; "
          f"finding files: {len(findings)}")
    for failure in fails:
        print("FAIL", failure)
    print(f"{checks} checks, {len(fails)} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
