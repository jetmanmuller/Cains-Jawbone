#!/usr/bin/env python3
"""Bounded lexical discovery screen for P31; never a semantic completeness test.

Run python3 solving/scripts/CJ-098__twin__p31-screen.py --check
Outputs all 99 literal 600-character tails, both token sets, and matches.
"""
import hashlib
import re
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[2]
s=(root/'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
h=list(re.finditer(r'^## Page (\d+)\s*$',s,re.M))
assert [int(x[1]) for x in h]==list(range(1,101))
p={int(x[1]):s[x.end():h[i+1].start() if i+1<len(h) else len(s)].strip() for i,x in enumerate(h)}
reaction=re.compile(r'\b(?:impress\w*|affect\w*|surpris\w*|astonish\w*|startl\w*|shock\w*|amaze\w*|stun\w*|pleas\w*|mov(?:e|ed|ing)|admir\w*)\b',re.I)
group=re.compile(r'\b(?:others|they|their|them|both|all|we|us|everybody|everyone|women|men|company|people|she|he)\b',re.I)
rows=[]
for page,body in p.items():
 if page==31: continue
 tail=body[-600:]; a=sorted({x.lower() for x in reaction.findall(tail)}); b=sorted({x.lower() for x in group.findall(tail)})
 rows.append((page,a,b,tail))
hits=[n for n,a,b,_ in rows if a and b]
quotes=[(31,'The others did not seem similarly impressed.'),(15,'Alexander, the only noteworthy Pope of my native land, was demonstrably affected.'),(19,'I was rather astonished to hear him saying'),(26,'I realised that I was impressionable'),(30,'Excellent, my dear Watson.'),(32,'My job might prove him right.'),(33,'I had never seen him so moved.'),(42,'a little heart, mirabile dictu, were moving inside.'),(46,'But he was pleased in a way'),(59,'It pleasured me, however'),(75,'would not have been surprised')]
for n,q in quotes: assert q in p[n], (n,q)
if '--check' in sys.argv:
 assert len(rows)==99 and hits==[15,19,26,32,33,42,46,59,75],hits
 assert p[31].startswith(quotes[0][1]); print('PASS: 100 pages, 99 bounded tails, 9 double-family hits, 11 quote/page checks')
else:
 for n,a,b,tail in rows: print(f'P{n} reaction={a!r} group={b!r} tail={tail!r}')
 print('DOUBLE-HITS',hits)
 print('sha256(source)=',hashlib.sha256(s.encode()).hexdigest())
