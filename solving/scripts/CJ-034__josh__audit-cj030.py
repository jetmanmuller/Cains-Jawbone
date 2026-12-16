#!/usr/bin/env python3
"""Independent audit of the bounded CJ-030 onset correction.

Checks exact printed-page membership of CJ-030's 12 additive spans and
independently enumerates the explicitly scoped whole-word begin/start/
commence forms. It verifies that each occurrence is covered by a quoted
span in CJ-019 or CJ-030, and rechecks declared per-page hit counts.
This is not a semantic-completeness test for every possible onset phrase.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

EXPECTED_ADDITIONS = {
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
EXPECTED_COUNTS = {
    6: 1, 10: 1, 14: 1, 18: 1, 28: 1, 33: 1, 40: 1, 44: 1,
    47: 1, 48: 1, 50: 2, 51: 1, 58: 1, 62: 1, 65: 1, 70: 1,
    82: 1, 88: 1,
}
POTENTIAL_OUT_OF_SCREEN = {
    (18, "my suspicion made an escaping movement, a movement of birth"),
    (45, "he gave up brandy. And took to absinthe"),
}
FORMS = re.compile(
    r"\b(?:beginning|begins|begun|began|begin|starting|started|starts|start|"
    r"commencing|commenced|commences|commence)\b",
    re.IGNORECASE,
)


def parse_sections(text: str, pattern: str, expected: list[int]) -> dict[int, str]:
    matches = list(re.finditer(pattern, text, re.MULTILINE))
    nums = [int(m.group(1)) for m in matches]
    if nums != expected:
        raise AssertionError(f"heading sequence mismatch: {nums[:10]} … ({len(nums)} headings)")
    return {
        int(m.group(1)): text[m.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        for i, m in enumerate(matches)
    }


def table_quotes(page_blocks: dict[int, str]) -> dict[int, list[str]]:
    result = {page: [] for page in page_blocks}
    for page, block in page_blocks.items():
        for line in block.splitlines():
            if not line.startswith("| “"):
                continue
            cell = line.split("|", 2)[1]
            result[page].extend(re.findall(r"“([^”]+)”", cell))
    return result


def correction_rows(text: str) -> set[tuple[int, str]]:
    start = text.index("## Evidence — additive page-local corrections")
    end = text.index("\n## Candidate-sweep dispositions", start)
    return {
        (int(page), quote)
        for page, quote in re.findall(r"^\| (\d+) \| “([^”]+)” \|", text[start:end], re.MULTILINE)
    }


def declared_counts(text: str) -> dict[int, int]:
    start = text.index("## Candidate-sweep dispositions")
    end = text.index("\n## Method and limits", start)
    return {
        int(page): int(count)
        for page, count in re.findall(r"^\| (\d+) \| (\d+) \| .+ \|$", text[start:end], re.MULTILINE)
    }


def quote_covers_span(page_text: str, quotes: list[str], span: tuple[int, int]) -> bool:
    left, right = span
    for quote in quotes:
        at = page_text.find(quote)
        while at >= 0:
            if at <= left and right <= at + len(quote):
                return True
            at = page_text.find(quote, at + 1)
    return False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2],
        help="repository snapshot to audit (defaults to this script's repository)",
    )
    root = parser.parse_args().root.resolve()
    source = (root / "Cains_Jawbone_full_text.md").read_text(encoding="utf-8")
    base = (root / "solving/findings/CJ-019__leo__temporal-inventory-audit.md").read_text(encoding="utf-8")
    addendum = (root / "solving/findings/CJ-030__leo__temporal-onset-repair.md").read_text(encoding="utf-8")

    pages = parse_sections(source, r"^## Page (\d+)\s*$", list(range(1, 101)) )
    base_start = base.index("## Corrected per-page inventory")
    base_end = base.index("\n## Ambiguous scope decisions and exclusions", base_start)
    base_pages = parse_sections(
        base[base_start:base_end], r"^### Page (\d+)\s*$", list(range(1, 101))
    )
    base_quotes = table_quotes(base_pages)
    additions = correction_rows(addendum)
    if additions != EXPECTED_ADDITIONS:
        raise AssertionError(
            f"correction table differs: unexpected={sorted(additions-EXPECTED_ADDITIONS)} "
            f"missing={sorted(EXPECTED_ADDITIONS-additions)}"
        )
    correction_quotes: dict[int, list[str]] = {page: [] for page in range(1, 101)}
    for page, quote in additions:
        if quote not in pages[page]:
            raise AssertionError(f"Page {page} exact correction not found in source: {quote!r}")
        correction_quotes[page].append(quote)

    observed: dict[int, int] = {}
    in_base = in_correction = 0
    for page, text in pages.items():
        hits = list(FORMS.finditer(text))
        if hits:
            observed[page] = len(hits)
        for hit in hits:
            span = hit.span()
            if quote_covers_span(text, base_quotes[page], span):
                in_base += 1
            elif quote_covers_span(text, correction_quotes[page], span):
                in_correction += 1
            else:
                raise AssertionError(
                    f"unrepresented source hit on Page {page}: {hit.group(0)!r} "
                    f"at offset {hit.start()}"
                )
    if observed != EXPECTED_COUNTS:
        raise AssertionError(f"per-page candidate counts differ: {observed!r}")
    if declared_counts(addendum) != EXPECTED_COUNTS:
        raise AssertionError(f"declared sweep rows differ: {declared_counts(addendum)!r}")
    total = sum(observed.values())
    if (total, in_base, in_correction) != (19, 6, 13):
        raise AssertionError((total, in_base, in_correction))

    leads = []
    for page, phrase in sorted(POTENTIAL_OUT_OF_SCREEN):
        if phrase not in pages[page]:
            raise AssertionError(f"manual out-of-screen review phrase not found: Page {page}: {phrase!r}")
        position = pages[page].index(phrase)
        if quote_covers_span(
            pages[page], base_quotes[page] + correction_quotes[page],
            (position, position + len(phrase)),
        ):
            raise AssertionError(f"manual out-of-screen lead is already quoted: Page {page}: {phrase!r}")
        leads.append((page, phrase))

    print(
        "PASS: independently parsed 100 source pages and 12 correction spans; "
        "all 19 scoped whole-word hits are covered by source-exact page quotes "
        f"({in_base} in CJ-019, {in_correction} in CJ-030); "
        "18 pages have hits with the declared per-page counts."
    )
    print("Scope note: this verifies the specified lexical screen, not semantic completeness.")
    for page, phrase in leads:
        print(f"REVIEW LEAD outside lexical screen, not in page table: Page {page}: {phrase!r}")


if __name__ == "__main__":
    main()
