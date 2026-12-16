"""Check the rendered evidence fields, not a parallel list of quotes."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[2]
source = (root / 'Cains_Jawbone_full_text.md').read_text()
pages = re.split(r'^## Page (\d+)$', source, flags=re.M)
bodies = dict(zip(map(int, pages[1::2]), pages[2::2]))
doc = (root / 'solving/attempts/CJ-025__toby__20261216.md').read_text()
rows = [line for line in doc.splitlines() if line.startswith('| Page')]
pairs = [(6, 90), (7, 91), (8, 19), (9, 86), (10, 99)]
count = 0
for row, pair in zip(rows, pairs, strict=True):
    _, left, right, note, _ = row.split('|')
    for page, field in zip(pair, (left, right)):
        if not re.fullmatch(fr' Page {page}:(?: `[^`]+`)+ ', field):
            raise ValueError(field)
        spans = re.findall(r'`([^`]+)`', field)
        if len(spans) != (2 if page in (9, 19) else 1):
            raise ValueError(field)
        offset = 0
        for span in spans:
            body = bodies[page]
            subprocess.run(['grep', '-Fq', '--', span], input=body, text=True, check=True)
            offset = body.index(span, offset) + len(span)
            count += 1
print(f'{count} literal spans in {len(rows)} pairs')
