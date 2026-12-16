#!/usr/bin/env python3
"""Independent source-display and screen audit for the CJ-042 Pages 41–45 pilot.

This independently parses printed pages, checks the 31 page-labelled exact
spans in the submitted attempt, recomputes the author's 350-character token
screens and checks every emitted rank row. It does not establish semantic
completeness or by itself infer adjacency.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-042__toby__20261216.md"
GENERATOR = ROOT / "solving/scripts/CJ-042__toby__screen.py"


def pages_from_source() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"expected printed Pages 1–100, got {len(pages)}")
    return pages


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[^\W\d_]{4,}", text.casefold()))


def parse_rank(line: str, expected_label: str, expected_page: int) -> list[tuple[int, int, list[str]]]:
    fields = line.split()
    if fields[:2] != [expected_label, str(expected_page)]:
        raise SystemExit(f"unexpected rank header: {line[:80]!r}")
    rows: list[tuple[int, int, list[str]]] = []
    for field in fields[2:]:
        match = re.fullmatch(r"(\d+):(\d+):(.*)", field)
        if not match:
            raise SystemExit(f"malformed rank record: {field!r}")
        target, count, common = match.groups()
        rows.append((int(target), int(count), common.split(",") if common else []))
    return rows


def expected_rank(source: int, query: set[str], pool: dict[int, set[str]]) -> list[tuple[int, int, list[str]]]:
    rows = [(page, len(query & terms), sorted(query & terms))
            for page, terms in pool.items() if page != source]
    return sorted(rows, key=lambda row: (-row[1], row[0]))


def main() -> None:
    pages = pages_from_source()
    attempt = ATTEMPT.read_text(encoding="utf-8")
    author_text = attempt.split("\n## Verification — CJ-045", 1)[0]
    quotations = re.findall(r"Page (\d+): “([^”]+)”", author_text)
    if len(quotations) != 31:
        raise SystemExit(f"expected 31 page-labelled spans in CJ-042 attempt, got {len(quotations)}")
    failures = [(int(page), quote) for page, quote in quotations if quote not in pages[int(page)]]
    if failures:
        raise SystemExit(f"displayed quote/page mismatches: {failures!r}")

    # The claimed distinctive name is source-unique to the two quoted pages.
    mccullough_pages = [number for number, body in pages.items() if "M’Cullough" in body]
    if mccullough_pages != [41, 93]:
        raise SystemExit(f"unexpected M’Cullough page distribution: {mccullough_pages}")
    if "Then I remembered Henry’s favourite quotation :" not in pages[41]:
        raise SystemExit("Page 41 quotation frame missing")
    if "And pipes for closets all over, and cutting the frames" not in pages[93]:
        raise SystemExit("Page 93 continuation phrase missing")

    starts = {number: tokens(body[:350]) for number, body in pages.items()}
    ends = {number: tokens(body[-350:]) for number, body in pages.items()}
    # Run the unchanged author generator in an isolated mini-worktree with
    # only its original attempt portion. Its own quote-count assertion scans
    # the entire attempt and would otherwise count this review's added prose.
    with tempfile.TemporaryDirectory(prefix="cj045-cj042-") as temp:
        temp_root = Path(temp)
        temp_generator = temp_root / "solving/scripts/CJ-042__toby__screen.py"
        temp_attempt = temp_root / "solving/attempts/CJ-042__toby__20261216.md"
        temp_source = temp_root / "Cains_Jawbone_full_text.md"
        temp_generator.parent.mkdir(parents=True)
        temp_attempt.parent.mkdir(parents=True)
        shutil.copy2(GENERATOR, temp_generator)
        shutil.copy2(SOURCE, temp_source)
        temp_attempt.write_text(author_text, encoding="utf-8")
        run = subprocess.run([sys.executable, str(temp_generator), "--windows"], cwd=temp_root,
                             check=True, capture_output=True, text=True)
    lines = run.stdout.splitlines()
    # Exact independent regeneration of each displayed 350-character boundary window.
    for number, body in pages.items():
        expected_window = f"{number} {body[:350]!r} {body[-350:]!r}"
        if lines[number - 1] != expected_window:
            raise SystemExit(f"Page {number} boundary-window display differs")

    rank_lines = lines[100:205]
    if len(rank_lines) != 105:
        raise SystemExit(f"expected 5 forward and 100 reverse rank lines, got {len(rank_lines)}")
    for index, seed in enumerate(range(41, 46)):
        observed = parse_rank(rank_lines[index], "F", seed)
        expected = expected_rank(seed, ends[seed], starts)
        if observed != expected or len(observed) != 99:
            raise SystemExit(f"forward ranking mismatch for Page {seed}")
    for offset, page in enumerate(range(1, 101), start=5):
        observed = parse_rank(rank_lines[offset], "R", page)
        expected = expected_rank(page, starts[page], ends)
        if observed != expected or len(observed) != 99:
            raise SystemExit(f"reverse ranking mismatch for Page {page}")

    print(f"CJ-045: {len(quotations)} exact displayed source spans verified; zero mismatches")
    print("CJ-045: all 100 first/last 350-character windows match source")
    print("CJ-045: independently reproduced all 495 forward and 9,900 reverse ranked rows")
    print(f"CJ-042 screen output SHA-256 (--windows): {hashlib.sha256(run.stdout.encode()).hexdigest()}")
    print("CJ-045: M’Cullough occurs only on printed Pages 41 and 93")


if __name__ == "__main__":
    main()
