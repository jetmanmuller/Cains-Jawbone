#!/usr/bin/env python3
"""Reproduce CJ-058 bounded Page 76–80 boundary screens and quote checks.

This is a lexical candidate-discovery/control script, not an ordering solver.
Run from the repository root:
    python3 solving/scripts/CJ-058__scorpion__boundary-pilot.py
    python3 solving/scripts/CJ-058__scorpion__boundary-pilot.py --check
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-058__scorpion__20261217.md"
FINDING = ROOT / "solving/findings/CJ-058__scorpion__pilot-result.md"
OUT = ROOT / "solving/findings/CJ-058__scorpion__boundary-windows.txt"
SEEDS = tuple(range(76, 81))
WINDOW = 600
STOP = set(
    "that this with from have were been would could should there their them "
    "they when then into about only some your said very what which where who "
    "just like much more also than had her him his she will once upon"
    .split()
)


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


def ranked(pages: dict[int, str], tails: dict[int, str], heads: dict[int, str], seed: int, reverse: bool = False):
    rows = []
    for other in pages:
        if other == seed:
            continue
        left, right = (tails[other], heads[seed]) if reverse else (tails[seed], heads[other])
        shared = sorted(tokens(left) & tokens(right))
        rows.append((-len(shared), other, shared))
    return sorted(rows)


def expected_dossier(pages: dict[int, str]) -> tuple[str, tuple[int, ...]]:
    heads = {n: body[:WINDOW] for n, body in pages.items()}
    tails = {n: body[-WINDOW:] for n, body in pages.items()}
    reverse_targets = tuple(dict.fromkeys(
        page
        for seed in SEEDS
        for _, page, _ in ranked(pages, tails, heads, seed)[:3]
    ))
    lines = [
        "CJ-058 bounded boundary dossier — primary source: Cains_Jawbone_full_text.md only.",
        f"Literal contiguous head/tail windows: {WINDOW} characters (short pages remain shorter).",
        "All-page lexical ranks include every other printed page, including zero-overlap rows.",
        "Reverse targets are the top three forward lexical starts per seed (ties by printed page); this is a bounded control pool, not semantic completeness.",
        "Word overlap is a retrieval aid only: it neither establishes nor excludes adjacency.",
        "",
    ]
    for n in pages:
        lines.append(f"PAGE {n:02} HEAD {heads[n]!r}")
        lines.append(f"PAGE {n:02} TAIL {tails[n]!r}")
    for seed in SEEDS:
        lines.append(f"\nFORWARD seed {seed}: all 99 other starts; ranked by descending distinct-token overlap, then page number.")
        for negative, page, shared in ranked(pages, tails, heads, seed):
            lines.append(f"{seed} / {page}: overlap={-negative}; shared={','.join(shared) if shared else '(none)'}")
    for target in reverse_targets:
        lines.append(f"\nREVERSE target {target}: all 99 other endings; ranked by descending distinct-token overlap, then page number.")
        for negative, page, shared in ranked(pages, tails, heads, target, reverse=True):
            lines.append(f"{page} / {target}: overlap={-negative}; shared={','.join(shared) if shared else '(none)'}")
    return "\n".join(lines) + "\n", reverse_targets


def check_quotes(pages: dict[int, str]) -> int:
    count = 0
    for file in (ATTEMPT, FINDING):
        text = file.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|\s*“([^”]+)”\s*\|", text, re.MULTILINE)
        if not rows:
            raise SystemExit(f"no page/quote evidence rows found in {file.relative_to(ROOT)}")
        for page_s, quote in rows:
            page = int(page_s)
            if page not in pages or quote not in pages[page]:
                raise SystemExit(f"page/quote mismatch in {file.relative_to(ROOT)}: Page {page} {quote!r}")
            subprocess.run(["grep", "-nF", quote, str(SOURCE)], check=True, stdout=subprocess.DEVNULL)
        count += len(rows)
    return count


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    dossier, reverse_targets = expected_dossier(pages)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != dossier:
            raise SystemExit("boundary dossier is stale; rerun without --check")
    else:
        OUT.write_text(dossier, encoding="utf-8")
    quote_rows = check_quotes(pages)
    forward_rows = len(SEEDS) * (len(pages) - 1)
    reverse_rows = len(reverse_targets) * (len(pages) - 1)
    print(
        f"PASS: 100 printed pages; 200 literal {WINDOW}-character windows; "
        f"{forward_rows} forward and {reverse_rows} reverse lexical rows reproduced; "
        f"{quote_rows} displayed page/quote rows checked."
    )
    print("Lexical ranking verifies retrieval arithmetic only; manual interpretation and completeness remain unverified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
