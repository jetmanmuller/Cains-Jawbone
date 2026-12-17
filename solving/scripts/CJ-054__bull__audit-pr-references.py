#!/usr/bin/env python3
"""Audit PR URLs in workflow indexes; --live checks GitHub metadata only.

Offline mode checks the CJ-051 correction. Historical HISTORY rows are immutable;
old pending markers are reported, not treated as current dispatch status.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[2]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--live', action='store_true')
args = p.parse_args()
files = ['WORK_QUEUE.md', 'HISTORY.md', 'ACCEPTED_FINDINGS.md']
texts = {f: (root / 'solving' / f).read_text() for f in files}
refs = sorted({int(n) for t in texts.values() for n in re.findall(
    r'https://github\.com/jetmanmuller/(?:Test-Cains-Jawbone|Cains-Jawbone)/pull/(\d+)', t)})
ledger = next(l for l in texts['ACCEPTED_FINDINGS.md'].splitlines() if l.startswith('| AF-CJ-051 |'))
assert '/pull/64)' in ledger and 'PR pending' not in ledger
correction = next(l for l in texts['HISTORY.md'].splitlines() if '| bull | CJ-054 |' in l)
assert '/pull/64)' in correction
print(f'PASS: CJ-051 metadata correction; {len(refs)} distinct explicit PR URLs across three indexes')
for f in files:
    for i, line in enumerate(texts[f].splitlines(), 1):
        if 'PR pending' in line:
            print(f'HISTORICAL PLACEHOLDER (not dispatch status): {f}:{i}')
if args.live:
    # Fetch only repository PR metadata, never PR bodies or puzzle material.
    records = json.loads(subprocess.check_output([
        'gh', 'pr', 'list', '--repo', 'jetmanmuller/Cains-Jawbone', '--state', 'all',
        '--limit', '1000', '--json', 'number,state,mergedAt'], text=True))
    prs = {v['number']: v for v in records}
    assert not (set(refs) - prs.keys()), f'Unknown PRs: {set(refs) - prs.keys()}'
    assert prs[64]['state'] == 'MERGED'
    print(f'PASS: all {len(refs)} referenced PR numbers exist; PR64 merged {prs[64]["mergedAt"]}')
