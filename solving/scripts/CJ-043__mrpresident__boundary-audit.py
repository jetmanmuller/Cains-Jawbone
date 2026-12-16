#!/usr/bin/env python3
"""Reproducible source-window, lexical-screen, and quote/page audit for CJ-043.
Lexical overlap is candidate discovery only, never a semantic adjacency score.
"""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
OUT=ROOT/'solving/findings/CJ-043__mrpresident__boundary-audit.txt'
ATTEMPT=ROOT/'solving/attempts/CJ-043__mrpresident__20261216.md'
SEEDS=range(36,41)
# Explanatory full reverse pools for close-reading targets and coarse lexical leaders.
REVERSE_TARGETS=(8,10,21,37,38,39,40)
QUOTES={
36:["I would give him another day, and then. . . .", "He had buried the corpse ; only the eyes showed."],
37:["I realised that I would have to do something.", "He would---I had sensed that---be intrinsicated and concealed, chamber within chamber ; if I durst open the bores, who would believe me?", "Death’s clumsy fingered, that was the really frightful thing :"],
38:["I was feeling better already, and was glad that a memory, true though dim, had led me to the place.", "You would get off with a whole skin, would you?", "There was something wrong."],
39:["They made a bet."],
40:["What chemistry!", "Now that I was approaching journey’s end, I began to ask myself disconcerting questions.", "I took a pill.", "Long she was ; but I did not linger to pay court to her."],
21:["To reckon with Henry! That was never easy.", "bending over the body of his latest victim."],
10:["Then came Hyacinth’s day.", "He laughed when he remembered that, as we were walking round the garden"],
8:["Could I be developing a green-eyed streak?"],
38:["I was feeling better already"],
40:["What chemistry!"],
}
def parse(text):
 parts=re.split(r'(?m)^## Page (\d+)\s*$',text)
 pages={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
 if set(pages)!=set(range(1,101)): raise SystemExit('expected exactly printed Pages 1–100')
 return pages
def tokens(text):
 return set(re.findall(r"[a-z]{4,}",text.lower()))-set('that this with from have were been would could should there their them they when then into about only some'.split())
def generate(pages):
 heads={n:t[:600] for n,t in pages.items()}; tails={n:t[-600:] for n,t in pages.items()}
 bad=[(n,q) for n,qs in QUOTES.items() for q in qs if q not in pages[n]]
 if bad: raise SystemExit(f'quote/page mismatch: {bad!r}')
 lines=['CJ-043 literal source-boundary dossier — Cains_Jawbone_full_text.md only.',
 'All windows below are contiguous first/last 600-character substrings (or the whole page if shorter). Token intersection is a lexical candidate screen only, not a semantic score or completeness proof.',
 'All five seed tails are compared with all 99 other starts, including zero overlaps; reverse pools include all 99 other endings for each named target.', '']
 for n in pages: lines += [f'PAGE {n:02} HEAD {heads[n]!r}',f'PAGE {n:02} TAIL {tails[n]!r}']
 for a in SEEDS:
  lines.append(f'\nFORWARD seed {a}: 99 other page starts, lexical overlap count including zeros.')
  for b in pages:
   if b!=a: lines.append(f'{a} / {b}: {len(tokens(tails[a]) & tokens(heads[b]))}')
 for b in REVERSE_TARGETS:
  lines.append(f'\nREVERSE target {b}: all 99 possible predecessors, including zero overlaps.')
  for a in pages:
   if a!=b: lines.append(f'{a} / {b}: {len(tokens(tails[a]) & tokens(heads[b]))}')
 return '\n'.join(lines)+'\n'
def main():
 pages=parse(SOURCE.read_text(encoding='utf-8'))
 attempt=ATTEMPT.read_text(encoding='utf-8')
 missing=[(n,q) for n,qs in QUOTES.items() for q in qs if q not in attempt]
 if missing: raise SystemExit(f'quote absent from displayed attempt: {missing!r}')
 out=generate(pages)
 if '--check' in sys.argv:
  if not OUT.exists() or OUT.read_text(encoding='utf-8')!=out: raise SystemExit('dossier stale; rerun without --check')
 else: OUT.write_text(out,encoding='utf-8')
 print(f'PASS: 100 pages/windows; 495 forward rows; {len(REVERSE_TARGETS)*99} reverse rows; {sum(map(len,QUOTES.values()))} exact source-page and displayed-attempt quote checks.')
if __name__=='__main__': main()
