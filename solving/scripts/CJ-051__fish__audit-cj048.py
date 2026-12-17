#!/usr/bin/env python3
"""Independent source/page and boundary-ranking reproduction for CJ-048."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'Cains_Jawbone_full_text.md'
ATT = ROOT / 'solving/attempts/CJ-048__josh__20261216.md'
FIND = ROOT / 'solving/findings/CJ-048__josh__bounded-pilot-result.md'
DOS = ROOT / 'solving/findings/CJ-048__josh__boundary-windows.txt'
STOP = set('that this with from have were been would could should there their them they when then into about only some'.split())

def main():
    text=SRC.read_text(encoding='utf-8')
    h=list(re.finditer(r'^## Page (\d+)\s*$', text, re.M))
    pages={int(x.group(1)):text[x.end():h[i+1].start() if i+1<len(h) else len(text)].strip() for i,x in enumerate(h)}
    assert list(sorted(pages)) == list(range(1,101))
    quotes=[]
    for path in (ATT,FIND):
        t=path.read_text(encoding='utf-8')
        # Citation forms used in attempt prose and evidence tables.
        quotes += [(path.name,int(n),q) for n,q in re.findall(r'\bP(\d+)(?:\s+(?:opens|closes|says|ends|describes|mentions|later says))?:?\s*`([^`]+)`',t)]
        quotes += [(path.name,int(n),q) for n,q in re.findall(r'^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|',t,re.M)]
    bad=[(f,n,q) for f,n,q in quotes if n not in pages or q not in pages[n]]
    assert not bad, bad
    heads={n:p[:600] for n,p in pages.items()}; tails={n:p[-600:] for n,p in pages.items()}
    assert all(len(x)==600 for x in heads.values()) and all(len(x)==600 for x in tails.values())
    def toks(s): return set(re.findall(r'[a-z]{4,}',s.lower()))-STOP
    expected=[]
    # Independently regenerate the ranked score rows represented in dossier.
    for label, fixeds, rev in [('FORWARD',range(51,56),False),('REVERSE',(2,13,15,32,34,42,49,53,54,57,70,79),True)]:
        for fixed in fixeds:
            scored=[]
            for other in pages:
                if other==fixed: continue
                a,b=(other,fixed) if rev else (fixed,other)
                scored.append((len(toks(tails[a]) & toks(heads[b])),other))
            scored.sort(key=lambda z:(-z[0],z[1]))
            expected += [f'{a} / {b}: overlap={score}' if not rev else f'{b} / {a}: overlap={score}' for score,a in scored]
    dossier=DOS.read_text(encoding='utf-8')
    # Compare every ranked pair/score, independent of header and window formatting.
    rows=re.findall(r'^(\d+) / (\d+): overlap=(\d+)$',dossier,re.M)
    got=[(int(a),int(b),int(s)) for a,b,s in rows]
    want=[]
    for fixeds,rev in ((range(51,56),False),((2,13,15,32,34,42,49,53,54,57,70,79),True)):
        for fixed in fixeds:
            vals=[]
            for other in pages:
                if other==fixed: continue
                a,b=(other,fixed) if rev else (fixed,other)
                vals.append((len(toks(tails[a])&toks(heads[b])),other))
            vals.sort(key=lambda x:(-x[0],x[1]))
            want += [(other,fixed,score) if rev else (fixed,other,score) for score,other in vals]
    assert got==want, f'rank/score discrepancy: {len(got)} vs {len(want)}; first diff {next(((i,x,y) for i,(x,y) in enumerate(zip(got,want)) if x!=y),None)}'
    assert len(quotes)==23 and len(got)==1683
    print(f'PASS: 100 printed page sections; {len(quotes)} page-labelled quote assertions; 200 exact 600-character windows; {len(got)} ranked pair/score rows independently reproduced (495 forward + 1,188 reverse).')
if __name__=='__main__': main()
