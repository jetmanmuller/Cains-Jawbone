#!/usr/bin/env python3
"""Audit CJ-184 (babylon): exact quote/page membership for printed Pages 35-36.

Run from the repository root:

    python3 solving/scripts/CJ-184__babylon__audit-pages-35-36.py

Checks, offline:
  * the primary source is unchanged (SHA-256 pinned, as in CJ-166/CJ-175);
  * printed Pages 35 and 36 exist with the stripped-body lengths, word
    counts, and sentence counts recorded in the main finding;
  * every curly-quoted span in a table row whose first cell is a page
    number (35 or 36), inside the Evidence section of the main CJ-184
    finding and of each atomic companion, occurs (whitespace-normalised)
    on that stated printed page;
  * the main finding has Page 35 / Page 36 evidence sections and each
    atomic companion exists and carries a Sources consulted section.

This verifies quote/page membership and file structure only. It makes no
literary identification, ordering, identity, or completeness claim.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
# Stripped-body length, word count, sentence count per page, as recorded
# in the main finding (re-derived from the source this run).
EXPECTED_PAGE_COUNTS = {35: (919, 163, 12), 36: (905, 171, 13)}
# Curly-quoted spans in Evidence-table rows across the four findings,
# counted from the first clean run (20261221); keep in sync with findings.
EXPECTED_QUOTE_SPANS = 27

FINDINGS = [
    "solving/findings/CJ-184__babylon__pages-35-36-allusions.md",
    "solving/findings/CJ-184__babylon__flying-squad.md",
    "solving/findings/CJ-184__babylon__period-lexicon.md",
    "solving/findings/CJ-184__babylon__alas-poor-hamlet-echo.md",
]


def normalize(text: str) -> str:
    return " ".join(text.split())


def source_pages(text: str) -> dict:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def evidence_section(text: str, rel: str) -> str:
    start = text.find("## Evidence")
    if start < 0:
        raise ValueError(f"{rel}: no '## Evidence' section")
    end = text.find("## Reasoning", start)
    if end < 0:
        raise ValueError(f"{rel}: no '## Reasoning' section after Evidence")
    return text[start:end]


def sentence_count(body: str) -> int:
    return len(re.findall(r"[.!?]+(?=\s|$)", body))


def main() -> int:
    errors = []
    source_bytes = SOURCE.read_bytes()
    digest = hashlib.sha256(source_bytes).hexdigest()
    if digest != SOURCE_SHA256:
        errors.append(f"primary-source hash changed: {digest} != {SOURCE_SHA256}")

    pages = source_pages(source_bytes.decode("utf-8"))
    for number, (expected_len, expected_words, expected_sentences) in (
        EXPECTED_PAGE_COUNTS.items()
    ):
        if number not in pages:
            errors.append(f"printed Page {number} missing from source")
            continue
        stripped = pages[number].strip()
        actual_len = len(stripped)
        if actual_len != expected_len:
            errors.append(
                f"printed Page {number}: stripped length {actual_len} != {expected_len}"
            )
        actual_words = len(stripped.split())
        if actual_words != expected_words:
            errors.append(
                f"printed Page {number}: word count {actual_words} != {expected_words}"
            )
        actual_sentences = sentence_count(stripped)
        if actual_sentences != expected_sentences:
            errors.append(
                f"printed Page {number}: sentence count {actual_sentences} "
                f"!= {expected_sentences}"
            )

    normalized_pages = {n: normalize(body) for n, body in pages.items()}

    quote_count = 0
    for rel in FINDINGS:
        path = ROOT / rel
        if not path.exists():
            errors.append(f"missing finding file: {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        if "## Sources consulted" not in text:
            errors.append(f"{rel}: missing '## Sources consulted' section")
        if rel.endswith("pages-35-36-allusions.md"):
            for heading in ("### Page 35", "### Page 36"):
                if heading not in text:
                    errors.append(f"{rel}: missing evidence heading {heading!r}")
        try:
            evidence = evidence_section(text, rel)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        for line in evidence.splitlines():
            match = re.match(r"\|\s*(\d+)\s*\|", line)
            if not match:
                continue
            page = int(match.group(1))
            if page not in (35, 36):
                errors.append(f"{rel}: unexpected page cell {page} in row: {line[:80]!r}")
                continue
            for quote in re.findall("“([^”]+)”", line):
                quote_count += 1
                if normalize(quote) not in normalized_pages[page]:
                    errors.append(
                        f"{rel}: Page {page} quote not found on stated page: {quote!r}"
                    )

    if EXPECTED_QUOTE_SPANS is not None and quote_count != EXPECTED_QUOTE_SPANS:
        errors.append(
            f"expected {EXPECTED_QUOTE_SPANS} quoted spans, found {quote_count}"
        )

    print(f"quoted spans checked: {quote_count}")
    if errors:
        print(f"FAIL: {len(errors)} issue(s)")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        "PASS: source hash pinned; Pages 35-36 lengths/word/sentence counts "
        "as recorded; every curly-quoted evidence span occurs on its stated "
        "printed page; main Page 35/Page 36 sections and all atomic "
        "companions present."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
