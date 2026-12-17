#!/usr/bin/env python3
"""Independent audit of CJ-075's Page 92 verse candidate screen.
Run from any working directory; reads only the repository text and local
candidate artifact. No solution/reference lookup is performed.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / 'Cains_Jawbone_full_text.md').read_text(encoding='utf-8')
parts = re.split(r'^## Page (\d+)\s*$', text, flags=re.M)
pages = {int(n): body.strip() for n, body in zip(parts[1::2], parts[2::2])}
assert list(pages) == list(range(1, 101))

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def blocks(body):
    return [b for b in re.split(r'\n\s*\n', body) if b.strip()]

# Independently reconstruct the four relevant structural classes.
mid_verse_ends = []
verse_heads = []
single_line_verse_heads = []
lowercase_prose_heads = []
for n, body in pages.items():
    para = blocks(body)
    last = para[-1]
    last_lines = [line for line in last.splitlines() if line.strip()]
    if last_lines and any(line.startswith('    ') for line in last_lines) and last_lines[-1].strip()[-1] not in '.!?':
        mid_verse_ends.append(n)
    first = para[0]
    first_lines = [line for line in first.splitlines() if line.strip()]
    if len(first_lines) >= 2 and not first_lines[0].startswith('    ') and any(line.startswith('    ') for line in first_lines[1:]):
        verse_heads.append(n)
    if len(first_lines) == 1 and len(para) > 1 and len(first_lines[0].strip()) < 90:
        single_line_verse_heads.append(n)
    if body[:1].islower():
        lowercase_prose_heads.append(n)

candidates = verse_heads + single_line_verse_heads
assert 92 in mid_verse_ends, mid_verse_ends
assert candidates == [13, 42, 93, 24, 50, 87], candidates
assert lowercase_prose_heads == [67, 74], lowercase_prose_heads

# Re-check every displayed excerpt from the CJ-075 script, plus the accepted
# AF-CJ-042 incoming quotation rival used in this independent assessment.
quotes = {
    13: ['Rintrah, where has thou hid thy bride?', 'Weeps she in desert shades?', 'Ocalythron.'],
    24: ['Of Cathleen, the daughter of Houlihan.'],
    42: ['Just broken to twine round they harp-strings, as if', 'no wild beat', 'Were now raging to torture the desert!'],
    50: ['The swallow, the bright Homonoea.'],
    67: ['the darker works of Beardsley and Felicien Rops', 'the Head, as we called him'],
    74: ['photographs of young and laughing athletes', 'the Head, as we called him'],
    87: ['Of the old bold mate of Henry Morgan.'],
    92: ['I felt perhaps sillily ready for some sort of cardiac revelation, or revaluation at least.',
         'Yet now my heart leaps, O beloved!', 'God’s child with his dew',
         'On they gracious gold hair, and those lilies still', 'living and blue'],
    93: ['And pipes for closets all over, and cutting the frames', 'too light,',
         'But M’Cullough he died in the sixties, and---well,',
         'I’m dying to-night. . . .',
         'Had not the author of Wails of a Tayside Inn said of them that they were the living poems'],
    41: ['Then I remembered Henry’s favourite quotation',
         'But M’Cullough ‘e wanted cabins with marble'],
}
checks = 0
for page, excerpts in quotes.items():
    body = norm(pages[page])
    for excerpt in excerpts:
        checks += 1
        assert norm(excerpt) in body, (page, excerpt)

# Candidate/reverse scope: six mechanical verse heads and two selected prose
# heads only; do not imply an exhaustive semantic search of other pages.
assert len(candidates) == 6
assert len(lowercase_prose_heads) == 2
print(f'pages={len(pages)} mid_verse_ends={mid_verse_ends}')
print(f'verse_heads={verse_heads}; single_line_heads={single_line_verse_heads}')
print(f'generated_candidates={candidates}; prose_comparisons={lowercase_prose_heads}')
print(f'exact_page_excerpt_checks={checks}; all_pass=True')
print('AF-CJ-042 incoming rival checked: Page 41 quoted M’Cullough list -> Page 93 continuation remains Possible in accepted ledger.')
