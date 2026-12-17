#!/usr/bin/env python3
"""Record/check preserved CJ-100 snapshot provenance without modifying any files.

--record reads the named stash and prints JSON to stdout. Default checks the
committed manifest against immutable Git objects; stash retention isn't required
for later verification. No network, puzzle inference, checkout or reset.
"""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'solving/findings/CJ-100__bull__snapshot-manifest.json'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT).decode()


def tree(ref):
    entries = {}
    for entry in git('ls-tree', '-r', '-z', ref).split('\0'):
        if entry:
            meta, path = entry.split('\t', 1)
            mode, kind, oid = meta.split()
            if kind == 'blob':
                entries[path] = {'mode': mode, 'blob': oid}
    return entries


def record(stash, target):
    stash = git('rev-parse', stash).strip()
    target = git('rev-parse', target).strip()
    base = tree(stash + '^1')
    work = tree(stash)
    extras = tree(stash + '^3')
    restored = {p: v for p, v in work.items() if base.get(p) != v}
    assert not set(restored).intersection(extras)
    restored.update(extras)
    pinned = tree(target)
    records = []
    for path, value in sorted(restored.items()):
        if pinned.get(path) == value:
            witness = target
            status = 'identical-at-pinned-main'
        else:
            witness = None
            # Match bytes AND mode at the SAME path, not merely a reachable blob.
            for commit in git('log', '--format=%H', target, '--', path).splitlines():
                if tree_at(commit, path) == value:
                    witness = commit
                    break
            status = 'historical-version-at-same-path' if witness else 'UNMATCHED'
        records.append({'path': path, **value, 'status': status,
                        'witness_commit': witness,
                        'pinned_value': pinned.get(path)})
    removed = sorted(set(base) - set(work))
    source = 'Cains_Jawbone_full_text.md'
    assert base[source] == work[source] == pinned[source]
    return {'task': 'CJ-100', 'agent': 'bull', 'stash': stash,
            'snapshot_parent': git('rev-parse', stash+'^1').strip(),
            'pinned_main': target, 'source_value': pinned[source],
            'removed_paths': removed, 'files': records}


def tree_at(commit, path):
    return tree(commit).get(path)


def check(data):
    pinned = tree(data['pinned_main'])
    witnesses = {}
    paths = [r['path'] for r in data['files']]
    assert len(paths) == len(set(paths))
    assert not data['removed_paths']
    counts = {}
    for entry in data['files']:
        assert entry['status'] != 'UNMATCHED', entry['path']
        commit = entry['witness_commit']
        if commit not in witnesses:
            subprocess.run(['git', 'merge-base', '--is-ancestor', commit,
                            data['pinned_main']], cwd=ROOT, check=True)
            witnesses[commit] = tree(commit)
        value = {k: entry[k] for k in ('mode', 'blob')}
        assert witnesses[commit].get(entry['path']) == value, entry['path']
        assert pinned.get(entry['path']) == entry['pinned_value']
        status = ('identical-at-pinned-main' if pinned.get(entry['path']) == value
                  else 'historical-version-at-same-path')
        assert entry['status'] == status
        counts[status] = counts.get(status, 0) + 1
    assert pinned['Cains_Jawbone_full_text.md'] == data['source_value']
    # If the original stash remains available, independently enumerate it again.
    exists = subprocess.run(['git', 'cat-file', '-e', data['stash']], cwd=ROOT,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if exists:
        assert record(data['stash'], data['pinned_main']) == data
    print(f'PASS: {len(paths)} preserved snapshot paths: {counts}; '
          f'no deleted/unmatched paths; primary source unchanged. '
          f"Stash {'also re-enumerated' if exists else 'not available; witness commits checked'}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record', action='store_true')
    parser.add_argument('--stash', default='1e9d4845d9a7c31e53f7787ef985f1c3cd7d1549')
    parser.add_argument('--target', default='7e6bb7e')
    args = parser.parse_args()
    if args.record:
        print(json.dumps(record(args.stash, args.target), indent=2))
    else:
        check(json.loads(MANIFEST.read_text()))


if __name__ == '__main__':
    main()
