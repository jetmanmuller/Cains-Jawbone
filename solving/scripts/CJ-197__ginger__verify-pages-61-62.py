#!/usr/bin/env python3
"""Audit for CJ-197 (Pages 61-62 allusion inventory, agent ginger).

Checks the source hash, that every manifest quote is on its printed page, that every
sentence of Pages 61-62 is touched by an entry, and that "dime" occurs once in the book.
--fetch also clones the Project Gutenberg mirrors (GITenberg on GitHub) and checks the
primary-text wording. --sources DIR reuses existing clones. Web pages (EB 1911, VCH,
Britannica, Merriam-Webster, Survey of London) are not machine-checked.
Exit status 0 = every check that ran passed.
"""
import argparse, glob, hashlib, json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
SENTENCES = {61: 10, 62: 9}
PRIMARY = [
    ("-uvres-compl-tes---Volume-1--13-Po-mes-Saturniens-F-tes-Galantes-Bonne-chanson-Romances-sans-__15112", "15112-8.txt",
     ["ses rayons supr\u00eames Et le vent ber\u00e7ait les n\u00e9nuphars bl\u00eames; Les grands n\u00e9nuphars entre les roseaux, Tristement luisaient sur les calmes eaux."]),
    ("Highways-and-Byways-in-Surrey_28057", "28057-8.txt",
     ["sarcophagus below Rysbrach's statues of the first Lord King and his lady, is the main offence.", "The charm of Ockham church lies in its tower"]),
    ("The-King-James-Version-of-the-Bible_10", "10.txt", ["17:9 The heart is deceitful above all things, and desperately wicked: who can know it?"]),
    ("Boswell-s-Life-of-Johnson--13-Abridged-and-edited-with-an-introduction-by-Charles-Grosvenor-Os__1564", "1564.txt", ["Samuel Johnson was born at Lichfield, in Staffordshire"]),
    ("Chambers-s-Twentieth-Century-Dictionary--part-3-of-4--N-R-_38699", "38699-8.txt", ["the nominalist schoolman, William of _Occam_ or _Ockham_"]),
    ("The-Criminal_44500", "44500-0.txt", ["Broadmoor for all laggs as go off their chump;", "Dartmoor for bad grub but plenty of chat;"]),
    ("Through-the-Looking-Glass_12", "12.txt", ["You see it's like a portmanteau--there are two meanings packed up into one word."]),
    ("Othello-the-Moor-of-Venice_1531", "1531.txt", ["What should such a fool Do with so good a wife?"]),
    ("The-Letters-of-Charles-Dickens--13-Vol.-2-1857-1870_25853", "25853-8.txt", ["An asthmatic sheep!"]),
    ("Life-of-Johnson-Volume-5--13-Tour-to-the-Hebrides--1773--and-Journey-into-North-Wales--1774-_10451", "10451-8.txt", ["At Dunvegan I had tasted lotus"]),
]
fails = 0
def check(ok, label):
    global fails
    fails += not ok
    print("OK  " if ok else "FAIL", label)
def norm(s):
    return re.sub(r"\s+", " ", s)
def read(path):
    raw = open(path, "rb").read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fetch", action="store_true"); ap.add_argument("--sources")
    a = ap.parse_args()
    raw = open(os.path.join(ROOT, "Cains_Jawbone_full_text.md"), "rb").read()
    check(hashlib.sha256(raw).hexdigest() == SHA, "source sha256")
    text = raw.decode("utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    man = os.path.join(ROOT, "solving/findings/CJ-197__ginger__pages-61-62-manifest.json")
    entries = json.load(open(man, encoding="utf-8"))["entries"]
    for e in entries:
        check(pages[e["page"]].count(e["quote"]) == 1, "%s on Page %d, once" % (e["id"], e["page"]))
    for p, n in SENTENCES.items():
        body = pages[p]
        spans = [(body.find(e["quote"]), len(e["quote"])) for e in entries if e["page"] == p]
        sents = [(m.start(), m.end()) for m in re.finditer(r"\S.*?[.?!](?=\s|$)", body, re.S)]
        check(len(sents) == n, "Page %d has %d sentences" % (p, n))
        for s, t in sents:
            check(any(q >= 0 and q < t and q + l > s for q, l in spans), "Page %d covered: %s" % (p, body[s:s + 40]))
    check(len(re.findall(r"\bdime\b", text, re.I)) == 1, "'dime' occurs once in the book")
    if a.fetch or a.sources:
        base = a.sources or tempfile.mkdtemp(prefix="cj197-")
        for repo, name, needles in PRIMARY:
            d = os.path.join(base, repo)
            if a.fetch and not os.path.isdir(d):
                subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/GITenberg/" + repo, d], check=True)
            f = os.path.join(d, name)
            hay = norm(read(f)) if os.path.exists(f) else ""
            for s in needles:
                check(norm(s) in hay, "%s: %s" % (name, s[:50]))
    else:
        print("primary-text checks skipped (use --fetch or --sources DIR)")
    print("RESULT:", "PASS" if not fails else "FAIL (%d)" % fails)
    return 1 if fails else 0
if __name__ == "__main__":
    sys.exit(main())
