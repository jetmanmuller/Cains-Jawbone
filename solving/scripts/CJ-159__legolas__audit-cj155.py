#!/usr/bin/env python3
"""Independent bounded audit of CJ-155's transformation and literal spans.

This parser does not import either CJ-134 or CJ-155 author checker. It checks
printed page headings and each of the 510 successor JSON spans directly
against source page bodies, reconstructs the exact stated 7-removal/1-addition
transformation from CJ-134 data, and verifies the rendered successor sections.
It does not validate inherited semantic labels or claim overall completeness.

Run from repository root:
    python3 solving/scripts/CJ-159__legolas__audit-cj155.py
"""
from __future__ import annotations
import copy
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ORIGINAL = ROOT / "solving/findings/CJ-134__jupiter__narrator-index-data.json"
SUCCESSOR = ROOT / "solving/findings/CJ-155__boromir__narrator-index-data.json"
INDEX = ROOT / "solving/findings/CJ-155__boromir__narrator-index.md"
SOURCE_SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
ORIGINAL_SHA = "d924b2223b0f80a964532c430ba444b2c7d593c1d7a3811f6ffb455af838100c"
SUCCESSOR_SHA = "c46bc494bb7c17446f041d6482cecdb6d7b30153cf160355d9cd14911cb6e234"

REMOVALS = {
    36: ("QUOTE-I", "Your good uncle, whom you count the father of your fortune, longed for this alliance."),
    41: ("QUOTE-I", "Then I remembered Henry’s favourite quotation :"),
    44: ("BODY", "Hodge, in the luxury of his first St. Bruno, kept on exacerbating the corner of my eye by fingering his sebaceous arrangement."),
    49: ("QUOTE-I", "I echoed the words of the poet :"),
    65: ("QUOTE-I", "All women become like their mothers. That is their tragedy. No man does. That’s his."),
    86: ("QUOTE-I", "I found myself thinking with a strange weakness of the poet’s lines :"),
    87: ("QUOTE-I", "Of the old bold mate of Henry Morgan."),
}
ADDITION = {
    "cat": "QUOTE-I",
    "layer": "quotation",
    "quote": "No more by thee my steps shall be for ever and for ever.",
    "note": "Possible embedded/allusive verse: first-person possessive “my”; literary layer is uncertain, and an ordinary narrator-prose reading remains possible. No external source identification.",
    "strength": "weak",
}
EXPECTED_META_UPDATES = {
    "task": "CJ-155",
    "agent": "boromir",
    "date": "20261220",
    "entry_count": 510,
    "repair_of": "CJ-134; bounded to CJ-136 explicit challenge, not a complete semantic re-audit",
}

def parse_source(text: str) -> tuple[list[int], dict[int, str]]:
    headings = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    order = [int(m.group(1)) for m in headings]
    bodies: dict[int, str] = {}
    for i, match in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        bodies[int(match.group(1))] = text[match.end():end].strip()
    return order, bodies


def count_entries(data: dict) -> int:
    return sum(len(data["pages"][str(page)]["entries"]) for page in range(1, 101))


def main() -> int:
    checks = 0
    failures: list[str] = []
    def test(condition: bool, label: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(label)

    source_bytes = SOURCE.read_bytes()
    source_text = source_bytes.decode("utf-8")
    source_sha = hashlib.sha256(source_bytes).hexdigest()
    original_bytes = ORIGINAL.read_bytes()
    successor_bytes = SUCCESSOR.read_bytes()
    original_sha = hashlib.sha256(original_bytes).hexdigest()
    successor_sha = hashlib.sha256(successor_bytes).hexdigest()
    source_order, bodies = parse_source(source_text)
    original = json.loads(original_bytes)
    successor = json.loads(successor_bytes)

    test(source_sha == SOURCE_SHA, f"unexpected source SHA-256: {source_sha}")
    test(original_sha == ORIGINAL_SHA, f"unexpected original-data SHA-256: {original_sha}")
    test(successor_sha == SUCCESSOR_SHA, f"unexpected successor-data SHA-256: {successor_sha}")
    test(source_order == list(range(1, 101)), "source printed headings are not exactly Pages 1–100 in order")
    test(list(map(int, original["pages"].keys())) == list(range(1, 101)), "original JSON page keys are not 1–100 in order")
    test(list(map(int, successor["pages"].keys())) == list(range(1, 101)), "successor JSON page keys are not 1–100 in order")
    test(original["meta"].get("source_sha256") == source_sha, "original JSON does not declare the pinned source hash")
    test(successor["meta"].get("source_sha256") == source_sha, "successor JSON does not declare the pinned source hash")
    test(original["meta"].get("entry_count") == 516 and count_entries(original) == 516, "original entry count is not 516")
    test(successor["meta"].get("entry_count") == 510 and count_entries(successor) == 510, "successor entry count is not 510")

    expected = copy.deepcopy(original)
    for page, (category, quote) in REMOVALS.items():
        entries = expected["pages"][str(page)]["entries"]
        hits = [i for i, entry in enumerate(entries) if entry.get("cat") == category and entry.get("quote") == quote]
        test(len(hits) == 1, f"original Page {page}: expected one exact {category} row, got {len(hits)}")
        if len(hits) == 1:
            removed = entries.pop(hits[0])
            test(removed.get("quote") in bodies[page], f"removed quote not literal on Page {page}")
    expected["pages"]["60"]["entries"].append(ADDITION)
    expected["meta"].update(EXPECTED_META_UPDATES)
    test(successor == expected, "successor is not exactly original data minus seven declared rows plus one declared Page 60 row and metadata updates")
    for page, entry in [(60, ADDITION)]:
        test(entry["quote"] in bodies[page], f"Page {page} addition is not literal on its printed page")
        occurrences = sum(1 for item in successor["pages"][str(page)]["entries"] if item == entry)
        test(occurrences == 1, f"Page {page} addition occurs {occurrences} times")

    # Independently check every inherited and new span against its source page
    # and ensure each exact quote is present in the rendered successor artifact.
    rendered = INDEX.read_text(encoding="utf-8")
    actual_count = 0
    for page in range(1, 101):
        entries = successor["pages"][str(page)].get("entries", [])
        test(bool(entries), f"successor Page {page}: no entries")
        for index, entry in enumerate(entries, 1):
            actual_count += 1
            quote = entry.get("quote", "")
            test(bool(quote), f"Page {page} entry {index}: empty quote")
            test(quote in bodies[page], f"Page {page} entry {index}: quote absent from its printed source page")
            test(quote in rendered, f"Page {page} entry {index}: exact quote absent from rendered successor index")
    test(actual_count == 510, f"independently visited {actual_count} successor entries, not 510")

    rendered_pages = [int(x) for x in re.findall(r"^### Page (\d+)\s*$", rendered, re.MULTILINE)]
    test(rendered_pages == list(range(1, 101)), "rendered successor index does not have exactly one ordered section per page")
    test("Possible" in successor["pages"]["60"]["entries"][-1]["note"], "Page 60 note does not preserve Possible qualification")
    test("ordinary narrator-prose reading remains possible" in successor["pages"]["60"]["entries"][-1]["note"], "Page 60 note omits the ordinary-prose alternative")

    print(f"CJ-159 independent audit: {checks} assertions, {len(failures)} failures")
    print(f"Source SHA-256: {source_sha}; original rows: {count_entries(original)}; successor rows checked: {actual_count}; pages: {len(rendered_pages)}")
    print(f"Exact transform: seven unique removals and one Page 60 addition; source quote checks: {actual_count}/510")
    for failure in failures:
        print("FAIL:", failure)
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())
