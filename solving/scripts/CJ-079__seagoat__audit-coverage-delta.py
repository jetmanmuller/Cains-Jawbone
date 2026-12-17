#!/usr/bin/env python3
"""Verify changed pilot artifacts, ledger membership, and cited spans at fixed revisions."""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OLD = '3b331166365e89987f1743a9c1cc1212f6737fc4'
NEW = 'b89fbf65c365e3b4a34992083f1d5793c79604a0'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def read(rev, path):
    return git('show', f'{rev}:{path}')


blocks = json.loads(read(OLD, 'solving/findings/CJ-056__lion__pilot-register.json'))['blocks']
assert len(blocks) == 20

def covered(rev):
    names = git('ls-tree', '-r', '--name-only', rev, '--', 'solving/attempts').splitlines()
    return {b['pages'] for b in blocks if any(p.startswith(f"solving/attempts/{b['pilot']}__") for p in names)}


before, after = covered(OLD), covered(NEW)
assert len(before) == 15 and len(after) == 17 and before <= after
assert after - before == {'76-80', '81-85'}
assert {b['pages'] for b in blocks} - after == {'66-70', '71-75', '96-100'}
ledger = 'solving/ACCEPTED_FINDINGS.md'
rows = [dict(re.findall(r'^\| (AF-\S+) \| (.*)$', read(rev, ledger), re.M)) for rev in (OLD, NEW)]
assert all(rows[1].get(k) == v for k, v in rows[0].items())
assert rows[1].keys() - rows[0].keys() == {'AF-CJ-062', 'AF-CJ-067', 'AF-CJ-070', 'AF-CJ-073'}
assert 'Page 86 → Page 24 and Page 86 → Page 87' in rows[1]['AF-CJ-067']
assert all(k not in rows[1] for k in ('AF-CJ-058', 'AF-CJ-060', 'AF-CJ-076'))
assert 'does not survive independent re-scoring' in read(NEW, 'solving/findings/CJ-076__lion__verify-cj060.md')
parts = re.split(r'^## Page (\d+)[ \t]*$', read(NEW, 'Cains_Jawbone_full_text.md'), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), parts[2::2]))
for page, quote in [(86, 'quiet feet'), (24, 'Of Cathleen, the daughter of Houlihan.'), (87, 'Of the old bold mate of Henry Morgan.'), (83, 'She enquired faintly what he meant by that stuff about good news from Ghent.'), (84, 'I wish she would tell me more.')]:
    assert quote in pages[page], (page, quote)
print('PASS: 15 → 17 blocks, four added ledger rows (two pilot dispositions), five exact excerpts.')
