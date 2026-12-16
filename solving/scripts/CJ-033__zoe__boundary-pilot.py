#!/usr/bin/env python3
"""CJ-033 reproducible candidate discovery and quote/page audit.
Lexical ranking is a screening aid only; it neither establishes nor excludes adjacency.
"""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
OUT=ROOT/'solving/findings/CJ-033__zoe__boundary-windows.txt'
QUOTES={
26:["He asked me about Ben Wade, hitherto merely mutely unemployed, and of course I said the right thing.","He had a wen, and scratched his left whisker."],
27:["Useful, courteous little chip of a bat. He had hushed my brat for me when he was only six, one morning on which I had wanted to go out for a walk."],
28:["Not a woman had entered as yet. I was in for a ticklish business, and I knew it. Forging ahead, I supposed they would call it, since the woman was not yet dead. You might not hear of her again."],
29:["I led the old mineralogist up the garden, if I may be permitted the expression, and introduced him to my lobelia and to my pretty lords and ladies. I wanted to see how the combination would suit him. I felt I ought to be drawing towards a close ; but one never knew."],
30:["this savours not of death, this hath a relish of eternity. Excellent, my dear Watson. But the leopard’s eyes do not bat a blink. Can she be guilty?"],
31:["The others did not seem similarly impressed."],
32:["I was a little consoled for the weeping weather by the fact that Gainsborough had gone out to-day."],
35:["For this time being, Henry was drawing towards a close."],
36:["Strange that old Calabar, as I called him, should fail me ; yet on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him."],
37:["Death’s clumsy fingered, that was the really frightful thing : I had seen them, beneath a debonair smile, fumbling so long about their business. I realised that I would have to do something."],
53:["So far the mind had been ambling, if I may dare the expression ; moving forward ungainly, as if by one hemisphere at a time."],
57:["It seemed from what I heard that Felton’s meat had been delivered at Brookesley for the first time that day."],
}
def parse(text):
 parts=re.split(r'(?m)^## Page (\d+)\s*$',text)
 p={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
 if set(p)!=set(range(1,101)): raise SystemExit('expected exactly printed Pages 1–100')
 return p
def tokens(text): return set(re.findall(r"[a-z]{4,}",text.lower()))-set('that this with from have were been would could should there their them they when then into about only some'.split())
def main():
 pages=parse(SOURCE.read_text(encoding='utf-8')); heads={n:t[:600] for n,t in pages.items()}; tails={n:t[-600:] for n,t in pages.items()}
 bad=[(n,q) for n,qs in QUOTES.items() for q in qs if q not in pages[n]]
 if bad: raise SystemExit(f'quote/page mismatches: {bad!r}')
 lines=['CJ-033 literal boundary dossier — Cains_Jawbone_full_text.md only.','Each head/tail is a contiguous 600-character substring; no sentence splitting. Scores rank shared tokens for discovery only; zero-overlap pages remain in enumerations.','']
 for n in pages: lines += [f'PAGE {n:02} HEAD {heads[n]!r}',f'PAGE {n:02} TAIL {tails[n]!r}']
 for seed in range(26,31):
  lines.append(f'\nFORWARD seed {seed}: all 99 possible page starts; lexical overlap count, all rows including zero.')
  for n in pages:
   if n!=seed: lines.append(f'{seed} / {n}: {len(tokens(tails[seed]) & tokens(heads[n]))}')
 for target in (31,35,37,53):
  lines.append(f'\nREVERSE target {target}: all 99 possible predecessors, including zero-overlap.')
  for n in pages:
   if n!=target: lines.append(f'{n} / {target}: {len(tokens(tails[n]) & tokens(heads[target]))}')
 out='\n'.join(lines)+'\n'
 if '--check' in sys.argv:
  if not OUT.exists() or OUT.read_text()!=out: raise SystemExit('dossier is stale; rerun without --check')
 else: OUT.write_text(out,encoding='utf-8')
 print(f'100 literal head/tail windows; 495 forward and 396 reverse rows; {sum(map(len,QUOTES.values()))} exact quote/page assertions pass.')
if __name__=='__main__':main()
