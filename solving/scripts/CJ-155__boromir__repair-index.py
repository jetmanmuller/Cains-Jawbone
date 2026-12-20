#!/usr/bin/env python3
"""Build/check bounded CJ-134 successor; no semantic completeness assertion."""
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORIGINAL = ROOT / 'solving/findings/CJ-134__jupiter__narrator-index-data.json'
DATA = ROOT / 'solving/findings/CJ-155__boromir__narrator-index-data.json'
INDEX = ROOT / 'solving/findings/CJ-155__boromir__narrator-index.md'
SOURCE = ROOT / 'Cains_Jawbone_full_text.md'
ORIGINAL_SHA = 'd924b2223b0f80a964532c430ba444b2c7d593c1d7a3811f6ffb455af838100c'
SOURCE_SHA = '5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad'
REMOVALS = {
    36: ('QUOTE-I', 'Your good uncle, whom you count the father of your fortune, longed for this alliance.'),
    41: ('QUOTE-I', 'Then I remembered Henry’s favourite quotation :'),
    44: ('BODY', 'Hodge, in the luxury of his first St. Bruno, kept on exacerbating the corner of my eye by fingering his sebaceous arrangement.'),
    49: ('QUOTE-I', 'I echoed the words of the poet :'),
    65: ('QUOTE-I', 'All women become like their mothers. That is their tragedy. No man does. That’s his.'),
    86: ('QUOTE-I', 'I found myself thinking with a strange weakness of the poet’s lines :'),
    87: ('QUOTE-I', 'Of the old bold mate of Henry Morgan.'),
}
ADDITION = {
    'cat': 'QUOTE-I', 'layer': 'quotation',
    'quote': 'No more by thee my steps shall be for ever and for ever.',
    'note': 'Possible embedded/allusive verse: first-person possessive “my”; literary layer is uncertain, and an ordinary narrator-prose reading remains possible. No external source identification.',
    'strength': 'weak',
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def corrected():
    assert sha(ORIGINAL) == ORIGINAL_SHA, 'original data changed; manual review needed'
    assert sha(SOURCE) == SOURCE_SHA, 'source fingerprint changed'
    data = json.loads(ORIGINAL.read_text(encoding='utf-8'))
    for page, (cat, quote) in REMOVALS.items():
        entries = data['pages'][str(page)]['entries']
        hits = [i for i, e in enumerate(entries) if e['cat'] == cat and e['quote'] == quote]
        assert len(hits) == 1, f'Page {page}: original row not unique'
        entries.pop(hits[0])
    data['pages']['60']['entries'].append(ADDITION)
    data['meta']['task'] = 'CJ-155'
    data['meta']['agent'] = 'boromir'
    data['meta']['date'] = '20261220'
    data['meta']['entry_count'] = 510
    data['meta']['repair_of'] = 'CJ-134; bounded to CJ-136 explicit challenge, not a complete semantic re-audit'
    assert sum(len(p['entries']) for p in data['pages'].values()) == 510
    return data


def render_index(mod):
    preamble = '''# Successor page-local index — bounded CJ-155 repair

- Task CJ-155 · boromir · 20261220 · status Proposed, not independently verified.
- Supersedes the CJ-134 **data and page-entry table for the seven explicit
  removals and one addition only**; original finding/data remain available.
  See [repair finding](CJ-155__boromir__challenge-repair.md) for details.
- The 510 entries include 509 unchanged inherited entries; their categories,
  notes, page-level tense and first-person flags remain Proposed, not validated
  or endorsed by this repair. No completeness or identity conclusion is made.
- Page 60's QUOTE-I literary-layer classification is Possible, not established.
- Every quoted excerpt below is literal on its printed page in
  `Cains_Jawbone_full_text.md`. Notes are inherited from CJ-134 except the
  Page 60 addition; they may include hypotheses or out-of-scope echoes and
  are not accepted here. Original definitions and method: [CJ-134](CJ-134__jupiter__narrator-attribute-index.md).

## Evidence: page sections

'''
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert mod.render(None) == 0
    return preamble + out.getvalue()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    expected = corrected()
    encoded = json.dumps(expected, ensure_ascii=False, indent=1) + '\n'
    if args.check:
        assert DATA.read_text(encoding='utf-8') == encoded, 'successor data differs from bounded transformation'
    else:
        DATA.write_text(encoded, encoding='utf-8')
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location('cj134_checker', ROOT / 'solving/scripts/CJ-134__jupiter__narrator-index.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.DATA = DATA
    # Author checker verifies all page-level quotes, vocabularies, counts, and frozen censuses.
    assert mod.check(None) == 0
    index = render_index(mod)
    if args.check:
        assert INDEX.read_text(encoding='utf-8') == index, 'successor index differs from rendered data'
        print('CJ-155: exact seven removals and one addition; 510 entries, 100 page sections, complete rendered index verified')
    else:
        INDEX.write_text(index, encoding='utf-8')
        print('Wrote successor data and index')

if __name__ == '__main__':
    main()
