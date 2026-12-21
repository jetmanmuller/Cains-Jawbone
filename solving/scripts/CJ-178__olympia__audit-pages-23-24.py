#!/usr/bin/env python3
"""Audit exact quote/page anchors for the CJ-178 Pages 23–24 inventory.

This proves only literal page membership of the declared spans. It does not
prove literary source attribution, interpretive confidence, or completeness.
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

# Exact anchors copied from the page-local and atomic finding evidence tables.
QUOTES = [
    (23, "Bill to Solve the Traffic Problem. Bill to improve the Secondary Schools."),
    (23, "the Duchess of that name"),
    (23, "the Wimpole Street singer"),
    (23, "Toll slowly, a match box rhythm."),
    (23, "Bryant and, of course, May."),
    (23, "Rub gently, she is here, under the snow."),
    (23, "Poor Oscar. Nor will the ends drop off. Nor can her eyes go out."),
    (23, "Pure Francis Thompson. He sold matches."),
    (23, "Fidelia Faustina Flora Blackwood, sister of Ebenezer Blackwood"),
    (23, "the Left Luggage Office"),
    (23, "Alexander having his first, and perhaps his second"),
    (23, "I think wistfully of the poet’s lines:"),
    (23, "But rum alone’s the tipple, and the heart’s delight"),
    (24, "Of Cathleen, the daughter of Houlihan."),
    (24, "This was an infernal nuisance ; a Chinese confrère of mine might even have called it a hellebore."),
    (24, "wild jasmine much as he reacted to roses. He throve on my roses."),
    (24, "Puffing at Gianaclis"),
    (24, "to carry the name of fourteen popes and two anti-popes"),
    (24, "To share it with Giulio de Medici"),
    (24, "the quality of mercy was little exerted, much less strained"),
    (24, "the poor old Ahkoond of Swat"),
    (24, "asked the poor old Ahkoond of Swat to share a dream next with her heart"),
    (24, "among these decorative but vestigial flowers."),
]

errors = []
if 23 not in PAGES or 24 not in PAGES:
    errors.append("printed Page 23 or Page 24 heading absent")
for page, quote in QUOTES:
    if page not in PAGES or quote not in PAGES[page]:
        errors.append(f"Page {page}: exact quote not found: {quote!r}")
print(f"Checked {len(QUOTES)} exact quote/page anchors on Pages 23–24")
if errors:
    print("FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print("PASS: all anchors occur on the stated printed page")
print("Scope: literal quote/page membership only; not attribution or completeness.")
