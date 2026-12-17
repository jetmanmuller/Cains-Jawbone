#!/usr/bin/env python3
"""600-char boundary screen, CJ-063; lexical rankings are discovery, not evidence."""
import re
from pathlib import Path
p=Path(__file__).resolve().parents[2]/'Cains_Jawbone_full_text.md'
s=p.read_text(); h=list(re.finditer(r'^## Page (\d+)\s*$',s,re.M))
assert [int(x[1]) for x in h]==list(range(1,101))
pages={int(x[1]):s[x.end():h[i+1].start() if i+1<len(h) else len(s)].strip() for i,x in enumerate(h)}
stop=set('that this with from have were been would could should there their them they when then into about only some what your which where while'.split())
def words(s): return set(re.findall(r'\b[a-z]{4,}\b',s.lower()))-stop
def rank(page,reverse=False):
 out=[]
 for j in range(1,101):
  if j==page: continue
  a,b=(j,page) if reverse else (page,j)
  hits=sorted(words(pages[a][-600:]) & words(pages[b][:600]))
  out.append((-len(hits),j,hits))
 return sorted(out)
quotes = [(86, 'quiet feet'), (86, 'poet’s lines'), (24, 'Of Cathleen, the daughter of Houlihan.'), (87, 'Of the old bold mate of Henry Morgan.'), (23, 'the heart’s delight'), (52, 'the mind’s feet'), (33, 'a box with his name on it'), (87, 'a loathsome mass of detestable putrescence'), (49, 'I always feel a bit dazed'), (80, 'Hospitality, when I came to consider it'), (88, 'mice were dancing on my little slab'), (64, 'that was the last day'), (89, 'it lay at that moment beneath my lips'), (37, 'Death’s clumsy fingered'), (8, 'Could I be developing a green-eyed streak?'), (90, 'It all seemed so fatuous.'), (71, 'But next day that religious fellow’s head drapery')]
for page,q in quotes: assert q in pages[page], (page,q)
if __name__=='__main__':
 for i in range(1,101): print('WINDOW',i,repr(pages[i][:600]),repr(pages[i][-600:]))
 for i in range(86,91):
  f=rank(i); print('FORWARD',i,repr(f))
  for j in sorted({x[1] for x in f[:2]}|({24,87} if i==86 else set())): print('REVERSE',j,repr(rank(j,True)))
