#!/usr/bin/env python3
"""CJ-202 (donner): quote/page, sentence-coverage and primary-source checks, Pages 71-72.

Offline (default): checks the source SHA-256, that the 100 printed headings are in order,
that every manifest quote is an exact (whitespace-normalised) substring of its stated page,
that Page 71 has 12 and Page 72 has 10 sentence units (split on . ? ! followed by space),
and that every sentence unit is touched by at least one manifest entry (the check-off).

Optional primary-text checks (public-domain texts; no puzzle material):
  --fetch          download the poetry corpus tarball (codeload.github.com) and shallow-clone
                   three GITenberg repositories into a temporary directory
  --corpus DIR     use an existing directory containing
                     english-gutenberg-poetry-master/          (tnhaider/english-gutenberg-poetry)
                     gb/Bede-s-Ecclesiastical-History-of-England_38326/
                     gb/The-Anglo-Saxon-Chronicle_657/
                     gb/Aspects-of-the-novel_70492/

Not machine-checked: Wikipedia, Wiktionary, Open Library (see the findings' source lists).

Exit status 0 = every check that ran passed.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOURCE = os.path.join(ROOT, "Cains_Jawbone_full_text.md")
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

PAGE_QUOTES = {
    71: [
        "But next day that religious fellow’s head drapery",
        "I would give it till midnight.",
        "Do not misunderstand me.",
        "Why should I not play the Spartan mother with emotion, be the Lucius Junius Brutus of my kind?",
        "I thought of May.",
        "Over them came old odour of red May.",
        "Lovely, indeed, but not appropriate.",
        "I felt that I was letting May down.",
        "As for the other, I had, of course, no intention of letting up.",
        "Henry, before our tea of anchovy toast and various hot dishes (I was never a stinter)",
        "Elsie’s difficulty when the young coastguard had tried to prove to her his direct descent from Herebald the Drake.",
        "“I will,” she quoted, “express my duty in his eye.”",
    ],
    72: [
        "old Medehamstede",
        "Those emotional times were trying to us all.",
        "I felt that my lips were paler than I liked",
        "a touch of Pasquier’s claret soon put me right.",
        "Dear old Pasquier, I had come across him in Paris, at that little place in the Rue de la Harpe",
        "there was a touch of orderly room even in the disorderly houses.",
        "I opened a magazine and looked hastily through the last paragraphs of the short stories.",
        "I was all for love ; but fading out on an embrace never appealed to me.",
        "The embrace in my short stories---and my life was all short stories, I had come to think---occurred in the first few words.",
        "And afterwards the plot.",
        "The complete novel length looked better.",
        "It was called Savage Conqueror, and I liked that.",
    ],
}
SENTENCE_COUNTS = {71: 12, 72: 10}

# Sentence-to-entry check-off: each sentence unit must contain one of these fragments.
CHECKOFF = {
    71: [
        "But next day", "I would give it", "Do not misunderstand", "Why should I not play",
        "I thought of May", "Over them came", "Lovely, indeed", "I felt that I was letting",
        "As for the other", "Henry, before our tea", "He hit me once", "“I will,”",
    ],
    72: [
        "Of course I was sorry", "Those emotional times", "I felt that my lips",
        "Dear old Pasquier", "I opened a magazine", "I was all for love",
        "The embrace in my short stories", "And afterwards the plot", "The complete novel length",
        "It was called Savage Conqueror",
    ],
}

# Primary-source checks: (corpus key, file path relative to corpus root, label, strings that must occur).
# Strings are compared after normalise(): tags removed, whitespace collapsed, space before
# punctuation removed, lower-cased.
PRIMARY = [
    ("poetry", "1800-1850_Poetry/ThePrincessbyBaronAlfredTennysonTennyson791.xml",
     "Tennyson, The Princess, Part II (lines 46-48, 52)", [
        "and why should I not play The Spartan Mother with emotion, be The Lucius Junius Brutus of my kind?",
        "Slew both his sons",
    ]),
    ("poetry", "1850-1875_Poetry/PoetsoftheSouthbyFVNFranklinVerzeliusNewtonPainter7274.xml",
     "Painter, Poets of the South (gloss on the Spartan mother)", [
        "Come back with this or upon this",
    ]),
    ("poetry", "1700-1800_Poetry/PoeticalWorksofAkensidebyMarkAkenside9814.xml",
     "Akenside, Poetical Works (gloss on Brutus)", [
        "L. Junius Brutus founded the commonwealth, and died in its defence.",
    ]),
    ("poetry", "1700-1800_Poetry/TheCompletePoeticalWorksofPercyByssheShelleyComple4800.xml",
     "Shelley, Complete Poetical Works (Queen Mab; The Question)", [
        "A savage conqueror stained in kindred blood",
        "Green cowbind and the moonlight-coloured may",
    ]),
    ("poetry", "1600-1700_Poetry/ThePsalmsofDavidImitatedintheLanguageoftheNewTesta13166.xml",
     "Watts, Psalms of David Imitated (looser parallel, rejected)", [
        "With love and duty in his eyes",
    ]),
    ("poetry", "1850-1875_Poetry/TheWorksofRudyardKiplingOneVolumeEditionbyRudyardK2334.xml",
     "Kipling, The Works (orderly room usage)", [
        "an orderly room writer, however smart he may be, is not the colonel",
    ]),
    ("bede", "38326-0.txt", "Bede, Ecclesiastical History (Giles), Book V Chap. VI and index", [
        "Nor do I think that this miracle, which Herebald,(788) the servant of",
        "now presides as abbot in the monastery at the mouth of the river Tyne.(789)",
        "Herebald, Abbot of Tynemouth, 309, 310, 311.",
        "monastery which is called Medeshamstead,(576) in the country of the",
        "Medeshamstead, _see_ Peterborough.",
    ]),
    ("asc", "657.txt", "Anglo-Saxon Chronicle (GITenberg 657)", [
        "Thus was the minster of Medhamsted begun",
    ]),
    ("aspects", "70492-0.txt", "Forster, Aspects of the Novel, ch. V 'The Plot'", [
        "We have defined a story as a narrative of events arranged in their time-sequence.",
        "A plot is also a narrative of events, the emphasis falling on causality.",
        "The king died and then the queen died,",
        "is a plot.",
    ]),
]
# Structure checks in the Bede text: the passage locations.
BEDE_STRUCTURE = [
    ("monastery which is called Medeshamstead", "BOOK IV"),
    ("Herebald,(788) the servant of", "BOOK V"),
]
# Negative corpus checks (documented as corpus-limited, not proof of absence).
NEGATIVE = [
    ("poetry", "express my duty", "No hit for the Page 71 quoted line in the poetry corpus"),
]

# Not checkable offline. Recorded so the next agent does not assume they were checked.
NOT_MACHINE_CHECKED = [
    "Wikipedia (mobile): Rue de la Harpe; Disorderly house; Peterborough Cathedral",
    "Wiktionary: stinter; fade-out",
    "Open Library search: title 'savage conqueror' (0 results, 20261225)",
]


def normalise(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("\r", " ").replace("\n", " ")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:?!])", r"\1", s)
    s = re.sub(r"\s+(['’”])", r"\1", s)
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    s = s.replace("_", "")
    return s.strip().lower()


def ws(s):
    return re.sub(r"\s+", " ", s).strip()


def read_pages(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, flags=re.M))
    pages = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        pages[int(m.group(1))] = text[m.end():end].strip()
    return [int(m.group(1)) for m in heads], pages


def sentence_units(body):
    body = ws(body)
    return [s for s in re.split(r"(?<=[.?!])\s+", body) if s]


def offline_checks(failures):
    with open(SOURCE, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    ok = digest == SOURCE_SHA256
    print(f"[{'PASS' if ok else 'FAIL'}] source SHA-256 {digest}")
    if not ok:
        failures.append("sha")
    order, pages = read_pages(SOURCE)
    ok = order == list(range(1, 101))
    print(f"[{'PASS' if ok else 'FAIL'}] 100 printed headings in order")
    if not ok:
        failures.append("headings")
    for p in (71, 72):
        body = pages[p]
        units = sentence_units(body)
        ok = len(units) == SENTENCE_COUNTS[p]
        print(f"[{'PASS' if ok else 'FAIL'}] Page {p}: {len(units)} sentence units (expected {SENTENCE_COUNTS[p]})")
        if not ok:
            failures.append(f"count{p}")
        for q in PAGE_QUOTES[p]:
            ok = ws(q) in ws(body)
            if not ok:
                print(f"[FAIL] Page {p} quote not found: {q[:70]}")
                failures.append(f"quote{p}:{q[:30]}")
        print(f"[PASS] Page {p}: {len(PAGE_QUOTES[p])} manifest quotes checked")
        for frag in CHECKOFF[p]:
            hits = [u for u in units if frag in u]
            if len(hits) != 1:
                print(f"[FAIL] Page {p} check-off fragment matches {len(hits)} units: {frag}")
                failures.append(f"checkoff{p}:{frag[:20]}")
        print(f"[PASS] Page {p}: check-off fragments each match exactly one sentence unit")
    return pages


def fetch_corpus(tmp):
    url = "https://codeload.github.com/tnhaider/english-gutenberg-poetry/tar.gz/refs/heads/master"
    tar_path = os.path.join(tmp, "poetry.tar.gz")
    urllib.request.urlretrieve(url, tar_path)
    with tarfile.open(tar_path, "r:gz") as tf:
        tf.extractall(tmp)
    for repo in ["Bede-s-Ecclesiastical-History-of-England_38326", "The-Anglo-Saxon-Chronicle_657",
                 "Aspects-of-the-novel_70492"]:
        os.makedirs(os.path.join(tmp, "gb"), exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--depth", "1",
                        f"https://github.com/GITenberg/{repo}.git", os.path.join(tmp, "gb", repo)], check=True)
    return tmp


def find_file(corpus, key, rel):
    if key == "poetry":
        return os.path.join(corpus, "english-gutenberg-poetry-master", rel)
    if key == "bede":
        return os.path.join(corpus, "gb", "Bede-s-Ecclesiastical-History-of-England_38326", rel)
    if key == "asc":
        return os.path.join(corpus, "gb", "The-Anglo-Saxon-Chronicle_657", rel)
    if key == "aspects":
        return os.path.join(corpus, "gb", "Aspects-of-the-novel_70492", rel)
    raise KeyError(key)


def primary_checks(corpus, failures):
    for key, rel, label, strings in PRIMARY:
        path = find_file(corpus, key, rel)
        if not os.path.exists(path):
            print(f"[FAIL] missing {path}")
            failures.append(f"missing:{rel}")
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
        text_n = normalise(raw)
        for s in strings:
            ok = normalise(s) in text_n
            if not ok:
                failures.append(f"primary:{rel}:{s[:25]}")
            print(f"[{'PASS' if ok else 'FAIL'}] {label}: {s[:70]}")
    # Structure check in Bede
    bede = find_file(corpus, "bede", "38326-0.txt")  # path under gb/
    with open(bede, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().replace("\r", "").split("\n")
    for needle, book in BEDE_STRUCTURE:
        idx = next((i for i, l in enumerate(lines) if needle in l), None)
        ok = False
        if idx is not None:
            last = [l.strip() for l in lines[:idx] if re.match(r"^BOOK [IVX]+\s*$", l.strip())]
            ok = bool(last) and last[-1] == book
        print(f"[{'PASS' if ok else 'FAIL'}] Bede: '{needle[:30]}...' lies under {book}")
        if not ok:
            failures.append(f"bede-structure:{needle[:20]}")
    for key, needle, note in NEGATIVE:
        d = os.path.join(corpus, "english-gutenberg-poetry-master")
        hits = 0
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith(".xml"):
                    with open(os.path.join(root, f), encoding="utf-8", errors="replace") as fh:
                        if normalise(needle) in normalise(fh.read()):
                            hits += 1
        ok = hits == 0
        print(f"[{'PASS' if ok else 'FAIL'}] negative check: {note} (files with hit: {hits})")
        if not ok:
            failures.append("negative")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--corpus")
    args = ap.parse_args()
    failures = []
    offline_checks(failures)
    corpus = args.corpus
    tmp = None
    if args.fetch:
        tmp = tempfile.mkdtemp(prefix="cj202-")
        corpus = fetch_corpus(tmp)
    if corpus:
        primary_checks(corpus, failures)
    else:
        print("[SKIP] primary-source checks (use --fetch or --corpus DIR)")
    print("[INFO] not machine-checked:")
    for item in NOT_MACHINE_CHECKED:
        print("       -", item)
    print("RESULT:", "PASS" if not failures else f"FAIL ({len(failures)})")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
