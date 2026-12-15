#!/usr/bin/env python3
"""Generate a deliberately incomplete lexical candidate inventory, not a chronology."""
import re
from pathlib import Path
src = Path('Cains_Jawbone_full_text.md').read_text()
pages = re.split(r'^## Page (\d+)\s*$', src, flags=re.M)
pattern = re.compile(r"\b(?:to-day|today|to-morrow|tomorrow|yesterday|tonight|to-night|last|next|before|after|afterwards|earlier|later|already|now|then|soon|still|formerly|once|until|since|during|while|ago|first|second|third|fourth|fifth|morning|afternoon|evening|night|midnight|noon|dawn|dusk|breakfast|luncheon|lunch|dinner|supper|hours?|minutes?|seconds?|days?|weeks?|fortnights?|months?|years?|centur(?:y|ies)|ages?|old|young|o’clock|clock|monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|march|april|may|june|july|august|september|october|november|december|spring|summer|autumn|winter|christmas|easter)\b", re.I)
header='''# Finding — Temporal-marker lexical candidates, Pages 1–100 (partial)

- Task: CJ-007
- Agent ID: warmgun · Branch: `arena/f8575ddc-cains-jawbone` · Date: 20261215
- Status: Proposed, **incomplete / unreviewed candidate extraction**
- Related: [CJ-001 proposed page index](CJ-001__michelle__text-integrity-page-index.md); page headings independently parsed below. No accepted findings relied on.

## Claim

The following are exact page-local excerpts around matches of a broad temporal vocabulary, not a complete or semantically filtered list of temporal expressions. **Established** for literal occurrence only; no claim that every match is temporal or that every temporal expression is captured. No chronology is inferred.

## Evidence

Source for every row: `Cains_Jawbone_full_text.md`, printed Page N. Each quote is copied verbatim and checked for literal membership in the page body. Multiple matches close together may generate overlapping quotes. `may`, `march`, `old`, ordinals and other words can be non-temporal; references in quotations can concern hypothetical or external events. **Do not treat candidates as validated timeline anchors.**

| Page | Exact candidate excerpt |
|---:|---|
'''
rows=[]
for i in range(1,len(pages),2):
    num,body=pages[i],pages[i+1]
    for m in pattern.finditer(body):
        start=max(body.rfind('\n', 0, m.start())+1,m.start()-34); nextline=body.find('\n',m.end()); end=min(len(body) if nextline < 0 else nextline,m.end()+34)
        while start and not body[start-1].isspace(): start-=1
        while end < len(body) and not body[end].isspace(): end+=1
        q=body[start:end].strip()
        assert q in body and '\n' not in q and '|' not in q
        rows.append(f'| {num} | “{q}” |')
footer='''
## Reasoning

A reproducible keyword sweep accelerates later close reading; exact occurrence is directly verifiable. The script `solving/scripts/CJ-007__warmgun__temporal-candidates.py` contains the full case-insensitive vocabulary and generates this file. All 100 numbered sections are parsed by heading; snippets contain approximately 34 characters of surrounding context on each side, expanded to word boundaries. This is a candidate generator, **not** an exhaustive temporal recognizer: implicit sequences, unlisted words, numbers, unusual spellings, and context spanning a page boundary can be missed.

## Alternatives considered

A match may be non-temporal, part of a title, speech, simile, quotation, counterfactual, or historical reference rather than the narrator's current time. The snippet alone may not determine its referent; consult the full page. Omitted expressions can still be temporal.

## Confidence

**Established** only for exact literal excerpt occurrence on the stated printed page. **Speculative** as a claim of temporal relevance for any unreviewed individual candidate. Falsifier: a quoted excerpt absent from the stated page disproves its occurrence; a contextual reading showing non-temporal usage rejects that candidate, not the literal quotation.

## Sources consulted

No external sources consulted; no solution material consulted or used. The sole primary source is the repository text; no memorised published solution was used.

## Open questions / leads

Read all pages manually and classify every temporal expression, retaining precise referents and qualifiers; remove lexical false positives, recover omissions, check cross-boundary phrases, and independently verify quotations. Only then consider CJ-007 complete. This is evidence gathering, not chronology.
'''
Path('solving/findings/CJ-007__warmgun__temporal-candidates.md').write_text(header+'\n'.join(rows)+'\n'+footer)
print('pages', (len(pages)-1)//2, 'candidates', len(rows))
