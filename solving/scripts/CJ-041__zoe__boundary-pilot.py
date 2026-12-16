#!/usr/bin/env python3
"""CJ-041 reproducible lexical screen and quote/page audit.
Lexical overlap is candidate discovery only; it neither proves nor excludes continuity.
"""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
OUT=ROOT/'solving/findings/CJ-041__zoe__boundary-windows.txt'
QUOTES={
31:["The others did not seem similarly impressed.","I had to reckon with Henry.","Was I a bomb, or only slow and godly and exceeding small?"],
21:["To reckon with Henry! That was never easy."],
86:["Next day I let Caroline Jasmine---what a name!---do her very damnedest for my guest. But I was doubtful of her influence all the while. What a man! Henry, I supposed, was about his business and concern, such as it was."],
32:["My job might prove him right."],
33:["I knew he could never be his old collected self again, and that my gray hairs would go down in sorrow to the grave."],
52:["The cardinal was acquitted to-day of all complicity in the affair of the Queen’s diamond necklace.","that the grave would be as little as my bed."],
34:["It was, I said to myself, a bad workman who could not play one tool against another."],
76:["Tools must be tooled in the de Quincey sense"],
35:["But he might return. One never knew.","I collected myself and mine, and went out to sniff the new air."],
97:["To have slept and to wake right up surrounded by an atmosphere in which Bunny and Perry went at it hammer and tongs, seemed almost sacrilege.","Ellen Brine of Allenburn would never mwore return."],
29:["I felt I ought to be drawing towards a close ; but one never knew."],
}
STOP=set('that this with from have were been would could should there their them they when then into about only some'.split())
def parse(text):
 parts=re.split(r'(?m)^## Page (\d+)\s*$',text)
 pages={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
 if set(pages)!=set(range(1,101)): raise SystemExit('expected exactly printed Pages 1–100')
 return pages
def tokens(text): return set(re.findall(r"[a-z]{4,}",text.lower()))-STOP
def main():
 pages=parse(SOURCE.read_text(encoding='utf-8'))
 bad=[(n,q) for n,qs in QUOTES.items() for q in qs if q not in pages[n]]
 if bad: raise SystemExit(f'quote/page mismatches: {bad!r}')
 heads={n:t[:600] for n,t in pages.items()}; tails={n:t[-600:] for n,t in pages.items()}
 lines=['CJ-041 boundary dossier — sole primary text: Cains_Jawbone_full_text.md.',
        'For each page, HEAD/TAIL are literal contiguous 600-character windows (shorter only if source page shorter). Token overlap is for discovery only.',
        'Every forward and reverse candidate, including zero overlap, is enumerated. U/unreviewed does not mean excluded.','']
 for n in pages: lines += [f'PAGE {n:02} HEAD {heads[n]!r}',f'PAGE {n:02} TAIL {tails[n]!r}']
 for seed in range(31,36):
  rows=sorted(((len(tokens(tails[seed])&tokens(heads[n])),n) for n in pages if n!=seed),key=lambda x:(-x[0],x[1]))
  lines.append(f'\nFORWARD seed {seed}: 99 page-start candidates; all overlap counts, descending then page.')
  for score,n in rows: lines.append(f'{seed} / {n}: {score}')
 for target in (21,31,52,76,97):
  rows=sorted(((len(tokens(tails[n])&tokens(heads[target])),n) for n in pages if n!=target),key=lambda x:(-x[0],x[1]))
  lines.append(f'\nREVERSE target {target}: all 99 possible predecessors; overlap counts, descending then page.')
  for score,n in rows: lines.append(f'{n} / {target}: {score}')
 data='\n'.join(lines)+'\n'
 if '--check' in sys.argv:
  if not OUT.exists() or OUT.read_text(encoding='utf-8')!=data: raise SystemExit('boundary dossier stale; regenerate it')
 else: OUT.write_text(data,encoding='utf-8')
 print(f'100 literal head/tail windows; 495 forward + 495 reverse rows; {sum(map(len,QUOTES.values()))} exact quote/page assertions pass.')
if __name__=='__main__': main()
