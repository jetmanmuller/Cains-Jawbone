#!/usr/bin/env python3
"""Audit CJ-168 (babylon): exact quote/page membership for printed Pages 3-4.

Run from the repository root:

    python3 solving/scripts/CJ-168__babylon__audit-pages-3-4.py

Checks, offline:
  * the primary source is unchanged (SHA-256 pinned from CJ-166's record);
  * printed Pages 3 and 4 exist with the stripped-body lengths recorded
    in the main finding;
  * every curly-quoted span in a table row whose first cell is a page
    number (3 or 4), inside the Evidence section of the main CJ-168
    finding and of each atomic companion, occurs (whitespace-normalised)
    on that stated printed page;
  * the main finding has Page 3 / Page 4 evidence sections and each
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
EXPECTED_STRIPPED_LEN = {3: 930, 4: 929}
# Count from the first clean run (20261221); keep in sync with the findings.
EXPECTED_QUOTE_SPANS = 56

FINDINGS = [
    "solving/findings/CJ-168__babylon__pages-3-4-allusions.md",
    "solving/findings/CJ-168__babylon__austin-freeman.md",
    "solving/findings/CJ-168__babylon__oppenheim.md",
    "solving/findings/CJ-168__babylon__rinehart.md",
    "solving/findings/CJ-168__babylon__hodder.md",
    "solving/findings/CJ-168__babylon__whitman-sleepers.md",
    "solving/findings/CJ-168__babylon__maestro-jimson.md",
    "solving/findings/CJ-168__babylon__lesurques.md",
    "solving/findings/CJ-168__babylon__cirque-d-hiver.md",
    "solving/findings/CJ-168__babylon__queen-can-do-no-wrong.md",
    "solving/findings/CJ-168__babylon__period-lexicon.md",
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


def main() -> int:
    errors = []
    source_bytes = SOURCE.read_bytes()
    digest = hashlib.sha256(source_bytes).hexdigest()
    if digest != SOURCE_SHA256:
        errors.append(f"primary-source hash changed: {digest} != {SOURCE_SHA256}")

    pages = source_pages(source_bytes.decode("utf-8"))
    for number, expected_len in EXPECTED_STRIPPED_LEN.items():
        if number not in pages:
            errors.append(f"printed Page {number} missing from source")
            continue
        actual = len(pages[number].strip())
        if actual != expected_len:
            errors.append(
                f"printed Page {number}: stripped length {actual} != {expected_len}"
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
        if rel.endswith("pages-3-4-allusions.md"):
            for heading in ("### Page 3", "### Page 4"):
                if heading not in text:
                    errors.append(f"{rel}: missing evidence heading {heading!r}")
        try:
            evidence = evidence_section(text, rel)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        for line in evidence.splitlines():
            match = re.match(r"\|\s*(\d)\s*\|", line)
            if not match:
                continue
            page = int(match.group(1))
            if page not in (3, 4):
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
        "PASS: source hash pinned; Pages 3-4 lengths as recorded; every "
        "curly-quoted evidence span occurs on its stated printed page; "
        "main Page 3/Page 4 sections and all atomic companions present."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
