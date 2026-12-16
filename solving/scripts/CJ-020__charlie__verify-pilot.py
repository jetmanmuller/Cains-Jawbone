"""Independent source/quote checks and byte-for-byte dossier reproduction.

No scoring inference is made by this script. Slash-separated metalinguistic
'show/till/next' in the attempt is not a purported source quotation.
"""
from pathlib import Path
import re
import subprocess
ROOT = Path(__file__).resolve().parents[2]
source = ROOT / 'Cains_Jawbone_full_text.md'
text = source.read_text()
pages = {int(n): t for n,t in re.findall(r'^## Page (\d+)\n(.*?)(?=^## Page |\Z)', text, re.M | re.S)}
assert sorted(pages) == list(range(1,101))
attempt = (ROOT/'solving/attempts/CJ-018__josh__20261216.md').read_text()
# Audit the original attempt, not later verifier commentary.
attempt = attempt.split('\n## Verification', 1)[0]
quotes = list(dict.fromkeys(re.findall('“([^”]+)”', attempt)))
# Printed-page locators independently read from the attempt, in quote order.
locators = [1,87,1,2,35,2,29,3,71,3,36,None,4,99,4,46,99,4,5,21,5,21,32,29,46,5]
assert len(quotes) == len(locators) == 26
for q,n in zip(quotes,locators):
    if n is None:
        assert q == 'show/till/next'
        continue
    assert q in pages[n], (n,q)
    subprocess.run(['grep','-nF',q,str(source)], check=True, stdout=subprocess.DEVNULL)
print('PASS: 25 unique quoted source spans, literal/page checks; 1 metalinguistic label excluded.')
script = ROOT/'solving/scripts/CJ-018__josh__boundary-audit.py'
output = subprocess.check_output(['python3',str(script)],cwd=ROOT)
assert output == (ROOT/'solving/findings/CJ-018__josh__boundary-audit.txt').read_bytes()
print('PASS: committed CJ-018 dossier is byte-for-byte reproducible.')
# Independently check displayed page boundary coverage.
dossier = output.decode()
assert [int(n) for n in re.findall(r'^PAGE (\d+) START:',dossier,re.M)] == list(range(1,101))
assert len(re.findall(r'^         END:',dossier,re.M)) == 100
print('PASS: 100 displayed starts and ends. Lexical rankings do not certify semantic coverage.')
report = (ROOT/'solving/findings/CJ-020__charlie__pilot-rescore.md').read_text()
rows = re.findall(r'^\| (\d+) \| “([^”]+)” \|',report,re.M)
assert len(rows) == 10
for n,q in rows:
    assert q in pages[int(n)], (n,q)
    subprocess.run(['grep','-nF',q,str(source)],check=True,stdout=subprocess.DEVNULL)
print('PASS: 10 independent review evidence rows match their source pages.')
