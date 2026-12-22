#!/usr/bin/env python3
"""CJ-193: check every Page 53/54 quote cell in the findings is literal on its page."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
parts = re.split(r"(?m)^## Page (\d+)\s*$", (root / "Cains_Jawbone_full_text.md").read_text(encoding="utf-8"))
pages = {int(parts[i]): " ".join(parts[i + 1].split()) for i in range(1, len(parts), 2)}
checked, failures = 0, []
files = sorted((root / "solving/findings").glob("CJ-193__benjamin__*.md"))
for f in files:
    section = None
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"## Evidence — Page (\d+)", line)
        if m:
            section = int(m[1])
        elif line.startswith("## "):
            section = None
        atomic = re.match(r'\| (53|54) \| "(.+?)" \|', line)
        row = re.match(r'\| "(.+?)" \|', line)
        if atomic:
            page, quote = int(atomic[1]), atomic[2]
        elif section and row:
            page, quote = section, row[1]
        else:
            continue
        checked += 1
        if quote not in pages[page]:
            failures.append(f"{f.name}: Page {page}: {quote!r}")
print(f"files={len(files)} quote_checks={checked} failures={len(failures)}")
print("\n".join(failures))
raise SystemExit(1 if failures or not checked else 0)
