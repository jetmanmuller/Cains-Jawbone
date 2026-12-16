"""Rebuild Sam's audit in isolation and check actual evidence columns."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
source = root / 'Cains_Jawbone_full_text.md'
script = Path('solving/scripts/CJ-023__sam__boundary-audit.py')
dossier = Path('solving/findings/CJ-023__sam__boundary-audit.txt')
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    (base / script.parent).mkdir(parents=True)
    (base / dossier.parent).mkdir()
    shutil.copy(source, base)
    shutil.copy(root / script, base / script)
    subprocess.run([sys.executable, base / script], check=True)
    assert (base / dossier).read_bytes() == (root / dossier).read_bytes()

parts = re.split(r'^## Page (\d+)$', source.read_text(), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), parts[2::2]))
attempt = (root / 'solving/attempts/CJ-023__sam__20261216.md').read_text()
fields = [line.split('|')[2] for line in attempt.splitlines()
          if line.startswith(('| Page ', '| Possible '))]
assert len(fields) == 11
count = 0
for field in fields:
    for page, span in re.findall(r'Pages? (\d+)|“([^”]+)”', field):
        if page:
            n = int(page)
            continue
        count += 1
        if span not in pages[n]:
            print('Nonliteral:', n, span)
        for fragment in re.split(r' / | \.\.\. ', span):
            subprocess.run(['grep', '-Fq', '--', fragment], input=pages[n], text=True, check=True)
print(count, 'displayed excerpts; all constituent fragments verified')
