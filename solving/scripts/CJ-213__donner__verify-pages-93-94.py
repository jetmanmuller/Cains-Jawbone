#!/usr/bin/env python3
"""CJ-213 (donner): quote/page, sentence-coverage and primary-source checks, Pages 93-94.

Offline (always):
  * source SHA-256 pinned;
  * 100 printed headings in order;
  * the 18 units U93-01..U94-12 (1 verse block + 5 prose on Page 93; 12 prose on Page 94)
    cover EVERY character of Pages 93 and 94 (alphanumeric concatenation equality);
  * every entry quote occurs (alphanumeric, case-insensitive) on its stated page;
  * every unit is touched by at least one entry (check-off).

Primary-text checks (need --corpus DIR or --fetch):
  * the public-domain poetry corpus (tnhaider/english-gutenberg-poetry, master tarball)
    must contain each source passage listed in CORPUS_CHECKS (alphanumeric match);
  * ABSENT_CHECKS: phrases that must NOT occur anywhere in the corpus (corpus-limited absence).

Not machine-checked (recorded in the findings and session log): Wiktionary 'darb';
Wikipedia biographies of Fred Perry and Bunny Austin; the Open Library title search
'wails of a tayside inn' (0 results, 20261225). Web sources are never run by this script.

Alphanumeric comparison: letters and digits only, lower-cased, so punctuation,
dashes, apostrophe variants and spacing differences do not matter. Word-level
differences (e.g. 'of' vs 'from') are reported explicitly as variants, not hidden.

Exit status 0 = every check that ran passed.
"""
import argparse
import hashlib
import os
import re
import sys
import tarfile
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOURCE = os.path.join(ROOT, "Cains_Jawbone_full_text.md")
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
CORPUS_URL = "https://codeload.github.com/tnhaider/english-gutenberg-poetry/tar.gz/refs/heads/master"

# Sentence/verse units, exactly as printed (curly apostrophes and dashes as in the source).
UNITS = {
    "U93-01": "And pipes for closets all over, and cutting the frames too light, But M’Cullough he died in the sixties, and---well, I’m dying to-night. . . .",
    "U93-02": "Had not the author of Wails of a Tayside Inn said of them that they were the living poems and that all the rest were dead?",
    "U93-03": "Had not the winger of Wimpole Street said that they were binding up their hearts away from breaking with a cerement of the grave?",
    "U93-04": "Anyway their hour had come and was now over ; just but emphatically over, and I could not be sorry.",
    "U93-05": "I knew, after arguing it out from one side of my aching head to another---those little Bunny and Perry, Pro and Con, had been at it hammer and tongs on the centre court between the two lobes of my brain---that if I had no tangible proof against the erstwhile cleanser of my old headgear, I had merely a thistledown of semi-conviction against the other.",
    "U93-06": "That his thought process, when I tapped its wire, had been calling her a Cambridge week, helped me, surely, not at all.",
    "U94-01": "Naturally I looked up.",
    "U94-02": "And I tell you I found it awe-inspiring enough to actually see my own name through the window, printed there in great letters for the gaze of all and sundry.",
    "U94-03": "With a blush I concentrated again on Henry, and asked myself if his recent activities did or did not constitute the darbs.",
    "U94-04": "With a final flirt at the fringe, the other tapped and scattered the saintly ashes.",
    "U94-05": "Agriculture was to take back her own, it seemed, and I rejoiced to have my last night of the bent broad back.",
    "U94-06": "I couldn’t think why I became suddenly aware of Yeats ; and then it came to me : we find heartedness among men that ride upon horses.",
    "U94-07": "It was here, of course, they commemorated Colonel Anthony every year.",
    "U94-08": "Good luck to him.",
    "U94-09": "Really I didn’t like the children.",
    "U94-10": "A little he and she bounced in, half settling on my side like sparrows, and devirginating a bag of gum prunes as they bounced.",
    "U94-11": "How could I concentrate?",
    "U94-12": "And Henry was waiting for me.",
}

