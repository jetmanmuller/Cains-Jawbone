#!/usr/bin/env python3
"""Independently audit CJ-053's saved windows, rankings and evidence displays."""
import ast
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
work = root / 'solving'
parts = re.split(r'^## Page (\d+)[ \t]*$', (root / 'Cains_Jawbone_full_text.md').read_text(), flags=re.M)
assert list(map(int, parts[1::2])) == list(range(1, 101))
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
dossier = (work / 'findings/CJ-053__ram__boundary-windows.txt').read_text()
windows = re.findall(r'^PAGE (\d+) (OPENING-SCREEN|HEAD-600|TAIL-600) (.*)$', dossier, re.M)
assert len(windows) == len({(p, kind) for p, kind, _ in windows}) == 300
for p, kind, literal in windows:
    body = pages[int(p)]
    assert ast.literal_eval(literal) == {'OPENING-SCREEN': body[:290], 'HEAD-600': body[:600], 'TAIL-600': body[-600:]}[kind]

stop = set('that this with from have were been would could should there their them they when then into about only some'.split())
def words(s):
    return set(re.split('[^a-z]+', s.lower())) - stop

left = {p: {w for w in words(s[-600:]) if len(w) >= 4} for p, s in pages.items()}
right = {p: {w for w in words(s[:600]) if len(w) >= 4} for p, s in pages.items()}
sections = re.split(r'^(FORWARD|REVERSE) (?:seed|target) (\d+):[^\n]*\n', dossier, flags=re.M)
assert list(zip(sections[1::3], map(int, sections[2::3]))) == [('FORWARD', p) for p in range(61, 66)] + [('REVERSE', p) for p in (11,13,22,23,26,31,43,45,57,61,62,70,72,87,88,90,93)]
for direction, fixed, rows in zip(sections[1::3], map(int, sections[2::3]), sections[3::3]):
    pairs = [(fixed, p) if direction == 'FORWARD' else (p, fixed) for p in pages if p != fixed]
    expected = sorted(((a,b,len(left[a] & right[b])) for a,b in pairs), key=lambda row: (-row[2], row[0], row[1]))
    assert [tuple(map(int, row)) for row in re.findall(r'^(\d+) / (\d+): overlap=(\d+)$', rows, re.M)] == expected

attempt = (work / 'attempts/CJ-053__ram__20261217.md').read_text()
finding = (work / 'findings/CJ-053__ram__pilot-result.md').read_text()
quotes = []
for line in attempt.splitlines():
    if line.startswith('| Seed '):
        evidence = line.split('|')[2]
        spans = re.findall(r'`([^`]+)`', evidence)
        prefixes = evidence.split('`')[::2]
        quotes.extend((int(re.findall(r'\bP(\d+)\b', pre)[-1]), q) for pre,q in zip(prefixes, spans))
assert len(quotes) == 28
quotes += [(int(p), q) for p,q in re.findall(r'^\| (\d+) \| `([^`]+)`', finding, re.M)]
assert len(quotes) == 40
for p,q in quotes:
    assert q in pages[p], (p,q)
echo = 'I thought I knew the type : learned in a macabre way, even distinguished'
assert [(p,s.count(echo)) for p,s in pages.items() if echo in s] == [(65,1),(90,1)]
assert pages[65].endswith(echo + '.') and pages[90].index(echo) < 300
print('PASS: 200 head/tail windows, 100 opening screens, 495 forward and 1683 reverse ranked rows, 40 quote/page displays, two echo occurrences')
