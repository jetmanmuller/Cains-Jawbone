#!/usr/bin/env python3
"""CJ-225 (rudolph): independent verification checks for CJ-191 (Pages 49-50).

Reuses CJ-191's declared UNITS/ANCHORS data (imported from zebulun's audit module)
but performs its own checks: source SHA-256, every one of the 26 transcription
units exact on its printed page (whitespace-compacted for the indented verse
lines), and every short anchor exact on its stated page.

Optional primary-text checks (public-domain / general educational texts; no
puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Web pages cited in the CJ-225
verification (Wiktionary yen) are not machine-checked here. No code searches
are performed by this script.
"""
import argparse
import hashlib
import importlib.util
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOURCE = os.path.join(ROOT, "Cains_Jawbone_full_text.md")
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
CJ191_AUDIT = os.path.join(ROOT, "solving", "scripts", "CJ-191__zebulun__audit-pages-49-50.py")

# (clone-url, directory name, file, encoding, label, [whitespace-normalised needles])
PRIMARY = [
    ("https://github.com/GITenberg/The-Importance-of-Being-Earnest--A-Trivial-Comedy-for-Serious-People_844.git",
     "The-Importance-of-Being-Earnest--A-Trivial-Comedy-for-Serious-People_844", "844.txt", "utf-8", "Wilde, Earnest (PG #844)", [
        "To be born, or at any rate bred, in a hand-bag, whether it had handles or not, seems to me to display a contempt for the ordinary decencies of family life that reminds one of the worst excesses of the French Revolution.",
    ]),
    ("https://github.com/GITenberg/Alice-s-Adventures-in-Wonderland_11.git",
     "Alice-s-Adventures-in-Wonderland_11", "11-0.txt", "utf-8", "Carroll, Alice (PG #11)", [
        "Begin at the beginning,",
        "and go on till you come to the end: then stop.",
    ]),
    ("https://github.com/GITenberg/The-Flying-Inn_59239.git",
     "The-Flying-Inn_59239", "59239-0.txt", "utf-8", "Chesterton, Flying Inn (PG #59239)", [
        "GILBERT K. CHESTERTON",
    ]),
    ("https://github.com/GITenberg/The-Lusiad--Or-The-Discovery-of-India-an-Epic-Poem_32528.git",
     "The-Lusiad--Or-The-Discovery-of-India-an-Epic-Poem_32528", "32528-0.txt", "utf-8", "Camões, Lusiad (PG #32528)", [
        "TRANSLATED FROM THE PORTUGUESE OF LUIS DE CAMO",
        "bard of Portugal",
    ]),
    ("https://github.com/GITenberg/Webster-s-Unabridged-Dictionary_29765.git",
     "Webster-s-Unabridged-Dictionary_29765", "29765-8.txt", "latin-1", "Webster 1913", [
        "A sylvan deity or demigod, represented as part man and part goat",
        "The unit of value and account in Japan.",
    ]),
    ("https://github.com/Cobrabb/ENC6428_Group1.git",
     "ENC6428_Group1", "Europe.txt", "utf-8", "Blake, Europe (Cobrabb mirror)", [
        "Bring Palamabron horned priest skipping upon the mountains",
        "And silent Elynittria the silver bowed queen",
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
    spec = importlib.util.spec_from_file_location("cj191_audit", CJ191_AUDIT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    pages = load_pages(raw.decode("utf-8"))
    compact_pages = {p: norm(b) for p, b in pages.items()}
    for uid, page, layer, text, _disp in mod.UNITS:
        if text not in pages[page] and norm(text) not in compact_pages[page]:
            print("FAIL unit not on page", uid, page, text[:80])
            ok = False
    print("units checked:", len(mod.UNITS))
    for page, quote, _files in mod.ANCHORS:
        if quote not in pages[page]:
            print("FAIL anchor not on page", page, quote)
            ok = False
    print("anchors checked:", len(mod.ANCHORS))
    return ok


def check_primary(base):
    ok = True
    cache = {}
    for url, repo, fname, enc, label, needles in PRIMARY:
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
    for url, repo, _f, _e, _l, _n in PRIMARY:
        dest = os.path.join(base, repo)
        if not os.path.exists(dest):
            subprocess.run(["git", "clone", "-q", "--depth", "1", url, dest], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--sources")
    args = ap.parse_args()
    ok = check_local()
    if args.fetch or args.sources:
        base = args.sources or tempfile.mkdtemp(prefix="cj225-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
