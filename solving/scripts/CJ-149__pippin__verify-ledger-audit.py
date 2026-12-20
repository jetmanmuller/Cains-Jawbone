#!/usr/bin/env python3
"""Independent review of CJ-141 against its historical ledger, not current main.

Requires git object 6d6fbce4429d4081ddb9ea887dd012596436e5bc; if shallow,
fetch it with `git fetch origin 6d6fbce4429d4081ddb9ea887dd012596436e5bc`.
Does not import the author script. No narrative seam is assessed.
"""
import collections
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
COMMIT = '6d6fbce4429d4081ddb9ea887dd012596436e5bc'
ledger = subprocess.check_output(['git', 'show', COMMIT + ':solving/ACCEPTED_FINDINGS.md'], cwd=ROOT)
assert hashlib.sha256(ledger).hexdigest() == 'd41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b'
rows = {line.split('|')[1].strip(): line for line in ledger.decode().splitlines() if line.startswith('| AF-CJ-')}
assert len(rows) == 58
pattern = re.compile(r'(?:Page\s*|P\s*)?(\d{1,3})\s*(?:→|->)\s*(?:Page\s*|P\s*)?(\d{1,3})')
counts = collections.Counter()
row_pairs = {}
outside = []
for rid, line in rows.items():
    pairs = [(int(a), int(b)) for a, b in pattern.findall(line)]
    for pair in pairs:
        if all(1 <= x <= 100 for x in pair): counts[rid, pair] += 1
        else: outside.append((rid, pair))
    row_pairs[rid] = {p for p in pairs if all(1 <= x <= 100 for x in p)}
nonempty = {k:v for k,v in row_pairs.items() if v}
assert len(nonempty) == 22 and sum(counts.values()) == 75 and len(counts) == 59
assert len(set().union(*nonempty.values())) == 35
assert set(outside) == {('AF-CJ-121', (1,0)), ('AF-CJ-121', (0,1))}
assert 'P86 → P24/P87 reverse completions' in rows['AF-CJ-029']
retained = {(12,13),(23,87),(41,93),(49,50),(52,53),(65,90),(73,74),(66,67),(86,24),(86,87)}
owners = {'AF-CJ-027':(12,13),'AF-CJ-029':(23,87),'AF-CJ-042':(41,93),'AF-CJ-044':(49,50),'AF-CJ-051':(52,53),'AF-CJ-053':(65,90),'AF-CJ-057':(73,74),'AF-CJ-089':(66,67)}
for rid, pair in owners.items(): assert pair in row_pairs[rid], (rid,pair)
assert {(86,24),(86,87)} <= row_pairs['AF-CJ-067']
assert 'alternative (never simultaneous)' in rows['AF-CJ-067']
assert retained == row_pairs['AF-CJ-102']
preds, succs = {a for a,b in retained}, {b for a,b in retained}
assert not preds & succs
assert {a for a in preds if sum(x==a for x,y in retained)>1} == {86}
assert {b for b in succs if sum(y==b for x,y in retained)>1} == {87}
source = (ROOT/'Cains_Jawbone_full_text.md').read_text()
pages = {int(n):s for n,s in re.findall(r'^## Page (\d+)\s*\n(.*?)(?=^## Page \d+\s*$|\Z)', source, re.M|re.S)}
for p, q in [(12,'She, beloved of Atimetus,'),(13,'Rintrah, where has thou hid thy bride?'),(93,'And pipes for closets all over, and cutting the frames'),(93,'But M’Cullough he died in the sixties')]: assert q in pages[p], (p,q)
# Run the original, unchanged, in an isolated directory containing its snapshot.
with tempfile.TemporaryDirectory() as td:
    dest = pathlib.Path(td)/'solving'; (dest/'scripts').mkdir(parents=True)
    (dest/'ACCEPTED_FINDINGS.md').write_bytes(ledger)
    author = 'CJ-141__mars__ledger-edges.py'
    shutil.copy(ROOT/'solving/scripts'/author, dest/'scripts'/author)
    run = subprocess.run([sys.executable, str(dest/'scripts'/author), '--check'], text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    print(run.stdout.splitlines()[-1])
print('58 rows; 75 literal in-range arrow occurrences; 59 distinct (row,pair) combinations; 35 unique pairs; 22 pair-bearing rows')
print('Duplicated row/pair mentions:', sorted((rid,pair,n) for (rid,pair),n in counts.items() if n>1))
print('Graph and four cited source anchors verified; no inference about actual page order.')
