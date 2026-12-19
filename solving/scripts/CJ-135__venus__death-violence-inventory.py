#!/usr/bin/env python3
"""CJ-135 bounded lexical death/violence/means inventory.

Read-only page parser. Fixed families and exact page-bounded occurrence
checks; this is a lexical census, not semantic exhaustiveness or identity work.
"""
from __future__ import annotations
import argparse, json, re, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'Cains_Jawbone_full_text.md'
EXPECTED_SHA256='5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad'
EXPECTED_COUNTS={'DEATH_KILLING':55,'VIOLENT_ACT':39,'WEAPON':7,'POISON_DRUG_DOSE':16,'GRAVE_FUNERAL_BURIAL':7}
EXPECTED_PAGES={'DEATH_KILLING':[1,2,3,5,8,11,13,20,21,22,26,27,28,30,33,35,36,37,45,46,47,59,60,62,66,67,68,69,77,78,81,86,87,89,93,99,100],'VIOLENT_ACT':[3,7,11,15,21,22,23,26,27,28,35,37,38,42,44,46,51,54,60,65,66,67,71,74,77,89,91,99,100],'WEAPON':[31,38,61,76,81,91],'POISON_DRUG_DOSE':[3,5,12,20,21,40,45,54,59,81,96,97],'GRAVE_FUNERAL_BURIAL':[1,12,33,36,52,93]}
FAMILIES={
 'DEATH_KILLING':r'\b(?:dead|death|deaths|die|dies|died|dying|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|assassin(?:ate|ated|ation|s)?|corpse(?:s)?|body|bodies|mortal|mortality)\b',
 'VIOLENT_ACT':r'\b(?:assassin(?:ate|ated|ation|s)?|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|stab(?:s|bed|bing)?|shoot(?:s|ing)?|shot|strangl(?:e|es|ed|ing)|drown(?:s|ed|ing)?|smother(?:s|ed|ing)?|suffocat(?:e|es|ed|ing)|hang(?:s|ed|ing)?|wound(?:s|ed|ing)?|beat(?:s|en|ing)?|assault(?:s|ed|ing)?|attack(?:s|ed|ing)?|blood|bleed(?:s|ing)?|struck|strike(?:s|n|ing)?|hit)\b',
 'WEAPON':r'\b(?:weapon(?:s)?|gun(?:s)?|pistol(?:s)?|revolver(?:s)?|rifle(?:s)?|shotgun(?:s)?|firearm(?:s)?|knife|knives|dagger(?:s)?|sword(?:s)?|blade(?:s)?|axe|axes|hatchet(?:s)?|billhook(?:s)?|club(?:s)?|bomb(?:s)?|bullet(?:s)?|spear(?:s)?|arrow(?:s)?|steel|flame)\b',
 'POISON_DRUG_DOSE':r'\b(?:poison(?:s|ed|ing)?|venom(?:s|ous)?|arsenic|strychnine|cyanide|chloroform|dose(?:s)?|drug(?:s|ged|ging)?|pill(?:s)?|aspirin|digitalis|vitriol|applejack|absinthe|gelsemium|laudanum|opium|castor oil|narcotic(?:s)?|toxin(?:s)?|substance)\b',
 'GRAVE_FUNERAL_BURIAL':r'\b(?:grave(?:s)?|graveside|bury|buries|buried|burying|burial(?:s)?|funeral(?:s)?|coffin(?:s)?|tomb(?:s)?|inter(?:ment|red|ring))\b',
}
def pages_from(text:str)->dict[int,str]:
 parts=re.split(r'(?m)^## Page ([0-9]+)\s*$',text)
 if len(parts)!=201: raise ValueError(f'expected 100 printed page sections; got {(len(parts)-1)//2}')
 out={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
 if list(out)!=list(range(1,101)): raise ValueError('page heading order/set mismatch')
 return out
def hits(pages):
 out=[]
 for page,body in pages.items():
  for family,expr in FAMILIES.items():
   for m in re.finditer(expr,body,re.I):
    # sentence-like context, preserving source characters exactly
    left=max(body.rfind('.',0,m.start()),body.rfind('?',0,m.start()),body.rfind('!',0,m.start()),body.rfind('\n',0,m.start()))+1
    stops=[x for x in (body.find('.',m.end()),body.find('?',m.end()),body.find('!',m.end()),body.find('\n',m.end())) if x>=0]
    right=min(stops) if stops else len(body)
    quote=body[left:right].strip()
    out.append({'page':page,'family':family,'match':m.group(0),'quote':quote,'start':m.start(),'end':m.end()})
 return out
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--check',action='store_true'); ap.add_argument('--json',action='store_true'); a=ap.parse_args()
 raw=SOURCE.read_text(encoding='utf-8'); pages=pages_from(raw); records=hits(pages)
 failures=[]
 if hashlib.sha256(raw.encode('utf-8')).hexdigest()!=EXPECTED_SHA256: failures.append('source SHA-256 changed')
 for r in records:
  if r['quote'] not in pages[r['page']]: failures.append(f"P{r['page']} nonliteral: {r['quote']}")
 counts={f:sum(r['family']==f for r in records) for f in FAMILIES}
 if counts!=EXPECTED_COUNTS: failures.append(f'counts changed: {counts}')
 page_sets={f:sorted({r['page'] for r in records if r['family']==f}) for f in FAMILIES}
 if page_sets!=EXPECTED_PAGES: failures.append(f'page sets changed: {page_sets}')
 for r in records:
  if pages[r['page']][r['start']:r['end']].casefold()!=r['match'].casefold(): failures.append(f"P{r['page']} offset mismatch: {r['match']}")
 if a.json: print(json.dumps({'families':FAMILIES,'counts':counts,'pages':page_sets,'hits':records},ensure_ascii=False,indent=2))
 else:
  print('Families:',FAMILIES); print('Counts:',counts); print('Page sets:',page_sets); print(f'Occurrences: {len(records)}; unique pages: {len({r["page"] for r in records})}; failed quote checks: {len(failures)}')
  if failures: print('\n'.join(failures))
 if failures: return 1
 return 0
if __name__=='__main__': raise SystemExit(main())
