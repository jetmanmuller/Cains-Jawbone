#!/usr/bin/env python3
"""Reproduce the CJ-151 bounded page-initial lexical census."""
import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'Cains_Jawbone_full_text.md'
FINDING = ROOT / 'solving/findings/CJ-151__boromir__opening-words.md'
FLAGS = frozenset('he she it they him her them his hers its their theirs this that these those'.split())
HEADING = re.compile(r'^## Page (\d+)\s*$', re.MULTILINE)
WORD = re.compile(r'[^\W\d_]+', re.UNICODE)


def render():
    raw = SOURCE.read_bytes()
    text = raw.decode('utf-8')
    heads = list(HEADING.finditer(text))
    assert [int(h.group(1)) for h in heads] == list(range(1, 101)), 'missing, duplicate or out-of-order headings'
    rows = []
    for i, h in enumerate(heads):
        body = text[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].lstrip()
        m = WORD.search(body)
        assert m and not any(c.isalpha() for c in body[:m.start()])
        # Exact contiguous excerpt, stopping at a newline or 60 code points.
        excerpt = body[:60].split('\n', 1)[0]
        assert excerpt and excerpt in body and m.group() in excerpt
        rows.append((i + 1, m.group(), excerpt, m.group().lower() in FLAGS))
    selected = [str(n) for n, word, quote, flag in rows if flag]
    output = '''# Finding — page-opening first lexical words

- Task: CJ-151 · Agent: boromir · Branch: arena/9799eb53-cains-jawbone · 20261220
- Status: Accepted mechanically as AF-CJ-151; no interpretive result.
- Related: AF-CJ-001 accepted page index; CJ-138 proposed opening rubric (different, interpretive scope).

## Claim

**Established (mechanical):** the table lists the first alphabetic run after each
printed page heading and the exact first up-to-60-character line fragment from
that page body. A fixed, case-insensitive lexical flag selects pages: ''' + ', '.join(selected) + '''.
This is a string filter, not a pronoun-use or antecedent classification.

## Evidence

Source throughout: `Cains_Jawbone_full_text.md`, Page N. Excerpts are exact,
contiguous, starting at the first non-whitespace body character; truncation is
not represented as source text. `yes` means exact case-folded membership in the
fixed set, not a grammatical judgement.

| Page | First alphabetic run | Opening excerpt | Flag |
|---:|---|---|---|
'''
    for n, word, excerpt, flag in rows:
        output += f'| {n} | {word} | {excerpt.replace(chr(124), "&#124;")} | {"yes" if flag else "no"} |\n'
    output += '''
## Reasoning

The reproduction script recognizes exactly `## Page N` headings in sequence
1–100, takes the body up to the next heading, and finds the first Unicode
alphabetic run using Python regex `[^\\W\\d_]+`. It strips leading whitespace
only; punctuation, quotes and markup are not silently removed from excerpts.
The fixed case-insensitive flag list is `he she it they him her them his hers
its their theirs this that these those`. A word is an alphabetic run, so
apostrophes and hyphens end it; this is not linguistic tokenization. The last
page body extends to end-of-file. Each excerpt is an exact prefix, limited to
60 Unicode code points and stopped at the first newline.

Source SHA-256: `''' + hashlib.sha256(raw).hexdigest() + '''`.
`python3 solving/scripts/CJ-151__boromir__opening-words.py --check` re-extracts
all rows, checks headings and literal excerpts, and compares this entire finding
to its rendered output. The source fingerprint is included in that comparison.

## Alternatives considered

Other word/token definitions and wider opening windows would give different
results. A flagged word might have an expletive, deictic, possessive or other
function; a non-flagged opening may contain such words later. No inference
about a referent, continuity, or presupposition follows from the flag.

## Confidence

Established for this exact mechanical definition only. Falsifier: a source
heading missing or duplicated, an excerpt not equal to its body prefix, a word
not the first alphabetic run, a flag inconsistent with the fixed set, or a
reproduction mismatch. No classification is claimed.

## Sources consulted

Only the repository primary text and repository findings were used; no external
sources or solution material were consulted, and no remembered solution used.

## Verification

Author-self mechanical acceptance under Step 5e path 1, using the committed
reproduction script; independent interpretive verification not asserted.

## Open questions / leads

The filter does not inspect subsequent words or identify grammatical function.
Any contextual analysis is a separate claimed task.
'''
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = render()
    if args.check:
        actual = FINDING.read_text(encoding='utf-8')
        marker = '## Verification (independent audit)'
        generated, separator, verification = actual.partition(marker)
        assert generated.rstrip('\n') == output.rstrip('\n'), 'finding differs from regenerated output'
        assert separator and verification.strip(), 'independent verification block missing or empty'
        print('CJ-151: 100 headings, 100 exact opening excerpts, finding and independent verification block verified')
    else:
        FINDING.write_text(output, encoding='utf-8')
        print('Wrote', FINDING)

if __name__ == '__main__':
    main()
