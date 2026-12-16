"""Run from repository root; literal checks without normalization."""
import re
import subprocess
from pathlib import Path

source = Path('Cains_Jawbone_full_text.md').read_text()
parts = re.split(r'^## Page (\d+)$', source, flags=re.M)
assert list(map(int, parts[1::2])) == list(range(1, 101))
pages = dict(enumerate(parts[2::2], 1))
index = next(Path('solving/findings').glob('CJ-001*')).read_text()
time = next(Path('solving/findings').glob('CJ-007__sgt*')).read_text()
sections = re.split(r'^### Page (\d+)$', time, flags=re.M)
rows = dict(zip(map(int, sections[1::2]), sections[2::2]))
total = spans = 0
for n, body in pages.items():
    words = re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", body)
    total += len(words)
    assert f'| {n} | {len(words)} | `{words[0]}` | `{words[-1]}` |' in index, n
    quotes = re.findall(fr'^\| {n} \| “([^”]+)”', index, re.M)
    markers = re.findall('“([^”]*)”', '\n'.join(line for line in rows[n].splitlines() if line.startswith('|')))
    spans += len(markers)
    for q in quotes + markers:
        if subprocess.run(['grep','-Fq','--',q], input=body, text=True).returncode:
            print('Not literal:', n, q)
    for m in re.findall(r'\b(?:yesterday|tomorrow|midnight|hours?|minutes?|years?|morning|evening)\b', body, re.I):
        if m not in ' '.join(markers):
            print('Review:', n, m)
print(total, spans)
