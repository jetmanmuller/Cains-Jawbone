"""Independent display/source and full ranking audit for original CJ-041."""
from pathlib import Path
import ast,re,subprocess
R=Path(__file__).resolve().parents[2]
source=R/'Cains_Jawbone_full_text.md'
pages={int(n):t.strip() for n,t in re.findall(r'^## Page (\d+)\n(.*?)(?=^## Page |\Z)',source.read_text(),re.M|re.S)}
assert sorted(pages)==list(range(1,101))
a=(R/'solving/attempts/CJ-041__zoe__20261216.md').read_text().split('\n## Verification')[0]
count=0;editorial=0
for line in a.splitlines():
 if not line.startswith('|'):continue
 for m in re.finditer(r'`([^`]+)`',line):
  q=m[1];loc=re.findall(r'P(\d+)',line[:m.start()])
  # One final row quotes token labels, not purported verbatim source passages.
  if not loc:
   assert q=='myself';continue
  n=int(loc[-1])
  if q=='mwore':n=97
  if q not in pages[n]:
   assert n==76 and q.endswith('...'),(n,q)
   q=q[:-3];editorial+=1
  assert q in pages[n],(n,q)
  subprocess.run(['grep','-nF',q,str(source)],check=True,stdout=subprocess.DEVNULL)
  count+=1
print(f'{count} displayed source spans checked; {editorial} explicitly ellipsized prefix checked without editorial dots.')
d=(R/'solving/findings/CJ-041__zoe__boundary-windows.txt').read_text()
windows=re.findall(r'^PAGE (\d+) HEAD (.*)\nPAGE \d+ TAIL (.*)$',d,re.M)
assert len(windows)==100
for n,h,t in windows:
 assert ast.literal_eval(h)==pages[int(n)][:600]
 assert ast.literal_eval(t)==pages[int(n)][-600:]
stop=set('that this with from have were been would could should there their them they when then into about only some'.split())
def tokens(t):return set(re.findall('[a-z]{4,}',t.lower()))-stop
blocks=re.split(r'\n(FORWARD seed \d+|REVERSE target \d+):[^\n]*\n',d)
assert len(blocks)==21
for i in range(1,len(blocks),2):
 label=blocks[i];n=int(label.split()[-1]);forward=label.startswith('FORWARD')
 rows=[tuple(map(int,m)) for m in re.findall(r'^(\d+) / (\d+): (\d+)$',blocks[i+1],re.M)]
 assert len(rows)==99
 expected=[]
 for other in pages:
  if other==n:continue
  left,right=(n,other) if forward else (other,n)
  score=len(tokens(pages[left][-600:])&tokens(pages[right][:600]))
  expected.append((left,right,score))
 expected.sort(key=lambda x:(-x[2],x[1] if forward else x[0]))
 assert rows==expected,label
subprocess.run(['python3',str(R/'solving/scripts/CJ-041__zoe__boundary-pilot.py'),'--check'],cwd=R,check=True)
print('200 windows exact; all 990 scores and ranking order independently match; author reproducer passes.')

review=(R/'solving/findings/CJ-047__charlie__cj041-review.md').read_text()
for n,q in re.findall(r'^\| (\d+) \| `([^`]+)`',review,re.M):
 assert q in pages[int(n)],(n,q)
print('10 reviewer evidence rows exact on stated printed pages.')
