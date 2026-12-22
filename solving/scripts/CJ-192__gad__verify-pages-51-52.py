#!/usr/bin/env python3
"""CJ-192 (gad): quote/page, sentence-coverage and primary-source checks, Pages 51-52.

Offline (default): checks the source SHA-256, that every manifest quote is an exact
substring of its printed page, and that every sentence on Pages 51 and 52 is touched
by at least one manifest entry (the inclusion/exclusion "check-off").

Optional primary-text checks (public-domain Project Gutenberg books mirrored by
GITenberg on GitHub; no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web sources cited in the finding
(hymnary.org, cricinfo.com, Wikipedia) are not machine-checked here.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOURCE = os.path.join(ROOT, "Cains_Jawbone_full_text.md")
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
MANIFEST = os.path.join(ROOT, "solving", "findings", "CJ-192__gad__pages-51-52-manifest.json")

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Leaves-of-Grass_1322", "1322.txt", "utf-8", "Whitman, Lilacs death carol", [
        "Come lovely and soothing death,",
        "Sooner or later delicate death.",
        "For the sure-enwinding arms of cool-enfolding death.",
        "Dark mother always gliding near with soft feet,",
        "From me to thee glad serenades, Dances for thee I propose saluting thee,",
        "And the soul turning to thee O vast and well-veil'd death,",
    ]),
    ("Leaves-of-Grass_1322", "1322.txt", "utf-8", "Whitman, Native Moments", [
        "I dance with the dancers and drink with the drinkers, The echoes ring with "
        "our indecent calls, I pick out some low person for my dearest friend,",
    ]),
    ("Leaves-of-Grass_1322", "1322.txt", "utf-8", "Whitman, Song of Myself 1-2", [
        "I lean and loafe at my ease observing a spear of summer grass.",
        "The smoke of my own breath,",
        "My respiration and inspiration, the beating of my heart, the passing of blood "
        "and air through my lungs,",
    ]),
    ("The-Importance-of-Being-Earnest--A-Trivial-Comedy-for-Serious-People_844",
     "844.txt", "utf-8", "Wilde, Earnest Act I", [
        "Why all these cups? Why cucumber sandwiches? Why such reckless extravagance "
        "in one so young? Who is coming to tea?",
    ]),
    ("The-French-Revolution--A-History_1301", "1301.txt", "utf-8", "Carlyle, FR", [
        "On that 31st of May, 1786, a miserable Cardinal Grand-Almoner Rohan",
    ]),
    ("The-Life-of-Marie-Antoinette-Queen-of-France_10555", "10555-8.txt", "latin-1",
     "Yonge, Marie Antoinette", [
        "The trial took place in May of the following year.",
        "But the cardinal was acquitted",
    ]),
    ("The-Cricket-Field-Or-the-History-and-Science-of-the-Game-of-Cricket_52022",
     "52022-0.txt", "utf-8", "Pycroft, The Cricket Field", [
        "the Hambledon Club could beat all England",
    ]),
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1",
     "Webster 1913, Yet n.", [
        "Yet, n. (Zoöl.) Defn: Any one of several species of large marine gastropods "
        "belonging to the genus Yetus, or Cymba; a boat shell.",
        "YATE Yate, n. Defn: A gate.",
    ]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-4-of-4--S-Z-and-supplements-_38700",
     "38700-8.txt", "latin-1", "Chambers, YETT", [
        "YETT, yet, _n._ (_Scot._) a gate, door--another term of _yate_",
    ]),
    ("The-Babe-BA_56986", "56986-0.txt", "utf-8", "E. F. Benson, The Babe (misreading)", [
        "that ‘the grave as little as my bed’ was an independent sentence",
    ]),
    ("Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889",
     "27889-8.txt", "latin-1", "Browne, Religio Medici (alternative, via Bartlett)", [
        "And as gently lay my head On my grave as now my bed!",
    ]),
]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load_pages(text):
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}


def check_local():
    ok = True
    raw = open(SOURCE, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    print("source sha256:", digest, "OK" if digest == SOURCE_SHA256 else "MISMATCH")
    ok &= digest == SOURCE_SHA256
    pages = load_pages(raw.decode("utf-8"))
    entries = json.load(open(MANIFEST, encoding="utf-8"))["entries"]
    spans = {51: [], 52: []}
    for e in entries:
        page, quote = e["page"], e["quote"]
        body = pages[page]
        hit = body.find(quote)
        if hit < 0:
            print("FAIL quote not on page", e["id"], page, quote)
            ok = False
            continue
        spans[page].append((hit, hit + len(quote), e["id"]))
    print("quote/page anchors checked:", len(entries))
    for page in (51, 52):
        body = pages[page]
        pos = 0
        sentences = [s for s in re.split(r"(?<=[.?!])\s+", body) if s]
        uncovered = []
        for s in sentences:
            a = body.index(s, pos)
            b = a + len(s)
            pos = b
            if not any(x < b and y > a for x, y, _ in spans[page]):
                uncovered.append(s)
        print("page %d: %d sentences, %d uncovered" % (page, len(sentences), len(uncovered)))
        for s in uncovered:
            print("  UNCOVERED:", s)
        ok &= not uncovered
    return ok


def check_primary(base):
    ok = True
    cache = {}
    for repo, fname, enc, label, needles in PRIMARY:
        path = os.path.join(base, repo, fname)
        if path not in cache:
            if not os.path.exists(path):
                print("FAIL missing primary text:", path)
                ok = False
                continue
            cache[path] = norm(open(path, encoding=enc, errors="replace").read())
        hay = cache[path]
        missing = [n for n in needles if norm(n) not in hay]
        print("%-4s %s (%s)" % ("OK" if not missing else "FAIL", label, repo))
        for n in missing:
            print("     missing:", n)
        ok &= not missing
    return ok


def fetch(base):
    for repo in sorted({p[0] for p in PRIMARY}):
        dest = os.path.join(base, repo)
        if not os.path.exists(dest):
            url = "https://github.com/GITenberg/%s.git" % repo
            subprocess.run(["git", "clone", "-q", "--depth", "1", url, dest], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--sources")
    args = ap.parse_args()
    ok = check_local()
    if args.fetch or args.sources:
        base = args.sources or tempfile.mkdtemp(prefix="cj192-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
