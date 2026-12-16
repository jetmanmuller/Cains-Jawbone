#!/usr/bin/env python3
"""Independent source/page and boundary-window audit for CJ-022 (CJ-027).

Checks exact displayed snippets against their printed source pages, independently
recomputes the heuristic windows, 5x99 forward lexical screens and 27x99 reverse
screens from the source, and compares them to CJ-022's committed dossier. This is
mechanical only; it does not decide adjacency or semantic completeness.
"""
from __future__ import annotations

import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-022__fitzwallace__20261216.md"
DOSSIER = ROOT / "solving/findings/CJ-022__fitzwallace__boundary-audit.txt"

# Transcribed independently from the attempt's page-cited candidate evidence.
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
    10: [
        "Then came Hyacinth’s day.",
        "He laughed when he remembered that, as we were walking round the garden,",
    ],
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

STOP = set("""a an the and or but if as of to in on at by for from with into about over
under before after then than that this these those it its is was were be been
being have has had do did can could would should will may might must not no nor
so very i me my we us our he him his she her hers they them their you your who
whom what which when where why how all any each every some more most much such
same other another own only also just even still again there here now""".split())


def page_map(text: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)):
        raise AssertionError(f"expected exactly printed Pages 1–100; got {len(pages)}")
    return pages


def sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", " ".join(text.split())) if part.strip()]


def tokens(text: str) -> set[str]:
    return {word.lower() for word in re.findall(r"[A-Za-z’'-]+", text)
            if len(word) > 2 and word.lower() not in STOP}


def parse_rows(block: str) -> dict[int, tuple[float, tuple[str, ...], str]]:
    lines = block.splitlines()
    rows = {}
    for i, line in enumerate(lines):
        m = re.match(r"  Page (\d+): score=([0-9.]+); overlap=(.*)$", line)
        if not m:
            continue
        if i + 1 >= len(lines) or not lines[i + 1].startswith("    START: ") and not lines[i + 1].startswith("    END: "):
            raise AssertionError(f"missing paired window after row: {line}")
        page = int(m.group(1))
        window = lines[i + 1].split(": ", 1)[1]
        overlap = tuple() if m.group(3) == "—" else tuple(m.group(3).split(","))
        rows[page] = (float(m.group(2)), overlap, window)
    return rows


def expected_rows(query: set[str], candidate_tokens: dict[int, set[str]], df: Counter, excluded: int) -> dict[int, tuple[float, tuple[str, ...]]]:
    result = {}
    for page, terms in candidate_tokens.items():
        if page == excluded:
            continue
        overlap = tuple(sorted(query & terms))
        score = sum(math.log(101 / (df[t] + 1)) for t in overlap)
        result[page] = (round(score, 3), overlap)
    return result


def assert_rows(actual: dict[int, tuple[float, tuple[str, ...], str]], expected: dict[int, tuple[float, tuple[str, ...]]], label: str) -> None:
    if set(actual) != set(expected) or len(actual) != 99:
        raise AssertionError(f"{label}: not 99 unique rival pages")
    for page, (score, overlap, _window) in actual.items():
        wanted_score, wanted_overlap = expected[page]
        if score != wanted_score or overlap != wanted_overlap:
            raise AssertionError(f"{label}, Page {page}: got {(score, overlap)}, expected {(wanted_score, wanted_overlap)}")


def main() -> int:
    pages = page_map(SOURCE.read_text(encoding="utf-8"))
    attempt = ATTEMPT.read_text(encoding="utf-8")
    dossier = DOSSIER.read_text(encoding="utf-8")
    quote_count = 0
    for page, snippets in QUOTES.items():
        for snippet in snippets:
            if snippet not in pages[page]:
                raise AssertionError(f"source mismatch: Page {page}: {snippet!r}")
            if snippet not in attempt:
                raise AssertionError(f"attempt display mismatch: Page {page}: {snippet!r}")
            quote_count += 1

    first = {n: sentences(pages[n])[:3] for n in pages}
    last = {n: sentences(pages[n])[-3:] for n in pages}
    for n in pages:
        for side, expected in (("START", " ".join(first[n])), ("END", " ".join(last[n]))):
            separator = "   " if side == "END" else " "
            line = f"PAGE {n:02d} {side}:{separator}{expected}"
            if line not in dossier:
                raise AssertionError(f"Page {n} {side}: dossier window mismatch")

    start_tokens = {n: tokens(" ".join(first[n])) for n in pages}
    end_tokens = {n: tokens(" ".join(last[n])) for n in pages}
    start_df = Counter(t for terms in start_tokens.values() for t in terms)
    end_df = Counter(t for terms in end_tokens.values() for t in terms)

    forward_headers = list(re.finditer(r"(?m)^FORWARD SCREEN — SEED PAGE (\d+) END:.*$", dossier))
    if [int(m.group(1)) for m in forward_headers] != list(range(11, 16)):
        raise AssertionError("forward seed headings do not exactly cover Pages 11–15")
    top_by_seed = {}
    for i, header in enumerate(forward_headers):
        end = forward_headers[i + 1].start() if i + 1 < len(forward_headers) else dossier.index("REVERSE SCREENS")
        block = dossier[header.end():end]
        seed = int(header.group(1))
        actual = parse_rows(block)
        expected = expected_rows(end_tokens[seed], start_tokens, start_df, seed)
        assert_rows(actual, expected, f"forward seed Page {seed}")
        for page, (_score, _overlap, window) in actual.items():
            if window != " ".join(first[page]):
                raise AssertionError(f"forward Page {page}: start-window mismatch")
        top_by_seed[seed] = [p for p, (score, _overlap) in sorted(expected.items(), key=lambda x: (-x[1][0], x[0])) if score > 0][:5]

    explicit = {12: [13], 13: [14]}
    reverse_headers = list(re.finditer(r"(?m)^REVERSE FOR SEED (\d+) / CANDIDATE PAGE (\d+).*START: (.*)$", dossier))
    expected_screens = []
    for seed in range(11, 16):
        candidates = list(dict.fromkeys(top_by_seed[seed] + explicit.get(seed, [])))
        expected_screens.extend((seed, candidate) for candidate in candidates)
    actual_screens = [(int(m.group(1)), int(m.group(2))) for m in reverse_headers]
    if actual_screens != expected_screens or len(actual_screens) != 27:
        raise AssertionError(f"reverse candidate list mismatch: {actual_screens}")
    for i, header in enumerate(reverse_headers):
        end = reverse_headers[i + 1].start() if i + 1 < len(reverse_headers) else len(dossier)
        seed, candidate = map(int, header.group(1, 2))
        block = dossier[header.end():end]
        actual = parse_rows(block)
        expected = expected_rows(start_tokens[candidate], end_tokens, end_df, candidate)
        assert_rows(actual, expected, f"reverse seed {seed} candidate Page {candidate}")
        for page, (_score, _overlap, window) in actual.items():
            if window != " ".join(last[page]):
                raise AssertionError(f"reverse Page {page}: end-window mismatch")

    print(f"PASS: {quote_count} independently transcribed quote/page checks; 100 exact source windows; "
          "all 5×99 forward rows and 27×99 reverse rows recompute exactly from source.")
    print("Interpretation remains human: no mechanical claim about adjacency or semantic exhaustiveness.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
