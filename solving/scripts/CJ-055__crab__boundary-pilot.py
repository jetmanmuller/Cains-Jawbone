#!/usr/bin/env python3
"""Reproduce the bounded CJ-055 boundary screen from the repository root.

This is a retrieval/audit tool, not a semantic completeness test. It prints
all 100 source-page opening/ending windows, 5 x 99 seed-to-start lexical
comparisons, reverse-end screens for manually retained candidate successor
pages, and exact page-local quote assertions used in the attempt.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SOURCE = Path("Cains_Jawbone_full_text.md")
SEEDS = tuple(range(66, 71))
WINDOW = 220
# Successor pages examined as plausible, competing, or useful reverse-screen
# candidates after the full forward retrieval pass and manual boundary review.
REVERSE_TARGETS = (1, 9, 27, 37, 63, 67, 68, 69, 70, 74, 81, 97, 100)

QUOTE_CHECKS = (
    (1, "I sit down alone at the appointed table and take up my pen"),
    (1, "to give all whom it may concern an exact account of what may happen."),
    (9, "The sound of the bell, as of a boding gnat"),
    (9, "The bell again, and then a far sensation of feet."),
    (27, "I had seen, day after day, every sunlit or night obscured detail of the funny old house I had visited so many years ago."),
    (27, "Through it, handsome, cadaverous and so quiet, had walked Death himself"),
    (37, "Death’s clumsy fingered, that was the really frightful thing"),
    (37, "I had seen them, beneath a debonair smile"),
    (63, "I cannot help, even with this supreme distraction"),
    (63, "My dear guest accepts a Rainbow."),
    (66, "the solemn old Hall, hung round with"),
    (66, "old Head, as we called him"),
    (66, "the find old Head"),
    (67, "the darker works of Beardsley and Felicien Rops"),
    (67, "the gloat curses of the Head, as we called him"),
    (67, "In the end I carried on as usual."),
    (68, "Out cascaded the darling young."),
    (68, "an untidy fellow, a myopic-looking creature, who clumsily stepped on my foot and touched a chord of memory at the same time."),
    (68, "who clumsily stepped on my foot"),
    (68, "It distracted."),
    (68, "like a mosquito about the ears, making Kreisler on his little fiddle"),
    (74, "But again I was distracted."),
    (69, "I came out of my waking dream with temples moist and tongue most damnably dry."),
    (69, "I cam to myself"),
    (69, "whole ickets also"),
    (69, "I had seen every minute of it."),
    (69, "I had seen a poor old man done slowly to death before my eyes."),
    (70, "It flashed through my mind"),
    (70, "The girl would find it in the morning, franked, and all ready to go upon its way."),
    (70, "I had told all I knew, and felt very tired."),
    (70, "Or would he simply try to do me in?"),
    (70, "BNut after all I was not going."),
    (73, "the little airless secret rooms hung round with"),
    (81, "The victim, for that I must now reluctantly call him"),
    (81, "blocked all the sweet air from the window"),
    (81, "He put out his hand and asked if death were so unlike sleep caught this way."),
    (81, "but from water---feel."),
    (97, "To have slept and to wake right up surrounded by an atmosphere"),
    (100, "I dimly guess why the old dead so wanted this."),
    (74, "photographs of young and laughing athletes"),
    (74, "and ringing with those words of the Head, as we called him"),
)


def read_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.MULTILINE)
    pages = {int(n): body.strip() for n, body in zip(parts[1::2], parts[2::2])}
    if list(pages) != list(range(1, 101)):
        raise SystemExit(f"Expected printed Pages 1–100 in order; got {list(pages)}")
    for number, quote in QUOTE_CHECKS:
        if quote not in pages[number]:
            raise SystemExit(f"Quote mismatch on Page {number}: {quote!r}")
    if not set(REVERSE_TARGETS).issubset(pages):
        raise SystemExit("Reverse target outside Pages 1–100")
    return pages


def words(text: str) -> set[str]:
    # Deliberately matches the ASCII, >=4-letter retrieval convention used
    # by preceding bounded pilot screens. Counts are not evidence scores.
    return set(re.findall(r"\b[a-z]{4,}\b", text.lower()))


def ranked(pages: dict[int, str], source_page: int, target_page: int, reverse: bool):
    if reverse:
        a, b = target_page, source_page
    else:
        a, b = source_page, target_page
    shared = sorted(words(pages[a][-WINDOW:]) & words(pages[b][:WINDOW]))
    return (-len(shared), target_page, shared)


def main() -> None:
    pages = read_pages()
    starts = {n: body[:WINDOW] for n, body in pages.items()}
    ends = {n: body[-WINDOW:] for n, body in pages.items()}

    print("# CJ-055 bounded boundary audit")
    print(f"Source: {SOURCE}; printed pages={len(pages)}; window={WINDOW} UTF-8 characters after strip")
    print("Retrieval tokens: unique lowercase ASCII words of at least four letters; ties by page number.")
    print("This lexical screen is not a semantic-completeness claim or an adjacency score.")
    print(f"Seed pages: {','.join(map(str, SEEDS))}; reverse-target pages: {','.join(map(str, REVERSE_TARGETS))}")

    print("\n## Exact quote/page assertions")
    for number, quote in QUOTE_CHECKS:
        print(f"PASS Page {number}: {json.dumps(quote, ensure_ascii=False)}")

    print("\n## All 100 boundary windows (first/last 220 characters)")
    for number in pages:
        print(f"Page {number:02d} START {json.dumps(starts[number], ensure_ascii=False)}")
        print(f"Page {number:02d} END   {json.dumps(ends[number], ensure_ascii=False)}")

    forward_count = 0
    print("\n## Forward retrieval: each seed tail against all 99 other starts")
    for seed in SEEDS:
        rows = sorted(ranked(pages, seed, target, reverse=False) for target in pages if target != seed)
        for rank, (negative_count, target, shared) in enumerate(rows, start=1):
            print(f"F seed={seed} rank={rank:02d} target={target:02d} overlap={-negative_count} shared={','.join(shared) or '-'}")
            forward_count += 1

    reverse_count = 0
    print("\n## Reverse rivals: each selected target start against all 99 other ends")
    for target in REVERSE_TARGETS:
        rows = sorted(ranked(pages, target, source_page, reverse=True) for source_page in pages if source_page != target)
        for rank, (negative_count, source_page, shared) in enumerate(rows, start=1):
            print(f"R target={target:02d} rank={rank:02d} source={source_page:02d} overlap={-negative_count} shared={','.join(shared) or '-'}")
            reverse_count += 1

    expected_forward = len(SEEDS) * 99
    expected_reverse = len(REVERSE_TARGETS) * 99
    if forward_count != expected_forward or reverse_count != expected_reverse:
        raise SystemExit("Comparison count mismatch")
    print("\n## Summary")
    print(f"pages={len(pages)} windows={2 * len(pages)} quote_assertions={len(QUOTE_CHECKS)}")
    print(f"forward_rows={forward_count} expected={expected_forward}")
    print(f"reverse_rows={reverse_count} expected={expected_reverse}")
    print("All exact-span and page-count assertions passed.")


if __name__ == "__main__":
    main()
