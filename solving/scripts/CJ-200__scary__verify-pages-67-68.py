#!/usr/bin/env python3
"""CJ-200 (scary): quote/page, sentence-coverage and primary-source checks, Pages 67-68.

Adapted from CJ-192 (gad), solving/scripts/CJ-192__gad__verify-pages-51-52.py.

Offline (default): checks the source SHA-256, that every manifest quote is an exact
substring of its printed page, and that every sentence on Pages 67 and 68 is touched
by at least one manifest entry (the inclusion/exclusion "check-off"). Quotes that the
CJ-200 findings tables attribute to a printed page are checked as well.

Optional primary-text checks (public-domain Project Gutenberg books mirrored by
GITenberg on GitHub; no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web sources cited in the finding
(Wikipedia, Wiktionary, Internet Archive, Historic England) are not machine-checked here.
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
MANIFEST = os.path.join(ROOT, "solving", "findings", "CJ-200__scary__pages-67-68-manifest.json")

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Leaves-of-Grass_1322", "1322.txt", "utf-8", "Whitman, Crossing Brooklyn Ferry", [
        "I too had been struck from the float forever held in solution, I too had "
        "receiv'd identity by my body, That I was I knew was of my body, and what I "
        "should be I knew I should be of my body.",
        "I celebrate myself, and sing myself,",
    ]),
    ("Poems-By-Walt-Whitman_8388", "8388-8.txt", "latin-1", "Whitman (Rossetti)", [
        "I too had been struck from the float for ever held in solution, I too had "
        "received identity by my Body; That I was, I knew, was of my body--and what I "
        "should be, I knew, I should be of my body.",
    ]),
    ("Highways-and-Byways-in-Surrey_28057", "28057-8.txt", "latin-1", "Parker, Surrey", [
        "Most of them climbed further, up to Hindhead, but Haslemere kept a few. Mrs. "
        "Allingham painted the Haslemere fish-shop and other village scenes, though she "
        "lived nearer Witley than Haslemere. Sir Arthur Conan Doyle played cricket for "
        "Haslemere till he went up the hill:",
        "the Whympers we have met",
        "First Edition, 1908",
    ]),
    ("The-Land-of-Mist_68903", "68903-0.txt", "utf-8", "Doyle, The Land of Mist", [
        "Title: The Land of mist Author: Arthur Conan Doyle",
    ]),
    ("The-Life-of-Columbus_15336", "15336.txt", "utf-8", "Helps, Columbus", [
        "on a Friday (not inauspicious in this case), the 3rd of August, 1492,",
        "women of Palos watched the specks of white sails vanishing in the west,",
    ]),
    ("Aubrey-Beardsley_33347", "33347.txt", "utf-8", "Ross, Aubrey Beardsley", [
        "Aubrey Beardsley was born on August 21st, 1872,",
        "Felicien Rops may be mentioned as an instance.",
    ]),
    ("The-Art-of-Aubrey-Beardsley_50171", "50171-8.txt", "latin-1", "Symons", [
        "great decadent art, the art of Rops or the art of Baudelaire,",
    ]),
    ("Stalky--amp--Co._3006", "3006.txt", "utf-8", "Kipling, Stalky & Co.", [
        "I gloat! Hear me!",
        "a \u201cgloat,\u201d which is not unremotely allied to the primitive man\u2019s song of triumph,",
        "I appeal to the Head, sir.",
    ]),
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "having a strong, heavy odor and a bitter taste; herb of grace. It is used in medicine.",
        "Defn: A Species of duck (Aythya vallisneria), esteemed for the delicacy of its "
        "flesh. It visits the United States in autumn;",
        "edible; as, the long clam (Mya arenaria), the quahog or round clam",
        "This is the first blink that ever I had of him. Bp. Hall.",
        "Lasciviousness; propensity to lewdness;",
        "In vengeance gloating on another's pain. Byron.",
        "2. To vomit. [Slang] Smollett.",
    ]),
    ("King-Richard-II_1776", "1776.txt", "utf-8", "Shakespeare, Richard II", [
        "I'll set a bank of rue, sour herb of grace. Rue, even for ruth, here shortly "
        "shall be seen, In the remembrance of a weeping queen.",
    ]),
    ("Hamlet-Prince-of-Denmark_1524", "1524.txt", "utf-8", "Shakespeare, Hamlet", [
        "we may call it herb of grace o' Sundays",
    ]),
    ("The-Complete-Poetical-Works-of-Edgar-Allan-Poe--13-Including-Essays-on-Poetry_10031",
     "10031-8.txt", "latin-1", "Poe, To Helen", ["Helen, thy beauty is to me"]),
    ("Prejudices-First-Series_53538", "53538-0.txt", "utf-8", "Mencken, Prejudices", [
        "PREJUDICES: FIRST SERIES", "Copyright, 1919, by",
    ]),
    ("Fires---Book-IIIThe-Hare-and-Other-Tales_42679", "42679-0.txt", "utf-8", "Gibson, Fires III", [
        "But always the first blink of light Would find her back at her own door.",
    ]),
    ("Poems_1469", "1469-0.txt", "utf-8", "Thompson, To Monica Thought Dying", [
        "TO MONICA THOUGHT DYING.", "With derelict trinkets of the darling young.",
    ]),
    ("Yorkshire_9973", "9973.txt", "utf-8", "Home, Yorkshire", [
        "It was before midnight on October 19, 1906, that the flames were first seen "
        "bursting from the Latham Chapel, where the organ was placed.",
    ]),
    ("Hawthorn-and-Lavender-with-Other-Verses_21662", "21662.txt", "utf-8", "Henley", [
        "Though they seem of the living, are damned and dead.",
    ]),
    ("Songs-of-Two-Nations_8127", "8127.txt", "latin-1", "Swinburne, Peter's Pence", [
        "With dusty shame, when thou art damned and dead.",
    ]),
    ("The-Song-of-Hiawatha_19", "19.txt", "utf-8", "Longfellow, Hiawatha XI", [
        "Hiawatha's Wedding-Feast",
    ]),
    ("The-Works-of-John-Dryden-now-first-collected-in-eighteen-volumes-Volume-11_44050",
     "44050-0.txt", "utf-8", "Dryden, Alexander's Feast", ["ALEXANDER'S FEAST,"]),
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
    spans = {67: [], 68: []}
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
    for page in (67, 68):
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
    """Page quotes in the tables of the CJ-200 findings must be on the stated page."""
    pages = load_pages(open(SOURCE, encoding="utf-8").read())
    folder = os.path.dirname(MANIFEST)
    ok, count = True, 0
    for name in sorted(os.listdir(folder)):
        if not (name.startswith("CJ-200__scary__") and name.endswith(".md")):
            continue
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        found = [(int(p), q) for p, q in re.findall(
            r"^\| Page (\d+) \| \u201c(.+?)\u201d \|", text, flags=re.M)]
        found += [(int(p), q) for p, q in re.findall(
            r'^\| P(67|68)-\d\d \| "(.+?)" \|', text, flags=re.M)]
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
        base = args.sources or tempfile.mkdtemp(prefix="cj200-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
