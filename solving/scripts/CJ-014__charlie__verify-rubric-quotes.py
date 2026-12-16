"""Independently check CJ-010 evidence rows against printed source pages."""
import re
from pathlib import Path
root = Path(__file__).resolve().parents[2]
source = (root / 'Cains_Jawbone_full_text.md').read_text()
pages = {int(n): t for n, t in re.findall(r'^## Page (\d+)\n(.*?)(?=^## Page |\Z)', source, re.M | re.S)}
finding = (root / 'solving/findings/CJ-010__rubbersoul__continuity-rubric.md').read_text()
rows = re.findall(r'^\| (\d+) \| “([^”]+)” \|', finding, re.M)
assert len(rows) == 7
for n, quote in rows:
    assert quote in pages[int(n)], (n, quote)
    print(f'Page {n}: {quote}')
print('PASS: 7 exact quote/page matches; not a test of rubric calibration.')
