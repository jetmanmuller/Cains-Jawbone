#!/usr/bin/env python3
"""Independent CJ-062 source, displayed-excerpt and lexical-screen checks.
Run from any cwd; no external dependencies, network or output files.
Display ellipses/slashes and punctuation substitutions are reported separately,
never passed off as literal primary-source quotations.
"""
import ast
import contextlib
import io
import os
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / 'Cains_Jawbone_full_text.md').read_text()
heads = list(re.finditer(r'^## Page ([0-9]+)[ \t]*$', text, re.M))
assert [int(h[1]) for h in heads] == list(range(1, 101))
pages = {int(h[1]): text[h.end():heads[i+1].start() if i+1 < len(heads) else len(text)].strip()
         for i, h in enumerate(heads)}
attempt = ROOT / 'solving/attempts/CJ-062__archer__20261217.md'
finding = ROOT / 'solving/findings/CJ-062__archer__bounded-pilot-result.md'
# Each curly-quoted display in reading order, independently assigned to its
# cited page. Slash-delimited lexical lists are explicitly not continuous quotes.
assignments = {
    attempt: [91,11,11,37,91,100,11,92,93,93,84,93,10,(93,10),48,93,93,48,93,93,93,94,58,58,58,(94,58),95,29,(95,29),22,95,22],
    finding: [91,11,37,100,92,92,93,84,93,94,58,95],
}

def squish(s):
    return ' '.join(s.split())

literal = formatted = token_lists = 0
qualifications = []
for path, mapping in assignments.items():
    excerpts = re.findall('“([^”]+)”', path.read_text())
    assert len(excerpts) == len(mapping), (path, len(excerpts))
    for index, (quote, page) in enumerate(zip(excerpts, mapping), 1):
        if isinstance(page, tuple):
            tokens = quote.split('/')
            assert all(any(re.search(r'\b'+re.escape(t)+r'\b', pages[n], re.I)
                           for n in page) for t in tokens)
            token_lists += 1
            continue
        if quote in pages[page]:
            literal += 1
            continue
        # Display-only handling: typography/line breaks, ellipses and terminal
        # punctuation not identical to the primary source are not called exact.
        pieces = re.split(r'…| / ', quote)
        source = squish(pages[page])
        cursor = 0
        for piece in pieces:
            piece = squish(piece).strip().rstrip('.,')
            if not piece:
                continue
            pos = source.find(piece, cursor)
            assert pos >= 0, (path.name, index, page, quote, piece)
            cursor = pos + len(piece)
        formatted += 1
        qualifications.append(f'{path.name} excerpt {index}: Page {page}: {quote!r}')

# Additional contextual quotes used only to re-evaluate the submitted pairs.
context_quotes = {
    94: ['Agriculture was to take back her own', 'A little he and she bounced in'],
    58: ['different in this from the agriculturist', 'the brats who had only uttered mutually',
         'And this stranger', 'there came a horribly official knock at the little blue door.'],
    95: ['I took up my pen', 'drew a sheet of notepaper towards me.'],
}
for n, quotes in context_quotes.items():
    for quote in quotes:
        assert quote in pages[n], (n, quote)

# Independently reconstruct word sets/ranks from raw page boundaries.
start = {n: b[:220] for n, b in pages.items()}
end = {n: b[-220:] for n, b in pages.items()}
def vocabulary(s):
    return frozenset(w for w in re.findall(r'\b[a-z]+\b', s.lower()) if len(w) >= 4)

def ranking(n, reverse=False):
    overlaps = []
    for m in range(1,101):
        if m == n:
            continue
        a, b = (m,n) if reverse else (n,m)
        shared = sorted(vocabulary(end[a]).intersection(vocabulary(start[b])))
        overlaps.append((-len(shared), m, shared))
    return sorted(overlaps, key=lambda row: (row[0],row[1]))

old = Path.cwd()
try:
    os.chdir(ROOT)
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        author = runpy.run_path(str(ROOT / 'solving/scripts/CJ-062__archer__boundary-audit.py'))
finally:
    os.chdir(old)
assert author['pages'] == pages
assert len(author['QUOTES']) == 14
quote_checks = 0
for n, spans in author['QUOTES'].items():
    for span in spans:
        assert span in pages[n], (n,span)
        quote_checks += 1
assert quote_checks == 22  # Author prose's historical '18' is stale.

targets = [11,37,100,84,93,10,48,58,29,22]
assert author['targets'] == targets
for n in range(91,96):
    assert author['rank'](n) == ranking(n), n
for n in targets:
    assert author['rank'](n, reverse=True) == ranking(n, True), n

# Check every printed score row, cutoff tie and displayed window, not just rank().
lines = capture.getvalue().splitlines()
seen = set()
printed = 0
for line in lines:
    if line.startswith('SEED '):
        match = re.fullmatch(r'SEED (\d+); END (.+)', line)
        seed = int(match[1]); reverse = False; cutoff_index = 11
        assert ast.literal_eval(match[2]) == end[seed]
        seen.add(('forward',seed)); actual = []
    elif line.startswith('TARGET P'):
        match = re.fullmatch(r'TARGET P(\d+); START (.+)', line)
        seed = int(match[1]); reverse = True; cutoff_index = 5
        assert ast.literal_eval(match[2]) == start[seed]
        seen.add(('reverse',seed)); actual = []
    elif line.startswith('  '):
        if reverse:
            match = re.fullmatch(r'  P(\d+) ->: (\d+) (.*?) \| END (.+)',line)
        else:
            match = re.fullmatch(r'  -> P(\d+): (\d+) (.*?) \| START (.+)',line)
        assert match, line
        n, score = int(match[1]), int(match[2])
        shared = match[3].split(',') if match[3] else []
        expected = ranking(seed,reverse)
        cutoff = expected[cutoff_index][0]
        expected = [r for r in expected if r[0] <= cutoff]
        actual.append((-score,n,shared))
        assert actual == expected[:len(actual)], line
        assert ast.literal_eval(match[4]) == (end[n] if reverse else start[n])
        printed += 1
    # At the final printed row of a section, full prefix validation is completed
    # below by a separate count derived from all section-specific cutoffs.
assert len(seen) == 15
expected_count = 0
for reverse, pool, cut in [(False,range(91,96),11),(True,targets,5)]:
    for n in pool:
        rows = ranking(n,reverse)
        expected_count += sum(r[0] <= rows[cut][0] for r in rows)
assert printed == expected_count
print(f'PASS: 100 pages; 200 independently defined 220-character windows; '
      f'22 author assertions; {literal} literal display strings, '
      f'{formatted} display-formatted excerpts, {token_lists} lexical lists')
print(f'PASS: all 495 forward / 990 reverse rows; {printed} displayed rows/windows including cutoff ties')
print('DISPLAY QUALIFICATIONS (source wording retained; no emendation):')
print('\n'.join(qualifications))
