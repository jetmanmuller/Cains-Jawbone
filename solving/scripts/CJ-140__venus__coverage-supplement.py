#!/usr/bin/env python3
"""Bounded supplement audit for CJ-135; fixed cues only, no semantic exhaustiveness."""
from pathlib import Path
import hashlib,re
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
EXPECTED_SHA256='5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad'
CUES={
 'SUICIDE':(r'\bsuicid(?:e|es|al)\b',[35]),
 'RAZOR':(r'\brazor(?:s)?\b',[61]),
 'CALABAR_BEAN':(r'\bCalabar Bean\b',[21]),
 'MITHRADATES_INOCULATION':(r'\bMithradates inoculation\b',[86]),
 'DO_ME_IN':(r'\bdo me in\b',[70]),
 'MURDERER':(r'\bmurderer(?:s)?\b',[85]),
 'HUNG':(r'\bhung\b',[66,73,85]),
 'PERISH':(r'\bperish(?:es|ed|ing)?\b',[86]),
}
QUOTES={
 35:'almost, it seemed, a certain suicide.',
 61:'Doctor Invincibilis, dear old Bill, he was no mean psychologist ; he had a razor.',
 21:'Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea',
 86:'think out the Mithradates inoculation for himself, and put it into practice? Perish the thought, and the fellow.',
 70:'Or would he simply try to do me in?',
 85:'The murderer that is to be hung next day, how does he sleep?',
 66:'the solemn old Hall, hung round with',
 73:'the little airless secret rooms hung round with',
}
def parse(raw):
 p=re.split(r'(?m)^## Page (\d+)\s*$',raw)
 if len(p)!=201: raise ValueError('not 100 pages')
 return {int(p[i]):p[i+1].strip() for i in range(1,len(p),2)}
def main():
 raw=SOURCE.read_text(encoding='utf-8'); errors=[]
 if hashlib.sha256(raw.encode()).hexdigest()!=EXPECTED_SHA256: errors.append('source SHA256 changed')
 pages=parse(raw)
 if list(pages)!=list(range(1,101)): errors.append('page headings differ')
 for name,(pattern,expected) in CUES.items():
  got=[n for n,b in pages.items() if re.search(pattern,b,re.I)]
  if got!=expected: errors.append(f'{name} pages {got} != {expected}')
 # Every displayed cited supplement/control string is literal on its printed page.
 for n,q in QUOTES.items():
  if q not in pages[n]: errors.append(f'Page {n} quote not literal: {q}')
 # Hung has an execution context on Page 85 and two unrelated/dependent Hall/room tails.
 if len(list(re.finditer(CUES['HUNG'][0],pages[85],re.I)))!=1: errors.append('Page 85 hung multiplicity mismatch')
 if errors:
  print('\n'.join('FAIL: '+e for e in errors)); return 1
 print('PASS: 8 fixed cue-family censuses, 8 page/context quote checks, source SHA256; 0 failures')
 return 0
if __name__=='__main__': raise SystemExit(main())
