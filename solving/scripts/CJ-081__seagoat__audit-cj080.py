#!/usr/bin/env python3
"""Independently verify CJ-080's displayed evidence and census."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
chunks = re.split(r'^## Page (\d+)[ \t]*$', (root / 'Cains_Jawbone_full_text.md').read_text(), flags=re.M)
assert list(map(int, chunks[1::2])) == list(range(1, 101))
pages = dict(zip(map(int, chunks[1::2]), map(str.strip, chunks[2::2])))
addendum = (root / 'solving/attempts/CJ-080__ram__20261217.md').read_text()
finding = (root / 'solving/findings/CJ-080__ram__repair-cj060.md').read_text()
cell = next(line.split('|')[2] for line in addendum.splitlines() if line.startswith('| Seed 83 unresolved'))
segments = cell.split('`')
assert len(segments) == 17
left = [(int(re.findall(r'\bP(\d+)\b', context)[-1]), quote) for context, quote in zip(segments[::2], segments[1::2])]
right = [(int(n), q) for n, q in re.findall(r'^\| (\d+) \| `([^`]+)`', finding, re.M)]
assert len(left) == len(right) == 8 and left == right
for n, quote in left + right:
    assert quote in pages[n], (n, quote)
assert pages[83].endswith(left[2][1]) and pages[84].startswith(left[3][1])
assert sorted(n for n in pages if pages[n][-1] == '?') == [2, 4, 10, 17, 30, 31, 37, 70]
assert [n for n in pages if pages[n].startswith('I wish')] == [84]
for page, group in [(83, 'Ghent|newsboy|flower-seller|metallic object'),
                    (84, 'Barbara|Kismet|blind sailor|gold waspish|Dagenham|oast-house|deceased|know each other')]:
    for term in group.split('|'):
        assert [n for n in pages if re.search(re.escape(term), pages[n], re.I)] == [page], term
print('PASS: 16 displayed quote/page assertions, both boundaries, 12 literal censuses, opening and end-mark censuses.')
