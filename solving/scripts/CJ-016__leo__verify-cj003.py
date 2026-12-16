#!/usr/bin/env python3
"""Independently check the quoted spans and page-section structure in CJ-003.

This offline verifier does not infer chronology or identify any character. It
checks that each curly-quoted span in each CJ-003 page section occurs verbatim
in the corresponding printed page of Cains_Jawbone_full_text.md.
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE_PATH = ROOT / "Cains_Jawbone_full_text.md"
FINDING_PATH = ROOT / "solving/findings/CJ-003__rubbersoul__pages-1-25.md"
PAGE_HEADER = re.compile(r"(?m)^## Page (\d+)\s*$")
INVENTORY_HEADER = re.compile(r"(?m)^### Page (\d+)\s*$")
QUOTED_SPAN = re.compile(r"“([^”]*)”", re.S)
CATEGORIES = (
    "Voice / distinctive",
    "Names / setting",
    "Time",
    "Echoes",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def split_pages(text: str) -> dict[int, str]:
    headings = list(PAGE_HEADER.finditer(text))
    numbers = [int(match.group(1)) for match in headings]
    expected = list(range(1, 101))
    if numbers != expected:
        fail(f"source page headings are not exactly 1–100 in order: {numbers!r}")
    pages: dict[int, str] = {}
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        pages[int(match.group(1))] = text[match.end():end]
    return pages


def main() -> None:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    finding = FINDING_PATH.read_text(encoding="utf-8")
    pages = split_pages(source)

    try:
        start = finding.index("## Evidence")
        end = finding.index("## Reasoning", start)
    except ValueError as exc:
        fail(f"finding is missing an Evidence or Reasoning boundary: {exc}")
    evidence = finding[start:end]
    headings = list(INVENTORY_HEADER.finditer(evidence))
    numbers = [int(match.group(1)) for match in headings]
    expected = list(range(1, 26))
    if numbers != expected:
        fail(f"inventory sections are not exactly Pages 1–25 in order: {numbers!r}")

    total = 0
    per_page: list[tuple[int, int, str]] = []
    for index, match in enumerate(headings):
        page_number = int(match.group(1))
        section_end = headings[index + 1].start() if index + 1 < len(headings) else len(evidence)
        section = evidence[match.end():section_end]

        for category in CATEGORIES:
            label = f"**{category}:**"
            count = section.count(label)
            if count != 1:
                fail(f"Page {page_number}: expected one {label} label, found {count}")

        spans = list(QUOTED_SPAN.finditer(section))
        if section.count("“") != len(spans) or section.count("”") != len(spans):
            fail(f"Page {page_number}: unmatched or nested curly quote delimiter")
        if '"' in section:
            fail(f"Page {page_number}: unsupported ASCII double quote delimiter")

        first_span = ""
        for span_match in spans:
            span = span_match.group(1)
            if not span:
                fail(f"Page {page_number}: empty quoted span")
            if span not in pages[page_number]:
                fail(f"Page {page_number}: quoted span absent from source page: {span!r}")
            if not first_span:
                first_span = span
            total += 1
        per_page.append((page_number, len(spans), first_span))

    print(f"PASS: 100 source page headings; 25 CJ-003 sections; {total} quoted spans match their stated pages.")
    print("PASS: each inventory section contains all four expected evidence-category labels.")
    for page_number, count, first_span in per_page:
        print(f"Page {page_number}: {count} spans; first verified span: {first_span!r}")


if __name__ == "__main__":
    main()
