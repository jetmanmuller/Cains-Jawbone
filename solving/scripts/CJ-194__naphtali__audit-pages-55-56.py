#!/usr/bin/env python3
"""Audit literal quote/page anchors in CJ-194 inventory against source pages."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[2]
TEXT = (ROOT / 'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
FINDING = (ROOT / 'solving/findings/CJ-194__naphtali__pages-55-56-allusion-inventory.md').read_text(encoding='utf-8')

def pages(text):
    out = {}
    for m in re.finditer(r'^## Page (\d+)\s*$', text, re.M):
        start = m.end()
        nxt = re.search(r'^## Page \d+\s*$', text[start:], re.M)
        end = start + nxt.start() if nxt else len(text)
        out[int(m.group(1))] = text[start:end]
    return out

source_pages = pages(TEXT)
finding_pages = {55: source_pages[55], 56: source_pages[56]}
anchors = {
 55: ["Old Mill at Bramley", "medlar tree", "octagonal brick dovecot", "sweet water grape vine", "the day before", "to-day", "that other fifth", "James had got off", "the Earl and his brother Alexander", "venetian red and peridot", "the two notes of a chord", "hard, gentle, hard, hard, gentle, gentle, gentle hard", "a pretty smell"],
 56: ["girl from the Asolo silk mills", "youth treated the young day", "Heaven knew", "six hours in an agony of recapitulation", "old Mrs. Larkin’s school", "technically a mixed infant", "called me Clare", "both voyant and audient", "revisualise more connectedly on an assuaged stomach", "bursting into pang in the sausage", "just like Pippa", "There was something", "the fashion, beastly"]
}
errors=[]
for page, quotes in anchors.items():
    for q in quotes:
        if q not in finding_pages[page]:
            errors.append(f'Page {page}: missing from source: {q!r}')
        if q not in FINDING:
            errors.append(f'Page {page}: missing from finding: {q!r}')
        whole = sum(body.count(q) for body in source_pages.values())
        if whole < 1:
            errors.append(f'Page {page}: no source occurrence: {q!r}')
print(f'Anchors checked: {sum(map(len, anchors.values()))}; pages: {sorted(anchors)}')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
print('PASS: all anchors occur on their stated printed page and in the finding.')
