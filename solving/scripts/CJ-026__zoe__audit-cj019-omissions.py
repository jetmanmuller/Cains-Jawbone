#!/usr/bin/env python3
"""Independent audit of specific CJ-019 semantic-onset omissions.

This does not attempt to prove a complete set of temporal expressions. It
re-runs the author's exact-span audit, then demonstrates that four explicit
onset phrases in the printed source are absent from the corresponding
page-local inventory tables despite onset being in CJ-019's declared scope.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving/findings/CJ-019__leo__temporal-inventory-audit.md"
AUTHOR_CHECK = ROOT / "solving/scripts/CJ-019__leo__verify-temporal-inventory.py"


def sections(text: str, pattern: str) -> dict[int, str]:
    found = list(re.finditer(pattern, text, re.MULTILINE))
    numbers = [int(m.group(1)) for m in found]
    assert numbers == list(range(1, 101)), numbers
    return {
        int(m.group(1)): text[m.end():found[i + 1].start() if i + 1 < len(found) else len(text)]
        for i, m in enumerate(found)
    }


def table_quotes(block: str) -> list[str]:
    result = []
    for line in block.splitlines():
        if line.startswith('| “'):
            first_cell = line.split('|', 2)[1]
            result.extend(re.findall(r'“([^”]+)”', first_cell))
    return result


def main() -> None:
    subprocess.run([sys.executable, str(AUTHOR_CHECK)], check=True)
    source_text = SOURCE.read_text(encoding='utf-8')
    finding_text = FINDING.read_text(encoding='utf-8')
    source_pages = sections(source_text, r'^## Page (\d+)\s*$')
    inventory_text = finding_text.split('## Corrected per-page inventory', 1)[1]
    inventory_text = inventory_text.split('## Ambiguous scope decisions and exclusions', 1)[0]
    inventory_pages = sections(inventory_text, r'^### Page (\d+)\s*$')

    witnesses = [
        (33, 'He started reading a letter from a woman', 'started reading'),
        (40, 'I began to ask myself disconcerting questions', 'began to ask'),
        (62, 'Yes, I began to understand', 'began to understand'),
        (65, 'I started to read Hardy’s exquisite production', 'started to read'),
    ]
    for page, exact_source_span, onset in witnesses:
        assert exact_source_span in source_pages[page], (page, exact_source_span)
        quotes = table_quotes(inventory_pages[page])
        assert not any(onset in quote for quote in quotes), (page, onset, quotes)
        print(f'OMISSION Page {page}: {exact_source_span!r} — not represented in that page’s inventory quotes')

    assert 'onset' in finding_text.split('## Review method and inclusion rules', 1)[1].split('## Confidence', 1)[0].lower()
    print('CHALLENGE: 4 explicit action/mental-process onsets meet the stated scope but are absent from the corresponding page tables.')


if __name__ == '__main__':
    main()
