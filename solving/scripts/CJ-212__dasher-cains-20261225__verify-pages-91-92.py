#!/usr/bin/env python3
"""CJ-212 (dasher-cains-20261225): quote/page, sentence-coverage and primary-source
checks for the printed Pages 91-92 literary-reference inventory.

Offline (default): checks the source SHA-256, all 100 printed headings in order,
Page 91/92 character and whitespace-word counts, that every manifest quote is an
exact (whitespace-normalised) substring of its stated printed page, that every
sentence/unit on Pages 91 and 92 (11 prose sentences on Page 91; 12 prose
sentences plus one verse unit on Page 92, as listed here and in the manifest's
source) is touched by at least one manifest entry, that every manifest quote
appears in the main CJ-212 finding, the declared whole-book literal page sets,
and that no CJ-212 markdown file contains a URL to a puzzle-discussion site.

Optional primary-text checks (public-domain Project Gutenberg books mirrored by
GITenberg on GitHub; no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web sources cited in the findings
are not machine-checked here (the Black Museum identification, for example, is
recorded as Possible with no source accessed — see the finding).

Usage:
  python3 solving/scripts/CJ-212__dasher-cains-20261225__verify-pages-91-92.py [--check]
  python3 solving/scripts/CJ-212__dasher-cains-20261225__verify-pages-91-92.py --fetch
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
MANIFEST = os.path.join(ROOT, "solving", "findings",
                        "CJ-212__dasher-cains-20261225__pages-91-92-manifest.json")
MAIN_FINDING = os.path.join(ROOT, "solving", "findings",
                            "CJ-212__dasher-cains-20261225__pages-91-92-allusions.md")

SENTENCES = {
    91: [
        "In my youth I had been worried that I bore the same name as Newbolt’s admiral and Shakespeare’s sergeant, and it had irked me when, in my student days, I had been known as the Smiler with the Knife.",
        "Afterwards I found it better in practice to capitalise my third letter.",
        "The Blue Rocket was still going down next day ; in fact, I knew too much to let it go up.",
        "It even seemed to be succeeding.",
        "The snowy-banded, dilettante, delicate-handed?",
        "At least I was the last.",
        "I would not say at last I was the least.",
        "I tried to interest him in my little Black Museum, and indeed elicited a frisson with the preserved eyeball of the well-known and respected Cadaver Charlie.",
        "The eye in which, just before its fellow was shot out by the Chicago sleuth, he had asked that suave detective if he, the detective, could see any green.",
        "It looked, though, as if Henry had been playing about with this exhibit.",
        "I would have to take steps.",
    ],
    92: [
        "My earlier days had been so different.",
        "There hadn’t been the comfort, the sense of indulgence, or of adventure, that there was now.",
        "I bit into the last of the oysters and someone carried away the shells.",
        "It had been, as I say, so different.",
        "Cascading down the bombazine of my great aunt’s knee, what futility!",
        "When all her desire had been to give me a lap.",
        "What frustration of her, and incidentally of myself, when to be nursed by her and to submit to her stories had meant access to that secret caddis-hoard of Devona or of minty humbugs.",
        "I wondered what Henry would think of next.",
        "I had plenty of time, my watch said.",
        "My eyes had groped foolishly at the barren moon of the near-by clock, and then fallen away.",
        "My watch must be my mentor.",
        "I felt perhaps sillily ready for some sort of cardiac revelation, or revaluation at least.",
        "Yet now my heart leaps, O beloved! God’s child with his dew On they gracious gold hair, and those lilies still living and blue",
    ],
}

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Browning-s-Shorter-Poems_16376", "16376-8.txt", "latin-1", "Browning, Karshish epistle II", [
        "Yet now my heart leaps, O beloved!",
        "On thy gracious gold hair, and those lilies still living and blue",
        "AN EPISTLE",
        "KARSHISH, THE ARAB PHYSICIAN",
    ]),
    ("The-Works-of-Robert-Louis-Stevenson---Swanston-Edition-Vol.-14_30659", "30659-8.txt", "latin-1",
     "Stevenson, A Portrait", [
         "the smiler with the knife,",
         "A PORTRAIT",
     ]),
    ("Collected-Poems-1897---1907-by-Henry-Newbolt_13900", "13900-8.txt", "latin-1",
     "Newbolt, Drake's Drum / Admirals All", [
         "Drake's Drum",
         "Effingham, Grenville, Raleigh, Drake,",
         "Benbow, Collingwood, Byron, Blake,",
     ]),
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "A twilled fabric for dresses, of which the warp is silk",
        "A kind of worsted lace or ribbon",
        "The larva of a caddice fly",
        "An admirer or lover of the fine arts",
    ]),
    ("Much-Ado-about-Nothing_1520", "1520.txt", "utf-8", "Shakespeare, Much Ado (checked candidate)", [
        "Francis Seacoal",
        "George Seacoal",
    ]),
]

BAD_URL_MARKERS = ("reddit.com", "coursehero.com", "cainsjawbone-solution", "solution-guides")


def norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip()


def read_pages(text):
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    return [int(parts[i]) for i in range(1, len(parts), 2)], {
        int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="offline checks (the default)")
    ap.add_argument("--fetch", action="store_true", help="also clone primary texts from GitHub")
    ap.add_argument("--sources", default=None, help="directory holding existing clones")
    args = ap.parse_args()

    failures = []
    total = [0]

    def check(cond, msg):
        total[0] += 1
        if not cond:
            failures.append(msg)
            print(f"FAIL: {msg}")

    raw = open(SOURCE, "rb").read()
    check(hashlib.sha256(raw).hexdigest() == SOURCE_SHA256, "source SHA-256")
    text = raw.decode("utf-8")
    headings, pages = read_pages(text)
    check(headings == list(range(1, 101)), "100 printed headings in order")

    manifest = json.load(open(MANIFEST, encoding="utf-8"))
    check(manifest["source_sha256"] == SOURCE_SHA256, "manifest source SHA-256")

    for page in (91, 92):
        body = pages[page].strip()
        info = manifest["pages"][str(page)]
        check(len(body) == info["chars"], f"Page {page} chars {len(body)} != {info['chars']}")
        check(len(body.split()) == info["words"], f"Page {page} words {len(body.split())} != {info['words']}")
        check(len(SENTENCES[page]) == info["sentences"], f"Page {page} sentence count")
        npage = norm(pages[page])
        for i, sent in enumerate(SENTENCES[page], 1):
            check(norm(sent) in npage, f"Page {page} sentence {i} verbatim")

    covered = {91: set(), 92: set()}
    for entry in manifest["entries"]:
        page = entry["page"]
        npage = norm(pages[page])
        for q in entry["quotes"]:
            check(norm(q) in npage, f"{entry['id']} quote on Page {page}: {q[:60]!r}")
        covered[page].update(entry["sentences"])
    for page in (91, 92):
        check(covered[page] == set(range(1, len(SENTENCES[page]) + 1)),
              f"Page {page} sentence coverage {sorted(covered[page])}")

    main_text = norm(open(MAIN_FINDING, encoding="utf-8").read()) if os.path.exists(MAIN_FINDING) else ""
    check(bool(main_text), "main finding exists")
    for entry in manifest["entries"]:
        for q in entry["quotes"]:
            check(norm(q) in main_text, f"{entry['id']} quote appears in main finding: {q[:60]!r}")

    for lit, expected in manifest["whole_book_literals"].items():
        hits = [p for p in sorted(pages) if lit in pages[p]]
        check(hits == expected, f"whole-book literal {lit!r} pages {hits} != {expected}")

    findings_dir = os.path.join(ROOT, "solving", "findings")
    history_dir = os.path.join(ROOT, "solving", "history")
    for d in (findings_dir, history_dir):
        for name in sorted(os.listdir(d)):
            if "CJ-212" in name and name.endswith(".md"):
                content = open(os.path.join(d, name), encoding="utf-8").read()
                for url in re.findall(r"https?://\S+", content):
                    check(not any(m in url for m in BAD_URL_MARKERS),
                          f"disallowed URL in {name}: {url[:80]}")

    if args.fetch or args.sources:
        tmp = args.sources or tempfile.mkdtemp(prefix="cj212src-")
        for repo, fname, enc, label, needles in PRIMARY:
            dest = os.path.join(tmp, repo)
            if not args.sources and not os.path.isdir(dest):
                r = subprocess.run(["git", "clone", "--depth", "1", "-q",
                                    f"https://github.com/GITenberg/{repo}.git", dest],
                                   capture_output=True, text=True)
                check(r.returncode == 0, f"clone {repo}: {r.stderr.strip()[:200]}")
            path = os.path.join(dest, fname)
            if not os.path.isfile(path):
                check(False, f"{label}: missing file {path}")
                continue
            book = norm(open(path, encoding=enc, errors="replace").read())
            for needle in needles:
                check(norm(needle) in book, f"{label}: {needle[:60]!r} in {fname}")

    print(f"{total[0]} checks, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
