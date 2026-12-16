"""Mechanical checks for leo's CJ-019 temporal-inventory revision.

This verifies unique (printed page, exact quote) membership pairs and the
documented page-review index. It does NOT prove semantic completeness or
validate interpretations.
"""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PARENT = ROOT / "solving/findings/CJ-015__sam__repaired-temporal-inventory.md"
FINDING = ROOT / "solving/findings/CJ-019__leo__temporal-inventory-audit.md"
EXPECTED_PAGES = list(range(1, 101))
# Difference counts are unique (printed page, exact quote) pairs; duplicate
# identical citations on one page collapse to one pair.
EXPECTED_NEW_SPANS = 158
EXPECTED_NEW_RATE_SPANS = {
    (23, "Toll slowly, a match box rhythm"),
    (29, "a quick stroll among my flowers"),
    (31, "the pleasure of speeding"),
    (31, "only slow and godly and exceeding small"),
    (51, "I would have to go slow"),
    (52, "How quickly the quicksands of crime got hold of the mind’s feet"),
    (65, "a slow methodical brain"),
    (69, "done slowly to death"),
    (83, "hurried away perforce without gaining her point"),
    (83, "daughterly swiftness"),
    (83, "that slow sweet name"),
    (86, "I hasten to inform him or her"),
    (98, "I was not to be hurried"),
    (98, "The money changed hands slowly"),
    (99, "swift-darting as the stars"),
    (99, "rapidity resting on depth"),
}
EXPECTED_REMOVED = {(12, "But a softer fellow")}
REQUIRED = {
    1: "St. Lazarus-in-the-Chine is full, no doubt, already",
    3: "they had always been very good to me",
    5: "I always used Bisto myself",
}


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
            # Only the first markdown table cell contains source spans; notes
            # use straight quotes so that prose is never mistaken for evidence.
            first_cell = line.split("|", 2)[1]
            quotes = re.findall(r"“([^”]+)”", first_cell)
            assert quotes, (page, line)
            for quote in quotes:
                assert quote.strip(), (page, line)
                all_quotes.add((page, quote))
                by_page[page].add(quote)
    return all_quotes, by_page


def main() -> None:
    source_text = SOURCE.read_text(encoding="utf-8")
    parent_text = PARENT.read_text(encoding="utf-8")
    finding_text = FINDING.read_text(encoding="utf-8")

    source_pages = sections(source_text, r"^## Page (\d+)\s*$")

    old_inventory = parent_text[
        parent_text.index("## Per-page inventory") : parent_text.index(
            "\n## 4. False positives and exclusions"
        )
    ]
    new_start = finding_text.index("## Corrected per-page inventory")
    new_end = finding_text.index("\n## Ambiguous scope decisions and exclusions", new_start)
    new_inventory = finding_text[new_start:new_end]
    old_pages = sections(old_inventory, r"^### Page (\d+)\s*$")
    new_pages = sections(new_inventory, r"^### Page (\d+)\s*$")

    old_quotes, _ = table_quotes(old_pages)
    new_quotes, new_quotes_by_page = table_quotes(new_pages)
    added = new_quotes - old_quotes
    removed = old_quotes - new_quotes
    assert len(added) == EXPECTED_NEW_SPANS, (len(added), sorted(added)[:10])
    assert EXPECTED_NEW_RATE_SPANS <= added, sorted(EXPECTED_NEW_RATE_SPANS - added)
    assert removed == EXPECTED_REMOVED, sorted(removed)

    failures = []
    grep_checks = 0
    for page, quote in sorted(new_quotes):
        if quote not in source_pages[page]:
            failures.append((page, quote, "not found in page-bounded source"))
            continue
        result = subprocess.run(
            ["grep", "-nF", "--", quote, str(SOURCE)],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        grep_checks += 1
        if result.returncode != 0:
            failures.append((page, quote, "grep -F failed"))
    assert not failures, failures[:20]

    for page, quote in REQUIRED.items():
        assert quote in new_quotes_by_page[page], (page, quote)

    review_start = finding_text.index("## Page-by-page review record")
    review_end = finding_text.index("## Corrected per-page inventory", review_start)
    review_text = finding_text[review_start:review_end]
    review_rows = re.findall(r"^\| (\d{1,3}) \| (.+?) \|$", review_text, re.MULTILINE)
    review_pages = [int(page) for page, note in review_rows if note.strip()]
    assert review_pages == EXPECTED_PAGES, review_pages

    assert "does not prove exhaustive completeness" in finding_text.lower()
    assert "does not prove semantic completeness" in Path(__file__).read_text(
        encoding="utf-8"
    ).lower()

    print(
        "PASS: 100 source/inventory pages; 100 nonempty page-review rows; "
        f"{len(new_quotes)} unique page/quote pairs; {grep_checks} grep -F checks; "
        f"{len(added)} new spans including {len(EXPECTED_NEW_RATE_SPANS)} rate/pace spans; "
        "expected Page 12 non-temporal row removed; "
        "all three CJ-017 witnesses present. Semantic completeness is not tested."
    )


if __name__ == "__main__":
    main()
