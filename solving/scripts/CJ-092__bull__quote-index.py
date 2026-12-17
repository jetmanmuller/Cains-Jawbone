#!/usr/bin/env python3
"""Bounded page-local double-quote census, printed Pages 76–100.

--check verifies the finding's generated table and literal context evidence.
Default prints the table. No source edits, network, cross-page pairing or speech
inference. Offsets are zero-based Python characters within stripped page bodies.
"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
FINDING = ROOT / 'solving/findings/CJ-092__bull__quote-inventory.md'
START = '<!-- generated-index:start -->'
END = '<!-- generated-index:end -->'


def source_pages():
    text = (ROOT / 'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
    heads = list(re.finditer(r'^## Page (\d+)[ \t]*$', text, re.M))
    assert [int(h[1]) for h in heads] == list(range(1, 101))
    return {int(h[1]): text[h.end():heads[i+1].start() if i+1 < len(heads) else len(text)].strip()
            for i, h in enumerate(heads)}


def scan(body):
    """Match CJ-073's latest-opening convention; report anomalous marks explicitly."""
    pairs, unmatched = [], []
    opening = None
    for offset, char in enumerate(body):
        if char == '"':
            unmatched.append(('ASCII', offset))
        elif char == '“':
            if opening is not None:
                unmatched.append(('“', opening))
            opening = offset
        elif char == '”':
            if opening is None:
                unmatched.append(('”', offset))
            else:
                pairs.append((opening, offset + 1, body[opening:offset+1]))
                opening = None
    if opening is not None:
        unmatched.append(('“', opening))
    return pairs, sorted(unmatched, key=lambda m: m[1])


def escape(text):
    return text.replace('|', r'\|').replace('\n', '<br>')


def render(pages):
    rows = ['| Page | Opening “ | Closing ” | Straight " | Paired spans (exact, delimiters included) | Pair offsets [start,end) | Unmatched marks |',
            '|---|---:|---:|---:|---|---|---|']
    for n in range(76, 101):
        body = pages[n]
        pairs, unmatched = scan(body)
        spans = '; '.join(escape(q) for _, _, q in pairs) or '—'
        offsets = '; '.join(f'[{a},{b})' for a, b, _ in pairs) or '—'
        marks = '; '.join(f'{m} at {o}' for m, o in unmatched) or '—'
        rows.append(f'| {n} | {body.count("“")} | {body.count("”")} | {body.count(chr(34))} | {spans} | {offsets} | {marks} |')
    return '\n'.join(rows)


CONTEXT = {
    76: ['I could not help recalling old Lord Pentarry and his minion.', 'he had said'],
    80: ['I wanted to do my best for this hopeful newcomer.', 'I said.'],
    89: ['I asked.', 'he answered.'],
    96: ['The whole business reminds me of the time', 'the Padre said to me',
         'I had been reading him my Ode on the Intimations of Immorality in Early Childhood.'],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    # Synthetic checks: unmatched opening/closing, repeated opening and ASCII.
    assert scan('“x”') == ([(0, 3, '“x”')], [])
    assert scan('” “') == ([], [('”', 0), ('“', 2)])
    assert scan('“a“b”') == ([(2, 5, '“b”')], [('“', 0)])
    assert scan('"x"') == ([], [('ASCII', 0), ('ASCII', 2)])
    pages = source_pages()
    for n, spans in CONTEXT.items():
        for quote in spans:
            assert quote in pages[n], (n, quote)
    counts = {n: len(scan(pages[n])[0]) for n in range(76, 101) if scan(pages[n])[0]}
    assert counts == {76: 1, 80: 1, 89: 2, 96: 1}, counts
    assert all(not scan(pages[n])[1] for n in range(76, 101))
    if args.check:
        finding = FINDING.read_text(encoding='utf-8')
        assert finding.count(START) == finding.count(END) == 1
        assert finding.split(START)[1].split(END)[0].strip() == render(pages)
        print('PASS: 25 pages; 5 literal page-local pairs on Pages 76,80,89,96; '
              'zero unmatched curly/ASCII marks; offsets/table and 9 context spans checked.')
    else:
        print(render(pages))


if __name__ == '__main__':
    main()
