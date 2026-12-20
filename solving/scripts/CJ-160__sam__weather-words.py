#!/usr/bin/env python3
"""Frozen case-insensitive wordform census, not a weather/event detector.

Run --write to regenerate the committed JSON, --check to compare it byte for
byte with a fresh source scan. Offsets count Unicode code points in the page
body after its heading newline; context is an exact 40-character flank slice.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'Cains_Jawbone_full_text.md'
DOSSIER = ROOT / 'solving/findings/CJ-160__sam__weather-words.json'
SHA = '5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad'
WORDS = ('rain','rains','rained','raining','rainy','snow','snows','snowed',
         'snowing','snowy','wind','winds','windy','storm','storms','stormy',
         'fog','foggy','mist','misty','frost','frosty','thunder','lightning',
         'sunshine','cloud','clouds','cloudy','hail','hailed','hailing')
# ASCII alphabetic lookarounds are intentional; case-insensitive exact words,
# not stemming. Hyphenated compounds count when the listed word occurs.
PATTERN = re.compile(r'(?<![A-Za-z])(?:' + '|'.join(WORDS) + r')(?![A-Za-z])', re.I)
HEADINGS = re.compile(r'^## Page ([0-9]+)\r?\n', re.M)


def generate():
    raw = SOURCE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError('source hash differs from pinned text')
    text = raw.decode('utf-8')
    headings = list(HEADINGS.finditer(text))
    nums = [int(m.group(1)) for m in headings]
    if nums != list(range(1, 101)):
        raise ValueError('expected exactly the consecutive headings 1–100')
    hits = []
    for i, heading in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        body = text[heading.end():end]
        if not body.strip():
            raise ValueError(f'empty page {i + 1}')
        for match in PATTERN.finditer(body):
            lo, hi = max(0, match.start()-40), min(len(body), match.end()+40)
            context = body[lo:hi]
            assert body[match.start():match.end()] == match.group()
            assert context[match.start()-lo:match.end()-lo] == match.group()
            hits.append({'page': nums[i], 'start': match.start(), 'end': match.end(),
                         'token': match.group(), 'context_start': lo, 'context_end': hi,
                         'context': context})
    return {'source_sha256': SHA, 'offset_unit': 'Unicode code points from page body',
            'matching': 'case insensitive; ASCII-letter lookarounds; exact listed forms',
            'forms': list(WORDS), 'page_count': len(headings), 'hit_count': len(hits),
            'page_hit_count': len({h['page'] for h in hits}), 'hits': hits}


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = generate()
    rendered = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if args.write:
        DOSSIER.write_text(rendered, encoding='utf-8')
    elif DOSSIER.read_text(encoding='utf-8') != rendered:
        raise SystemExit('FAIL: dossier differs from freshly generated census')
    print(f"PASS: {data['page_count']} pages, {data['hit_count']} hits, {data['page_hit_count']} pages with hits")


if __name__ == '__main__':
    main()
