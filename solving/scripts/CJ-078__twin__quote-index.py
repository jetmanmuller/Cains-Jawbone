#!/usr/bin/env python3
"""Reproduce the page-local Unicode-double-quote index; no speech inference.

    python3 solving/scripts/CJ-078__twin__quote-index.py --check

No cross-page pairing: isolated marks are printed separately. Straight ASCII
quotes are counted and printed as raw individual marks, not paired. This is a
typographic inventory only, not a complete inventory of spoken language.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'Cains_Jawbone_full_text.md'
FINDING = ROOT / 'solving/findings/CJ-078__twin__quote-inventory.md'
START = '<!-- generated-index:start -->'
END = '<!-- generated-index:end -->'

def pages():
    text = SOURCE.read_text(encoding='utf-8')
    headings = list(re.finditer(r'^## Page (\d+)\s*$', text, re.MULTILINE))
    assert [int(x[1]) for x in headings] == list(range(1, 101))
    return {int(h[1]): text[h.end():headings[i+1].start() if i+1 < len(headings) else len(text)].strip() for i,h in enumerate(headings)}

def render():
    out = ['| Page | Opening “ | Closing ” | Straight " | Page-local paired spans (exact) | Unpaired marks |',
           '|---|---:|---:|---:|---|---|']
    p = pages()
    for n in range(26, 51):
        text = p[n]; marks = list(re.finditer('[“”"]', text))
        spans=[]; unpaired=[]; opened=None
        for match in marks:
            mark=match.group()
            if mark == '"':
                unpaired.append(f'ASCII at offset {match.start()}')
            elif mark == '“':
                if opened is not None: unpaired.append(f'“ at offset {opened}')
                opened=match.start()
            elif opened is None: unpaired.append(f'” at offset {match.start()}')
            else:
                spans.append(text[opened:match.end()]); opened=None
        if opened is not None: unpaired.append(f'“ at offset {opened}')
        spans = [s.replace('|', r'\|').replace('\n', '<br>') for s in spans]
        out.append(f'| {n} | {text.count("“")} | {text.count("”")} | {text.count(chr(34))} | '+ ('; '.join(spans) if spans else '—') + ' | ' + ('; '.join(unpaired) if unpaired else '—') + ' |')
    return '\n'.join(out)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
    generated=render()
    if args.check:
        content=FINDING.read_text(encoding='utf-8')
        expected=content.split(START,1)[1].split(END,1)[0].strip()
        if generated != expected: raise SystemExit('FAIL: generated table differs from finding')
        print('PASS: all 25 page-local delimiter counts and exact paired spans match finding')
    else: print(generated)
if __name__=='__main__': main()
