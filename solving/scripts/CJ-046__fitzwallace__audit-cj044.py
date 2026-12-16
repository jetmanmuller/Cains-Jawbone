#!/usr/bin/env python3
"""Independent source/page and boundary-screen audit for CJ-044.

This re-parses the source independently of the CJ-044 generator, checks every
short quote displayed in the attempt/finding on its printed page, validates
all 200 literal 600-character windows, and recomputes all 5x99 forward and
5x99 reverse lexical rows. It verifies mechanics only, not continuity or
semantic search completeness.
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-044__mattsantos__20261216.md"
FINDING = ROOT / "solving/findings/CJ-044__mattsantos__pilot-result.md"
DOSSIER = ROOT / "solving/findings/CJ-044__mattsantos__boundary-windows.txt"
FORWARD_SEEDS = (46, 47, 48, 49, 50)
REVERSE_TARGETS = (22, 50, 63, 88, 96)
STOP = set("that this with from have were been would could should there their them they when then into about only some".split())

# Each tuple is one displayed assertion in either document. Repeated assertions
# in the standalone finding are deliberately counted separately.
ATTEMPT_QUOTES = [
    (46, "He was enthusiastic and provided a chop for me"),
    (46, "said it was good he had visited England to-day for the first time."),
    (88, "I always liked to listen to him."),
    (47, "she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme."),
    (63, "I cannot help, even with this supreme distraction"),
    (63, "My dear guest accepts a Rainbow."),
    (16, "He was ready to love."),
    (48, "I met Ecky that evening, he was very happy"),
    (48, "When I greeted him he nearly fell on my nose."),
    (22, "He always talked to me about murder, when we were alone together."),
    (49, "I echoed the words of the poet :"),
    (49, "And silent Elynittria, the silver-bowed queen,"),
    (50, "The swallow, the bright Homonoea."),
    (86, "quiet feet"),
    (50, "The fellow seemed absorbed. It is a marvellous gift, I always think."),
    (96, "Now I think I will try a cup of what they insolently call Golden Tips"),
    (96, "I study the only literature before me."),
    (80, "He tasted love with half his mind"),
]
FINDING_QUOTES = [
    (49, "I echoed the words of the poet :"),
    (49, "And silent Elynittria, the silver-bowed queen,"),
    (50, "The swallow, the bright Homonoea."),
]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"(?m)^## Page (\d+)\s*$", text))
    pages = {
        int(m.group(1)): text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, m in enumerate(heads)
    }
    if set(pages) != set(range(1, 101)):
        raise AssertionError(f"expected printed Pages 1–100; got {sorted(pages)}")
    return pages


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower())) - STOP


def checked_quotes(path: Path, spans: list[tuple[int, str]], pages: dict[int, str]) -> None:
    text = path.read_text(encoding="utf-8")
    for page, quote in spans:
        assert quote in text, f"P{page} assertion absent from {path.name}: {quote!r}"
        assert quote in pages[page], f"P{page} quote absent from source: {quote!r}"


def audit_windows_and_rows(pages: dict[int, str], dossier: str) -> None:
    heads = {n: body[:600] for n, body in pages.items()}
    tails = {n: body[-600:] for n, body in pages.items()}
    assert all(len(heads[n]) == len(tails[n]) == 600 for n in pages)

    head_rows = {int(n): ast.literal_eval(value) for n, value in re.findall(r"^PAGE (\d+) HEAD (.+)$", dossier, re.M)}
    tail_rows = {int(n): ast.literal_eval(value) for n, value in re.findall(r"^PAGE (\d+) TAIL (.+)$", dossier, re.M)}
    assert set(head_rows) == set(tails) == set(range(1, 101))
    assert set(tail_rows) == set(heads) == set(range(1, 101))
    for n in pages:
        assert head_rows[n] == heads[n], f"Page {n} head window mismatch"
        assert tail_rows[n] == tails[n], f"Page {n} tail window mismatch"

    lines = dossier.splitlines()
    for seed in FORWARD_SEEDS:
        marker = f"FORWARD seed {seed}:"
        start = lines.index(next(line for line in lines if line.startswith(marker)))
        rows = []
        for line in lines[start + 1:]:
            if line.startswith("FORWARD seed ") or line.startswith("REVERSE target "):
                break
            m = re.fullmatch(r"(\d+) / (\d+): overlap=(\d+)", line)
            if m:
                a, b, score = map(int, m.groups())
                rows.append((a, b, score))
        expected = sorted(
            ((seed, page, len(words(tails[seed]) & words(heads[page]))) for page in pages if page != seed),
            key=lambda row: (-row[2], row[1]),
        )
        assert rows == expected, f"forward rows/order mismatch for seed {seed}"

    for target in REVERSE_TARGETS:
        marker = f"REVERSE target {target}:"
        start = lines.index(next(line for line in lines if line.startswith(marker)))
        rows = []
        for line in lines[start + 1:]:
            if line.startswith("FORWARD seed ") or line.startswith("REVERSE target "):
                break
            m = re.fullmatch(r"(\d+) / (\d+): overlap=(\d+)", line)
            if m:
                a, b, score = map(int, m.groups())
                rows.append((a, b, score))
        expected = sorted(
            ((page, target, len(words(tails[page]) & words(heads[target]))) for page in pages if page != target),
            key=lambda row: (-row[2], row[0]),
        )
        assert rows == expected, f"reverse rows/order mismatch for target {target}"

    assert len(re.findall(r"^PAGE \d+ HEAD ", dossier, re.M)) == 100
    assert len(re.findall(r"^PAGE \d+ TAIL ", dossier, re.M)) == 100


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    checked_quotes(ATTEMPT, ATTEMPT_QUOTES, pages)
    checked_quotes(FINDING, FINDING_QUOTES, pages)
    dossier = DOSSIER.read_text(encoding="utf-8")
    audit_windows_and_rows(pages, dossier)
    print(
        f"PASS: {len(ATTEMPT_QUOTES) + len(FINDING_QUOTES)} displayed quote/page assertions "
        f"({len(set(ATTEMPT_QUOTES + FINDING_QUOTES))} distinct spans); 100 source pages; "
        "200 exact 600-character windows; 5×99 forward and 5×99 reverse rows/order independently recomputed."
    )
    print("Interpretive limits and semantic completeness require independent human review.")


if __name__ == "__main__":
    main()
