#!/usr/bin/env python3
"""Verify CJ-030's additive lexical-onset correction to CJ-019.

The CJ-019 and CJ-026 scripts are rerun against the unchanged historical
base. This script checks CJ-030's 12 exact page/quote additions, reconciles
the specified begin/start/commence whole-word screen over all 100 printed
pages with the base-plus-addendum inventory, and checks the combined counts.
It does NOT prove general semantic completeness or validate interpretation.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PARENT = ROOT / "solving/findings/CJ-015__sam__repaired-temporal-inventory.md"
BASE_FINDING = ROOT / "solving/findings/CJ-019__leo__temporal-inventory-audit.md"
ADDENDUM = ROOT / "solving/findings/CJ-030__leo__temporal-onset-repair.md"
BASE_CHECK = ROOT / "solving/scripts/CJ-019__leo__verify-temporal-inventory.py"
CHALLENGE_CHECK = ROOT / "solving/scripts/CJ-026__zoe__audit-cj019-omissions.py"
EXPECTED_PAGES = list(range(1, 101))
EXPECTED_BASE_PAIRS = 619
EXPECTED_BASE_ADDITIONS = 158
EXPECTED_COMBINED_PAIRS = 631
EXPECTED_COMBINED_ADDITIONS = 170
EXPECTED_REMOVED = {(12, "But a softer fellow")}
EXPECTED_CJ017 = {
    (1, "St. Lazarus-in-the-Chine is full, no doubt, already"),
    (3, "they had always been very good to me"),
    (5, "I always used Bisto myself"),
}
EXPECTED_NEW = {
    (6, "I started my fellow garden enthusiast on the foxgloves"),
    (14, "her companion started"),
    (18, "even to start with, for a course of soup, and then another of dishes"),
    (33, "He started reading a letter from a woman"),
    (40, "I began to ask myself disconcerting questions"),
    (44, "the second wife’s brother had begun to suspect"),
    (50, "I begin at the beginning"),
    (51, "As I progressed, I began to remember what my favourite author had called him"),
    (58, "the over-vague conversation he began to force on me"),
    (62, "Yes, I began to understand"),
    (65, "I started to read Hardy’s exquisite production"),
    (70, "finish what I had begun"),
}
EXPECTED_HITS = {
    6: 1,
    10: 1,
    14: 1,
    18: 1,
    28: 1,
    33: 1,
    40: 1,
    44: 1,
    47: 1,
    48: 1,
    50: 2,
    51: 1,
    58: 1,
    62: 1,
    65: 1,
    70: 1,
    82: 1,
    88: 1,
}
LEXICAL_CANDIDATE = re.compile(
    r"\b(?:begin|begins|began|begun|beginning|start|starts|started|starting|"
    r"commence|commences|commenced|commencing)\b",
    re.IGNORECASE,
)


def sections(text: str, heading_pattern: str) -> dict[int, str]:
    matches = list(re.finditer(heading_pattern, text, re.MULTILINE))
    numbers = [int(match.group(1)) for match in matches]
    assert numbers == EXPECTED_PAGES, (heading_pattern, numbers)
    return {
        int(match.group(1)): text[
            match.end() : matches[index + 1].start()
            if index + 1 < len(matches)
            else len(text)
        ]
        for index, match in enumerate(matches)
    }


def table_quotes(page_sections: dict[int, str]) -> tuple[set[tuple[int, str]], dict[int, set[str]]]:
    all_quotes: set[tuple[int, str]] = set()
    by_page: dict[int, set[str]] = {page: set() for page in EXPECTED_PAGES}
    for page, block in page_sections.items():
        for line in block.splitlines():
            if not line.startswith("| “"):
                continue
            first_cell = line.split("|", 2)[1]
            quotes = re.findall(r"“([^”]+)”", first_cell)
            assert quotes, (page, line)
            for quote in quotes:
                assert quote.strip(), (page, line)
                all_quotes.add((page, quote))
                by_page[page].add(quote)
    return all_quotes, by_page


def correction_rows(text: str) -> set[tuple[int, str]]:
    start = text.index("## Evidence — additive page-local corrections")
    end = text.index("\n## Candidate-sweep dispositions", start)
    table = text[start:end]
    result = set()
    for line in table.splitlines():
        match = re.match(r"^\| (\d+) \| “([^”]+)” \|", line)
        if match:
            result.add((int(match.group(1)), match.group(2)))
    return result


def declared_candidate_rows(text: str) -> dict[int, int]:
    start = text.index("## Candidate-sweep dispositions")
    end = text.index("\n## Method and limits", start)
    table = text[start:end]
    rows = {
        int(page): int(count)
        for page, count in re.findall(r"^\| (\d+) \| (\d+) \| .+ \|$", table, re.MULTILINE)
    }
    return rows


def main() -> None:
    # Reproduce the pre-correction baseline and the independent challenge on
    # that immutable baseline before checking the additive correction.
    subprocess.run([sys.executable, str(BASE_CHECK)], check=True)
    subprocess.run([sys.executable, str(CHALLENGE_CHECK)], check=True)

    source_text = SOURCE.read_text(encoding="utf-8")
    parent_text = PARENT.read_text(encoding="utf-8")
    base_text = BASE_FINDING.read_text(encoding="utf-8")
    addendum_text = ADDENDUM.read_text(encoding="utf-8")
    source_pages = sections(source_text, r"^## Page (\d+)\s*$")

    parent_inventory = parent_text[
        parent_text.index("## Per-page inventory") : parent_text.index(
            "\n## 4. False positives and exclusions"
        )
    ]
    parent_pages = sections(parent_inventory, r"^### Page (\d+)\s*$")
    base_start = base_text.index("## Corrected per-page inventory")
    base_end = base_text.index("\n## Ambiguous scope decisions and exclusions", base_start)
    base_inventory = base_text[base_start:base_end]
    base_pages = sections(base_inventory, r"^### Page (\d+)\s*$")

    parent_pairs, _ = table_quotes(parent_pages)
    base_pairs, base_by_page = table_quotes(base_pages)
    correction_pairs = correction_rows(addendum_text)
    assert correction_pairs == EXPECTED_NEW, (
        sorted(correction_pairs - EXPECTED_NEW),
        sorted(EXPECTED_NEW - correction_pairs),
    )
    assert len(base_pairs) == EXPECTED_BASE_PAIRS, len(base_pairs)
    assert len(correction_pairs) == 12
    assert not (base_pairs & correction_pairs), sorted(base_pairs & correction_pairs)

    base_added = base_pairs - parent_pairs
    base_removed = parent_pairs - base_pairs
    assert len(base_added) == EXPECTED_BASE_ADDITIONS, len(base_added)
    assert base_removed == EXPECTED_REMOVED, sorted(base_removed)

    combined_pairs = base_pairs | correction_pairs
    combined_by_page = {page: set(quotes) for page, quotes in base_by_page.items()}
    for page, quote in correction_pairs:
        combined_by_page[page].add(quote)
    combined_added = combined_pairs - parent_pairs
    combined_removed = parent_pairs - combined_pairs
    assert len(combined_pairs) == EXPECTED_COMBINED_PAIRS, len(combined_pairs)
    assert len(combined_added) == EXPECTED_COMBINED_ADDITIONS, len(combined_added)
    assert combined_removed == EXPECTED_REMOVED, sorted(combined_removed)
    for page, quote in EXPECTED_CJ017:
        assert quote in combined_by_page[page], (page, quote)

    grep_checks = 0
    for page, quote in sorted(correction_pairs):
        assert quote in source_pages[page], (page, quote, "not present on cited page")
        result = subprocess.run(
            ["grep", "-nF", "--", quote, str(SOURCE)],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        grep_checks += 1
        assert result.returncode == 0, (page, quote, "grep -F failed")

    actual_hits: dict[int, int] = {}
    base_hit_count = 0
    correction_hit_count = 0
    for page, source_page in source_pages.items():
        matches = list(LEXICAL_CANDIDATE.finditer(source_page))
        if not matches:
            continue
        actual_hits[page] = len(matches)
        for match in matches:
            word = match.group(0)
            page_quotes = combined_by_page[page]
            assert any(
                re.search(rf"\b{re.escape(word)}\b", quote, re.IGNORECASE)
                for quote in page_quotes
            ), (page, word, "lexical hit absent from combined page table")
            if any(
                re.search(rf"\b{re.escape(word)}\b", quote, re.IGNORECASE)
                for quote in base_by_page[page]
            ):
                base_hit_count += 1
            else:
                assert any(
                    item_page == page
                    and re.search(rf"\b{re.escape(word)}\b", quote, re.IGNORECASE)
                    for item_page, quote in correction_pairs
                ), (page, word, "not represented by correction")
                correction_hit_count += 1
    assert actual_hits == EXPECTED_HITS, (actual_hits, EXPECTED_HITS)
    assert sum(actual_hits.values()) == 19, sum(actual_hits.values())
    assert base_hit_count == 6, base_hit_count
    assert correction_hit_count == 13, correction_hit_count
    assert declared_candidate_rows(addendum_text) == EXPECTED_HITS

    review_start = addendum_text.index("## Candidate-sweep dispositions")
    review_end = addendum_text.index("## Method and limits", review_start)
    review_text = addendum_text[review_start:review_end]
    listed_review_pages = re.findall(r"^\| (\d+) \| (\d+) \|", review_text, re.MULTILINE)
    assert len(listed_review_pages) == len(EXPECTED_HITS)
    assert "does not test general semantic completeness" in addendum_text.lower()
    assert "semantic completeness" in Path(__file__).read_text(encoding="utf-8").lower()

    print(
        "PASS: CJ-030 adds 12 exact page/quote pairs (12 grep -F checks); "
        "CJ-019 base 619 + correction 12 = 631 unique pairs; "
        "170 additions and the same single Page 12 removal versus CJ-015; "
        "all three CJ-017 witnesses retained; 19 whole-word begin/start/commence "
        "hits across 18 pages accounted for (6 in base, 13 occurrences in 12 "
        "correction pairs). This targeted check does not prove semantic completeness."
    )


if __name__ == "__main__":
    main()
