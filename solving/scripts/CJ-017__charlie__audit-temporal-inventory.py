"""Independent literal audit plus narrowly specified omission witnesses.

Success reproduces the challenge witnesses, NOT inventory completeness.
"""
from pathlib import Path
import re
import subprocess
ROOT = Path(__file__).resolve().parents[2]
def sections(path, level):
    text = path.read_text()
    matches = list(re.finditer(rf'^{level} Page (\d+)\s*$', text, re.M))
    assert [int(m[1]) for m in matches] == list(range(1, 101))
    return {int(m[1]): text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)] for i,m in enumerate(matches)}
source_path = ROOT / 'Cains_Jawbone_full_text.md'
src = sections(source_path, '##')
inv = sections(ROOT / 'solving/findings/CJ-015__sam__repaired-temporal-inventory.md', '###')
count = 0
for n, block in inv.items():
    for line in block.splitlines():
        if line.startswith('| “'):
            for q in re.findall('“([^”]+)”', line):
                assert q in src[n], (n,q)
                count += 1
assert count == 464
print(f'PASS literal subset: {count} exact page/quote matches in 100 sections')
witnesses = [(1, 'St. Lazarus-in-the-Chine is full, no doubt, already.', 'already'),
             (3, 'they had always been very good to me', 'always'),
             (5, 'I always used Bisto myself', 'always')]
for n,q,marker in witnesses:
    assert q in src[n], (n,q)
    subprocess.run(['grep','-nF',q,str(source_path)], check=True, stdout=subprocess.DEVNULL)
    table_quotes = [q for line in inv[n].splitlines() if line.startswith('| “') for q in re.findall('“([^”]+)”',line)]
    assert not any(marker in q for q in table_quotes), (n,marker)
    print(f'OMITTED Page {n}: {q}')
print('PASS: three explicit aspect/habit witnesses absent from their page quote tables.')
for n,q in [(4, 'Perhaps he has already tumbled in'), (7, 'It had always struck me')]:
    assert q in src[n] and q in inv[n], (n,q)
    subprocess.run(['grep','-nF',q,str(source_path)], check=True, stdout=subprocess.DEVNULL)
print('PASS: comparator quotes on Pages 4 and 7 occur in both source and inventory.')
