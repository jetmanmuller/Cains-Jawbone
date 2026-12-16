"""From repository root: print literal windows and ranked lexical controls."""
import re
from pathlib import Path
parts = re.split(r'^## Page (\d+)\s*$', Path('Cains_Jawbone_full_text.md').read_text(), flags=re.M)
p = {int(k):v.strip() for k,v in zip(parts[1::2], parts[2::2])}
assert list(p)==list(range(1,101))
def words(s):
    return set(re.findall(r'\b[a-z]{4,}\b',s.lower()))
def rank(i, reverse=False):
    rows=[]
    for j in p:
        if i==j: continue
        a,b=(j,i) if reverse else (i,j)
        hits=words(p[a][-220:]) & words(p[b][:220])
        rows.append((-len(hits),j,sorted(hits)))
    return sorted(rows)
for i,s in p.items(): print(i,repr(s[:220]),repr(s[-220:]))
for i in range(56,61):
    r=rank(i)
    j=r[0][1]
    print('seed',i,repr(p[i][-220:]),r[:2],repr(p[j][:220]))
    t=rank(j,True)
    k=next(x for _,x,_ in t if x!=i)
    print('reverse',j,t[:2],k,repr(p[k][-220:]))
    print(r,t)
