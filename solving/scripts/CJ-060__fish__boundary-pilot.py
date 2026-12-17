#!/usr/bin/env python3
"""CJ-060 reproducible boundary search and displayed quote/page audit.

This is a bounded candidate-discovery aid, not an ordering solver. It records
literal 600-character boundary windows, all seed-forward lexical comparisons,
and complete reverse lexical screens for the manually/lexically selected
candidate openings. Run from the repository root:
    python3 solving/scripts/CJ-048__josh__boundary-pilot.py
    python3 solving/scripts/CJ-048__josh__boundary-pilot.py --check
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-060__fish__20261217.md"
FINDING = ROOT / "solving/findings/CJ-060__fish__pilot-result.md"
OUT = ROOT / "solving/findings/CJ-060__fish__boundary-windows.txt"
SEEDS = tuple(range(81, 86))
REVERSE_TARGETS = (11, 14, 31, 33, 37, 39, 42, 49, 56, 57, 70, 71, 72, 77, 78, 80, 81, 82, 83, 84, 85, 91, 96, 97)
STOP = set("that this with from have were been would could should there their them they when then into about only some".split())


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    pages = {
        int(head.group(1)): text[head.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, head in enumerate(heads)
    }
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"expected exactly printed Pages 1–100; found {sorted(pages)}")
    return pages


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower())) - STOP


def score_rows(tails: dict[int, str], heads: dict[int, str], fixed: int, *, reverse: bool):
    rows = []
    for other in heads:
        if other == fixed:
            continue
        left, right = (other, fixed) if reverse else (fixed, other)
        rows.append((len(tokens(tails[left]) & tokens(heads[right])), other))
    return sorted(rows, key=lambda row: (-row[0], row[1]))


def expected_dossier(pages: dict[int, str]) -> str:
    heads = {n: body[:600] for n, body in pages.items()}
    tails = {n: body[-600:] for n, body in pages.items()}
    lines = [
        "CJ-060 source-derived boundary dossier — Cains_Jawbone_full_text.md only.",
        "Windows are literal contiguous substrings (characters); lexical overlap is discovery only.",
        "All candidate lists contain every other printed page, including zero-overlap rows.",
        "Reverse targets are selected candidate openings, not an exhaustive semantic target set.",
        "",
    ]
    for n in pages:
        lines.append(f"PAGE {n:02} OPENING-SCREEN {pages[n][:290]!r}")
        lines.append(f"PAGE {n:02} HEAD-600 {heads[n]!r}")
        lines.append(f"PAGE {n:02} TAIL-600 {tails[n]!r}")
    for seed in SEEDS:
        lines.append(f"\nFORWARD seed {seed}: all 99 other starts; ranked by overlap then printed page.")
        for score, other in score_rows(tails, heads, seed, reverse=False):
            lines.append(f"{seed} / {other}: overlap={score}")
    for target in REVERSE_TARGETS:
        lines.append(f"\nREVERSE target {target}: all 99 other endings; ranked by overlap then printed page.")
        for score, other in score_rows(tails, heads, target, reverse=True):
            lines.append(f"{other} / {target}: overlap={score}")
    return "\n".join(lines) + "\n"


def cited_quotes(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    rows = []
    # Attempt prose citations use P<number> followed by an optional short verb.
    rows.extend(
        (int(page), quote)
        for page, quote in re.findall(
            r"\bP(\d+)(?:\s+(?:opens|closes|says|ends|describes|mentions|later says))?:?\s*`([^`]+)`",
            text,
        )
    )
    # Finding evidence table uses the printed page number in its first column.
    rows.extend(
        (int(page), quote)
        for page, quote in re.findall(r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", text, re.MULTILINE)
    )
    return rows


def check_quotes(pages: dict[int, str]) -> int:
    checked = 0
    for path in (ATTEMPT, FINDING):
        for page, quote in cited_quotes(path):
            if page not in pages or quote not in pages[page]:
                raise SystemExit(f"displayed quote/page mismatch in {path.name}: P{page} {quote!r}")
            checked += 1
    if checked == 0:
        raise SystemExit("no displayed quote/page assertions found")
    return checked


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    dossier = expected_dossier(pages)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != dossier:
            raise SystemExit("boundary dossier is stale; rerun without --check")
    else:
        OUT.write_text(dossier, encoding="utf-8")
    quotes = check_quotes(pages)
    print(
        f"100 pages; 200 exact 600-character windows; 100 opening screens; "
        f"{len(SEEDS) * 99} forward and {len(REVERSE_TARGETS) * 99} reverse rows; "
        f"{quotes} displayed quote/page checks pass."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
