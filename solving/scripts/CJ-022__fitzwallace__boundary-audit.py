#!/usr/bin/env python3
"""Reproducible lexical boundary screen for CJ-022 seed Pages 11–15.

The output is a candidate-discovery dossier, not a page-ordering algorithm.
For each seed, it compares the final three heuristically segmented sentences
with the first three sentences of every other printed page, including zero
lexical overlaps. It then reverse-screens the top lexical candidate from each
seed against every page ending. All 100 start/end windows are emitted.
Lexical ranking cannot certify semantic coverage or an adjacency.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
SEEDS = range(11, 16)
STOP = set("""a an the and or but if as of to in on at by for from with into about over
under before after then than that this these those it its is was were be been
being have has had do did can could would should will may might must not no nor
so very i me my we us our he him his she her hers they them their you your who
whom what which when where why how all any each every some more most much such
same other another own only also just even still again there here now""".split())


def parse_pages(text: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): " ".join(parts[i + 1].split())
             for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"Expected Pages 1–100, found {len(pages)}")
    return pages


def sentences(text: str) -> list[str]:
    return [piece.strip() for piece in re.split(r"(?<=[.!?])\s+", text) if piece.strip()]


def tokens(text: str) -> list[str]:
    return [word.lower() for word in re.findall(r"[A-Za-z’'-]+", text)
            if len(word) > 2 and word.lower() not in STOP]


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    chunks = {page: sentences(text) for page, text in pages.items()}
    starts = {page: chunks[page][:3] for page in pages}
    ends = {page: chunks[page][-3:] for page in pages}
    start_tokens = {page: set(tokens(" ".join(window))) for page, window in starts.items()}
    end_tokens = {page: set(tokens(" ".join(window))) for page, window in ends.items()}
    start_df = Counter(term for terms in start_tokens.values() for term in terms)
    end_df = Counter(term for terms in end_tokens.values() for term in terms)
    output: list[str] = [
        "CJ-022 — printed-page boundary candidate dossier (primary text only)",
        "Seeds: printed Pages 11–15; candidate starts/endings cover Pages 1–100.",
        "Sentence boundaries are heuristic punctuation splits. Lexical overlap is only a discovery screen; it does not establish continuity, direction, or adjacency.",
        "Every target page is listed for each seed, including zero-overlap candidates.",
        "",
        "ALL PAGE BOUNDARY WINDOWS (first/last up to three heuristic sentences)",
    ]
    for page in range(1, 101):
        output.append(f"PAGE {page:02d} START: {' '.join(starts[page])}")
        output.append(f"PAGE {page:02d} END:   {' '.join(ends[page])}")
    output.append("")
    top_by_seed: dict[int, list[int]] = {}
    for seed in SEEDS:
        output.append(f"FORWARD SCREEN — SEED PAGE {seed:02d} END: {' '.join(ends[seed])}")
        ranked = []
        for target in range(1, 101):
            overlap = end_tokens[seed] & start_tokens[target]
            if target == seed:
                continue
            score = sum(math.log(101 / (start_df[word] + 1)) for word in overlap)
            ranked.append((score, target, overlap))
        ranked.sort(key=lambda row: (-row[0], row[1]))
        top_by_seed[seed] = [target for score, target, overlap in ranked if score > 0][:5]
        for score, target, overlap in ranked:
            output.append(f"  Page {target:02d}: score={score:.3f}; overlap={','.join(sorted(overlap)) if overlap else '—'}")
            output.append(f"    START: {' '.join(starts[target])}")
    output.append("")
    output.append("REVERSE SCREENS — each seed's five highest-ranked nonzero forward candidates plus manually surfaced candidates, vs all other page endings")
    explicit_candidates = {12: [13], 13: [14]}
    for seed, ranked_candidates in top_by_seed.items():
        candidates = list(dict.fromkeys(ranked_candidates + explicit_candidates.get(seed, [])))
        for candidate in candidates:
            source = "manual boundary cue" if candidate in explicit_candidates.get(seed, []) else "lexical shortlist"
            output.append(f"REVERSE FOR SEED {seed:02d} / CANDIDATE PAGE {candidate:02d} ({source}) START: {' '.join(starts[candidate])}")
            ranked = []
            for predecessor in range(1, 101):
                if predecessor == candidate:
                    continue
                overlap = start_tokens[candidate] & end_tokens[predecessor]
                score = sum(math.log(101 / (end_df[word] + 1)) for word in overlap)
                ranked.append((score, predecessor, overlap))
            ranked.sort(key=lambda row: (-row[0], row[1]))
            for score, predecessor, overlap in ranked:
                output.append(f"  Page {predecessor:02d}: score={score:.3f}; overlap={','.join(sorted(overlap)) if overlap else '—'}")
                output.append(f"    END: {' '.join(ends[predecessor])}")
    output.extend([
        "",
        "Coverage: 5 seed endings compared with all 99 other page starts per seed; all 100 start/end windows printed.",
        "Reverse screen: up to five nonzero lexical candidates per seed plus manually surfaced Pages 13 and 14 compared with all 99 other page endings.",
        "Interpretation: scores only prioritize manual inspection. Zero-overlap rows are included; neither zero nor nonzero overlap certifies or excludes semantic continuity.",
    ])
    print("\n".join(output))


if __name__ == "__main__":
    main()
