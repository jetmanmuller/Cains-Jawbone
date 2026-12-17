#!/usr/bin/env python3
"""Audit original displays and repair spans without importing author code."""
from collections import Counter, defaultdict
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
def read(path):
    return (root / path).read_text()

parts = re.split(r'^## Page (\d+)$', read('Cains_Jawbone_full_text.md'), flags=re.M)
assert list(map(int, parts[1::2])) == list(range(1,101))
pages = dict(zip(map(int,parts[1::2]), map(str.strip,parts[2::2])))
original = read('solving/attempts/CJ-023__sam__20261216.md').split('## Verification', 1)[0]
seen = defaultdict(set)
for row in original.splitlines():
    segments = re.split('“([^”]+)”', row)
    pool = set()
    for context, span in zip(segments[::2], segments[1::2]):
        for first, last in re.findall(r'Pages? (\d+)(?:–(\d+))?', context):
            pool.update(range(int(first), int(last or first)+1))
        seen[span].update(pool)
counts = Counter()
compressed = set()
for quote, pool in seen.items():
    literal = any(quote in pages[p] for p in (pool or pages))
    if '/' in quote and not any(c.isspace() for c in quote):
        counts['tokens'] += 1
    elif len(quote.split()) < 4:
        counts['literal-short' if literal else 'normalized-short'] += 1
    elif literal:
        counts['literal-long'] += 1
    else:
        compressed.add(quote)
assert counts == {'tokens':4, 'literal-short':13, 'normalized-short':6, 'literal-long':27}
assert compressed == {'The golden one is gone from the banquets, / She, beloved of Atimetus,', 'On that very day ... another terrible thing happened.'}
line1,line2 = next(q for q in compressed if ' / ' in q).split(' / ')
assert re.search(re.escape(line1)+r'\n[ \t]+'+re.escape(line2),pages[12])
assert 'On that very day, I recalled, another terrible thing happened.' in pages[15]
# Independently verify the repair's evidence columns and finding table.
add = read('solving/attempts/CJ-090__ram__20261217.md')
finding = read('solving/findings/CJ-090__ram__repair-cj023.md')
checks = [(int(p),q) for p,q in re.findall(r'^\| (\d+) \| `([^`]+)`',finding,re.M)]
for row in add.splitlines():
    if row.startswith('| Seed '):
        segments = row.split('|')[2].split('`')
        checks += [(int(re.findall(r'\bP(\d+)\b',ctx)[-1]),q) for ctx,q in zip(segments[::2],segments[1::2])]
assert len(checks) == 20
for p,q in checks:
    assert q in pages[p], (p,q)
assert pages[12].endswith(line2) and pages[13].startswith('Rintrah, where has thou hid thy bride?')
assert pages[13].endswith('But one never knew.') and pages[14].startswith('My ears were becoming attuned')
for p,q in [(76,'in the de quincey sense'),(13,'stooping over the other body'),(14,'henry stooped'),(15,'that very day'),([13,29],'but one never knew')]:
    assert [n for n,s in pages.items() if q in s.casefold()] == (p if isinstance(p,list) else [p])
print('PASS: 52 unique original spans classified, two compressions resolved, 20 repair displays and boundary/census assertions checked.')
