#!/usr/bin/env python3
"""CJ-207: literal page/quote and sentence coverage audit for printed Pages 81–82.

Default/--check: source SHA, 100 unique headings, manifest anchors, 32 sentence
check-offs, inventory table and atomic primary quotes. --fetch: also checks the
cited public-domain primary/reference snippets via GitHub GITenberg mirrors and
the Perseus Latin text through api.github.com. --sources DIR reuses local clones.
No puzzle, solution, or external allusion-service content is accessed.
"""
import argparse
import base64
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINDINGS = ROOT / "solving" / "findings"
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = FINDINGS / "CJ-207__comet__pages-81-82-manifest.json"
MAIN = FINDINGS / "CJ-207__comet__pages-81-82-allusions.md"
ATOMIC = [
    "browning-gondola", "henry-v-green-fields", "nero-artifex", "doyle-speckled-band",
    "hamlet-carnal-acts", "masefield-cain-mistake", "genesis-cain-mark", "lapsang-tea",
    "ladder-superstition", "batter-matter", "mice-ice-wordplay",
]
SOURCES = [
    ("Dramatic-Romances_4253", "4253.txt", "utf-8", "Browning: In a Gondola", [
        "IN A GONDOLA", "were death so unlike sleep,", "Caught this way? Death's to fear from flame or steel,",
        "Or poison doubtless; but from water--feel!", "Go find the bottom!",
    ]),
    ("King-Henry-V_1119", "1119.txt", "utf-8", "Shakespeare: Henry V II.iii", [
        "ACT II. PROLOGUE.", "SCENE III.", "for his nose was as sharp as a pen, and 'a babbl'd of green fields.",
    ]),
    ("The-Adventures-of-Sherlock-Holmes_1661", "1661.txt", "utf-8", "Doyle: Speckled Band", [
        "VIII. THE ADVENTURE OF THE SPECKLED BAND", "the band! The speckled band!",
    ]),
    ("Hamlet-Prince-of-Denmark_1524", "1524.txt", "utf-8", "Shakespeare: Hamlet V.ii", [
        "ACT V.", "Scene II. A hall in the Castle.", "Of carnal, bloody and unnatural acts;",
    ]),
    ("Salt-Water-Ballads_52761", "52761-0.txt", "utf-8", "Masefield: One of the Bo’sun’s Yarns", [
        "ONE OF THE BO’SUN’S YARNS", "Wi’ one o’ the brand o’ Cain for mate ’n’ a human mistake for cook.",
    ]),
    ("The-Bible-King-James-version-Book-1-Genesis_8001", "8001.txt", "utf-8", "Genesis 4:15", [
        "01:004:015 And the LORD said unto him", "mark upon Cain, lest any finding him should kill him.",
    ]),
    ("The-Lives-of-the-Twelve-Caesars-Volume-06--Nero_6391", "6391.txt", "utf-8", "Suetonius: Nero 49 (English)", [
        "XLIX.", "What an artist is now about to perish!",
    ]),
    ("Tea-its-history-and-mystery_72306", "72306-0.txt", "utf-8", "Walsh: Tea (1892)", [
        "COPYRIGHTED, 1892,", "They are classed in trade as Lapsing, Tong-quam, Padrae, Pekoe, Oolong, and Canton Souchongs.",
        "Foochow-Souchong", "tarry flavor",
    ]),
    ("Current-SuperstitionsCollected-from-the-Oral-Tradition-of-English-Speaking-Folk_18992", "18992.txt", "utf-8", "Bergen: Current Superstitions (1896)", [
        "1896", "It is unlucky to pass under a ladder.", "Walking under a ladder is considered very unlucky.",
    ]),
    ("Little-Songs-of-Long-Ago-More-old-Nursery-Rhymes_55107", "55107-0.txt", "utf-8", "Nursery song: Oh! Dear", [
        "OH! DEAR, WHAT CAN THE MATTER BE?", "Oh! dear, what can the matter be?", "Johnny’s so long at the fair.",
    ]),
    ("The-Fairy-Land-of-Science_5726", "5726.txt", "utf-8", "Buckley: common ice phrase (not attribution)", [
        "great masses of ice", "the glacier's mouth",
    ]),
]
PERSEUS_URL = "https://api.github.com/repos/PerseusDL/canonical-latinLit/contents/data/phi1348/abo016/phi1348.abo016.perseus-lat2.xml"
PERSEUS_REL = Path("canonical-latinLit") / "phi1348.abo016.perseus-lat2.xml"


def normal(value):
    value = unicodedata.normalize("NFKC", value).replace("’", "'").replace("‘", "'")
    value = value.replace("—", "--").replace("–", "--")
    return " ".join(value.split())


def pages(text):
    return {int(n): body.strip() for n, body in re.findall(
        r"^## Page (\d+)\s*\n\s*(.*?)(?=^## Page |\Z)", text, re.M | re.S)}


def sentences(body):
    return [x.strip() for x in re.findall(r"[^.!?]+[.!?]+|[^.!?]+$", body) if x.strip()]


def check(label, condition, ok, failures):
    if condition:
        ok.append(label)
    else:
        failures.append(label)


