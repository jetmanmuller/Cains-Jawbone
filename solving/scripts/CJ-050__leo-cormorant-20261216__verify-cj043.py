#!/usr/bin/env python3
"""Independent mechanical audit of the merged CJ-043 Pages 36–40 pilot.

Run from any directory with:
    python3 solving/scripts/CJ-050__leo-cormorant-20261216__verify-cj043.py

This verifier independently parses the source pages, reconstructs the 600-
character boundary windows and every published lexical count, and checks all
21 distinct page-labelled source excerpts in the CJ-043 attempt. The lexical
screen is a reproducibility check only, not evidence of semantic completeness.
"""
from __future__ import annotations

import ast
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-043__mrpresident__20261216.md"
SCRIPT = ROOT / "solving/scripts/CJ-043__mrpresident__boundary-audit.py"
DOSSIER = ROOT / "solving/findings/CJ-043__mrpresident__boundary-audit.txt"
SEEDS = tuple(range(36, 41))
REVERSE_TARGETS = (8, 10, 21, 37, 38, 39, 40)
STOP = set(
    "that this with from have were been would could should there their them "
    "they when then into about only some".split()
)

# Exact, page-bounded source substrings displayed or specifically cited in the
# original CJ-043 evidence tables. Punctuation normalization at P11 and the
# explicit ellipsis at P10 are checked and reported separately below.
QUOTE_SPANS = (
    (36, "I would give him another day, and then. . . ."),
    (36, "He had buried the corpse ; only the eyes showed."),
    (
        21,
        "To reckon with Henry! That was never easy. Just beyond the laurels, "
        "I turned sharply and there he was, bending over the body of his latest victim.",
    ),
    (11, "If Henry had been there he could have told me what to do"),
    (22, "He always talked to me about murder"),
    (37, "Death’s clumsy fingered, that was the really frightful thing :"),
    (37, "I realised that I would have to do something."),
    (
        37,
        "He would---I had sensed that---be intrinsicated and concealed, "
        "chamber within chamber ; if I durst open the bores, who would believe me?",
    ),
    (
        38,
        "I was feeling better already, and was glad that a memory, true though "
        "dim, had led me to the place.",
    ),
    (38, "You would get off with a whole skin, would you?"),
    (38, "I cried softly, as I stabbed once."),
    (38, "There was something wrong."),
    (
        39,
        "She said it didn’t matter what they had done, because she was still "
        "an M.D., and she’d got another one.",
    ),
    (39, "They made a bet."),
    (8, "Could I be developing a green-eyed streak?"),
    (
        10,
        "Then came Hyacinth’s day. He laughed when he remembered that, as we "
        "were walking round the garden",
    ),
    (40, "What chemistry! That the winds are really not infectious."),
    (
        40,
        "Now that I was approaching journey’s end, I began to ask myself "
        "disconcerting questions.",
    ),
    (40, "Long she was ; but I did not linger to pay court to her."),
    (38, "the woman sitting so near me"),
    (38, "you"),
)


def parse_pages(text: str) -> dict[int, str]:
    """Extract stripped printed-page bodies, checking unique complete pagination."""
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    pages: dict[int, str] = {}
    for index, match in enumerate(heads):
        page = int(match.group(1))
        end = heads[index + 1].start() if index + 1 < len(heads) else len(text)
        if page in pages:
            raise SystemExit(f"duplicate printed page heading: {page}")
        pages[page] = text[match.end():end].strip()
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"expected printed Pages 1–100; found {sorted(pages)}")
    return pages


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower())) - STOP


def audit_windows_and_rows(
    pages: dict[int, str], dossier: str
) -> tuple[int, int, dict[tuple[int, int], int], dict[tuple[int, int], int]]:
    heads = {page: body[:600] for page, body in pages.items()}
    tails = {page: body[-600:] for page, body in pages.items()}
    seen_heads: dict[int, str] = {}
    seen_tails: dict[int, str] = {}
    forward: dict[tuple[int, int], int] = {}
    reverse: dict[tuple[int, int], int] = {}
    mode: str | None = None
    seed_or_target: int | None = None

    for line in dossier.splitlines():
        match = re.fullmatch(r"PAGE (\d{2,3}) HEAD (.+)", line)
        if match:
            seen_heads[int(match.group(1))] = ast.literal_eval(match.group(2))
            continue
        match = re.fullmatch(r"PAGE (\d{2,3}) TAIL (.+)", line)
        if match:
            seen_tails[int(match.group(1))] = ast.literal_eval(match.group(2))
            continue
        match = re.fullmatch(r"FORWARD seed (\d+):.*", line)
        if match:
            mode, seed_or_target = "forward", int(match.group(1))
            continue
        match = re.fullmatch(r"REVERSE target (\d+):.*", line)
        if match:
            mode, seed_or_target = "reverse", int(match.group(1))
            continue
        match = re.fullmatch(r"(\d+) / (\d+): (\d+)", line)
        if match and mode and seed_or_target is not None:
            left, right, count = map(int, match.groups())
            key = (left, right)
            target = forward if mode == "forward" else reverse
            if key in target:
                raise SystemExit(f"duplicate {mode} comparison row: {key}")
            target[key] = count

    if set(seen_heads) != set(range(1, 101)) or seen_heads != heads:
        raise SystemExit("one or more of the 100 stored head windows differs from source")
    if set(seen_tails) != set(range(1, 101)) or seen_tails != tails:
        raise SystemExit("one or more of the 100 stored tail windows differs from source")

    expected_forward = {
        (seed, page): len(tokens(tails[seed]) & tokens(heads[page]))
        for seed in SEEDS
        for page in pages
        if page != seed
    }
    expected_reverse = {
        (page, target): len(tokens(tails[page]) & tokens(heads[target]))
        for target in REVERSE_TARGETS
        for page in pages
        if page != target
    }
    if forward != expected_forward:
        missing = set(expected_forward) - set(forward)
        extra = set(forward) - set(expected_forward)
        wrong = [key for key in set(forward) & set(expected_forward) if forward[key] != expected_forward[key]]
        raise SystemExit(
            f"forward comparison mismatch: {len(missing)} missing, "
            f"{len(extra)} extra, {len(wrong)} wrong; first wrong={wrong[:5]}"
        )
    if reverse != expected_reverse:
        missing = set(expected_reverse) - set(reverse)
        extra = set(reverse) - set(expected_reverse)
        wrong = [key for key in set(reverse) & set(expected_reverse) if reverse[key] != expected_reverse[key]]
        raise SystemExit(
            f"reverse comparison mismatch: {len(missing)} missing, "
            f"{len(extra)} extra, {len(wrong)} wrong; first wrong={wrong[:5]}"
        )
    return len(forward), len(reverse), forward, reverse


