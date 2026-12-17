#!/usr/bin/env python3
"""Verify exact evidence for CJ-074's three bounded context classifications.

These assertions verify occurrences/framing order, not interpretive labels,
speaker identities, a speech census or page ordering. No generated files/network.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
source = (ROOT / 'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')

def page(n):
    match = re.search(rf'^## Page {n}[ \t]*\n(.*?)(?=^## Page [0-9]+[ \t]*$|\Z)',
                      source, re.M | re.S)
    assert match, n
    return match[1].strip()

QUOTES = {
    9: ['“Let us work while it is yet Day ; for the Knight cometh when no man can work.”'],
    12: ['“Ah, are you digging on my grave?”'],
    14: ['“Are you going to leave everything to me?”',
         '“You must do just as you think fit, May.”'],
}
CONTEXT = {
    9: ['I remembered that', 'a tactless hand had left on the blackboard'],
    12: ['I became a trifle abstracted.',
         'He might answer to the same name as the man who sang',
         'I suddenly remembered the words of the poet'],
    14: ['My ears were becoming attuned', 'what the woman was saying',
         'she asked', 'he answered',
         'there came a pause during which both seemed busy with their thoughts.'],
}
for n in QUOTES:
    body = page(n)
    for text in QUOTES[n] + CONTEXT[n]:
        assert text in body, (n, text)
    # Make the local framing transparent without reclassifying it mechanically.
    assert [body.index(q) for q in QUOTES[n]] == sorted(body.index(q) for q in QUOTES[n])
    print(f'Page {n}: {len(QUOTES[n])} exact delimited span(s), '
          f'{len(CONTEXT[n])} exact context span(s)')
assert page(9).index(CONTEXT[9][0]) < page(9).index(CONTEXT[9][1]) < page(9).index(QUOTES[9][0])
assert page(12).index(CONTEXT[12][1]) < page(12).index(QUOTES[12][0]) < page(12).index(CONTEXT[12][2])
b = page(14)
assert b.index(CONTEXT[14][1]) < b.index(QUOTES[14][0]) < b.index(CONTEXT[14][2]) < b.index(CONTEXT[14][3]) < b.index(QUOTES[14][1]) < b.index(CONTEXT[14][4])
print('PASS: 4 exact delimited spans and 10 exact contextual spans; local framing order checked.')