# Entries: (entry id, unit id, page, quote as printed). Quote must occur on the page (alphanumeric).
ENTRIES = [
    ("P93-01", "U93-01", 93, "And pipes for closets all over, and cutting the frames too light"),
    ("P93-02", "U93-01", 93, "But M’Cullough he died in the sixties, and---well"),
    ("P93-03", "U93-01", 93, "I’m dying to-night"),
    ("P93-04", "U93-02", 93, "the living poems and that all the rest were dead"),
    ("P93-05", "U93-02", 93, "the author of Wails of a Tayside Inn"),
    ("P93-06", "U93-03", 93, "the winger of Wimpole Street"),
    ("P93-07", "U93-03", 93, "binding up their hearts away from breaking with a cerement of the grave"),
    ("P93-08", "U93-05", 93, "Bunny and Perry"),
    ("P93-09", "U93-05", 93, "hammer and tongs on the centre court"),
    ("P93-10", "U93-05", 93, "thistledown of semi-conviction"),
    ("P93-11", "U93-05", 93, "erstwhile cleanser of my old headgear"),
    ("P93-12", "U93-06", 93, "Cambridge week"),
    ("P93-13", "U93-04", 93, "Anyway their hour had come"),
    ("P94-01", "U94-01", 94, "Naturally I looked up"),
    ("P94-02", "U94-02", 94, "in great letters for the gaze of all and sundry"),
    ("P94-03", "U94-03", 94, "concentrated again on Henry"),
    ("P94-04", "U94-03", 94, "constitute the darbs"),
    ("P94-05", "U94-04", 94, "a final flirt at the fringe"),
    ("P94-06", "U94-04", 94, "scattered the saintly ashes"),
    ("P94-07", "U94-05", 94, "Agriculture was to take back her own"),
    ("P94-08", "U94-05", 94, "the bent broad back"),
    ("P94-09", "U94-06", 94, "aware of Yeats"),
    ("P94-10", "U94-06", 94, "we find heartedness among men that ride upon horses"),
    ("P94-11", "U94-07", 94, "commemorated Colonel Anthony every year"),
    ("P94-12", "U94-08", 94, "Good luck to him"),
    ("P94-13", "U94-09", 94, "Really I didn’t like the children"),
    ("P94-14", "U94-10", 94, "devirginating a bag of gum prunes"),
    ("P94-15", "U94-10", 94, "half settling on my side like sparrows"),
    ("P94-16", "U94-11", 94, "How could I concentrate"),
    ("P94-17", "U94-12", 94, "And Henry was waiting for me"),
]

# Corpus checks: (file relative to the corpus root, label, [(must-contain alnum text), ...])
CORPUS_CHECKS = [
    ("1850-1875_Poetry/Verses18891896byRudyardKipling323.xml",
     "Kipling, 'M'Andrew's Hymn' ll.51-52 (Verses 1889-1896)",
     ["And pipes for closets all over , and cutting the frames too light",
      "But M'Cullough he died in the Sixties , and — Well , I 'm dying to-night"]),
    ("1800-1850_Poetry/TheCompletePoemsofHenryWadsworthLongfellowbyHenryW1365.xml",
     "Longfellow, 'Children' stanza 9 (paraphrase source)",
     ["For ye are living poems ,", "And all the rest are dead"]),
    ("1800-1850_Poetry/ThePoeticalWorksofElizabethBarrettBrowningVolume2b33363.xml",
     "Barrett Browning, 'The Cry of the Children' ll.57-58 (variant: 'from' in corpus)",
     ["They are binding up their hearts away from breaking ,", "With a cerement from the grave ."]),
    ("1800-1850_Poetry/ThePoeticalWorksofElizabethBarrettBrowningVolume1b37452.xml",
     "Barrett Browning letter heading: 50 Wimpole Street (address link only)",
     ["LONDON : 50 WIMPOLE STREET"]),
    ("1850-1875_Poetry/ResponsibilitiesandotherpoemsbyWBWilliamButlerYeat36865.xml",
     "Yeats, 'At Galway Races' ll.15-16 (variant: 'hearteners' in corpus)",
     ["AT GALWAY RACES", "And we find hearteners among men", "That ride upon horses ."]),
    ("1500-1600_Poetry/TheWorksofChristopherMarloweVol3of3byChristopherMa21262.xml",
     "Hero and Leander, The Third Sestiad l.10 ('devirginate'; continuation, not Marlowe's own lines per docImprint)",
     ["Fair Hero , left devirginate ,"]),
    ("1800-1850_Poetry/PoemsandSongsbyBjrnstjerneBjrnson6619.xml",
     "Bjornson, 'Poems and Songs' generic simile 'like sparrows'",
     ["Like sparrows in spring , scatter-brained and careless ."]),
]

# Corpus-wide absence checks (corpus-limited; not proof of absence elsewhere).
ABSENT_CHECKS = [
    "wails of a tayside inn",
    "saintly ashes",
    "take back her own",
    "bent broad back",
    "colonel anthony",
    "gum prunes",
    "centre court",
    "singer of wimpole street",
]

# Expected alphanumeric variants, reported (not failures): page form vs corpus form.
VARIANTS = [
    ("Yeats 'heartedness' (page) vs 'hearteners' (corpus)", "we find heartedness among men that ride upon horses", "we find hearteners among men"),
    ("EBB 'cerement of the grave' (page) vs 'cerement from the grave' (corpus)", "with a cerement of the grave", "with a cerement from the grave"),
    ("Kipling 'sixties' (page) vs 'Sixties' (corpus): capitalisation only", "in the sixties", "in the Sixties"),
]


