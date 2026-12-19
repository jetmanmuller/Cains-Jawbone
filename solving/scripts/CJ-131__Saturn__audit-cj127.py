#!/usr/bin/env python3
"""Independent, read-only audit of CJ-127's declared Page 51 screen."""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
raw=(ROOT/'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
parts=re.split(r'^## Page (\d+)\s*$',raw,flags=re.M)
pages={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
assert sorted(pages)==list(range(1,101))
exact={
'ALL ENGLAND':r'all england','GUINEA':r'guinea\w*','TWENTY-NINE':r'twenty-nine','YETS':r'yets',
'PASSING THROUGH':r'passing through',"ANOTHER MAN'S WORK":r"another man[’']s work",'FAVOURITE AUTHOR':r'favourite author',
'LOVELY AND SOOTHING':r'lovely and soothing','COOL-ENFOLDING':r'cool-enfolding','DARK MOTHER':r'dark mother',
'WELL-VEIL\'D':r"well-veil[’']d",'GLAD SERENADES':r'glad serenades','DANCES FOR THEE':r'dances for thee','TEN YEARS':r'ten years'}
components={'ELEVEN':r'\beleven\w*','FAVOURITE':r'favourite','AUTHOR':r'author','MOTHER':r'mother','DANC':r'danc\w*','CALLED HIM':r'called him'}
def census(pat): return [p for p,t in pages.items() if re.search(pat,t,re.I)]
for k,v in exact.items(): assert census(v)==[51],(k,census(v))
expect={'ELEVEN':[36,51],'FAVOURITE':[41,51],'AUTHOR':[51,67,93],'MOTHER':[3,10,51,65,71,84],'DANC':[51,88],'CALLED HIM':[18,36,39,51,61,64,66,67,74]}
for k,v in components.items(): assert census(v)==expect[k],(k,census(v))
pool=sorted({p for pat in list(exact.values())+list(components.values()) for p in census(pat)}-{51})
assert pool==[3,10,18,36,39,41,61,64,65,66,67,71,74,84,88,93]
# Independently verify the displayed anchor strings and terminal spans.
anchors={41:['Then I remembered Henry’s favourite quotation'],67:['the author of the Land of Mist played cricket for it'],93:['the author of Wails of a Tayside Inn'],36:['At eleven in the forenoon','Strange that old Calabar, as I called him'],3:['O my mother was loath to have her go away'],10:['Ear-drops, as my mother had called them'],65:['All women become like their mothers'],71:['the Spartan mother with emotion'],84:['the converted oast-house where his mother lives'],88:['mice were dancing on my little slab'],18:['would I have called him to me had it not been for money?'],39:['He called him a Free Knowledgist','two all for that year'],61:['the Great Lexicographer, as we, not unnaturally, called him in the family'],64:['the other called him a demure hypocrite or a blockhead'],66:['the find old Head, as we called him'],67:['the Head, as we called him'],74:['the Head, as we called him']}
for p,ss in anchors.items():
 for s in ss: assert s in pages[p],(p,s)
ends={3:'No friend of mine takes his ease in my chair. I have no chair.',10:'was it for that that I had begun to tire of her already?',18:'I am so afraid he will look just like every one else.',36:'He had buried the corpse ; only the eyes showed.',39:'They made a bet.',41:'Social Hall',61:'one could really almost weep at his morbid mistrust of sheep.',64:'To give all---as I had given all to him---was very bone of my bone.',65:'learned in a macabre way, even distinguished.',66:'hung round with',67:'In the end I carried on as usual.',71:'express my duty in his eye.”',74:'came the wise old reply.',84:'Yes, what would I feel like? She is delightful.',88:'mice were dancing on my little slab.',93:'helped me, surely, not at all.',50:'He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens.'}
for p,s in ends.items(): assert pages[p].endswith(s),(p,s)
assert 'He had called him cool-enfolding and a dark mother.' in pages[51]
assert pages[50].endswith(ends[50])
print(f'PASS: 100 pages; {len(exact)} exact families; {len(components)} component families; pool={pool}; {sum(map(len,anchors.values()))} displayed anchors and {len(ends)} terminal spans verified.')
