"""Print every ranked screen; --windows adds literal source windows."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
parts = re.split(r'^## Page (\d+)$', (root/'Cains_Jawbone_full_text.md').read_text(), flags=re.M)
assert list(map(int, parts[1::2])) == list(range(1,101))
pages = dict(enumerate(map(str.strip, parts[2::2]), 1))

def tokens(s):
    return set(re.findall(r'[^\W\d_]{4,}', s.casefold()))

starts = {i: tokens(t[:350]) for i,t in pages.items()}
ends = {i: tokens(t[-350:]) for i,t in pages.items()}
if '--windows' in sys.argv:
    for i,t in pages.items():
        print(i, repr(t[:350]), repr(t[-350:]))

def rank(label, i, query, pool):
    rows = sorted(((j, query & pool[j]) for j in pool if i != j), key=lambda r: (-len(r[1]),r[0]))
    assert len(rows) == 99
    print(label, i, *(f'{j}:{len(s)}:{",".join(sorted(s))}' for j,s in rows))

for i in range(41,46):
    rank('F',i,ends[i],starts)
for j in pages:
    rank('R',j,starts[j],ends)

attempt = (root/'solving/attempts/CJ-042__toby__20261216.md').read_text()
quotes = re.findall(r'Page (\d+): “([^”]+)”', attempt)
assert len(quotes) == attempt.count('“') == attempt.count('”') > 0
for n, quote in quotes:
    subprocess.run(['grep','-Fq','--',quote], text=True, input=pages[int(n)], check=True)
assert [i for i,t in pages.items() if 'M’Cullough' in t] == [41,93]
print(len(quotes), 'literal page excerpts verified')
