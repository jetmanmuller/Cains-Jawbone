#!/usr/bin/env python3
"""Audit the literal quote/page anchors cited in the CJ-169 Pages 5–6 findings.

This checks page membership and exact strings only; it does not establish
literary-source identification or inventory completeness.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PAGES = {}
current = None
for line in SOURCE.read_text(encoding="utf-8").splitlines():
    match = re.fullmatch(r"## Page (\d+)", line)
    if match:
        current = int(match.group(1))
        PAGES[current] = []
    elif current is not None:
        PAGES[current].append(line)
PAGES = {page: "\n".join(lines) for page, lines in PAGES.items()}

# (printed page, exact excerpt), copied from the finding evidence tables.
QUOTES = [
    (5, "Thomas Hardy had been"),
    (5, "something vaguely Buddhistic"),
    (5, "He went on about Browning."),
    (5, "a certain good-looking Evelyn Hope was dead"),
    (5, "I always used Bisto myself"),
    (5, "Cerebos and Cerebos and Cerebos"),
    (5, "Emperor’s Peg---equal parts of vitriol and applejack"),
    (5, "cut out the stops"),
    (5, "incontinently powdered my nose"),
    (6, "Achilles thought to take from the lips of Cressida"),
    (6, "Electric Febrifuge may be"),
    (6, "bad for life’s fitful fever"),
    (6, "I started my fellow garden enthusiast on the foxgloves."),
    (6, "parti-panties"),
    (6, "Mrs. Gay used to lie upon her visits"),
    (6, "nightmares of the Speckled Band"),
    (6, "the only dangling bell-wire in all the place"),
]

errors = []
if 5 not in PAGES or 6 not in PAGES:
    errors.append("printed Page 5 or Page 6 heading absent")
for page, quote in QUOTES:
    if page not in PAGES or quote not in PAGES[page]:
        errors.append(f"Page {page}: exact quote not found: {quote!r}")
print(f"Checked {len(QUOTES)} exact quote/page anchors on Pages 5–6")
if errors:
    print("FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print("PASS: all anchors occur on the stated printed page")
print("Scope: literal quote/page membership only; not source attribution or completeness.")
