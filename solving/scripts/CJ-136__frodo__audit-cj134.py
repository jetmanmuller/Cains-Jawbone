#!/usr/bin/env python3
"""Independent mechanical audit for CJ-136 / the CJ-134 index.

This intentionally does not import the author checker. It separately parses
printed page headings and the JSON index, then validates page coverage,
literal quote membership, vocabulary, and the declared entry count. It also
prints QUOTE-I entries whose cited span has no recognizable first-person form
for human review; that diagnostic is not a completeness proof (French and
other inflected forms are not covered).

Run from the repository root:
    python3 solving/scripts/CJ-136__frodo__audit-cj134.py
"""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DATA = ROOT / "solving/findings/CJ-134__jupiter__narrator-index-data.json"
VALID_CATS = {"FRAME", "GENDER", "NAME", "ROLE", "KIN", "BODY", "HABIT", "SELF", "SPECIES", "QUOTE-I"}
VALID_LAYERS = {"scene", "memory", "speech", "quotation", "reflection", "hypothetical"}
VALID_STRENGTHS = {None, "strong", "moderate", "weak"}
ENGLISH_FP = re.compile(r"(?<![\w’])(?:I|me|my|mine|myself)(?![\w’])", re.I)

text = SOURCE.read_text(encoding="utf-8")
parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
pages = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
data = json.loads(DATA.read_text(encoding="utf-8"))
sections = {int(k): v for k, v in data["pages"].items()}
errors: list[str] = []
checks = 0

def test(condition: bool, label: str) -> None:
    global checks
    checks += 1
    if not condition:
        errors.append(label)

test(sorted(pages) == list(range(1, 101)), f"source headings not exactly 1..100: {sorted(pages)}")
test(sorted(sections) == list(range(1, 101)), f"index sections not exactly 1..100: {sorted(sections)}")
test(hashlib.sha256(SOURCE.read_bytes()).hexdigest() == data["meta"]["source_sha256"], "source SHA-256 differs from data metadata")
entry_count = 0
fp_pages = []
quote_i_no_english = []
for page_no in range(1, 101):
    section = sections.get(page_no, {})
    test(section.get("first_person") is True, f"Page {page_no}: first_person flag is not true")
    if section.get("first_person"):
        fp_pages.append(page_no)
    test(section.get("tense") in {"present", "past", "mixed"}, f"Page {page_no}: invalid tense tag")
    entries = section.get("entries", [])
    test(bool(entries), f"Page {page_no}: no index entries")
    for ix, entry in enumerate(entries, 1):
        entry_count += 1
        quote = entry.get("quote", "")
        test(bool(quote), f"Page {page_no} entry {ix}: empty quote")
        test(quote in pages.get(page_no, ""), f"Page {page_no} entry {ix}: quote absent from printed page")
        test(entry.get("cat") in VALID_CATS, f"Page {page_no} entry {ix}: invalid category")
        test(entry.get("layer") in VALID_LAYERS, f"Page {page_no} entry {ix}: invalid layer")
        test(entry.get("strength") in VALID_STRENGTHS, f"Page {page_no} entry {ix}: invalid strength")
        if entry.get("cat") == "QUOTE-I" and not ENGLISH_FP.search(quote):
            quote_i_no_english.append((page_no, quote))

test(entry_count == data["meta"].get("entry_count") == 516, f"entry count mismatch: {entry_count}")
print(f"CJ-136 independent mechanical audit: {checks} assertions, {len(errors)} failures; {entry_count} entries / {len(sections)} pages")
print(f"Source SHA-256: {hashlib.sha256(SOURCE.read_bytes()).hexdigest()}")
print(f"Pages tagged first-person: {len(fp_pages)} / 100")
print("QUOTE-I entries without a recognized English I/me/my/mine/myself form (review flags, not automatic failures):")
for page_no, quote in quote_i_no_english:
    print(f"  Page {page_no}: {quote!r}")
for error in errors:
    print("FAIL:", error)
raise SystemExit(1 if errors else 0)
