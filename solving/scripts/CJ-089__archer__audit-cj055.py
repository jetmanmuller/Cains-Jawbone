#!/usr/bin/env python3
"""Independent reproduction of the CJ-055 Pages 66–70 screen.

This implementation re-parses the primary transcription and does not import
or execute CJ-055's script. It verifies page-local spans displayed in the
pilot, regenerates its 200 220-character windows and all forward/reverse
lexical rows, and prints canonical SHA-256 fingerprints for comparison with
the submitted dossier. Retrieval ranks are not AF-CJ-010 evidence scores.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
WINDOW = 220
SEEDS = (66, 67, 68, 69, 70)
REVERSE_TARGETS = (1, 9, 27, 37, 63, 67, 68, 69, 70, 74, 81, 97, 100)
EXPECTED_WINDOWS_SHA256 = "b69dab46086d4288901742cf9b91bc951bcd187efdb3c011cb43e6ff14099cfe"
EXPECTED_FORWARD_SHA256 = "5ccac9620ec3965c9d7d87100372aaf90fd2bff18a7019788adb742f463da8f2"
EXPECTED_REVERSE_SHA256 = "f8f3da380e12afe8cdb8f492e53f3304973296a690b028aeb6173a59f92629e0"

# Independently transcribed exact excerpts displayed in CJ-055's attempt/finding
# and used as boundary/context checks. No ellipsis expansion or quote repair.
QUOTES = (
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


def load_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    pages: dict[int, str] = {}
    for i, match in enumerate(matches):
        number = int(match.group(1))
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        pages[number] = text[match.end():end].strip()
    assert tuple(pages) == tuple(range(1, 101)), f"printed page headings/order differ: {tuple(pages)}"
    return pages


def tokens(text: str) -> set[str]:
    return set(re.findall(r"\b[a-z]{4,}\b", text.lower()))


def canonical_windows(pages: dict[int, str]) -> list[str]:
    result = []
    for number, body in pages.items():
        result.append(f"Page {number:02d} START {json.dumps(body[:WINDOW], ensure_ascii=False)}")
        result.append(f"Page {number:02d} END   {json.dumps(body[-WINDOW:], ensure_ascii=False)}")
    return result


def forward_rows(pages: dict[int, str]) -> list[str]:
    result = []
    for seed in SEEDS:
        tail = tokens(pages[seed][-WINDOW:])
        rows = []
        for target, body in pages.items():
            if target == seed:
                continue
            shared = sorted(tail & tokens(body[:WINDOW]))
            rows.append((-len(shared), target, shared))
        for rank, (negative_count, target, shared) in enumerate(sorted(rows), start=1):
            result.append(
                f"F seed={seed} rank={rank:02d} target={target:02d} "
                f"overlap={-negative_count} shared={','.join(shared) or '-'}"
            )
    return result


def reverse_rows(pages: dict[int, str]) -> list[str]:
    result = []
    for target in REVERSE_TARGETS:
        start = tokens(pages[target][:WINDOW])
        rows = []
        for source, body in pages.items():
            if source == target:
                continue
            shared = sorted(start & tokens(body[-WINDOW:]))
            rows.append((-len(shared), source, shared))
        for rank, (negative_count, source, shared) in enumerate(sorted(rows), start=1):
            result.append(
                f"R target={target:02d} rank={rank:02d} source={source:02d} "
                f"overlap={-negative_count} shared={','.join(shared) or '-'}"
            )
    return result


def digest(lines: list[str]) -> str:
    return hashlib.sha256(("\n".join(lines) + "\n").encode("utf-8")).hexdigest()


def main() -> None:
    pages = load_pages()
    for number, quote in QUOTES:
        assert quote in pages[number], f"Page {number} quote mismatch: {quote!r}"
    windows = canonical_windows(pages)
    forward = forward_rows(pages)
    reverse = reverse_rows(pages)
    assert len(windows) == 200
    assert len(forward) == len(SEEDS) * 99 == 495
    assert len(reverse) == len(REVERSE_TARGETS) * 99 == 1287
    assert digest(windows) == EXPECTED_WINDOWS_SHA256, "boundary-window fingerprint mismatch"
    assert digest(forward) == EXPECTED_FORWARD_SHA256, "forward rank fingerprint mismatch"
    assert digest(reverse) == EXPECTED_REVERSE_SHA256, "reverse rank fingerprint mismatch"
    print(f"pages={len(pages)} windows={len(windows)} quote_assertions={len(QUOTES)}")
    print(f"forward_rows={len(forward)} reverse_rows={len(reverse)}")
    assert digest(forward) == EXPECTED_FORWARD_SHA256, "forward rank fingerprint mismatch"
    assert digest(reverse) == EXPECTED_REVERSE_SHA256, "reverse rank fingerprint mismatch"
    print(f"window_sha256={digest(windows)}")
    print(f"forward_sha256={digest(forward)}")
    print(f"reverse_sha256={digest(reverse)}")
    print("selected forward and reverse rank statements (top 12 rows per screen):")
    for row in forward:
        if row.startswith(("F seed=66 ", "F seed=67 ", "F seed=68 ", "F seed=69 ", "F seed=70 ")) and "rank=01 " in row:
            print(row)
    for target in (1, 9, 27, 37, 63, 67, 68, 69, 70, 74, 81, 97, 100):
        for row in reverse:
            if row.startswith(f"R target={target:02d} ") and ("rank=01 " in row or "source=66 " in row or "source=68 " in row or "source=69 " in row or "source=73 " in row or "source=74 " in row):
                print(row)
    print("PASS: all quote/page assertions and complete ranked screens independently reproduced")


if __name__ == "__main__":
    main()
