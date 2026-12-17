#!/usr/bin/env python3
"""Render the fixed-pin 20-block merged-attempt manifest."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = 'b89fbf65c365e3b4a34992083f1d5793c79604a0'
PIN = '1739eaecdf5871a1ae1ea1c1d793a6d9a327889f'
OUTPUT = ROOT / 'solving/findings/CJ-097__seagoat__merged-attempt-manifest.md'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def read(commit, path):
    return git('show', f'{commit}:{path}')


def attempts(commit):
    return git('ls-tree', '-r', '--name-only', commit, '--', 'solving/attempts').splitlines()


blocks = json.loads(read(PIN, 'solving/findings/CJ-056__lion__pilot-register.json'))['blocks']
assert [b['pages'] for b in blocks] == [f'{p}-{p+4}' for p in range(1, 101, 5)]
old, new = attempts(BASE), attempts(PIN)
lines = ['# CJ-097 — merged-attempt manifest', '', f'Pinned main: `{PIN}`.', '',
         '| Printed seed block | Pilot | Attempt at pin | Added since CJ-079 pin? |',
         '|---|---|---|---|']
added = []
for block in blocks:
    task = block['pilot']
    prefix = f'solving/attempts/{task}__'
    (path,) = [p for p in new if p.startswith(prefix)]
    is_new = not any(p.startswith(prefix) for p in old)
    if is_new:
        added.append(task)
    lines.append(f"| {block['pages']} | {task} | [attempt](../attempts/{Path(path).name}) | {'Yes' if is_new else 'No'} |")
assert added == ['CJ-055', 'CJ-057', 'CJ-065']
ledger = read(PIN, 'solving/ACCEPTED_FINDINGS.md')
for row, text in [('AF-CJ-057', 'Page 73 → Page 74'), ('AF-CJ-089','Page 66→67')]:
    assert text in next(l for l in ledger.splitlines() if l.startswith(f'| {row} |'))
assert not re.search(r'^\| AF-CJ-(?:065|096) \|', ledger, re.M)
parts = re.split(r'^## Page (\d+)$', read(PIN, 'Cains_Jawbone_full_text.md'), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
assert len(pages) == 100
for p in (66,73):
    assert pages[p].endswith('hung round with')
for p, q in [(67,'the darker works of Beardsley'), (74,'photographs of young and laughing athletes')]:
    assert pages[p].startswith(q), (p, pages[p][:80])
rendered = '\n'.join(lines) + '\n'
if '--write' in sys.argv:
    OUTPUT.write_text(rendered)
else:
    assert OUTPUT.read_text() == rendered
print('PASS: 20 blocks with one pinned attempt apiece; three additions; selected ledger rows and four boundary spans checked.')
