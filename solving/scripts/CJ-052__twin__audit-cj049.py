#!/usr/bin/env python3
"""Independent reproduction of CJ-049; run from repository root."""
import re
import subprocess
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[2]
text = (root / 'Cains_Jawbone_full_text.md').read_text()
headers = list(re.finditer(r'^## Page (\d+)\s*$', text, re.M))
assert [int(m[1]) for m in headers] == list(range(1, 101))
pages = {int(m[1]): text[m.end():headers[i+1].start() if i+1 < len(headers) else len(text)].strip() for i,m in enumerate(headers)}
quotes = [(56,'pang in the sausage'),(58,'talking about Browning'),(2,'figures and letters'),(25,'literary bloke'),(39,'They made a bet'),(57,'went to South Africa'),(21,'To reckon with Henry'),(64,'exercise of fealty'),(43,'Banana Split'),(59,'entertain divine Xenocrate'),(57,'Felton’s meat'),(21,'There was blood'),(83,'good news from Ghent'),(60,'folding steps'),(28,'overlooked the stone'),(56,'Asolo silk mills'),(15,'life was found'),(28,'I found myself')]
for page, quote in quotes:
    assert quote in pages[page], (page, quote)

def vocab(s):
    return set(re.findall(r'\b[a-z]{4,}\b', s.lower()))
def rank(target, reverse=False):
    rows=[]
    for other in range(1,101):
        if other == target: continue
        a,b = (other,target) if reverse else (target,other)
        common = sorted(vocab(pages[a][-220:]) & vocab(pages[b][:220]))
        rows.append((-len(common),other,common))
    return sorted(rows)
output=subprocess.check_output([sys.executable, str(root/'solving/scripts/CJ-049__donna__screen.py')],cwd=root,text=True).splitlines()
assert len(output)==115
for i in range(100):
    assert output[i] == f'{i+1} {pages[i+1][:220]!r} {pages[i+1][-220:]!r}'
expected=[(2,25,39),(21,2,64),(2,43,39),(57,21,83),(28,56,15)]
for idx,seed in enumerate(range(56,61)):
    forward=rank(seed); target=forward[0][1]; reverse=rank(target,True)
    competitor=next(j for _,j,_ in reverse if j != seed)
    assert (target,forward[1][1],competitor)==expected[idx]
    start=100+3*idx
    assert output[start] == f'seed {seed} {pages[seed][-220:]!r} {forward[:2]} {pages[target][:220]!r}'
    assert output[start+1] == f'reverse {target} {reverse[:2]} {competitor} {pages[competitor][-220:]!r}'
    assert output[start+2] == f'{forward} {reverse}'
print('PASS: 100 pages, 200 windows, 18 quote/page assertions, 495 forward and 495 reverse rows including ties; all output reproduced')
