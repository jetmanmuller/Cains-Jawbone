#!/usr/bin/env python3
"""Independent character-position scan of CJ-160's frozen wordform census."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
source = (ROOT / 'Cains_Jawbone_full_text.md').read_bytes()
dossier = json.loads((ROOT / 'solving/findings/CJ-160__sam__weather-words.json').read_text(encoding='utf-8'))
finding = (ROOT / 'solving/findings/CJ-160__sam__weather-census.md').read_text(encoding='utf-8')
forms = ('rain rains rained raining rainy snow snows snowed snowing snowy wind winds windy '
         'storm storms stormy fog foggy mist misty frost frosty thunder lightning sunshine '
         'cloud clouds cloudy hail hailed hailing').split()
pinned = '5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad'
checks = 0

def check(condition, why):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(why)

check(hashlib.sha256(source).hexdigest() == pinned == dossier['source_sha256'], 'source SHA')
check(dossier['forms'] == forms and len(forms) == len(set(forms)) == 31, 'forms list')
# Independent line-wise page parser; body includes blank line after heading.
pages = {}
current = None
for line in source.decode('utf-8').splitlines(keepends=True):
    if line.startswith('## Page ') and line.rstrip('\r\n')[8:].isdigit():
        number = int(line.rstrip('\r\n')[8:])
        check(number not in pages, f'duplicate heading {number}')
        pages[number] = ''
        current = number
    elif current is not None:
        pages[current] += line
check(list(pages) == list(range(1,101)), 'ordered unique headings')
check(all(p.strip() for p in pages.values()), 'nonempty page bodies')

# Explicitly check both ASCII boundary characters. Python IGNORECASE is used
# only for literal string equality, including its Unicode special cases; no
# author regex, word boundary, or author parser is imported.
def is_ascii_letter(c):
    return bool(c) and ('a' <= c <= 'z' or 'A' <= c <= 'Z')

hits = []
for page, body in pages.items():
    for i in range(len(body)):
        if i and is_ascii_letter(body[i-1]):
            continue
        for word in forms:
            end = i + len(word)
            if end > len(body) or (end < len(body) and is_ascii_letter(body[end])):
                continue
            token = body[i:end]
            if re.fullmatch(re.escape(word), token, flags=re.IGNORECASE) is None:
                continue
            lo, hi = max(0, i-40), min(len(body), end+40)
            hits.append({'page': page, 'start': i, 'end': end, 'token': token,
                         'context_start': lo, 'context_end': hi, 'context': body[lo:hi]})
check(hits == dossier['hits'], 'independent full hit/offset/context comparison')
check(dossier['page_count'] == len(pages) == 100, 'page count')
check(dossier['hit_count'] == len(hits) == 15, 'hit count')
check(dossier['page_hit_count'] == len({h['page'] for h in hits}) == 12, 'hit page count')
# Independently check each displayed evidence quotation in its original page
# and in the corresponding hit's context, retaining duplicate pages/order.
rows = re.findall(r'^\| (\d+) \| “([^”]+)” \|$', finding, flags=re.M)
check(len(rows) == len(hits), 'finding evidence table count')
for (page, quote), hit in zip(rows, hits):
    check(int(page) == hit['page'], f'table page {page}')
    check(quote in pages[int(page)] and quote in hit['context'], f'table quote {page}: {quote}')
    check(pages[int(page)][hit['start']:hit['end']] == hit['token'], 'token offset')
    check(pages[int(page)][hit['context_start']:hit['context_end']] == hit['context'], 'context offsets')
print(f'CJ-164 independent audit: {checks} checks, 0 failures; 31 forms, 100 pages, 15 hits, 12 pages')
