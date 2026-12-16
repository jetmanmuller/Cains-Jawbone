"""Independent display audit; exit 0 reproduces discrepancies, not acceptance."""
from pathlib import Path
import re,subprocess,ast
R=Path(__file__).resolve().parents[2]
source=R/'Cains_Jawbone_full_text.md'
pages={int(n):t.strip() for n,t in re.findall(r'^## Page (\d+)\n(.*?)(?=^## Page |\Z)',source.read_text(),re.M|re.S)}
a=(R/'solving/attempts/CJ-033__zoe__20261216.md').read_text().split('\n## Verification')[0]
rows=[]
# Determine page attribution by nearest explicit P-number before each backtick.
for line in a.splitlines():
 if not line.startswith('|'):continue
 for m in re.finditer(r'`([^`]+)`',line):
  loc=re.findall(r'P(\d+)',line[:m.start()])
  assert loc,(line,m[1])
  rows.append((int(loc[-1]),m[1]))
miss=[]
for n,q in rows:
 if q not in pages[n]:miss.append((n,q))
 else:subprocess.run(['grep','-nF',q,str(source)],check=True,stdout=subprocess.DEVNULL)
assert [n for n,q in miss]==[37,28,33,96],miss
assert [n for n,q in miss if not q.endswith('...')]==[]
print(f'{len(rows)} displayed spans checked; {len(miss)} nonliteral (four explicitly ellipsized excerpts).')
for n,q in miss:print(n,repr(q))
# No punctuation/ellipsis normalization is silently counted as literal success.
code=(R/'solving/scripts/CJ-033__zoe__boundary-pilot.py').read_text()
checks=next(ast.literal_eval(x.value) for x in ast.parse(code).body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='QUOTES' for t in x.targets))
assert sum(map(len,checks.values()))==13
assert all(q in pages[n] for n,qs in checks.items() for q in qs)
subprocess.run(['python3',str(R/'solving/scripts/CJ-033__zoe__boundary-pilot.py'),'--check'],cwd=R,check=True)
d=(R/'solving/findings/CJ-033__zoe__boundary-windows.txt').read_text()
for n,h,t in re.findall(r'^PAGE (\d+) HEAD (.*)\nPAGE \d+ TAIL (.*)$',d,re.M):
 assert ast.literal_eval(h)==pages[int(n)][:600]
 assert ast.literal_eval(t)==pages[int(n)][-600:]
assert len(re.findall(r'^PAGE \d+ HEAD ',d,re.M))==100
assert len(re.findall(r'^\d+ / \d+: \d+$',d,re.M))==495+396
print('13 author assertions pass; 200 windows exact; 891 rows; dossier reproduces.')
for n,q in [(30,'Then I try her out'),(30,'But the leopard’s eyes do not bat a blink.'),(31,'The others did not seem similarly impressed.'),(31,'duet by rill and corncrake')]:
 assert q in pages[n]
 subprocess.run(['grep','-nF',q,str(source)],check=True,stdout=subprocess.DEVNULL)
print('Semantic review source examples pass page/grep checks.')
review=(R/'solving/findings/CJ-039__charlie__cj033-review.md').read_text()
checks2=re.findall(r'^\| (\d+) \| `([^`]+)`',review,re.M)
assert len(checks2)==7
for n,q in checks2:
 assert q in pages[int(n)]
 subprocess.run(['grep','-nF',q,str(source)],check=True,stdout=subprocess.DEVNULL)
print('Seven reviewer evidence rows pass exact page/grep checks.')
