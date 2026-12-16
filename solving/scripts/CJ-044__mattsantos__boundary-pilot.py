#!/usr/bin/env python3
"""CJ-044 reproducible boundary search and displayed quote/page audit.

This is a bounded candidate-discovery aid, not an ordering solver. It records
literal 600-character windows and every lexical comparison, including zeros.
Run from the repository root:
    python3 solving/scripts/CJ-044__mattsantos__boundary-pilot.py
    python3 solving/scripts/CJ-044__mattsantos__boundary-pilot.py --check
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-044__mattsantos__20261216.md"
FINDING = ROOT / "solving/findings/CJ-044__mattsantos__pilot-result.md"
OUT = ROOT / "solving/findings/CJ-044__mattsantos__boundary-windows.txt"
SEEDS = tuple(range(46, 51))
# Reverse screens are complete for the five openings reviewed as the strongest
# local starts or explicit semantic contenders. The selection is documented in
# the attempt; lexical scores do not determine inclusion or adjacency.
REVERSE_TARGETS = (22, 50, 63, 88, 96)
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


def expected_dossier(pages: dict[int, str]) -> str:
    heads = {n: body[:600] for n, body in pages.items()}
    tails = {n: body[-600:] for n, body in pages.items()}
    lines = [
        "CJ-044 source-derived boundary dossier — Cains_Jawbone_full_text.md only.",
        "Windows are literal contiguous substrings (characters); lexical overlap is for discovery only.",
        "Every candidate list contains all other printed pages, including zero-overlap rows.",
        "",
    ]
    for n in pages:
        lines.append(f"PAGE {n:02} HEAD {heads[n]!r}")
        lines.append(f"PAGE {n:02} TAIL {tails[n]!r}")
    for seed in SEEDS:
        lines.append(f"\nFORWARD seed {seed}: all 99 other starts; ranked by overlap then printed page.")
        ranked = sorted(
            ((-len(tokens(tails[seed]) & tokens(heads[n])), n) for n in pages if n != seed)
        )
        for neg_score, n in ranked:
            lines.append(f"{seed} / {n}: overlap={-neg_score}")
    for target in REVERSE_TARGETS:
        lines.append(f"\nREVERSE target {target}: all 99 other endings; ranked by overlap then printed page.")
        ranked = sorted(
            ((-len(tokens(tails[n]) & tokens(heads[target])), n) for n in pages if n != target)
        )
        for neg_score, n in ranked:
            lines.append(f"{n} / {target}: overlap={-neg_score}")
    return "\n".join(lines) + "\n"


def check_attempt_quotes(pages: dict[int, str]) -> int:
    text = ATTEMPT.read_text(encoding="utf-8")
    rows = re.findall(r"P(\d+)(?: (?:ends|opens|introduces|says))?:? `([^`]+)`", text)
    if len(rows) != 18:
        raise SystemExit(f"expected 18 displayed quote/page assertions, found {len(rows)}")
    for page_s, quote in rows:
        page = int(page_s)
        if page not in pages or quote not in pages[page]:
            raise SystemExit(f"displayed quote/page mismatch: P{page} {quote!r}")
    finding = FINDING.read_text(encoding="utf-8")
    finding_rows = re.findall(r"P(\d+)(?: (?:ends|opens|introduces|says))?:? `([^`]+)`", finding)
    for page_s, quote in finding_rows:
        page = int(page_s)
        if page not in pages or quote not in pages[page]:
            raise SystemExit(f"finding quote/page mismatch: P{page} {quote!r}")
    if len(finding_rows) != 3:
        raise SystemExit(f"expected 3 finding quote/page assertions, found {len(finding_rows)}")
    return len(rows) + len(finding_rows)


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    dossier = expected_dossier(pages)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != dossier:
            raise SystemExit("boundary dossier is stale; rerun without --check")
    else:
        OUT.write_text(dossier, encoding="utf-8")
    quotes = check_attempt_quotes(pages)
    print(
        f"100 pages; 200 exact 600-character windows; "
        f"{len(SEEDS) * 99} forward and {len(REVERSE_TARGETS) * 99} reverse rows "
        f"with independently reproduced overlaps; {quotes} displayed quote/page "
        "checks pass."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
