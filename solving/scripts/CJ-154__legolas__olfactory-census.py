#!/usr/bin/env python3
"""Reproduce the fixed olfactory-wordform census for printed Pages 1–25.

Usage: python3 solving/scripts/CJ-154__legolas__olfactory-census.py --check
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = ROOT / "solving/findings/CJ-154__legolas__olfactory-hits.json"

# Frozen case-insensitive lexical forms. This is a bounded cue family, not a
# semantically exhaustive inventory of every possible smell description.
PATTERN = re.compile(
    r"\b(?:smell(?:s|ed|ing)?|scent(?:s|ed|ing)?|odor(?:s|ous)?|"
    r"odour(?:s|ous)?|fragrance(?:s)?|fragrant|"
    r"stink(?:s|ing|y|ier|iest)?|whiff(?:s|ed|ing)?|"
    r"perfume(?:s|d|ing)?|aroma(?:s|tic)?|reek(?:s|ed|ing)?|"
    r"stench(?:es)?|redolent)\b",
    re.IGNORECASE,
)


def parse_pages(text: str) -> dict[int, str]:
    headers = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    heading_order = [int(header.group(1)) for header in headers]
    if heading_order != list(range(1, 101)):
        raise ValueError(f"expected printed headings 1–100 in order; got {heading_order}")
    pages: dict[int, str] = {}
    for i, header in enumerate(headers):
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        pages[int(header.group(1))] = text[header.end():end].strip("\n")
    return pages


def context_for(body: str, start: int, end: int, radius: int = 55) -> str:
    left = max(0, start - radius)
    right = min(len(body), end + radius)
    excerpt = body[left:right].replace("\n", " ")
    return ("…" if left else "") + excerpt + ("…" if right < len(body) else "")


def collect(pages: dict[int, str]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for page_number in range(1, 26):
        body = pages[page_number]
        for match in PATTERN.finditer(body):
            start, end = match.span()
            rows.append({
                "page": page_number,
                "start_1based": start + 1,
                "end_1based_inclusive": end,
                "token": match.group(0),
                "context": context_for(body, start, end),
            })
    return rows


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    pages = parse_pages(text)
    if not set(range(1, 101)).issubset(pages):
        raise SystemExit("source does not contain all printed page headings 1–100")
    source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    actual = collect(pages)
    if "--refresh" in sys.argv:
        manifest = {
            "source_sha256": source_hash,
            "pages_covered": [1, 25],
            "pattern": PATTERN.pattern,
            "flags": "IGNORECASE",
            "offset_convention": "1-based start and 1-based inclusive end within the page body after the heading",
            "hits": actual,
        }
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {len(actual)} hits to {MANIFEST.relative_to(ROOT)}")
        return 0
    if not MANIFEST.exists():
        raise SystemExit(f"missing manifest: {MANIFEST}")
    expected = json.loads(MANIFEST.read_text(encoding="utf-8"))
    failures = []
    if expected.get("source_sha256") != source_hash:
        failures.append("source SHA-256 differs from frozen manifest")
    if expected.get("pattern") != PATTERN.pattern or expected.get("flags") != "IGNORECASE":
        failures.append("frozen regex differs from manifest")
    if expected.get("hits") != actual:
        failures.append("computed exact hit list/context differs from manifest")
    if expected.get("pages_covered") != [1, 25]:
        failures.append("manifest scope is not Pages 1–25")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print(f"PASS: {len(actual)} exact matches on Pages 1–25; source SHA-256 {source_hash}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
