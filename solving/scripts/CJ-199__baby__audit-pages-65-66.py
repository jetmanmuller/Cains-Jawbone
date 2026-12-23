#!/usr/bin/env python3
"""CJ-199 (baby): quote/page, sentence-coverage and primary-source checks, Pages 65-66.

Offline (default):
  * source SHA-256 matches the pinned transcription;
  * every manifest quote is an exact substring of its stated printed page;
  * every sentence on Pages 65 and 66 is touched by at least one manifest entry;
  * every curly-quoted Page 65/66 span in the findings' Evidence tables is literal;
  * the two Page 66 triads share the ordered initials G, W, R.

Optional primary-text checks (public-domain Project Gutenberg books mirrored by
the GITenberg organisation on GitHub; no puzzle material):
  --fetch          shallow-clone the listed repositories into a temporary directory
  --sources DIR    use repositories already cloned under DIR

Exit status 0 = every check that ran passed. Wikipedia pages cited in the
findings are not machine-checked here.
"""
import argparse
import glob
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
FINDINGS = os.path.join(ROOT, "solving", "findings")
MANIFEST = os.path.join(FINDINGS, "CJ-199__baby__pages-65-66-manifest.json")
PAGES = (65, 66)

# (repository, file, encoding, label, [whitespace-normalised strings that must occur])
PRIMARY = [
    ("The-Home-Book-of-Verse---Volume-4_2622", "2622.txt", "latin-1",
     "Thornbury, The Court Historian", [
         "THE COURT HISTORIAN Lower Empire. Circa A. D. 700",
         "The Monk Arnulphus uncorked his ink",
         "His palette gleamed with a burnished green, Bright as a dragon-fly's skin: "
         "His gold-leaf shone like the robe of a queen,",
     ]),
    ("The-Importance-of-Being-Earnest--A-Trivial-Comedy-for-Serious-People_844",
     "844.txt", "utf-8", "Wilde, Earnest Act I", [
         "All women become like their mothers. That is their tragedy. No man does. "
         "That's his. Jack. Is that clever?",
     ]),
    ("The-Chronicles-of-Newgate-v-22_46746", "46746.txt", "latin-1",
     "Griffiths, Chronicles of Newgate ii", [
         'James Townshend Saward, commonly called "Jem the Penman,"',
     ]),
    ("The-Bible-King-James-version-Book-8-Ruth_8008", "8008.txt", "latin-1",
     "Ruth 2 (AV)", [
         "let me glean and gather after the reapers among the sheaves",
         "And her mother in law said unto her, Where hast thou gleaned to day?",
     ]),
    ("The-Poetical-Works-of-Thomas-Hood_15652", "15652.txt", "latin-1", "Hood, Ruth", [
        "Where I reap thou shouldst but glean, Lay thy sheaf adown and come, "
        "Share my harvest and my home.",
    ]),
    ("The-Collected-Poems-of-Rupert-Brooke_262", "262.txt", "utf-8",
     "Brooke, It's Not Going to Happen Again", [
         "I have risen to the uttermost Heaven of Joy, I have sunk to the sheer Hell of Pain--",
     ]),
    ("The-Early-Poems-of-Alfred-Lord-Tennyson_8601", "8601.txt", "latin-1",
     "Tennyson, Locksley Hall (and editor's Dante note)", [
         "this is truth the poet sings, That a sorrow's crown of sorrow [7] is "
         "remembering happier things.",
         "[Footnote 7: The reference is to Dante, 'Inferno', v. 121-3:--",
     ]),
    ("Divine-Comedy-Longfellow-s-Translation-Hell_1001", "1001.txt", "utf-8",
     "Dante, Inferno v (Longfellow)", [
         'There is no greater sorrow Than to be mindful of the happy time',
     ]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-1-of-4--A-D-_37683",
     "37683-8.txt", "latin-1", "Chambers, AFFRONT", [
         "to meet face to face: to insult openly:",
     ]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-2-of-4--E-M-_38538",
     "38538-8.txt", "latin-1", "Chambers, FIVES / IRRITATE / MACABERESQUE", [
         "a game of handball played in a roomy court against a wall, chiefly at the "
         "great public schools of England.",
         "that which causes irritation.",
         "pertaining to, or like, the Dance of Death. [Fr. _La Danse Macabre_",
     ]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-3-of-4--N-R-_38699",
     "38699-8.txt", "latin-1", "Chambers, NEAPOLITAN ICE / QUIP", [
         "NEAPOLITAN ICE, a combination of two different ices.",
         "a sharp, sarcastic turn, a gibe: a quick retort.",
     ]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-4-of-4--S-Z-and-supplements-_38700",
     "38700-8.txt", "latin-1", "Chambers, VIRIDESCENT / STIMULANT", [
         "_adj._ slightly green: greenish.--_n._ VIRIDES'CENCE.",
         "anything that stimulates or excites",
     ]),
    ("Ice-Creams-Water-Ices-Frozen-Puddings-Together-with-Refreshments-for-all-Social-Affairs_8501",
     "8501.txt", "latin-1", "Rorer, Ice Creams", [
         "NEAPOLITAN BLOCKS These are made by putting layers of various kinds and colors "
         "of ice creams into a brick mold.",
         "PISTACHIO ICE CREAM",
         "10 drops of green coloring",
     ]),
    ("The-Renaissance--Studies-in-Art-and-Poetry_2398", "2398.txt", "latin-1",
     "Pater, The Renaissance (La Gioconda)", [
         "the unfathomable smile",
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
    good = digest == SOURCE_SHA256
    print("source sha256:", digest, "OK" if good else "MISMATCH")
    ok &= good
    pages = load_pages(raw.decode("utf-8"))

    entries = json.load(open(MANIFEST, encoding="utf-8"))["entries"]
    ids = [e["id"] for e in entries]
    if len(ids) != len(set(ids)):
        print("FAIL duplicate manifest ids")
        ok = False
    spans = {p: [] for p in PAGES}
    for e in entries:
        hit = pages[e["page"]].find(e["quote"])
        if hit < 0:
            print("FAIL quote not on page", e["id"], e["page"], e["quote"])
            ok = False
            continue
        spans[e["page"]].append((hit, hit + len(e["quote"])))
    print("manifest quote/page anchors checked:", len(entries))

    for page in PAGES:
        body, pos, uncovered = pages[page], 0, []
        sentences = [s for s in re.split(r"(?<=[.?!])\s+", body) if s]
        for s in sentences:
            a = body.index(s, pos)
            pos = b = a + len(s)
            if not any(x < b and y > a for x, y in spans[page]):
                uncovered.append(s)
        print("page %d: %d sentences, %d uncovered" % (page, len(sentences), len(uncovered)))
        for s in uncovered:
            print("  UNCOVERED:", s)
        ok &= not uncovered

    # Evidence-table rows of the form "| Page N | “quote” | ... |" or "| P65-01 | “quote” | ..."
    row = re.compile(r"^\| (?:Page (\d+)|P(\d+)-\d+) \| “(.*?)” \|", re.M)
    n = 0
    for path in sorted(glob.glob(os.path.join(FINDINGS, "CJ-199__baby__*.md"))):
        for m in row.finditer(open(path, encoding="utf-8").read()):
            page, quote = int(m.group(1) or m.group(2)), m.group(3)
            n += 1
            if quote not in pages[page]:
                print("FAIL finding quote not on page", os.path.basename(path), page, quote)
                ok = False
    print("finding-table quotes checked:", n)
    ok &= n > 0

    triad = re.search(r"(Green) and (white) and (rose), (grit), (wisdom) and (reliability)", pages[66])
    colours = [w[0].upper() for w in triad.groups()[:3]] if triad else []
    virtues = [w[0].upper() for w in triad.groups()[3:]] if triad else []
    good = colours == virtues == ["G", "W", "R"]
    print("Page 66 triad initials:", colours, virtues, "OK" if good else "FAIL")
    return ok and good


def check_primary(base):
    ok, cache = True, {}
    for repo, fname, enc, label, needles in PRIMARY:
        path = os.path.join(base, repo, fname)
        if path not in cache:
            if not os.path.exists(path):
                print("FAIL missing primary text:", path)
                ok = False
                continue
            cache[path] = norm(open(path, encoding=enc, errors="replace").read())
        missing = [x for x in needles if norm(x) not in cache[path]]
        print("%-4s %s (%s)" % ("OK" if not missing else "FAIL", label, repo))
        for x in missing:
            print("     missing:", x)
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
        base = args.sources or tempfile.mkdtemp(prefix="cj199-src-")
        if args.fetch:
            fetch(base)
        ok &= check_primary(base)
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
