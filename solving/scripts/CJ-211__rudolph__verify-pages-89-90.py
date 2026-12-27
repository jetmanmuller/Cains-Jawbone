#!/usr/bin/env python3
"""CJ-211 (rudolph): quote/page, sentence-coverage and primary-source checks, Pages 89-90.

Adapted from CJ-206 (rudolph), solving/scripts/CJ-206__rudolph__verify-pages-79-80.py.

Offline (default): checks the source SHA-256, that every manifest quote is an exact
substring of its printed page, and that every sentence on Pages 89 and 90 is touched
by at least one manifest entry (the inclusion/exclusion "check-off"). Quotes that the
CJ-211 findings tables attribute to a printed page are checked as well.

Optional primary-text checks (public-domain books mirrored by GITenberg on GitHub;
no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Reference pages cited in the finding
(Wiktionary collop/deerstalker/soigne/sangfroid, Wikipedia deerstalker hat) and the
failed Spey Royal fetches are not machine-checked here.

The offline phrase screens described in the finding (Shakespeare Complete Works and
Bartlett exact-phrase searches) were run by the author separately; the Bartlett
needle below machine-checks the retained "circumstances alter cases" line only.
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
MANIFEST = os.path.join(ROOT, "solving", "findings", "CJ-211__rudolph__pages-89-90-manifest.json")

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "A small slice of meat; a piece of flesh.",
        "Evenness of mind; that calm temper or firmness of mind which is not easily elated or depressed; patience; calmness; composure; as, to bear misfortunes with equanimity.",
        "(b) That which puts an end to expectation, hope, or joy.",
        "A plume or bunch of feathers, esp. such a bunch worn on the helmet; any military plume, or ornamental group of feathers.",
        "Freedom from agitation or excitement of mind; coolness in trying circumstances; indifference; calmness.",
        "Feeble in mind; weak; silly; stupid; foolish; fatuitous.",
        "Any one of the Fungi, a large and very complex group of thallophytes of low organization, -- the molds, mildews, rusts, smuts, mushrooms, toadstools, puff balls, and the allies of each.",
        "A body of seats on the floor of a music hall or theater nearest the orchestra",
    ]),
    ("Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889", "27889-8.txt", "latin-1", "Bartlett, Familiar Quotations", [
        "Circumstances alter cases.",
    ]),
    ("The-King-James-Bible_10900", "10900-8.txt", "utf-8", "King James Bible", [
        "keep himself unspotted from the world.",
        "David took from him a thousand chariots, and seven hundred horsemen",
        "David took from him a thousand chariots, and seven thousand horsemen",
    ]),
    ("The-Life-of-James-McNeill-Whistler_47363", "47363-8.txt", "utf-8", "Life of James McNeill Whistler", [
        "I wish I had said that, Whistler.",
        "You will, Oscar, you will.",
    ]),
    ("Whistler-Stories_13973", "13973.txt", "utf-8", "Whistler Stories", [
        "Never mind, dear Oscar--you will,",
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
    spans = {89: [], 90: []}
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
    for page in (89, 90):
        body = pages[page]
        pos = 0
        sentences = [s for s in re.split(r"(?<=[.?!])(?<!Mrs\.)\s+", body) if s]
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


def check_findings():
    """Page quotes in the tables of the CJ-211 findings must be on the stated page."""
    pages = load_pages(open(SOURCE, encoding="utf-8").read())
    folder = os.path.dirname(MANIFEST)
    ok, count = True, 0
    for name in sorted(os.listdir(folder)):
        if not (name.startswith("CJ-211__rudolph__") and name.endswith(".md")):
            continue
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        found = [(int(p), q) for p, q in re.findall(
            r"^\| Page (89|90) \| \u201c(.+?)\u201d \|", text, flags=re.M)]
        found += [(int(p), q) for p, q in re.findall(
            r'^\| P(89|90)-\d\d \| "(.+?)" \|', text, flags=re.M)]
        for page, quote in found:
            count += 1
            if quote not in pages[page]:
                print("FAIL quote not on page", name, page, quote)
                ok = False
    print("finding-table quotes checked:", count)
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
    ok &= check_findings()
    if args.fetch or args.sources:
        base = args.sources or tempfile.mkdtemp(prefix="cj211-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
