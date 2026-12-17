#!/usr/bin/env python3
"""Independently verify CJ-110's casefolded families and display evidence."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
pages = {}
page = None
for line in (root / 'Cains_Jawbone_full_text.md').read_text().splitlines():
    m = re.fullmatch(r'## Page (\d+)', line)
    if m:
        page = int(m[1])
        assert page not in pages
        pages[page] = []
    elif page is not None:
        pages[page].append(line)
assert list(pages) == list(range(1,101))
text = {p: '\n'.join(lines).strip() for p, lines in pages.items()}
hits = {term: [p for p, body in text.items() if term in body.casefold()]
        for term in ('lexicographer','namesake','colney hatch')}
assert hits == {'lexicographer':[61,64], 'namesake':[15,18,61], 'colney hatch':[61]}
assert sorted(set(hits['lexicographer'] + hits['namesake']) - {61}) == [15,18,64]
attempt = (root / 'solving/attempts/CJ-110__ram__20261217.md').read_text().split('\n## Verification —')[0]
opening = re.search(r'^Page 61 opens: “([^”]+)”', attempt, re.M)[1]
assert text[61].startswith(opening)
count = 1
for p, row in re.findall(r'^\| (64|15|18|60)(?: \([^|]+\))? \| ([^|]+) \|', attempt, re.M):
    for excerpt in re.findall('“([^”]+)”', row):
        assert excerpt.removeprefix('…') in text[int(p)], (p, excerpt)
        count += 1
assert count == 9
assert text[60].endswith('No more by thee my steps shall be for ever and for ever.')
assert text[64].endswith('To give all---as I had given all to him---was very bone of my bone.')
assert 'the goal of my pilgrimage might easily make it Broadmoor' in text[61]
finding = (root / 'solving/findings/CJ-110__ram__p61*').parent
(path,) = finding.glob('CJ-110__ram__*.md')
display = next(l for l in path.read_text().splitlines() if l.startswith('- Displayed spans'))
for p, q in re.findall(r'Page (\d+)’s “([^”]+)”', display.replace("'", '’')):
    assert q in text[int(p)]
assert len(re.findall(r'Page \d+’s “', display.replace("'", '’'))) == 3
print('PASS: 100 pages, three families, three candidates, nine attempt displays and three finding excerpts, two boundary checks.')