def audit_quotes(pages: dict[int, str], author_attempt: str) -> int:
    failures = []
    for page, quote in QUOTE_SPANS:
        if quote not in pages[page]:
            failures.append(f"source: P{page} {quote!r}")
        if quote not in author_attempt:
            failures.append(f"attempt display: P{page} {quote!r}")
    if failures:
        raise SystemExit("quote/page mismatch:\n" + "\n".join(failures))

    # P11's wording is right but the displayed terminal comma is not literal.
    p11_words = "If Henry had been there he could have told me what to do"
    if p11_words + "." not in pages[11]:
        raise SystemExit("expected source P11 sentence with terminal period")
    if p11_words + "," not in author_attempt:
        raise SystemExit("expected displayed P11 punctuation for discrepancy check")
    if p11_words + "," in pages[11]:
        raise SystemExit("unexpectedly found displayed P11 comma as source text")

    # P10 is an explicitly ellipsized excerpt: verify its exact source prefix
    # and ensure the ellipsis is visible in the author's display.
    p10_prefix = (
        "He laughed when he remembered that, as we were walking round the garden"
    )
    if p10_prefix + "..." not in author_attempt:
        raise SystemExit("expected visible P10 editorial ellipsis")
    source_after = pages[10][pages[10].index(p10_prefix) + len(p10_prefix):]
    if not source_after.startswith(","):
        raise SystemExit("P10 source prefix did not continue with expected comma")
    return len(QUOTE_SPANS)


def audit_author_script() -> tuple[list[int], int]:
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    quote_dict = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "QUOTES"
            for target in node.targets
        ):
            quote_dict = node.value
            break
    if not isinstance(quote_dict, ast.Dict):
        raise SystemExit("could not locate the author's QUOTES dictionary")
    keys = [ast.literal_eval(key) for key in quote_dict.keys]
    duplicates = sorted(key for key, count in Counter(keys).items() if count > 1)
    effective = {
        ast.literal_eval(key): ast.literal_eval(value)
        for key, value in zip(quote_dict.keys, quote_dict.values)
    }
    effective_checks = sum(map(len, effective.values()))
    if duplicates != [38, 40] or effective_checks != 13:
        raise SystemExit(
            f"unexpected author QUOTES mapping: duplicate keys={duplicates}, "
            f"effective checks={effective_checks}"
        )
    return duplicates, effective_checks


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    author_text = ATTEMPT.read_text(encoding="utf-8")
    # The original attempt is the section before this verifier's signed addendum.
    author_attempt = author_text.split("\n## Verification — CJ-050", 1)[0]
    forward_rows, reverse_rows, forward, reverse = audit_windows_and_rows(
        pages, DOSSIER.read_text(encoding="utf-8")
    )
    quote_count = audit_quotes(pages, author_attempt)
    duplicate_keys, effective_checks = audit_author_script()

    print(
        f"PASS: 100 printed pages; 200 exact 600-character body windows; "
        f"{forward_rows} forward and {reverse_rows} reverse comparison rows "
        "independently recomputed; dossier matches all source windows/counts; "
        f"{quote_count} distinct displayed page/source excerpts checked."
    )
    key_forward = {
        "36/21": forward[(36, 21)],
        "37/38": forward[(37, 38)],
        "38/39": forward[(38, 39)],
        "39/8": forward[(39, 8)],
        "39/10": forward[(39, 10)],
        "40/97": forward[(40, 97)],
    }
    key_reverse = {
        "11/39": reverse[(11, 39)],
        "79/39": reverse[(79, 39)],
        "84/39": reverse[(84, 39)],
        "8/39": reverse[(8, 39)],
        "10/39": reverse[(10, 39)],
        "3/40": reverse[(3, 40)],
        "5/40": reverse[(5, 40)],
        "8/40": reverse[(8, 40)],
        "10/40": reverse[(10, 40)],
    }
    print(f"KEY FORWARD COUNTS: {key_forward}")
    print(f"KEY REVERSE COUNTS: {key_reverse}")
    print(
        "QUALIFICATION: the CJ-043 script's QUOTES dictionary repeats keys "
        f"{duplicate_keys}; Python overwrites earlier P38/P40 lists, leaving "
        f"{effective_checks} effective assertions (script output says 13, "
        "while attempt/finding say 12). The independent 21-span audit covers "
        "the displayed excerpts the author script omits. P11's displayed "
        "terminal comma differs from the source period; P10's ellipsis is an "
        "explicit abbreviation whose source prefix is exact."
    )


if __name__ == "__main__":
    main()
