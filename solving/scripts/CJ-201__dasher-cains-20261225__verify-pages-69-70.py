#!/usr/bin/env python3
"""CJ-201 (dasher-cains-20261225): quote/page, sentence-coverage and primary-source
checks for the printed Pages 69-70 literary-reference inventory.

Offline (default): checks the source SHA-256, all 100 printed headings in order,
Page 69/70 character and whitespace-word counts, that every manifest quote is an
exact (whitespace-normalised) substring of its stated printed page, that every
sentence on Pages 69 and 70 (13 + 9, as listed here and in the manifest's
source) is touched by at least one manifest entry, that every manifest quote
appears in the main CJ-201 finding, the declared whole-book literal page sets,
and that no CJ-201 markdown file contains a URL to a puzzle-discussion site.

Optional primary-text checks (public-domain Project Gutenberg books mirrored by
GITenberg on GitHub; no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web sources cited in the findings
(Wikipedia, BBC, Art UK) are not machine-checked here.

Usage:
  python3 solving/scripts/CJ-201__dasher-cains-20261225__verify-pages-69-70.py [--check]
  python3 solving/scripts/CJ-201__dasher-cains-20261225__verify-pages-69-70.py --fetch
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
                        "CJ-201__dasher-cains-20261225__pages-69-70-manifest.json")
MAIN_FINDING = os.path.join(ROOT, "solving", "findings",
                            "CJ-201__dasher-cains-20261225__pages-69-70-allusions.md")

SENTENCES = {
    69: [
        "I came out of my waking dream with temples moist and tongue most damnably dry.",
        "I had to believe myself, for I had never previously deceived myself.",
        "Yes, I cam to myself, if you must know, when yon same star, that’s westward from the pole, had made his course to illume that part of heaven where now it burns.",
        "A time, I thought, not only utterly depressing in itself, but also, when one is alone, as Dutch as dillwater.",
        "What, I asked myself, ought I to do?",
        "The answer was plain enough.",
        "When I was ten I had messily collected eggs.",
        "When I was twelve I had collected bus tickets and, if I had known where to look for them, would doubtless have collected whole ickets also.",
        "The answer was plain enough.",
        "I must---oh, final and most difficult hobby!---collect myself.",
        "It was ghastly.",
        "I had seen every minute of it.",
        "I had seen a poor old man done slowly to death before my eyes.",
    ],
    70: [
        "It flashed through my mind that the place between Eros and the Queen’s Hall had horribly changed since Orpen painted it in 1912, also that even if I took the warnings of the Ming and got there instantaneously, my modest Munich would have to bracket, at my expense, with islands more correctly known as Efate.",
        "BNut after all I was not going.",
        "Rather I intended to finish what I had begun.",
        "The girl would find it in the morning, franked, and all ready to go upon its way.",
        "I had told all I knew, and felt very tired.",
        "Would he ignore what I had said, leaving me to do my worst?",
        "And if so, what worst could I do?",
        "Or would he come to me and cringe for silence, relying on our old association, when he had babbled at me knee, the arthritic one, that surely the cabbage butterflies were fragments of a poem God had written and, as being too good for us, torn up?",
        "Or would he simply try to do me in?",
    ],
}

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Hamlet-Prince-of-Denmark_1524", "1524.txt", "utf-8", "Shakespeare, Hamlet I.i (Bernardo)", [
        "When yond same star that's westward from the pole",
        "Had made his course to illume that part of heaven",
        "Scene I. Elsinore. A platform before the Castle.",
    ]),
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "To throw or spread light upon; to make light or bright",
        "from charge for postage, as a letter, package, or packet",
        "To place within brackets; to connect by brackets",
        "a white butterfly (Pieris",
        "An herb (Peucedanum graveolens)",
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

    for page in (69, 70):
        body = pages[page].strip()
        info = manifest["pages"][str(page)]
        check(len(body) == info["chars"], f"Page {page} chars {len(body)} != {info['chars']}")
        check(len(body.split()) == info["words"], f"Page {page} words {len(body.split())} != {info['words']}")
        check(len(SENTENCES[page]) == info["sentences"], f"Page {page} sentence count")
        npage = norm(pages[page])
        for i, sent in enumerate(SENTENCES[page], 1):
            check(norm(sent) in npage, f"Page {page} sentence {i} verbatim")

    covered = {69: set(), 70: set()}
    for entry in manifest["entries"]:
        page = entry["page"]
        npage = norm(pages[page])
        for q in entry["quotes"]:
            check(norm(q) in npage, f"{entry['id']} quote on Page {page}: {q[:60]!r}")
        covered[page].update(entry["sentences"])
    for page in (69, 70):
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

    # URL hygiene in every CJ-201 markdown artifact.
    findings_dir = os.path.join(ROOT, "solving", "findings")
    history_dir = os.path.join(ROOT, "solving", "history")
    for d in (findings_dir, history_dir):
        for name in sorted(os.listdir(d)):
            if "CJ-201" in name and name.endswith(".md"):
                content = open(os.path.join(d, name), encoding="utf-8").read()
                for url in re.findall(r"https?://\S+", content):
                    check(not any(m in url for m in BAD_URL_MARKERS),
                          f"disallowed URL in {name}: {url[:80]}")

    if args.fetch or args.sources:
        tmp = args.sources or tempfile.mkdtemp(prefix="cj201src-")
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
