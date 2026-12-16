#!/usr/bin/env python3
"""Reproducible lexical candidate search for the CJ-028 Pages 16–20 pilot.
Lexical overlap is a discovery aid only; it does not infer page order."""
from __future__ import annotations
import math, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
OUT=ROOT/'solving/findings/CJ-028__mrpresident__boundary-audit.txt'
STOP=set('''a an the and or but if as of to in on at by for from with into about over under before after then than that this these those it its is was were be been being have has had do did can could would should will may might must not no nor so very i me my we us our he him his she her hers they them their you your who whom what which when where why how all any each every some more most much such same other another own only also just even still again there here now'''.split())
CHECKS={
16:["Should I make an effort and go back to Henry? He was ready to love. That at least was obvious."],
17:["She is very beautiful. Why should I think her beauty somewhat sinister? Because, perhaps, marriage is in the air?"],
18:["I have never met any really wicked person before. I feel rather frightened. I am so afraid he will look just like every one else."],
19:["Usually he just said William Sydney Porter, which I offended ; but then he said something much worse."],
20:["We have circled and circled till we have arrived home again, we two."],
26:["The girl had left Henry by this time, thank God."],
87:["My guest has, I think, a Byzantine beauty, as of a golden snake."],
34:["It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it."],
48:["I had always thought that Tate essentially meant sugar."],
25:["After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue.", "they had, in the words of the old song, gone the same way home."],
}
def parse(text):
 p=re.split(r'(?m)^## Page (\d+)\s*$',text)
 pages={int(p[i]):' '.join(p[i+1].split()) for i in range(1,len(p),2)}
 if set(pages)!=set(range(1,101)): raise SystemExit('expected exactly printed Pages 1–100')
 return pages
def sents(t): return [x.strip() for x in re.split(r'(?<=[.!?])\s+',t) if x.strip()]
def toks(t): return [x.lower() for x in re.findall(r"[A-Za-z’'-]+",t) if len(x)>2 and x.lower() not in STOP]
def main():
 pages=parse(SOURCE.read_text(encoding='utf-8'))
 errors=[(p,q) for p,qs in CHECKS.items() for q in qs if q not in pages[p]]
 if errors: raise SystemExit(f'quote/page mismatch: {errors!r}')
 starts={n:sents(pages[n])[:3] for n in pages}; ends={n:sents(pages[n])[-3:] for n in pages}
 ht={n:toks(' '.join(starts[n])) for n in pages}; et={n:toks(' '.join(ends[n])) for n in pages}
 hdf=Counter(x for v in ht.values() for x in set(v)); edf=Counter(x for v in et.values() for x in set(v))
 out=['CJ-028 boundary dossier — Cains_Jawbone_full_text.md only','All printed-page starts/ends; IDF lexical ranking is only candidate discovery.','']
 for n in pages: out += [f'PAGE {n:02d} START: {starts[n][0]}',f'         END:   {ends[n][-1]}']
 for seed in range(16,21):
  rank=[]
  for target in pages:
   if target==seed:continue
   ov=set(et[seed])&set(ht[target])
   if ov:rank.append((sum(math.log(101/(hdf[w]+1)) for w in ov),target,sorted(ov)))
  out += [f'\nFORWARD — seed {seed} last-three-sentence tokens vs other page first-three-sentence tokens']
  for score,target,ov in sorted(rank,key=lambda x:(-x[0],x[1]))[:15]:out.append(f'Page {target:02d} score={score:.3f} overlap={",".join(ov)} START: {" ".join(starts[target])}')
 candidates={16:26,17:87,18:34,19:48,20:25}
 for seed,target in candidates.items():
  rank=[]
  for pred in pages:
   if pred==target:continue
   ov=set(ht[target])&set(et[pred])
   if ov:rank.append((sum(math.log(101/(edf[w]+1)) for w in ov),pred,sorted(ov)))
  out += [f'\nREVERSE — illustrative candidate Page {target} opening vs all page endings (seed {seed})']
  for score,pred,ov in sorted(rank,key=lambda x:(-x[0],x[1]))[:10]:out.append(f'Page {pred:02d} score={score:.3f} overlap={",".join(ov)} END: {" ".join(ends[pred])}')
 out += ['',f'Coverage: 5 × 99 forward comparisons and 5 × 99 reverse comparisons; all 100 page openings/endings displayed. Eleven short quote/page assertions passed.','Lexical rankings are incomplete for semantic candidates and do not certify adjacency or its absence.']
 OUT.write_text('\n'.join(out)+'\n',encoding='utf-8')
 print('CJ-028: 100 page boundaries, 495 forward + 495 reverse comparisons, 11 quote/page checks passed')
if __name__=='__main__': main()
