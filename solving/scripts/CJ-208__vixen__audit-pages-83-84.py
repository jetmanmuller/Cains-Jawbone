#!/usr/bin/env python3
"""Offline mechanical audit for CJ-208 (printed Pages 83-84).

Default mode verifies the primary text, page census, JSON ledger, main finding,
and atomic-file links. Optional --reference-root and --poetry-root arguments
also check the exact reference wording in the permitted temporary source
clones/corpus used by the author. No network access is used.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT_PATH = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST_PATH = ROOT / "solving/findings/CJ-208__vixen__pages-83-84-manifest.json"
MAIN_FINDING = ROOT / "solving/findings/CJ-208__vixen__pages-83-84-allusions.md"
REQUIRED_FIELDS = ("decision", "discourse_layer", "candidate", "source", "confidence", "falsifier")

# (kind, relative path, exact wording to find after punctuation/whitespace
# normalization). These are reference comparisons, not primary-page anchors.
REFERENCE_CHECKS = (
    ("sources", "Pomegranates-from-an-English-Garden-A-selection-from-the-poems-of-Robert-Browning_53335/53335-0.txt", "Oh, to be in England now that April’s there,"),
    ("sources", "Pomegranates-from-an-English-Garden-A-selection-from-the-poems-of-Robert-Browning_53335/53335-0.txt", "Far brighter than this gaudy melon-flower!"),
    ("sources", "Pomegranates-from-an-English-Garden-A-selection-from-the-poems-of-Robert-Browning_53335/53335-0.txt", "Was no more than his due who brought good news from Ghent."),
    ("sources", "Selections-from-the-Poems-and-Plays-of-Robert-Browning_28041/28041-8.txt", "I must learn Spanish, one of these days,"),
    ("sources", "Selections-from-the-Poems-and-Plays-of-Robert-Browning_28041/28041-8.txt", "Only for that slow sweet name's sake."),
    ("sources", "Hamlet-Prince-of-Denmark_1122/1122.txt", "springes to catch woodcocks!"),
    ("sources", "The-Tragicall-Historie-of-Hamlet-Prince-of-Denmarke-The-First-Bad-Quarto_9077/9077-8.txt", "Springes to catch woodcocks,"),
    ("poetry", "1850-1875_Poetry/NewPoemsbyFrancisThompson1471.xml", "Stung by those wild brown bees , her eyes !"),
    ("poetry", "1700-1800_Poetry/TheCompletePoeticalWorksofPercyByssheShelleyComple4800.xml", "springes to catch woodcocks"),
    ("poetry", "1700-1800_Poetry/ThePoeticalWorksofWilliamWordsworthVolume2byWillia12145.xml", "Thou one blind Sailor , rich in joy"),
)


def parse_pages(text: str) -> dict[int, tuple[int, int, str]]:
    lines = text.splitlines()
    pages: dict[int, tuple[int, int, str]] = {}
    for page in range(1, 101):
        header = f"## Page {page}"
        if header in lines:
            index = lines.index(header)
            body_index = index + 2
            pages[page] = (index + 1, body_index + 1, lines[body_index])
    return pages


def sentences(body: str) -> list[str]:
    return re.split(r"(?<=[.!?])\s+", body.strip())


def tokens(value: str) -> str:
    """Normalize reference text without changing its word sequence."""
    value = html.unescape(re.sub(r"<[^>]+>", " ", value))
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Run the offline checks (default behavior).")
    parser.add_argument("--reference-root", type=Path, help="Directory containing the permitted GITenberg clones.")
    parser.add_argument("--poetry-root", type=Path, help="Directory containing the permitted offline poetry XML corpus.")
    args = parser.parse_args()

    checks = 0
    failures: list[str] = []

    def check(condition: bool, label: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(label)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    raw = TEXT_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    check(sha == manifest["source_sha256"], f"source SHA-256 mismatch: {sha}")
    text = raw.decode("utf-8")
    pages = parse_pages(text)
    check(len(pages) == 100, f"expected 100 pages, got {len(pages)}")

    for page_text, stats in manifest["pages"].items():
        page = int(page_text)
        check(page in pages, f"Page {page} missing")
        if page not in pages:
            continue
        header_line, body_line, body = pages[page]
        sent = sentences(body)
        check(header_line == stats["header_line"], f"P{page} header line: {header_line} != {stats['header_line']}")
        check(body_line == stats["body_line"], f"P{page} body line: {body_line} != {stats['body_line']}")
        check(len(body) == stats["chars"], f"P{page} character count mismatch")
        check(len(body.split()) == stats["whitespace_words"], f"P{page} word count mismatch")
        check(len(sent) == stats["sentences"], f"P{page} sentence count: {len(sent)} != {stats['sentences']}")
        check(body.count("’") == stats["curly_apostrophes"], f"P{page} curly apostrophe count mismatch")
        check(body.count("'") == stats["straight_apostrophes"], f"P{page} straight apostrophe count mismatch")
        check(body.count("“") + body.count("”") + body.count('"') == stats["double_quotes"], f"P{page} double quote count mismatch")
        check(body.count(" ; ") == stats["spaced_semicolons"], f"P{page} spaced semicolon count mismatch")
        check(body.count("---") == stats["triple_hyphens"], f"P{page} triple hyphen count mismatch")

    main_text = MAIN_FINDING.read_text(encoding="utf-8")
    seen_ids: set[str] = set()
    for entry in manifest["entries"]:
        eid = entry["id"]
        check(eid not in seen_ids, f"duplicate entry ID {eid}")
        seen_ids.add(eid)
        page = entry["page"]
        check(page in pages, f"{eid}: page missing")
        if page not in pages:
            continue
        body = pages[page][2]
        sent = sentences(body)
        index = entry["sentence"] - 1
        check(0 <= index < len(sent), f"{eid}: sentence index out of range")
        check(entry["quote"] in body, f"{eid}: quote not verbatim on Page {page}")
        if 0 <= index < len(sent):
            check(entry["quote"] == sent[index], f"{eid}: quote is not the complete declared sentence")
        for field in REQUIRED_FIELDS:
            check(bool(entry.get(field)), f"{eid}: missing {field}")
        check("2026-12-25" in entry["source"], f"{eid}: access date missing from source field")
        check(eid in main_text, f"{eid}: ID missing from main finding")
        check(entry["quote"] in main_text, f"{eid}: exact quote missing from main finding")
        atomic = entry.get("atomic")
        if atomic:
            path = ROOT / atomic
            check(path.exists(), f"{eid}: atomic file missing: {atomic}")
            if path.exists():
                check(eid in path.read_text(encoding="utf-8"), f"{eid}: ID missing from atomic file")

    # One and only one ledger row per source sentence on each page.
    for page_text, stats in manifest["pages"].items():
        page = int(page_text)
        if page not in pages:
            continue
        entries = sorted((e for e in manifest["entries"] if e["page"] == page), key=lambda e: e["sentence"])
        expected_sentences = sentences(pages[page][2])
        check([e["sentence"] for e in entries] == list(range(1, len(expected_sentences) + 1)), f"P{page}: sentence coverage is not one-to-one")
        check([e["quote"] for e in entries] == expected_sentences, f"P{page}: ledger quotes do not reproduce the page sentences")
        check(len(entries) == stats["sentences"], f"P{page}: ledger row count mismatch")

    # No forbidden URL may occur as a link in the CJ-208 findings. The
    # disclosure may name the domains, but must not turn them into evidence links.
    disallowed = ("dokumen.pub", "cains-jawbone.github.io", "scabard.com")
    for path in sorted((ROOT / "solving/findings").glob("CJ-208__vixen__*.md")):
        for url in re.findall(r"https?://[^\s)>]+", path.read_text(encoding="utf-8")):
            for fragment in disallowed:
                check(fragment not in url.lower(), f"forbidden URL in {path.name}: {url}")

    check("CJ-243" in main_text, "verification handoff CJ-243 missing")
    check("six" in main_text and "three" in main_text, "exposure counts are not disclosed")
    check("No solution material" in main_text, "no-solution affirmation missing")

    reference_checks = 0
    if args.reference_root or args.poetry_root:
        check(bool(args.reference_root and args.poetry_root), "reference mode requires both --reference-root and --poetry-root")
        roots = {"sources": args.reference_root, "poetry": args.poetry_root}
        for kind, relative, quote in REFERENCE_CHECKS:
            root = roots[kind]
            if root is None:
                continue
            path = root / relative
            reference_checks += 1
            check(path.exists(), f"reference file missing: {path}")
            if path.exists():
                check(tokens(quote) in tokens(path.read_text(encoding="utf-8", errors="replace")), f"reference wording not found: {quote!r} in {path}")
    else:
        print("Reference-clone checks: not requested (primary/ledger audit only).")

    print(f"CJ-208 audit: {checks} checks, {len(failures)} failures; {reference_checks} reference-clone checks requested")
    for failure in failures:
        print(f"  FAIL: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
