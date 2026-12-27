#!/usr/bin/env python3
"""CJ-223 (verifier: donner) re-check of the CJ-194 Pages 55-56 inventory by naphtali.

Checks, all against Cains_Jawbone_full_text.md (read-only) and the CJ-194 finding:
  1. Full-form quotes (longer than the CJ-194 anchors) occur verbatim on their stated printed page.
  2. Ellipsed quotes ("A … B") have both halves on the stated page, in order.
  3. Every CJ-194 anchor (26) still occurs on its page (the CJ-194 audit logic, re-implemented).
  4. Omission check: each verifier-identified phrase that occurs on Page 55 or 56 is listed
     as present or absent in the CJ-194 inventory text (absent = coverage gap for challenge).
  5. Optional --corpus DIR: whole-word occurrence counts in the permitted poetry corpus
     (tnhaider/english-gutenberg-poetry, XML), including the Pippa Passes passage window.
Exit 1 if any check 1-3 fails. Gaps (check 4) and corpus counts (check 5) are reported, not failures.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = (ROOT / 'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
FINDING = (ROOT / 'solving/findings/CJ-194__naphtali__pages-55-56-allusion-inventory.md').read_text(encoding='utf-8')
PIPPA_FINDING = (ROOT / 'solving/findings/CJ-194__naphtali__pippa-candidate.md').read_text(encoding='utf-8')


def pages(text):
    out = {}
    for m in re.finditer(r'^## Page (\d+)\s*$', text, re.M):
        start = m.end()
        nxt = re.search(r'^## Page \d+\s*$', text[start:], re.M)
        end = start + nxt.start() if nxt else len(text)
        out[int(m.group(1))] = text[start:end]
    return out


SRC = pages(TEXT)
P = {55: SRC[55], 56: SRC[56]}

# 1. Full-form quotes, verbatim on the stated page (verifier re-read, Pages 55-56 only).
FULL = {
    55: [
        "I had groped for my first cigarette of the day, eyes hardly open, a few miles on.",
        "So easily were things forgotten!",
        "I found it difficult to realise that to-day had once been an English holiday, like that other fifth, and for much the same reason.",
        "James had got off, the Earl and his brother Alexander had emphatically not.",
        "The two smells, of the medlar and the vine, had been the two notes of a chord, venetian red and peridot,",
        "loud and tenuous?",
        "a monotone save for this variation",
        "once it had been hard, gentle, hard, hard, gentle, gentle, gentle hard.",
        "It had been a pretty smell.",
    ],
    56: [
        "It was just when the girl from the Asolo silk mills contended that morning was.",
        "I spent those six hours in an agony of recapitulation.",
        "Even as a tiny toddler, at old Mrs. Larkin’s school, when I was technically a mixed infant, I had shown signs of possessing these uncanny powers.",
        "In fact Mrs. Larkin might have called me Clare, so both voyant and audient was I.",
        "For a long time I sat and mused, looking into vacancy across the table.",
        "Gradually a realisation came to me that I would revisualise more connectedly on an assuaged stomach.",
        "I hoped for breakfast soon, nor was I to be disappointed.",
        "There was that silly girl of mine bursting into pang in the sausage, just like Pippa, as she always did.",
        "Heaven knew I would have been in bed, had not my head been surcharged with too perilous a stuff for sleep.",
    ],
}

# Ellipsed quote in P56-11: "There was something … about the fashion, beastly"
ELLIPSIS = (56, "There was something", "about the fashion, beastly")

# 3. CJ-194 anchors (as recorded in the CJ-194 audit script).
ANCHORS = {
    55: ["Old Mill at Bramley", "medlar tree", "octagonal brick dovecot", "sweet water grape vine", "the day before", "to-day", "that other fifth", "James had got off", "the Earl and his brother Alexander", "venetian red and peridot", "the two notes of a chord", "hard, gentle, hard, hard, gentle, gentle, gentle hard", "a pretty smell"],
    56: ["girl from the Asolo silk mills", "youth treated the young day", "Heaven knew", "six hours in an agony of recapitulation", "old Mrs. Larkin’s school", "technically a mixed infant", "called me Clare", "both voyant and audient", "revisualise more connectedly on an assuaged stomach", "bursting into pang in the sausage", "just like Pippa", "There was something", "the fashion, beastly"],
}

# 4. Verifier-identified phrases on Pages 55-56 (candidate omissions from the inventory).
OMISSION_CHECK = [
    (55, "loud and tenuous"),
    (55, "a monotone save for this variation"),
    (55, "English holiday"),
    (55, "So easily were things forgotten"),
    (55, "eyes hardly open"),
    (55, "groped for my first cigarette"),
    (56, "too perilous a stuff for sleep"),
    (56, "I had shown signs of possessing these uncanny powers"),
    (56, "uncanny powers"),
    (56, "looking into vacancy across the table"),
    (56, "Gradually a realisation came to me"),
    (56, "I hoped for breakfast soon, nor was I to be disappointed"),
]

CORPUS_TERMS = ["silk-mills", "silk mills", "Asolo", "Pippa", "sausage", "pang", "young day", "perilous stuff", "Heaven knew", "voyant", "audient", "medlar", "dovecot", "peridot", "Larkin", "Clare"]
PIPPA_WINDOW_START = "NEW YEAR 'S DAY AT ASOLO"
PIPPA_WINDOW_END = "This was No . II"


def corpus_report(corpus_dir):
    files = sorted(Path(corpus_dir).rglob('*.xml'))
    print(f'Corpus XML files: {len(files)}')
    texts = {f: f.read_text(encoding='utf-8', errors='ignore') for f in files}
    for term in CORPUS_TERMS:
        pat = re.compile(r'(?<![A-Za-z])' + re.escape(term) + r'(?![A-Za-z])', re.I)
        hits = [f.name for f, t in texts.items() if pat.search(t)]
        print(f'  corpus files containing {term!r}: {len(hits)}')
    # Pippa Passes passage window in the complete Browning text (window only; not the whole book).
    for f, t in texts.items():
        if 'TheCompletePoeticandDramaticWorksofRobertBrowning' in f.name:
            s = t.find(PIPPA_WINDOW_START)
            e = t.find(PIPPA_WINDOW_END, s)
            if s >= 0 and e > s:
                win = t[s:e].lower()
                print(f'  Pippa Passes window in {f.name}: {len(win)} chars')
                for term in ["silk-mills", "asolo", "pippa", "sausage", "pang", "holiday", "day", "fashion", "clare", "silly"]:
                    pat = re.compile(r'(?<![a-z])' + re.escape(term) + r'(?![a-z])')
                    print(f'    window whole-word count {term!r}: {len(pat.findall(win))}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--corpus', help='directory of the tnhaider/english-gutenberg-poetry extract')
    args = ap.parse_args()

    errors = []
    for page, quotes in FULL.items():
        for q in quotes:
            if P[page].count(q) != 1:
                errors.append(f'check1 Page {page}: full-form quote not verbatim once: {q[:70]!r}')
    page, a, b = ELLIPSIS
    ia = P[page].find(a)
    ib = P[page].find(b)
    if ia < 0 or ib < 0 or ib < ia:
        errors.append(f'check2 Page {page}: ellipsis halves missing or out of order')
    for pg, quotes in ANCHORS.items():
        for q in quotes:
            if q not in P[pg]:
                errors.append(f'check3 Page {pg}: anchor missing from source: {q!r}')
            if q not in FINDING:
                errors.append(f'check3 Page {pg}: anchor missing from finding: {q!r}')
    print(f'check1 full-form quotes: {sum(len(v) for v in FULL.values())}; check2 ellipsis halves in order: {ia >= 0 and ib >= ia}; check3 anchors: {sum(len(v) for v in ANCHORS.values())}')

    print('check4 omission check (phrase on page -> present in CJ-194 inventory?):')
    for pg, ph in OMISSION_CHECK:
        on_page = ph in P[pg]
        in_finding = ph in FINDING or ph in PIPPA_FINDING
        status = 'GAP' if on_page and not in_finding else ('present' if in_finding else ('absent-from-page' if not on_page else '?'))
        print(f'  P{pg} {ph!r}: on_page={on_page} in_finding={in_finding} -> {status}')

    if args.corpus:
        corpus_report(args.corpus)

    if errors:
        print('\n'.join(errors))
        raise SystemExit(1)
    print('PASS: checks 1-3 (verbatim full-form quotes, ellipsis order, 26 anchors on page and in finding).')


if __name__ == '__main__':
    main()
