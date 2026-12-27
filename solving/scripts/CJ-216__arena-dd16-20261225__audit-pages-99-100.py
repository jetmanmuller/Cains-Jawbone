#!/usr/bin/env python3
"""Offline mechanical audit for CJ-216 (printed Pages 99-100).

Default mode verifies the primary text, page census, JSON ledger, main finding,
and atomic-file links. Optional --reference-root and --poetry-root arguments
also check exact wording in the permitted temporary GITenberg clones and the
offline public-domain poetry corpus used by the author. No network access is
used by this script.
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
AGENT = "arena-dd16-20261225"
TEXT_PATH = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST_PATH = ROOT / f"solving/findings/CJ-216__{AGENT}__pages-99-100-manifest.json"
MAIN_FINDING = ROOT / f"solving/findings/CJ-216__{AGENT}__pages-99-100-allusions.md"
DATE = "2026-12-27"
REQUIRED_FIELDS = ("decision", "discourse_layer", "candidate", "source", "confidence", "falsifier")

# (kind, relative path, exact wording to find after punctuation/whitespace
# normalization). These are reference comparisons, not primary-page anchors.
REFERENCE_CHECKS = (
    ("sources", "A-Shropshire-Lad_5720/5720.txt", "And little 'twill matter to one."),
    ("sources", "New-Poems_1471/1471-0.txt", "The bur o’ the world, man’s congregation shun,"),
    ("sources", "The-Complete-Works-of-William-Shakespeare_100/100-0.txt", "With all his crimes broad blown, as flush as May;"),
    ("sources", "Familiar-QuotationsTheir-Sources-in-Ancient-and-Modern-Literature_27889/27889-8.txt", "With all his crimes broad blown, as flush as May."),
    ("sources", "The-Complete-Works-of-William-Shakespeare_100/100-0.txt", "Was it the proud full sail of his great verse,"),
    ("sources", "Webster-s-Unabridged-Dictionary_29765/29765-8.txt", "to detain in conversation to weariness"),
    ("sources", "Chambers-s-Twentieth-Century-Dictionary--part-2-of-4--E-M-_38538/38538-8.txt", "KURSAAL"),
    ("poetry", "1850-1875_Poetry/NewPoemsbyFrancisThompson1471.xml", "The bur o ’ the world , man 's congregation shun ,"),
    ("poetry", "1600-1700_Poetry/PoemsofHenryVaughanSiluristVolumeIIbyHenryVaughan28375.xml", "as steadfast as the sun"),
    ("poetry", "1800-1850_Poetry/TheHouseofLifebyDanteGabrielRossetti3692.xml", "penetrating sense"),
)


def parse_pages(text: str) -> dict[int, tuple[int, int, str]]:
    lines = text.splitlines()
    pages: dict[int, tuple[int, int, str]] = {}
    for page in range(1, 101):
        header = f"## Page {page}"
        if header not in lines:
            continue
        index = lines.index(header)
        body_index = index + 1
        while body_index < len(lines) and not lines[body_index].strip():
            body_index += 1
        if body_index < len(lines):
            pages[page] = (index + 1, body_index + 1, lines[body_index])
    return pages


def sentences(body: str) -> list[str]:
    return re.split(r"(?<=[.!?])\s+", body.strip())


def read_text(path: Path) -> str:
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def tokens(value: str) -> str:
    """Normalize reference text without changing its word sequence."""
    value = html.unescape(re.sub(r"<[^>]+>", " ", value))
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Run the offline checks (default behavior).")
    parser.add_argument("--reference-root", type=Path, help="Directory containing permitted GITenberg clones.")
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
    check(manifest["task_id"] == "CJ-216", "wrong task ID in manifest")
    check(manifest["agent"] == AGENT, "wrong agent ID in manifest")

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
            check(entry["quote"] == sent[index], f"{eid}: quote is not the complete declared coverage unit")
        for field in REQUIRED_FIELDS:
            check(isinstance(entry.get(field), str) and bool(entry[field]), f"{eid}: missing or non-string {field}")
        check(DATE in entry["source"], f"{eid}: access date missing from source field")
        check(bool(entry.get("exposure_status")), f"{eid}: exposure status missing")
        check(eid in main_text, f"{eid}: ID missing from main finding")
        check(entry["quote"] in main_text, f"{eid}: exact quote missing from main finding")
        atomic = entry.get("atomic", [])
        check(isinstance(atomic, list), f"{eid}: atomic must be a list")
        if isinstance(atomic, list):
            for relative in atomic:
                path = ROOT / relative
                check(path.exists(), f"{eid}: atomic file missing: {relative}")
                if path.exists():
                    check(eid in path.read_text(encoding="utf-8"), f"{eid}: ID missing from atomic file {relative}")

    # One and only one ledger row per mechanical coverage unit on each page.
    check(len(manifest["entries"]) == 32, f"expected 32 entries, got {len(manifest['entries'])}")
    for page_text, stats in manifest["pages"].items():
        page = int(page_text)
        if page not in pages:
            continue
        entries = sorted((e for e in manifest["entries"] if e["page"] == page), key=lambda e: e["sentence"])
        expected_sentences = sentences(pages[page][2])
        check([e["sentence"] for e in entries] == list(range(1, len(expected_sentences) + 1)), f"P{page}: coverage is not one-to-one")
        check([e["quote"] for e in entries] == expected_sentences, f"P{page}: ledger quotes do not reproduce page coverage units")
        check(len(entries) == stats["sentences"], f"P{page}: ledger row count mismatch")

    # No forbidden solution-site URL may occur as a link in this task's findings.
    disallowed = ("dokumen.pub", "cains-jawbone.github.io", "scabard.com")
    for path in sorted((ROOT / "solving/findings").glob(f"CJ-216__{AGENT}__*.md")):
        for url in re.findall(r"https?://[^\s)>]+", path.read_text(encoding="utf-8")):
            for fragment in disallowed:
                check(fragment not in url.lower(), f"forbidden URL in {path.name}: {url}")
        if path != MAIN_FINDING:
            check("None of these sources contained solution material" in path.read_text(encoding="utf-8"), f"no-solution affirmation missing in {path.name}")

    check("None of these sources contained solution material" in main_text, "main no-solution affirmation missing")
    check("quarantined" in main_text.lower(), "exposure quarantine missing from main finding")
    check(("Pending a different agent" in main_text) or ("CJ-253" in main_text and "Pending" in main_text), "independent verification handoff missing")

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
                check(tokens(quote) in tokens(read_text(path)), f"reference wording not found: {quote!r} in {path}")
    else:
        print("Reference-clone/corpus checks: not requested (primary/ledger audit only).")

    print(f"CJ-216 audit: {checks} checks, {len(failures)} failures; {reference_checks} reference checks requested")
    for failure in failures:
        print(f"  FAIL: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