def alnum(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def normalise_xml(raw):
    s = re.sub(r"<[^>]+>", " ", raw)
    s = s.replace("’", "'").replace("‘", "'")
    return s


def read_pages(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, flags=re.M))
    pages = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        pages[int(m.group(1))] = text[m.end():end].strip()
    return [int(m.group(1)) for m in heads], pages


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
    for p in (93, 94):
        units = [u for u in UNITS if u.startswith(f"U{p}-")]
        joined = "".join(alnum(UNITS[u]) for u in sorted(units))
        body = alnum(pages[p])
        ok = joined == body
        print(f"[{'PASS' if ok else 'FAIL'}] Page {p}: {len(units)} units cover every alphanumeric character of the page")
        if not ok:
            failures.append(f"coverage{p}")
    print(f"[PASS] unit count: {len(UNITS)} units (1 verse + 5 prose on p93; 12 prose on p94)") if len(UNITS) == 18 else (print("[FAIL] unit count"), failures.append("units"))
    for eid, uid, p, q in ENTRIES:
        ok = alnum(q) in alnum(pages[p])
        if not ok:
            print(f"[FAIL] {eid} quote not on Page {p}: {q[:60]}")
            failures.append(f"quote:{eid}")
    print(f"[PASS] {len(ENTRIES)} entry quotes checked against their stated pages" if not any(f.startswith('quote') for f in failures) else "[FAIL] entry quotes")
    used = {uid for _, uid, _, _ in ENTRIES}
    missing = [u for u in UNITS if u not in used]
    ok = not missing
    print(f"[{'PASS' if ok else 'FAIL'}] check-off: every unit has at least one entry (missing: {missing})")
    if not ok:
        failures.append("checkoff")
    return pages


def fetch_corpus(tmp):
    tar_path = os.path.join(tmp, "poetry.tar.gz")
    urllib.request.urlretrieve(CORPUS_URL, tar_path)
    with tarfile.open(tar_path, "r:gz") as tf:
        tf.extractall(tmp)
    return tmp


def corpus_root(corpus):
    return os.path.join(corpus, "english-gutenberg-poetry-master")


def corpus_checks(corpus, failures):
    root = corpus_root(corpus)
    for rel, label, needles in CORPUS_CHECKS:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            print(f"[FAIL] missing corpus file {rel}")
            failures.append(f"missing:{rel}")
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = alnum(normalise_xml(fh.read()))
        for n in needles:
            ok = alnum(n) in text
            if not ok:
                failures.append(f"corpus:{label[:20]}:{n[:20]}")
            print(f"[{'PASS' if ok else 'FAIL'}] {label}: {n[:60]}")
    for label, page_form, corpus_form in VARIANTS:
        print(f"[INFO] variant: {label} | page='{page_form}' | corpus='{corpus_form}'")


def absence_checks(corpus, failures):
    root = corpus_root(corpus)
    hits = {n: 0 for n in ABSENT_CHECKS}
    targets = {n: alnum(n) for n in ABSENT_CHECKS}
    for dp, _, files in os.walk(root):
        for f in files:
            if not f.endswith(".xml"):
                continue
            with open(os.path.join(dp, f), encoding="utf-8", errors="replace") as fh:
                t = alnum(normalise_xml(fh.read()))
            for n, a in targets.items():
                if a in t:
                    hits[n] += 1
    for n in ABSENT_CHECKS:
        ok = hits[n] == 0
        if not ok:
            failures.append(f"absent:{n[:20]}")
        print(f"[{'PASS' if ok else 'FAIL'}] corpus-wide absence (corpus-limited): '{n}' in {hits[n]} files")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", help="directory containing english-gutenberg-poetry-master/")
    ap.add_argument("--fetch", action="store_true", help="download the poetry corpus tarball")
    args = ap.parse_args()
    failures = []
    offline_checks(failures)
    corpus = args.corpus
    if args.fetch:
        corpus = fetch_corpus(tempfile.mkdtemp(prefix="cj213-"))
    if corpus:
        corpus_checks(corpus, failures)
        absence_checks(corpus, failures)
    else:
        print("[SKIP] primary-corpus checks (use --corpus DIR or --fetch)")
    print("[INFO] not machine-checked: Wiktionary 'darb'; Wikipedia 'Fred Perry', 'Bunny Austin'; Open Library 'wails of a tayside inn' (0 results)")
    print("RESULT:", "PASS" if not failures else f"FAIL ({len(failures)})")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
