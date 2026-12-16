#!/usr/bin/env python3
"""Mechanically verify CJ-022 source quotes and reproduce its boundary dossier.

This script checks source/page membership and audit reproducibility only. It
does not decide whether a candidate is an adjacency or certify semantic
coverage.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-022__fitzwallace__20261216.md"
AUDIT_SCRIPT = ROOT / "solving/scripts/CJ-022__fitzwallace__boundary-audit.py"
DOSSIER = ROOT / "solving/findings/CJ-022__fitzwallace__boundary-audit.txt"

QUOTES = {
    1: ["what may happen"],
    3: ["At my meeting with Clement yesterday", "he had been quite specific"],
    11: [
        "I did not quite agree with de Quincey that murders in Ireland did not count.",
        "His great voice, tuned and broken at the capstan bar, would have breezily put me right.",
    ],
    25: ["in the words of the old song, gone the same way home"],
    55: ["So easily were things forgotten!"],
    74: ["one by one the touch of life has turned to truth", "a golden impartiality"],
    76: ["Tools must be tooled in the de Quincey sense,"],
    12: [
        "But then I suddenly remembered the words of the poet :",
        "The golden one is gone from the banquets,",
        "She, beloved of Atimetus,",
    ],
    13: [
        "Rintrah, where has thou hid thy bride?",
        "Weeps she in desert shades?",
        "Alas! my Rintrah, bring the lovely jealous",
        "Ocalythron.",
        "Henry was now stooping over the other body, whistling between its teeth.",
        "But one never knew.",
    ],
    14: [
        "My ears were becoming attuned, and for the first time I heard clearly what the woman was saying :",
        "At my sign, Henry stooped and made all clean again.",
        "How we had laughed that day in the hay field",
    ],
    10: ["Then came Hyacinth’s day.", "He laughed when he remembered that, as we were walking round the garden,"],
    35: ["(alas, poor Richard! Alas, poor Thomas!)"],
    28: ["since the woman was not yet dead"],
    68: ["Yet, I supposed, to wantonly look back like that buttered no parsnips."],
    19: ["He pulled my ears"],
    15: [
        "And my namesake wrote a letter,",
        "black spot on her breast",
        "Her lover was all over black ; but not the least sign of life was found in either.",
    ],
    61: ["I had always been proud of my namesake, the Great Lexicographer,"],
    91: ["In my youth I had been worried that I bore the same name"],
    33: ["He was picking round among all she had left behind and found a box with his name on it."],
    99: ["And she wore a mauve love-knot on her breast,"],
}


def parse_pages(text: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)):
        raise AssertionError(f"expected printed Pages 1–100; found {len(pages)}")
    return pages


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    attempt = ATTEMPT.read_text(encoding="utf-8")
    checked = 0
    for page, snippets in QUOTES.items():
        for snippet in snippets:
            if snippet not in pages[page]:
                raise AssertionError(f"Page {page}: source quote missing: {snippet!r}")
            if snippet not in attempt:
                raise AssertionError(f"Page {page}: verified quote not present in attempt: {snippet!r}")
            checked += 1

    regenerated = subprocess.check_output([sys.executable, str(AUDIT_SCRIPT)], cwd=ROOT)
    if regenerated != DOSSIER.read_bytes():
        raise AssertionError("boundary dossier differs from regenerated script output")
    dossier = regenerated.decode("utf-8")
    starts = re.findall(r"^PAGE (\d+) START:", dossier, re.MULTILINE)
    ends = re.findall(r"^PAGE (\d+) END:", dossier, re.MULTILINE)
    if [int(page) for page in starts] != list(range(1, 101)) or len(ends) != 100:
        raise AssertionError("dossier does not contain exactly 100 starts and 100 ends")

    forward_sections = re.split(r"^FORWARD SCREEN — SEED PAGE (\d+) END:.*$", dossier, flags=re.MULTILINE)
    forward_counts = {}
    for index in range(1, len(forward_sections), 2):
        seed = int(forward_sections[index])
        block = forward_sections[index + 1].split("FORWARD SCREEN — SEED PAGE", 1)[0]
        block = block.split("REVERSE SCREENS", 1)[0]
        rows = re.findall(r"^  Page (\d+): score=", block, re.MULTILINE)
        if len(rows) != 99 or len(set(rows)) != 99 or str(seed) in rows:
            raise AssertionError(f"Page {seed}: forward screen coverage is not 99 unique rival pages")
        forward_counts[seed] = len(rows)
    if set(forward_counts) != set(range(11, 16)):
        raise AssertionError(f"wrong forward seed coverage: {sorted(forward_counts)}")

    reverse_sections = re.split(r"^REVERSE FOR SEED (\d+) / CANDIDATE PAGE (\d+).*START:.*$", dossier, flags=re.MULTILINE)
    reverse_count = 0
    for index in range(1, len(reverse_sections), 3):
        seed, candidate = int(reverse_sections[index]), int(reverse_sections[index + 1])
        block = reverse_sections[index + 2].split("REVERSE FOR SEED", 1)[0]
        rows = re.findall(r"^  Page (\d+): score=", block, re.MULTILINE)
        if len(rows) != 99 or len(set(rows)) != 99 or str(candidate) in rows:
            raise AssertionError(f"Page {seed} / candidate {candidate}: reverse screen coverage is incomplete")
        reverse_count += 1
    if reverse_count < 27:
        raise AssertionError(f"expected at least 27 reverse rival screens, found {reverse_count}")

    print(f"PASS: {checked} exact quote/page spans; 100 source pages; 100 start/end windows; "
          "5 × 99 forward target rows; "
          f"{reverse_count} × 99 reverse rival rows; dossier reproducible.")
    print("Interpretive limits (adjacency, semantic completeness, and confidence) require human review.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
