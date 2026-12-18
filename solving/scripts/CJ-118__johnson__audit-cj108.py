#!/usr/bin/env python3
"""Independent audit of the merged CJ-108 Page 16 antecedent screen.

This audit re-parses printed-page headings (rather than importing or invoking
the author's script), re-censuses three declared token families, verifies the
candidate pool and every excerpt displayed in the CJ-108 attempt/finding, and
checks the printed Page 15 control boundary. It makes no predecessor-absence
or exhaustiveness claim outside those families.

Read-only. Run with --check; exits nonzero on any mismatch.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
failures: list[str] = []
checks = 0


def check(condition: bool, label: str) -> None:
    global checks
    checks += 1
    state = "PASS" if condition else "FAIL"
    print(f"{state}  {label}")
    if not condition:
        failures.append(label)


text = SOURCE.read_text(encoding="utf-8")
headings = list(re.finditer(r"(?m)^## Page ([0-9]+)\s*$", text))
heading_numbers = [int(match.group(1)) for match in headings]
check(
    heading_numbers == list(range(1, 101)),
    "printed page headings occur once each in order from 1 through 100",
)

pages: dict[int, str] = {}
for index, match in enumerate(headings):
    end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
    pages[int(match.group(1))] = text[match.end() : end].strip()
check(len(pages) == 100 and 15 in pages and 16 in pages,
      "100 page bodies parsed, including Pages 15 and 16")

# Reproduce the author's three declared case-insensitive substring families
# using this independent parser; then cross-check with whole-word variants.
declared_families = {
    "EYEBROW": re.compile(r"eyebrow", re.IGNORECASE),
    "EXPLOSION": re.compile(r"explosion", re.IGNORECASE),
    "AUNT MARY": re.compile(r"aunt mary", re.IGNORECASE),
}
declared_hits: dict[str, list[int]] = {}
for label, pattern in declared_families.items():
    declared_hits[label] = [page for page in range(1, 101) if pattern.search(pages[page])]
    print(f"declared {label}: {declared_hits[label]}")
    check(declared_hits[label] == [16], f"declared {label} family occurs on Page 16 only")

whole_word_families = {
    "EYEBROW": re.compile(r"\beyebrows?\b", re.IGNORECASE),
    "EXPLOSION": re.compile(r"\bexplosions?\b", re.IGNORECASE),
    "AUNT MARY": re.compile(r"\baunt\s+mary\b", re.IGNORECASE),
}
for label, pattern in whole_word_families.items():
    word_hits = [page for page in range(1, 101) if pattern.search(pages[page])]
    print(f"whole-word {label}: {word_hits}")
    check(word_hits == [16], f"whole-word {label} cross-check matches Page 16 only")

candidate_pool = sorted({page for page_list in declared_hits.values() for page in page_list} - {16})
print(f"candidate pool outside Page 16: {candidate_pool}")
check(candidate_pool == [], "declared-family candidate pool outside Page 16 is empty")

# Exact excerpts in the CJ-108 attempt and finding. The source page is taken
# from the printed heading parser above, not from line-number coincidence.
spans = [
    (16, "One’s eyebrows were one’s own, I always thought."),
    (16, "Though I did remember a case---Aunt Mary’s, to be precise---when it was not so."),
    (16, "She had met him after the explosion, of course ;"),
    (16, "And they dropped, naturally, like two fuzzy caterpillars into the clear soup at supper."),
    (16, "The old days."),
    (16, "the man who made up for"),
    (15, "they were both struck by lightning."),
    (15, "Sarah’s left eye was injured, and there appeared a black spot on her breast."),
    (15, "but not the least sign of life was found in either."),
]
for page, excerpt in spans:
    check(excerpt in pages[page], f"Page {page} contains displayed excerpt: {excerpt[:56]}...")

# Reproduce the two longer display-level excerpts and the control's page edge.
check(
    "One’s eyebrows were one’s own, I always thought. Though I did remember a case---Aunt Mary’s, to be precise---when it was not so. She had met him after the explosion, of course"
    in pages[16],
    "Page 16 opening excerpt through 'of course' is contiguous and literal",
)
check(
    pages[15].endswith("but not the least sign of life was found in either."),
    "Page 15 closes with the quoted 'not the least sign of life' sentence",
)
check(
    not any(pattern.search(pages[15]) for pattern in declared_families.values()),
    "printed Page 15 control carries none of the three declared families",
)

print(f"\n--check: {checks} assertions; failures={len(failures)}")
sys.exit(1 if failures else 0)