def clone(repo, directory):
    if not directory.exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/GITenberg/{repo}.git", str(directory)], check=True)


def perseus(directory):
    cached = directory / PERSEUS_REL
    if cached.exists():
        return cached.read_text(encoding="utf-8")
    request = urllib.request.Request(PERSEUS_URL, headers={"Accept": "application/vnd.github+json", "User-Agent": "comet-CJ207-audit"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    return base64.b64decode(data["content"]).decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="run the default offline audit (also implied)")
    parser.add_argument("--fetch", action="store_true", help="also verify cited external primary/reference snippets")
    parser.add_argument("--sources", type=Path, help="existing directory of GITenberg clones; with --fetch it is reused")
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    by_page = pages(text)
    ok, failures = [], []
    check("source SHA-256", hashlib.sha256(raw).hexdigest() == data["source_sha256"], ok, failures)
    headings = re.findall(r"^## Page (\d+)\s*$", text, re.M)
    check("100 unique printed headings", len(headings) == len(set(headings)) == 100 and set(map(int, headings)) == set(range(1, 101)), ok, failures)
    split = {page: sentences(by_page[page]) for page in (81, 82)}
    for page in (81, 82):
        check(f"Page {page}: sentence count", len(split[page]) == data["page_sentences"][str(page)], ok, failures)
    entries = data["entries"]
    ids = [entry["id"] for entry in entries]
    check("unique manifest IDs", len(ids) == len(set(ids)), ok, failures)
    for entry in entries:
        page, index, quote = entry["page"], entry["sentence"], entry["quote"]
        check(f"{entry['id']} page membership", quote in by_page[page], ok, failures)
        check(f"{entry['id']} assigned sentence", 1 <= index <= len(split[page]) and quote in split[page][index - 1], ok, failures)
    for page in (81, 82):
        covered = {entry["sentence"] for entry in entries if entry["page"] == page}
        check(f"Page {page}: every sentence dispositioned", covered == set(range(1, len(split[page]) + 1)), ok, failures)
    inventory = MAIN.read_text(encoding="utf-8")
    displayed = re.findall(r"^\| (P\d{2}-\d{2}[A-Z]?) \| `([^`]+)` \|", inventory, re.M)
    lookup = {entry["id"]: entry["quote"] for entry in entries}
    check("inventory IDs exactly once", len(displayed) == len(entries) and len({i for i, _ in displayed}) == len(entries) and {i for i, _ in displayed} == set(ids), ok, failures)
    for ident, quote in displayed:
        check(f"inventory {ident} literal", lookup.get(ident) == quote, ok, failures)
    for slug in ATOMIC:
        path = FINDINGS / f"CJ-207__comet__{slug}.md"
        if not path.exists():
            failures.append(f"missing atomic: {path.name}")
            continue
        doc = path.read_text(encoding="utf-8")
        for heading in ("## Claim", "## Evidence", "## Reasoning", "## Alternatives considered", "## Confidence", "## Sources consulted", "## Verification", "## Open questions / leads"):
            check(f"{slug}: {heading}", heading in doc, ok, failures)
        anchors = re.findall(r"\*\*Anchor:\*\* (P\d{2}-\d{2}[A-Z]?)", doc)
        check(f"{slug}: at least one manifest anchor", bool(anchors), ok, failures)
        for ident in anchors:
            check(f"{slug}: manifest anchor {ident}", ident in lookup, ok, failures)
        quotes = re.findall(r"\*\*Page (\d+) quote:\*\* `([^`]+)`", doc)
        check(f"{slug}: primary quote displayed", bool(quotes), ok, failures)
        for page, quote in quotes:
            page = int(page)
            check(f"{slug}: Page {page} exact quote", quote in by_page[page] and quote in [e["quote"] for e in entries if e["page"] == page], ok, failures)
    if args.fetch:
        with tempfile.TemporaryDirectory(prefix="cj207-comet-") as tmp:
            directory = args.sources or Path(tmp)
            directory.mkdir(parents=True, exist_ok=True)
            for repo, filename, encoding, label, snippets in SOURCES:
                clone(repo, directory / repo)
                path = directory / repo / filename
                if not path.exists():
                    failures.append(f"{label}: missing {filename}")
                    continue
                body = normal(path.read_text(encoding=encoding))
                for snippet in snippets:
                    check(f"{label}: {snippet}", normal(snippet) in body, ok, failures)
            latin = perseus(directory)
            chapter = re.search(r'<div type="textpart" n="49" subtype="chapter">(.*?)<div type="textpart" subtype="section" n="2">', latin, re.S)
            section = re.search(r'<div type="textpart" subtype="section" n="1">(.*?)</div>', chapter.group(1), re.S) if chapter else None
            check("Suetonius Latin: chapter 49 section 1", bool(section), ok, failures)
            check("Suetonius Latin: qualis artifex pereo!", bool(section and "qualis artifex pereo!" in normal(section.group(1))), ok, failures)
    print(f"{len(ok)} checks passed; {len(failures)} failed; {len(entries)} manifest anchors; 32 sentences (18/14); {len(ATOMIC)} atomic findings.")
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
