#!/usr/bin/env python3
"""Compare local pilot inputs with the immutable CJ-056 publication tree."""
import argparse
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = '7ca84b86804037a49cf501889de90b3b812d077c'
INPUTS = (
    'Cains_Jawbone_full_text.md', 'solving/WORK_QUEUE.md',
    'solving/ACCEPTED_FINDINGS.md', 'solving/attempts/', 'solving/findings/',
    'solving/scripts/CJ-056__lion__register-audit.py',
)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def paths(raw):
    return {p for p in raw.split(b'\0') if p}


def check(revision):
    base = git('rev-parse', '--verify', BASE + '^{commit}').strip().decode()
    if revision is None:
        changes = paths(git('diff', '--no-renames', '--name-only', '-z', base, '--', *INPUTS))
        changes |= paths(git('ls-files', '--others', '--exclude-standard', '-z', '--', *INPUTS))
    else:
        target = git('rev-parse', '--verify', '--end-of-options', revision + '^{commit}').strip().decode()
        changes = paths(git('diff', '--no-renames', '--name-only', '-z', base, target, '--', *INPUTS))
    if changes:
        print('REVIEW NEEDED: watched inputs differ from the CJ-056 publication snapshot:')
        for name in sorted(changes):
            print(' ', name.decode(errors='backslashreplace'))
        return 1
    print('No watched local input changes since the CJ-056 publication tree.')
    print('Live issue #6 / PR status was not checked.')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revision', help='check a local commit instead of the working tree')
    try:
        return check(parser.parse_args().revision)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f'UNAVAILABLE: cannot compare local trees: {exc}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
