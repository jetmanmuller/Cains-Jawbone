#!/usr/bin/env python3
"""CJ-126 (adams): bounded Page 76 generic-diction antecedent supplement.

Declared families are exactly the three case-insensitive regexes below.  The
script parses all 100 printed pages, reproduces every census/occurrence count,
the non-self pool, all displayed spans and each candidate's exact terminal
span.  It also checks mechanically that no declared hit occurs inside the
selected terminal span.  Full candidate pages are available with --dossier;
their interpretation under AF-CJ-010 is recorded separately in the finding.

Read-only with respect to the primary source.  Run from any directory:
    python3 solving/scripts/CJ-126__adams__p76-generic-screen.py --check
    python3 solving/scripts/CJ-126__adams__p76-generic-screen.py --dossier

This is not a predecessor-absence, semantic-exhaustiveness, identity or
ordering test.  Pronouns and synonyms/other word forms are deliberately out
of scope.  Exit 0 means every mechanical assertion passed.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

FAMILIES = {
    "SMILE_FORMS": r"\bsmil(?:e|es|ed|ing)\b",
    "OPPOSITE": r"\bopposite\b",
    "FOREGROUND": r"\bforeground\b",
}
EXPECTED_CENSUS = {
    "SMILE_FORMS": [37, 66, 76, 100],
    "OPPOSITE": [17, 47, 50, 76],
    "FOREGROUND": [76, 87],
}
EXPECTED_POOL = [17, 37, 47, 50, 66, 87, 100]
OPENING = (
    "Looking over at the sly sideways smile which seemed to fill all the "
    "foreground opposite me, I could not help recalling old Lord Pentarry "
    "and his minion."
)

# Exact source spans displayed in the finding.  TERMINAL_SPANS are suffixes,
# not editorially truncated approximations.
HIT_SPANS = {
    17: "She slips like a blonde lily into the chair opposite.",
    37: "I had seen them, beneath a debonair smile, fumbling so long about their business.",
    47: "But, looking across at the figure opposite me, I realise that it is actually she and not Babs that has got me.",
    50: "And the wonderful hands at the opposite side of the table were at work with a caseful of strange pens.",
    66: "and I wished I could see whether she were smiling or not as she said it.",
    87: "and a foreground of exquisitely coloured vegetation with somewhat the consistency of fur stoles",
    100: "The girl is smiling at me.",
}
TERMINAL_SPANS = {
    17: "Because, perhaps, marriage is in the air?",
    37: "if I durst open the bores, who would believe me?",
    47: "But as a proof that what I say is true, she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme.",
    50: "He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens.",
    66: "I remembered the clanging fives courts, and the solemn old Hall, hung round with",
    75: "It seemed almost certain that the blight would be destroyed : the blight on the May, or on the delight that is as wide-eyed as a marigold.",
    87: "it must be---worse : a loathsome mass of detestable putrescence.",
    100: "Good-bye, Henry. He drops awa. . . . .",
}


def load_pages() -> tuple[dict[int, str], str, list[str]]:
    raw = SOURCE.read_text(encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    failures: list[str] = []
    if digest != EXPECTED_SHA256:
        failures.append(f"source SHA256 {digest} != {EXPECTED_SHA256}")
    parts = re.split(r"^## Page (\d+)$", raw, flags=re.M)
    numbers = [int(value) for value in parts[1::2]]
    bodies = [value.strip() for value in parts[2::2]]
    if numbers != list(range(1, 101)):
        failures.append(f"page headings are not exactly ordered 1–100: {numbers}")
    pages = dict(zip(numbers, bodies))
    if len(pages) != 100 or any(not pages.get(number) for number in range(1, 101)):
        failures.append("page parser did not produce 100 unique nonempty pages")
    return pages, digest, failures


def matches(pages: dict[int, str], pattern: str, page: int) -> list[re.Match[str]]:
    return list(re.finditer(pattern, pages[page], flags=re.I))


def run_checks(pages: dict[int, str], digest: str, failures: list[str]) -> tuple[dict[str, list[int]], dict[str, dict[int, int]], list[int], int]:
    checks = len(failures)

    def check(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(message)

    check(digest == EXPECTED_SHA256, "source digest mismatch")
    check(sorted(pages) == list(range(1, 101)), "printed page set mismatch")
    census: dict[str, list[int]] = {}
    counts: dict[str, dict[int, int]] = {}
    for name, pattern in FAMILIES.items():
        counts[name] = {
            page: len(matches(pages, pattern, page))
            for page in range(1, 101)
            if matches(pages, pattern, page)
        }
        census[name] = sorted(counts[name])
        check(census[name] == EXPECTED_CENSUS[name],
              f"{name} census {census[name]} != {EXPECTED_CENSUS[name]}")
        check(all(count == 1 for count in counts[name].values()),
              f"{name} has a page with other than one occurrence: {counts[name]}")
        check(sum(counts[name].values()) == len(EXPECTED_CENSUS[name]),
              f"{name} total occurrence count mismatch")

    pool = sorted({page for hits in census.values() for page in hits} - {76})
    check(pool == EXPECTED_POOL, f"non-self pool {pool} != {EXPECTED_POOL}")
    check(len(pool) == 7, "non-self pool does not contain seven pages")
    check(all(not matches(pages, pattern, 75) for pattern in FAMILIES.values()),
          "Page 75 control unexpectedly contains a declared family")
    check(pages[76].startswith(OPENING), "Page 76 opening span mismatch")
    check(pages[75].endswith(TERMINAL_SPANS[75]), "Page 75 terminal span mismatch")

    for page, span in HIT_SPANS.items():
        check(span in pages[page], f"Page {page} hit display is not literal: {span}")
    for page, span in TERMINAL_SPANS.items():
        check(pages[page].endswith(span), f"Page {page} terminal span is not an exact suffix")

    # Mechanical seam-shape observation: every declared hit on a non-self
    # candidate precedes the exact terminal span selected for full-context
    # scoring.  This does not itself decide the interpretive AF-CJ-010 score.
    for page in EXPECTED_POOL:
        terminal_start = len(pages[page]) - len(TERMINAL_SPANS[page])
        page_hits = [
            match
            for pattern in FAMILIES.values()
            for match in matches(pages, pattern, page)
        ]
        check(bool(page_hits), f"Page {page} pool member has no declared hit")
        check(all(match.end() <= terminal_start for match in page_hits),
              f"Page {page} has a declared hit inside its selected terminal span")
        check(pages[page].find(HIT_SPANS[page]) >= 0,
              f"Page {page} hit context missing")

    return census, counts, pool, checks


def dossier(pages: dict[int, str], digest: str, census: dict[str, list[int]],
            counts: dict[str, dict[int, int]], pool: list[int]) -> str:
    lines = [
        "CJ-126 adams — Page 76 generic-diction screen dossier",
        f"Source SHA256: {digest}",
        "Declared regexes (case-insensitive):",
    ]
    lines += [f"  {name}: {pattern}" for name, pattern in FAMILIES.items()]
    lines.append("Censuses (page: occurrence count):")
    for name in FAMILIES:
        lines.append(f"  {name}: {census[name]}; counts={counts[name]}")
    lines.append(f"Non-self pool: {pool}")
    lines.append("Every candidate below is reproduced in full; terminal spans are exact suffixes.")
    for page in [75, 76] + pool:
        lines += ["", f"===== PRINTED PAGE {page} — FULL TEXT =====", pages[page]]
        if page in TERMINAL_SPANS:
            lines += [f"EXACT TERMINAL SPAN: {TERMINAL_SPANS[page]}"]
        if page in HIT_SPANS:
            lines += [f"DECLARED-HIT CONTEXT: {HIT_SPANS[page]}"]
        if page not in (75, 76):
            terminal_start = len(pages[page]) - len(TERMINAL_SPANS[page])
            hits = [
                (match.start(), match.end(), match.group(0))
                for pattern in FAMILIES.values()
                for match in matches(pages, pattern, page)
            ]
            lines.append(f"DECLARED MATCH OFFSETS (zero-based, terminal starts at {terminal_start}): {sorted(hits)}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="run mechanical assertions (default)")
    mode.add_argument("--dossier", action="store_true", help="print full candidate contexts after assertions pass")
    args = parser.parse_args()

    pages, digest, failures = load_pages()
    census, counts, pool, checks = run_checks(pages, digest, failures)
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        print(f"FAIL: {len(failures)} failures across {checks} checks", file=sys.stderr)
        return 1
    if args.dossier:
        print(dossier(pages, digest, census, counts, pool), end="")
    else:
        for name in FAMILIES:
            print(f"{name}: pages={census[name]}; counts={counts[name]}")
        print(f"Non-self pool: {pool}")
        print(f"PASS: {checks} checks; 100 pages, three declared censuses, seven full-context candidates, exact hit/terminal spans")
    return 0


if __name__ == "__main__":
    sys.exit(main())
