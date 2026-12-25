#!/usr/bin/env python3
"""CJ-206 (rudolph): quote/page, sentence-coverage and primary-source checks, Pages 79-80.

Adapted from CJ-200 (scary), solving/scripts/CJ-200__scary__verify-pages-67-68.py.

Offline (default): checks the source SHA-256, that every manifest quote is an exact
substring of its printed page, and that every sentence on Pages 79 and 80 is touched
by at least one manifest entry (the inclusion/exclusion "check-off"). Quotes that the
CJ-206 findings tables attribute to a printed page are checked as well.

Optional primary-text checks (public-domain books mirrored by GITenberg on GitHub;
no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web sources cited in the finding
(Wikipedia red grouse and Bob Martin, Wiktionary proverb, Henriette's Herbal
reprint of the 1918 Dispensatory, USF ClipArt ETC transcription of Evans Birds)
are not machine-checked here.

The offline phrase screens described in the finding (Shakespeare and Bartlett
exact-phrase searches, and the 1,426-file Gutenberg poetry corpus) were run by
the author separately; the Shakespeare and Bartlett needles below machine-check
the retained source lines only.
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
MANIFEST = os.path.join(ROOT, "solving", "findings", "CJ-206__rudolph__pages-79-80-manifest.json")

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "The herb wolfsbane, or monkshood; -- applied to any plant of the genus Aconitum (tribe Hellebore), all the species of which are poisonous.",
        "An extract or tincture obtained from Aconitum napellus, used as a poison and medicinally.",
        "The poisonous herb aconite; also, an extract from it.",
        "To become suddenly suffused, as the cheeks; to turn red; to blush.",
        "The flowers of the hawthorn; -- so called from their time of blossoming; also, the hawthorn.",
        "Not cautious; not circumspect; not attending to the circumstances on which safety and interest depend; heedless; careless;",
        "To part; to disunite; to separate; to sunder.",
        "Courtship; -- chiefly in the phrase to make love, i. e., to court,",
        "To make love to, to express affection for; to woo.",
        "The goddess of flowers and spring.",
        "A wish of health and happiness, as in pledging a person in a toast.",
        "Artfully cunning; secretly mischievous; wily.",
        "Remiss; backward; not using due diligence or care; not earnest or eager; as, slack in duty or service.",
        "A Spanish light-colored dry wine, made in Andalusia.",
        "Not violated; uninjured; unhurt; unbroken.",
        "Not corrupted, defiled, or profaned; chaste; pure.",
        "The forehead or brow, the part of the face above the eyes; sometimes, also, the whole face.",
    ]),
    ("The-Complete-Works-of-William-Shakespeare_100", "100-0.txt", "utf-8", "Shakespeare, Complete Works", [
        "With all his crimes broad blown, as flush as May;",
        "if it be not now, yet it will come. The readiness is all.",
        "daughter, Helena, And won her soul; and she, sweet lady, dotes,",
    ]),
    ("Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889", "27889-8.txt", "latin-1", "Bartlett, Familiar Quotations", [
        "With all his crimes broad blown, as flush as May.",
        "if it be not now, yet it will come: the readiness is all.",
    ]),
    ("In-memoriam_70950", "70950-0.txt", "utf-8", "Tennyson, In Memoriam", [
        "He tasted love with half his mind, Nor ever drank the inviolate spring Where nighest heaven, who first could fling This bitter seed among mankind;",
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
    spans = {79: [], 80: []}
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
    for page in (79, 80):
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
    """Page quotes in the tables of the CJ-206 findings must be on the stated page."""
    pages = load_pages(open(SOURCE, encoding="utf-8").read())
    folder = os.path.dirname(MANIFEST)
    ok, count = True, 0
    for name in sorted(os.listdir(folder)):
        if not (name.startswith("CJ-206__rudolph__") and name.endswith(".md")):
            continue
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        found = [(int(p), q) for p, q in re.findall(
            r"^\| Page (79|80) \| \u201c(.+?)\u201d \|", text, flags=re.M)]
        found += [(int(p), q) for p, q in re.findall(
            r'^\| P(79|80)-\d\d \| "(.+?)" \|', text, flags=re.M)]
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
        base = args.sources or tempfile.mkdtemp(prefix="cj206-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
