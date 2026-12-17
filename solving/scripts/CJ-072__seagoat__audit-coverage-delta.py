#!/usr/bin/env python3
"""Reproduce the pinned CJ-056 → CJ-072 merge-coverage delta offline."""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = '7ca84b86804037a49cf501889de90b3b812d077c'
PIN = '3b331166365e89987f1743a9c1cc1212f6737fc4'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


register = json.loads(git('show', f'{BASE}:solving/findings/CJ-056__lion__pilot-register.json'))
old = [b for b in register['blocks'] if b['status'] == 'in-progress']
assert len(old) == 7 and len(register['blocks']) == 20
attempts = git('ls-tree', '-r', '--name-only', PIN, '--', 'solving/attempts').splitlines()
new = []
for b in old:
    prefix = f"solving/attempts/{b['pilot']}__"
    found = [path for path in attempts if path.startswith(prefix)]
    print(f"{b['pages']} {b['pilot']}: {', '.join(found) or 'no merged attempt at pin'}")
    if found:
        new.append(b['pilot'])
assert new == ['CJ-063', 'CJ-062']
ledger = 'solving/ACCEPTED_FINDINGS.md'
assert git('show', f'{BASE}:{ledger}') == git('show', f'{PIN}:{ledger}')
source = git('show', f'{PIN}:Cains_Jawbone_full_text.md')
parts = re.split(r'^## Page (\d+)[ \t]*$', source, flags=re.M)
pages = dict(zip(map(int, parts[1::2]), parts[2::2]))
for p, excerpt in [(86, 'quiet feet'), (24, 'Of Cathleen, the daughter of Houlihan.'),
                   (87, 'Of the old bold mate of Henry Morgan.')]:
    assert excerpt in pages[p], (p, excerpt)
print('PASS: 2 additional attempts; 15/20 merged coverage; ledger byte-for-byte unchanged; 3 proposal excerpts checked.')
