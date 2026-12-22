#!/usr/bin/env python3
"""Reproduce and check the CJ-190 Pages 47-48 reference/allusion quote census.

What this script establishes (mechanical facts only):

  * Cains_Jawbone_full_text.md parses into 100 ordered printed-page sections
    and still matches the pinned SHA-256;
  * every quoted span used by the CJ-190 inventory occurs on the printed page
    the inventory states, with the recorded on-page and whole-book counts;
  * the declared proper-name / token census for Pages 47-48 (exact,
    case-sensitive literals) has the recorded whole-book page sets;
  * every quoted span also occurs verbatim in the main inventory markdown, so
    the finding and the manifest cannot drift apart.

What it does NOT establish: that any identification is correct, that the
candidate list is semantically exhaustive, or anything about page order,
chronology, narrator/character identity, murders or motives.

Usage:
    python3 solving/scripts/CJ-190__reuben__verify-pages-47-48-inventory.py --write
    python3 solving/scripts/CJ-190__reuben__verify-pages-47-48-inventory.py --check
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = ROOT / "solving/findings/CJ-190__reuben__pages-47-48-quote-manifest.json"
INVENTORY = ROOT / "solving/findings/CJ-190__reuben__pages-47-48-allusion-inventory.md"

SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# (entry id, printed page, exact quoted span, short label)
ENTRIES: list[tuple[str, int, str, str]] = [
    ("P47-01", 47, "Babs now moves across the vision", "name: Babs (first occurrence)"),
    ("P47-02", 47, "two straight downfalls, as it were, of copper upon her head", "hair imagery: copper downfalls"),
    ("P47-03", 47, "had split in terror into twin cataracts", "simile: twin cataracts"),
    ("P47-04", 47, "the first, much needed rain of the week", "excluded: weather/relative time"),
    ("P47-05", 47, "a birth of little silver frogs all along the road", "rain imagery: silver frogs"),
    ("P47-06", 47, "We were sitting in the verandah", "loanword: verandah"),
    ("P47-07", 47, "I always think of that, even in England", "place name: England"),
    ("P47-08", 47, "it is actually she and not Babs that has got me", "idiom: got me (repeated)"),
    ("P47-09", 47, "Got me, that is a terrible conjunction of two little words", "metalanguage: conjunction of two little words"),
    ("P47-10", 47, "Henry does not like it at all", "name: Henry"),
    ("P47-11", 47, "thoughts of Orange Pekoe to a Special Orange Supreme", "tea grade: Orange Pekoe / Special Orange Supreme"),
    ("P48-01", 48, "I had always thought that Tate essentially meant sugar", "name/brand: Tate / sugar"),
    ("P48-02", 48, "under the gas fire and pulled out when there was nobody else", "object/action: gas fire"),
    ("P48-03", 48, "But he said to her, as in the game a lot of them played there once", "parlour game echo: Consequences"),
    ("P48-04", 48, "had wormed his way into the Book of Common Prayer", "named text: Book of Common Prayer (with Tate)"),
    ("P48-05", 48, "But I didn\u2019t think he would tast so good ; I preferred the sugar one", "spelling anomaly: tast"),
    ("P48-06", 48, "I thought they were together too much", "excluded: ordinary narration"),
    ("P48-07", 48, "I became convinced that I must be a sad dog", "period idiom: sad dog"),
    ("P48-08", 48, "I tried to remember all the times when one of the other sex had preoccupied me", "excluded: ordinary narration"),
    ("P48-09", 48, "I tried to forgive", "excluded: ordinary narration"),
    ("P48-10", 48, "He called her Crataegus Oxyacantha over the cocktails", "binomial: Crataegus Oxyacantha"),
    ("P48-11", 48, "I knew it by the way he laughed, and I too rolled about", "excluded: ordinary narration"),
    ("P48-12", 48, "But I liked the real way to call her best", "cue to common name of Crataegus Oxyacantha"),
    ("P48-13", 48, "I met Ecky that evening, he was very happy ; but just about all in", "name: Ecky; idiom: all in"),
    ("P48-14", 48, "When I greeted him he nearly fell on my nose", "phrase echo: fell on my nose"),
]

# Exact, case-sensitive literals from Pages 47-48; reports whole-book page sets.
NAME_CENSUS: list[str] = [
    "Babs", "Henry", "England", "Orange", "Pekoe", "verandah",
    "cataracts", "silver frogs", "Got me", "got me",
    "Tate", "sugar", "Book of Common Prayer", "tast", "sad dog",
    "Crataegus", "Oxyacantha", "cocktails", "Ecky", "all in", "my nose",
]


def parse_pages(text: str) -> dict[int, str]:
    headers = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    order = [int(h.group(1)) for h in headers]
    if order != list(range(1, 101)):
        raise ValueError(f"expected printed headings 1-100 in order; got {order}")
    pages: dict[int, str] = {}
    for i, header in enumerate(headers):
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        pages[int(header.group(1))] = text[header.end():end].strip("\n").strip()
    return pages


def build(pages: dict[int, str], digest: str) -> dict:
    quotes = []
    for entry_id, page, quote, label in ENTRIES:
        quotes.append({
            "id": entry_id,
            "page": page,
            "label": label,
            "quote": quote,
            "occurrences_on_page": pages[page].count(quote),
            "occurrences_in_book": sum(body.count(quote) for body in pages.values()),
        })
    census = []
    for literal in NAME_CENSUS:
        hits = {p: body.count(literal) for p, body in sorted(pages.items()) if literal in body}
        census.append({
            "literal": literal,
            "pages": sorted(hits),
            "total_occurrences": sum(hits.values()),
        })
    return {
        "task": "CJ-190",
        "agent": "reuben",
        "source_file": "Cains_Jawbone_full_text.md",
        "source_sha256": digest,
        "pages_covered": [47, 48],
        "page_lengths_chars": {str(p): len(pages[p]) for p in (47, 48)},
        "page_word_counts_whitespace": {str(p): len(pages[p].split()) for p in (47, 48)},
        "quote_entries": quotes,
        "name_census": census,
        "scope_note": (
            "Mechanical census only: quote/page membership, whole-book occurrence "
            "counts and declared-literal page sets. No identification, "
            "exhaustiveness, ordering, chronology, identity, murder or motive "
            "claim is made or verified here."
        ),
    }


def main(argv: list[str]) -> int:
    mode = argv[1] if len(argv) > 1 else "--check"
    if mode not in {"--check", "--write"}:
        print(f"unknown mode {mode!r}; use --check or --write")
        return 2

    text = SOURCE.read_text(encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != SOURCE_SHA256:
        print(f"FAIL: source SHA-256 mismatch: {digest} != {SOURCE_SHA256}")
        return 1

    pages = parse_pages(text)
    data = build(pages, digest)

    if mode == "--write":
        MANIFEST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"WROTE {MANIFEST.relative_to(ROOT)} ({len(data['quote_entries'])} quotes, {len(data['name_census'])} literals)")
        return 0

    errors: list[str] = []
    if not MANIFEST.exists():
        errors.append(f"missing manifest: {MANIFEST.relative_to(ROOT)}")
    else:
        existing = json.loads(MANIFEST.read_text(encoding="utf-8"))
        if existing != data:
            errors.append("manifest does not match freshly computed data")

    for q in data["quote_entries"]:
        if q["occurrences_on_page"] != 1:
            errors.append(f"{q['id']}: expected 1 occurrence on Page {q['page']}, got {q['occurrences_on_page']}")
        if q["occurrences_in_book"] != 1:
            errors.append(f"{q['id']}: expected 1 occurrence in book, got {q['occurrences_in_book']}")

    if not INVENTORY.exists():
        errors.append(f"missing inventory: {INVENTORY.relative_to(ROOT)}")
    else:
        inv_text = INVENTORY.read_text(encoding="utf-8")
        for q in data["quote_entries"]:
            if q["quote"] not in inv_text:
                errors.append(f"{q['id']}: quote not found verbatim in {INVENTORY.name}: {q['quote']!r}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(f"OK: {len(data['quote_entries'])} quotes verified on Pages 47-48 and in {INVENTORY.name}; "
          f"{len(data['name_census'])} literals checked; SHA-256 matches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
