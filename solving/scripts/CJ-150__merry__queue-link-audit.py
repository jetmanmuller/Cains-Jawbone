#!/usr/bin/env python3
"""Audit local markdown links in WORK_QUEUE.md without network access."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / "solving/WORK_QUEUE.md"
text = QUEUE.read_text(encoding="utf-8")
failures = []
checked = 0
for target in re.findall(r"\]\(([^)]+)\)", text):
    if target.startswith(("http://", "https://", "#")):
        continue
    path, _, fragment = target.partition("#")
    dest = ROOT / "solving" / path
    checked += 1
    if not dest.is_file():
        failures.append(f"missing local target: {target}")
        continue
    if fragment and dest.suffix == ".md":
        headings = []
        for line in dest.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("#"):
                heading = line.lstrip("#").strip().lower()
                heading = re.sub(r"[^a-z0-9 -]", "", heading).strip().replace(" ", "-")
                headings.append(heading)
        # GitHub drops punctuation and whitespace, but retains internal hyphens.
        if fragment.lower() not in headings:
            failures.append(f"missing markdown heading fragment: {target}")
if failures:
    print("FAIL", len(failures), "of", checked, "local links")
    print("\n".join(failures))
    raise SystemExit(1)
print(f"PASS: {checked} local queue links resolve (including heading fragments)")
