#!/usr/bin/env python3
"""Print a reproducible boundary dossier for CJ-018 from the primary text.

This is a candidate-discovery aid only: word overlap is not an ordering score.
It reports each printed page's first/last sentences and ranks all page starts
against the final three sentences of seed Pages 1-5 using IDF-weighted lexical
overlap. It does not infer page adjacency, identity, or chronology.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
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
    expected = set(range(1, 101))
    if set(pages) != expected:
        raise SystemExit(f"expected printed Pages 1-100; found {len(pages)} pages")
    return pages


def sentences(text: str) -> list[str]:
    # Preserve original punctuation and words; simple boundary segmentation is
    # only for the audit display, not a claim about syntax.
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]


def tokens(text: str) -> list[str]:
    return [w.lower() for w in re.findall(r"[A-Za-z’'-]+", text)
            if len(w) > 2 and w.lower() not in STOP]


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    all_heads = {n: sentences(pages[n])[:3] for n in pages}
    all_tails = {n: sentences(pages[n])[-3:] for n in pages}
    seed_tails = {n: tokens(" ".join(all_tails[n])) for n in range(1, 6)}
    head_tokens = {n: tokens(" ".join(all_heads[n])) for n in pages}
    df = Counter(term for words in head_tokens.values() for term in set(words))
    print("CJ-018 boundary dossier — primary text only")
    print("All 100 printed-page starts and ends; lexical rank is a search aid, not evidence of adjacency.\n")
    for n in pages:
        print(f"PAGE {n:02d} START: {all_heads[n][0]}")
        print(f"         END:   {all_tails[n][-1]}")
    print("\nTOP LEXICAL SCREEN CANDIDATES (last three sentences of seed vs first three of every other page)")
    for seed in range(1, 6):
        ranked = []
        tail_set = set(seed_tails[seed])
        for target in pages:
            if target == seed:
                continue
            overlap = tail_set & set(head_tokens[target])
            if not overlap:
                continue
            score = sum(math.log((101) / (df[word] + 1)) for word in overlap)
            ranked.append((score, target, sorted(overlap)))
        ranked.sort(key=lambda row: (-row[0], row[1]))
        print(f"\nSEED PAGE {seed} END: {' '.join(all_tails[seed])}")
        if not ranked:
            print("  No lexical overlap candidates.")
        for score, target, terms in ranked[:15]:
            print(f"  Page {target:02d} score={score:.3f} overlap={','.join(terms)}")
            print(f"    START: {' '.join(all_heads[target])}")
    # Reverse rival screens for the five manually retained candidate screens
    # in the attempt. These are not accepted/retained links; the screen makes
    # competing ends visible before deciding whether any edge merits retention.
    candidates = {1: 87, 2: 35, 3: 71, 4: 99, 5: 21}
    tail_tokens = {n: tokens(" ".join(all_tails[n])) for n in pages}
    tail_df = Counter(term for words in tail_tokens.values() for term in set(words))
    print("\nREVERSE LEXICAL SCREENS (candidate openings vs all 100 page endings; candidate edges remain unretained)")
    for seed, target in candidates.items():
        ranked = []
        target_terms = set(head_tokens[target])
        for predecessor in pages:
            if predecessor == target:
                continue
            overlap = target_terms & set(tail_tokens[predecessor])
            if not overlap:
                continue
            score = sum(math.log((101) / (tail_df[word] + 1)) for word in overlap)
            ranked.append((score, predecessor, sorted(overlap)))
        ranked.sort(key=lambda row: (-row[0], row[1]))
        print(f"\nSEED {seed} SCREEN -> PAGE {target} START: {' '.join(all_heads[target])}")
        for score, predecessor, terms in ranked[:10]:
            print(f"  Page {predecessor:02d} score={score:.3f} overlap={','.join(terms)}")
            print(f"    END: {' '.join(all_tails[predecessor])}")
    print("\nCoverage: 5 seed tails compared against 99 other page starts each; all 100 starts and ends displayed.")
    print("Reverse candidate screens: five manually chosen weak candidates compared with all 99 other page endings each.")
    print("Interpretation: lexical overlap is only candidate discovery; every overlap requires manual scope, direction, immediacy, and rival review.")


if __name__ == "__main__":
    main()
