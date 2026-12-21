#!/usr/bin/env python3
"""Reproduce and check the CJ-170 Pages 7-8 reference/allusion quote census.

What this script establishes (mechanical facts only):

  * the source parses into 100 ordered printed-page sections and still has
    the pinned SHA-256;
  * every quoted span used by the CJ-170 inventory occurs on the printed page
    the inventory states, the stated number of times, and occurs nowhere else
    in the book (whole-file occurrence count);
  * the declared proper-name/token census for Pages 7-8 (exact, case-sensitive
    literals) has the recorded whole-book page sets;
  * every quoted span also occurs verbatim in the inventory finding markdown,
    so the finding and the manifest cannot drift apart.

What it does NOT establish: that any identification is correct, that the
candidate list is semantically exhaustive, or anything about page order,
chronology, identities, murders or motives.

Usage:
    python3 solving/scripts/CJ-170__ephesus__verify-pages-7-8-inventory.py --check
    python3 solving/scripts/CJ-170__ephesus__verify-pages-7-8-inventory.py --write
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = ROOT / "solving/findings/CJ-170__ephesus__pages-7-8-quote-manifest.json"
INVENTORY = ROOT / "solving/findings/CJ-170__ephesus__pages-7-8-allusion-inventory.md"

SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# (entry id, printed page, exact quoted span, short label)
ENTRIES: list[tuple[str, int, str, str]] = [
    ("P7-01", 7, "after rereading Typhoon", "title: Typhoon"),
    ("P7-02", 7, "It had always struck me as a remarkable work", "comment on the named work"),
    ("P7-03", 7, "Now was the hour when Charles Victor Hugo Renard-Beinsky had risen untimely",
     "composite proper name"),
    ("P7-04", 7, "for the sake of the investigating judge", "legal office"),
    ("P7-05", 7, "the slap of the Firth of Forth above the heart", "place name in simile"),
    ("P7-06", 7, "wading out over the coal dust in the morning", "coal-waste shore detail"),
    ("P7-07", 7, "who would believe an investigator who had not stirred from Baker Street?",
     "street name in detective frame"),
    ("P7-08", 7, "I was a judge, but with no sombre little cap", "judicial head-covering"),
    ("P7-09", 7, "no machinery to make my judgements effective", "excluded: no referent"),
    ("P7-10", 7, "Would I be comforted by a Jew\u2019s lime and the concomitant odour?",
     "obscure phrase: Jew's lime"),
    ("P7-11", 7, "I tried, and felt relieved.", "sequel clause to the Jew's lime question"),
    ("P7-12", 7, "to read Conrad in search of his Youth, or in Search of a Father, was it?",
     "author plus two title-shaped phrases"),
    ("P7-13", 7, "But I had always found Conrad unreadable, as far from English as the Poles",
     "author plus Poles wordplay"),
    ("P8-01", 8, "Could I be developing a green-eyed streak?", "green-eyed idiom"),
    ("P8-02", 8, "I investigated the body before me with the aid of a powerful glass.",
     "glass = lens, period sense"),
    ("P8-03", 8, "I knew I ought to have the body as long as possible.", "have the body"),
    ("P8-04", 8, "I measured the distance carefully with my eye : a good forty inches",
     "excluded: measurement"),
    ("P8-05", 8, "I gathered from his talk that Guido looked his last to-day on the sausage place",
     "Guido / looked his last / sausage place"),
    ("P8-06", 8, "---furtively I knew how excellent---", "disjointed parenthesis"),
    ("P8-07", 8, "that Kilmarnock and Belmerino completely lost their heads",
     "two names plus beheading idiom"),
    ("P8-08", 8, "Later she was wearing the same bow---I loathed bows myself---",
     "bow homograph"),
    ("P8-09", 8, "he found them and trimmed the left end", "obscure action"),
    ("P8-10", 8, "Then he turned what he was holding a bit ; so that it pushed its way right through.",
     "a bit: possible tool pun"),
    ("P8-11", 8, "Then he twiddled the black knobby thing, and Mr. Hall burst in upon us.",
     "knobby thing plus Mr. Hall"),
    ("P8-12", 8, "The knobby thing was black and red.", "knobby thing restated"),
]

# Exact, case-sensitive literals taken from Pages 7-8; the census reports the
# set of printed pages on which each literal occurs anywhere in the book.
NAME_CENSUS: list[str] = [
    "Typhoon", "Charles Victor Hugo Renard-Beinsky", "Firth of Forth", "Baker Street",
    "Conrad", "Youth", "Search of a Father", "Poles", "Jew\u2019s lime",
    "Guido", "Kilmarnock", "Belmerino", "Mr. Hall", "knobby",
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
        "task": "CJ-170",
        "agent": "ephesus",
        "source_file": "Cains_Jawbone_full_text.md",
        "source_sha256": digest,
        "pages_covered": [7, 8],
        "page_lengths_chars": {str(p): len(pages[p]) for p in (7, 8)},
        "page_word_counts_whitespace": {str(p): len(pages[p].split()) for p in (7, 8)},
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
    pages = parse_pages(text)
    data = build(pages, digest)

    if mode == "--write":
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {MANIFEST.relative_to(ROOT)}")
        return 0

    failures: list[str] = []
    checks = 0

    checks += 1
    if digest != SOURCE_SHA256:
        failures.append(f"source SHA-256 changed: {digest}")

    inventory_text = INVENTORY.read_text(encoding="utf-8") if INVENTORY.exists() else ""
    if not inventory_text:
        failures.append(f"missing inventory finding {INVENTORY.relative_to(ROOT)}")

    for entry in data["quote_entries"]:
        checks += 3
        if entry["occurrences_on_page"] != 1:
            failures.append(
                f"{entry['id']}: {entry['occurrences_on_page']} occurrences on Page {entry['page']}")
        if entry["occurrences_in_book"] != 1:
            failures.append(
                f"{entry['id']}: {entry['occurrences_in_book']} occurrences in the whole book")
        if inventory_text and entry["quote"] not in inventory_text:
            failures.append(f"{entry['id']}: quote not quoted verbatim in the inventory finding")

    if MANIFEST.exists():
        committed = json.loads(MANIFEST.read_text(encoding="utf-8"))
        checks += 1
        if committed != data:
            failures.append("committed manifest differs from the recomputed census")
    else:
        failures.append(f"missing manifest {MANIFEST.relative_to(ROOT)}")

    for row in data["name_census"]:
        checks += 1
        if not row["pages"]:
            failures.append(f"census literal {row['literal']!r} occurs nowhere")

    print(f"source SHA-256 {digest}")
    print(f"pages parsed: {len(pages)}; quote entries: {len(data['quote_entries'])}; "
          f"census literals: {len(data['name_census'])}")
    for row in data["name_census"]:
        print(f"  census {row['literal']!r}: pages {row['pages']} "
              f"({row['total_occurrences']} occurrences)")
    print(f"checks run: {checks}; failures: {len(failures)}")
    for failure in failures:
        print(f"  FAIL {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
