"""Raw contiguous 600-character boundary windows and complete lexical screens.

This is an audit/review aid, not an ordering solver. No lexical overlap is
required for a candidate. U decisions mean unresolved, NOT excluded.
"""
from pathlib import Path
import re,json,sys,subprocess
ROOT=Path(__file__).resolve().parents[2]
S=ROOT/'Cains_Jawbone_full_text.md'
pages={int(n):t.strip() for n,t in re.findall(r'^## Page (\d+)\n(.*?)(?=^## Page |\Z)',S.read_text(),re.M|re.S)}
assert sorted(pages)==list(range(1,101))
heads={n:t[:600] for n,t in pages.items()}
tails={n:t[-600:] for n,t in pages.items()}
def tok(t):return set(re.findall(r"[a-z]{4,}",t.lower()))-set('that this with from have were been would could should there their them they when then into about only some'.split())
# Manual review codes: U = unresolved/no specific continuation identified;
# G = grouping/echo only; C = positive syntactic candidate, NOT accepted.
selected={(21,36):'C',(21,6):'G',(21,75):'G',(22,33):'G',(22,64):'G',
          (23,24):'C',(23,87):'C',(24,75):'G',(24,86):'G',(25,7):'G',(25,56):'G'}
lines=['CJ-029 raw boundary dossier — sole primary text; offsets are characters, not sentence parsing.',
       'Windows are literal contiguous substrings; JSON escapes preserve newlines. U never means excluded.','']
for n in pages:
    lines += [f'PAGE {n} HEAD {json.dumps(heads[n],ensure_ascii=False)}',f'PAGE {n} TAIL {json.dumps(tails[n],ensure_ascii=False)}']
for seed in range(21,26):
    lines.append(f'\nSEED {seed}: all 99 alternatives, including zero-overlap; rank is discovery only.')
    ranked=sorted(((-len(tok(tails[seed]) & tok(heads[n])),n) for n in pages if n!=seed))
    for neg,n in ranked:
        lines.append(f'{seed} / {n}: overlap={-neg} review={selected.get((seed,n),"U")}')
# Complete reverse enumeration for two seed-23 candidates and the seed-21 event lead.
for target in (24,87,36):
    lines.append(f'\nREVERSE target {target}: all 99 possible predecessors, including zero-overlap.')
    for neg,n in sorted((-len(tok(tails[n]) & tok(heads[target])),n) for n in pages if n!=target):
        lines.append(f'{n} / {target}: overlap={-neg}')
out=ROOT/'solving/findings/CJ-029__charlie__boundary-windows.txt'
if '--check' in sys.argv:
    assert out.read_text()=='\n'.join(lines)+'\n'
else:out.write_text('\n'.join(lines)+'\n')
# Display-derived quote checking for attempt/finding evidence only.
count=0
for path in [ROOT/'solving/attempts/CJ-029__charlie__20261216.md', ROOT/'solving/findings/CJ-029__charlie__pilot-result.md']:
    if not path.exists():continue
    for n,q in re.findall(r'P(\d+) `([^`]+)`',path.read_text()):
        assert q in pages[int(n)],(path.name,n,q)
        subprocess.run(['grep','-nF',q,str(S)],check=True,stdout=subprocess.DEVNULL)
        count+=1
print(f'100 literal head/tail windows; 495 forward, 297 reverse alternatives; {count} displayed quote checks pass.')
if '--starts' in sys.argv:
    for n in pages:print(n,' '.join(heads[n][:270].split()))
