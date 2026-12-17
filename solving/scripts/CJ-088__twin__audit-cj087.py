#!/usr/bin/env python3
"""Independent check of CJ-033 display and CJ-087 repair (no author imports)."""
from pathlib import Path
from collections import Counter
import re
root=Path(__file__).resolve().parents[2]
s=(root/'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
h=list(re.finditer(r'^## Page (\d+)\s*$',s,re.M))
assert [int(m[1]) for m in h]==list(range(1,101))
pages={int(m[1]):s[m.end():h[i+1].start() if i+1<len(h) else len(s)].strip() for i,m in enumerate(h)}
original=(root/'solving/attempts/CJ-033__zoe__20261216.md').read_text()
table=original.split('## Evidence per link',1)[1].split('## Non-adjacency relations',1)[0]
displays=[(30,'Can she be guilty?'),(30,'But the leopard’s eyes do not bat a blink.'),(31,'The others did not seem similarly impressed.'),(32,'My job might prove him right'),(26,'He asked me about Ben Wade, hitherto merely mutely unemployed, and of course I said the right thing.'),(37,'Death’s clumsy fingered, that was the really frightful thing : I had seen them...'),(23,'I hate seeing things like this in the paper.'),(27,'one morning on which I had wanted to go out for a walk.'),(36,'on the morning after I had introduced him to the person most concerned'),(28,'I found myself by that one of the windows...'),(28,'You might not hear of her again.'),(33,'He was picking round among all she had left behind...'),(96,'Now I think I will try a cup...'),(29,'I felt I ought to be drawing towards a close ; but one never knew.'),(35,'For this time being, Henry was drawing towards a close. I was not sorry.')]
actual=re.findall(r'`([^`]+)`',table)
assert Counter(actual)==Counter(q for _,q in displays), (actual,displays)
assert len(displays)==15 and len({q for _,q in displays})==15
for page,q in displays:
    if q.endswith('...'): assert q not in pages[page] and q[:-3] in pages[page],(page,q)
    else: assert q in pages[page],(page,q)
expanded=[(28,'I found myself by that one of the windows which overlooked the stone broach spire'),(33,'He was picking round among all she had left behind and found a box with his name on it.'),(37,'Death’s clumsy fingered, that was the really frightful thing : I had seen them, beneath a debonair smile, fumbling so long about their business.'),(96,'Now I think I will try a cup of what they insolently call Golden Tips, a find young Tippy Tea.')]
for page,q in expanded: assert q in pages[page]
repair=(root/'solving/findings/CJ-087__ram__repair-cj033.md').read_text()
rows=re.findall(r'^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|',repair,re.M)
assert len(rows)==10
for page,q in rows: assert q in pages[int(page)],(page,q)
addendum=(root/'solving/attempts/CJ-087__ram__20261217.md').read_text()
addendum_table=addendum.split('## Corrected evidence for seed 30',1)[1].split('## Reasoning summary',1)[0]
addendum_spans=[(30,'Then I try her out'),(30,'But the leopard’s eyes do not bat a blink.'),(30,'Can she be guilty?'),(31,'The others did not seem similarly impressed.'),(31,'duet by rill and corncrake'),(32,'My job might prove him right.')]
assert Counter(re.findall(r'`([^`]+)`',addendum_table))==Counter(q for _,q in addendum_spans)
for page,q in addendum_spans: assert q in pages[page]
for term,expected in [('similarly impressed',[31]),('the others did not seem',[31]),('can she be guilty',[30]),('do not bat a blink',[30])]:
    assert [n for n,p in pages.items() if term in p.lower()]==expected
assert pages[30].endswith('Can she be guilty?')
assert pages[31].startswith('The others did not seem similarly impressed.')
assert pages[32].endswith('My job might prove him right.')
print('PASS: 15 original table spans (11 literal/4 ellipsized), 4 full expansions, 10 repair evidence spans, 6 addendum table spans, 4 scoped censuses and 3 boundaries')
