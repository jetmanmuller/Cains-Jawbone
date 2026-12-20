#!/usr/bin/env python3
"""Review CJ-156's historical census with an independent scanner.

Requires historical commit object; shallow clones can fetch it with:
  git fetch origin 6d6fbce4429d4081ddb9ea887dd012596436e5bc
No imports from CJ-156; no primary text or narrative inference.
"""
import collections
import hashlib
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[2]
commit = '6d6fbce4429d4081ddb9ea887dd012596436e5bc'
blob = subprocess.check_output(['git', 'show', commit + ':solving/ACCEPTED_FINDINGS.md'], cwd=root)
assert hashlib.sha256(blob).hexdigest() == 'd41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b'
rows = [s for s in blob.decode('utf-8').splitlines() if s.startswith('| AF-CJ-')]
ids = [s.split('|')[1].strip() for s in rows]
assert len(ids) == len(set(ids)) == 58
# Reimplement scan using separate left/right number expressions about each arrow.
# Compare exact spans with CJ-141's disclosed pattern, rather than merely totals.
left = re.compile(r'(?<!\w)(?:Page\s*|P)?(\d{1,3})\s*$', re.I)
right = re.compile(r'\s*(?:Page\s*|P)?(\d{1,3})(?!\d)', re.I)
canonical = re.compile(r'(?<!\w)(?:Page\s*|P)?(?P<a>\d{1,3})\s*(?:→|->)\s*(?:Page\s*|P)?(?P<b>\d{1,3})(?!\d)', re.I)
occurrences = []
for rid, row in zip(ids, rows):
    independent = []
    for arrow in re.finditer(r'→|->', row):
        l = left.search(row[:arrow.start()]); r = right.match(row, arrow.end())
        if l and r:
            independent.append((l.start(), r.end(), int(l.group(1)), int(r.group(1))))
    expected = [(m.start(), m.end(), int(m['a']), int(m['b'])) for m in canonical.finditer(row)]
    assert independent == expected, (rid, independent, expected)
    occurrences.extend((rid,a,b) for _,_,a,b in independent)
valid = [(rid,a,b) for rid,a,b in occurrences if 1 <= a <= 100 and 1 <= b <= 100]
invalid = [(rid,a,b) for rid,a,b in occurrences if not (1 <= a <= 100 and 1 <= b <= 100)]
assert sorted(invalid) == [('AF-CJ-121',0,1),('AF-CJ-121',1,0)]
row_pairs = set(valid); pairs = {(a,b) for _,a,b in valid}; with_pairs = {rid for rid,_,_ in valid}
assert (len(valid),len(row_pairs),len(pairs),len(with_pairs)) == (75,59,35,22)
counts = collections.Counter(valid)
assert counts['AF-CJ-027',12,13] == 2
row029 = rows[ids.index('AF-CJ-029')]
assert 'P86 → P24/P87 reverse completions' in row029
assert ('AF-CJ-029',86,24) in row_pairs and ('AF-CJ-029',86,87) not in row_pairs
assert (86,87) in pairs  # shorthand expansion increases row-pair, not global-pair, count
print('PASS: SHA-256, 58 rows, per-occurrence scanner agreement, 75 raw / 59 row-pairs / 35 pairs / 22 rows; 2 excluded scores; shorthand gives 60 row/pairs')
