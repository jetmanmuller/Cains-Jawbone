#!/usr/bin/env python3
"""CJ-219 (rudolph): independent verification checks for CJ-178 (Pages 23-24).

Offline (default): checks the source SHA-256, that all 23 CJ-178 quote/page anchors
plus the verifier's added disposition quotes are exact substrings of their printed
pages, and that every sentence on Pages 23 and 24 is touched by at least one anchor
(CJ-178's tabled anchors or the verifier's exclusion dispositions for the sentences
CJ-178 left untabled).

Optional primary-text checks (public-domain books mirrored by GITenberg on GitHub;
no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web pages cited in the CJ-219
verification (Wikipedia Bryant & May and Francis Thompson; Wiktionary confrere)
are not machine-checked here.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOURCE = os.path.join(ROOT, "Cains_Jawbone_full_text.md")
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# CJ-178's 23 anchors (as in solving/scripts/CJ-178__olympia__audit-pages-23-24.py)
CJ178_ANCHORS = [
    (23, "Bill to Solve the Traffic Problem. Bill to improve the Secondary Schools."),
    (23, "the Duchess of that name"),
    (23, "the Wimpole Street singer"),
    (23, "Toll slowly, a match box rhythm."),
    (23, "Bryant and, of course, May."),
    (23, "Rub gently, she is here, under the snow."),
    (23, "Poor Oscar. Nor will the ends drop off. Nor can her eyes go out."),
    (23, "Pure Francis Thompson. He sold matches."),
    (23, "Fidelia Faustina Flora Blackwood, sister of Ebenezer Blackwood"),
    (23, "the Left Luggage Office"),
    (23, "Alexander having his first, and perhaps his second"),
    (23, "I think wistfully of the poet’s lines:"),
    (23, "But rum alone’s the tipple, and the heart’s delight"),
    (24, "Of Cathleen, the daughter of Houlihan."),
    (24, "This was an infernal nuisance ; a Chinese confrère of mine might even have called it a hellebore."),
    (24, "wild jasmine much as he reacted to roses. He throve on my roses."),
    (24, "Puffing at Gianaclis"),
    (24, "to carry the name of fourteen popes and two anti-popes"),
    (24, "To share it with Giulio de Medici"),
    (24, "the quality of mercy was little exerted, much less strained"),
    (24, "the poor old Ahkoond of Swat"),
    (24, "asked the poor old Ahkoond of Swat to share a dream next with her heart"),
    (24, "among these decorative but vestigial flowers."),
]

# Verifier-added exclusion dispositions for sentences CJ-178 left untabled.
VERIFIER_ANCHORS = [
    (23, "I hate seeing things like this in the paper."),
    (23, "I am never asked. I am not qualified. It is all so sudden."),
    (23, "But I feel I am letting the dear girl down."),
    (23, "She marches by on muscular pink hocks."),
    (24, "Next day I saw that my suspicions of Caroline had been well-founded."),
    (24, "To that extent I was satisfied with him."),
]

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("The-Complete-Works-of-William-Shakespeare_100", "100-0.txt", "utf-8", "Shakespeare, Complete Works", [
        "The quality of mercy is not strain'd; It droppeth as the gentle rain from heaven",
    ]),
    ("Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889", "27889-8.txt", "latin-1", "Bartlett, Familiar Quotations", [
        "The quality of mercy is not strain'd, It droppeth as the gentle rain from heaven",
        "Toll slowly.",
    ]),
    ("Laughable-Lyrics_13649", "13649.txt", "utf-8", "Lear, Laughable Lyrics", [
        "THE AKOND OF SWAT.",
        "Is the Akond of SWAT?",
    ]),
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "To drink spirituous or strong liquors habitually",
        "A genus of perennial herbs (Helleborus) of the Crowfoot family, mostly having powerfully cathartic and even poisonous qualities.",
        "Throve or Thrived",
        "Of or pertaining to a vestige or remnant; like a vestige.",
    ]),
    ("The-Unicorn-from-the-Stars-and-Other-Plays_26144", "26144-8.txt", "utf-8", "Yeats, Unicorn from the Stars (intro.)", [
        "Cathleen ni Houlihan",
    ]),
    ("The-Countess-Cathleen_5167", "5167.txt", "utf-8", "Yeats, The Countess Cathleen", [
        "THE COUNTESS CATHLEEN",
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
    spans = {23: [], 24: []}
    for label, anchors in (("CJ-178", CJ178_ANCHORS), ("verifier-added", VERIFIER_ANCHORS)):
        for page, quote in anchors:
            hit = pages[page].find(quote)
            if hit < 0:
                print("FAIL quote not on page", label, page, quote)
                ok = False
                continue
            spans[page].append((hit, hit + len(quote)))
    print("CJ-178 anchors checked:", len(CJ178_ANCHORS), "; verifier-added:", len(VERIFIER_ANCHORS))
    for page in (23, 24):
        body = pages[page]
        pos = 0
        sentences = [s for s in re.split(r"(?<=[.?!])\s+", body) if s]
        uncovered = []
        for s in sentences:
            a = body.index(s, pos)
            b = a + len(s)
            pos = b
            if not any(x < b and y > a for x, y in spans[page]):
                uncovered.append(s)
        print("page %d: %d sentence units, %d uncovered" % (page, len(sentences), len(uncovered)))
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
        base = args.sources or tempfile.mkdtemp(prefix="cj219-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
