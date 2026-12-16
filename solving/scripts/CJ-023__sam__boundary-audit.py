#!/usr/bin/env python3
"""Reproduce CJ-023's source-only, bounded page-boundary search.

For seed Pages 11-15, compare each last-five-sentence window with the first
five sentences of every other printed page. Then, for each manually reviewed
candidate opening, compare that opening with the last-five-sentence windows
of all other pages. IDF lexical overlap is candidate discovery only; it is not
an adjacency score and cannot rule out semantic candidates with no overlap.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
OUT = ROOT / "solving/findings/CJ-023__sam__boundary-audit.txt"
SEEDS = range(11, 16)
# Candidates retained for manual discussion; inclusion here is not an edge.
CANDIDATES = {
    11: [3, 4, 32, 76],
    12: [74, 25, 53, 13],
    13: [90, 72, 95, 14],
    14: [20, 10, 68, 15],
    15: [20, 33, 22, 27, 99],
}
# Exact literal excerpts from the cited printed pages, including all passages
# quoted in the attempt. Every item is checked against its page section.
CHECKS = {
    3: ["At my meeting with Clement yesterday, he had been quite specific"],
    9: ["The sound of the bell, as of a boding gnat, just came to me."],
    10: ["Then came Hyacinth’s day."],
    4: ["Henry taking the part of Lesurques and mixed him up with Le Cirque d’Hiver."],
    32: ["Henry had also gone to-day ; poor Henry, who had stayed uncomfortably after his meeting with Clément yesterday."],
    11: [
        "After all the Grundy Sapphic of yesterday had described a more universal taking off in Ireland.",
        "I did not quite agree with de Quincey that murders in Ireland did not count.",
        "But perhaps it was an optimistic memory which told me that such things used not to happen when the queer old Dean was alive.",
    ],
    12: [
        "But then I suddenly remembered the words of the poet :",
        "The golden one is gone from the banquets,",
        "She, beloved of Atimetus,",
    ],
    13: [
        "Rintrah, where has thou hid thy bride?",
        "Then against a possible invasion of my privacy, I touched my white cheeks until they blushed.",
        "Henry was now stooping over the other body, whistling between its teeth.",
        "I remembered, of course, that there was a conduit dating from 1597 standing here in the market place.",
        "But one never knew.",
    ],
    14: [
        "My ears were becoming attuned, and for the first time I heard clearly what the woman was saying :",
        "Some fragments of dejected flesh still lay among the rests of the spilled wine.",
        "At my sign, Henry stooped and made all clean again.",
        "How we had laughed that day in the hay field when John sat on the buttered rolls,",
    ],
    15: [
        "On that very day, I recalled, another terrible thing happened.",
        "John Hewit and Sarah Drew, just engaged to be married, were working together in a field of barley when they were both struck by lightning.",
        "And my namesake wrote a letter, in which he said that Sarah’s left eye was injured, and there appeared a black spot on her breast.",
        "there appeared a black spot on her breast.",
        "Her lover was all over black ; but not the least sign of life was found in either.",
    ],
    25: [
        "After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue.",
        "in the words of the old song, gone the same way home.",
    ],
    27: ["Death himself, tapping unnoticed at the very walls of the mansions of life"],
    33: [
        "He was picking round among all she had left behind and found a box with his name on it.",
        "He started reading a letter from a woman, dead the same day.",
    ],
    68: ["Out cascaded the darling young."],
    74: [
        "photographs of young and laughing athletes, lads who had profited and gone on",
        "a golden impartiality.",
    ],
    76: ["“Tools must be tooled in the de Quincey sense,” he had said"],
    90: ["While my mind had been thus far away, a grotesque looking old gentleman had fluttered like a bat to the seat between us"],
    99: [
        "And she wore a mauve love-knot on her breast, and the ends were unequal.",
        "she wasn’t the one I’d killed.",
    ],
}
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
        raise SystemExit(f"expected printed Pages 1-100; found {len(pages)}")
    return pages


def sentences(text: str) -> list[str]:
    # Do not split an initialism such as B.B.C. as though each internal dot
    # ended a sentence. This is still a mechanical windowing heuristic.
    marker = "<CJ023DOT>"
    protected = re.sub(r"\b(?:[A-Z]\.){2,}",
                       lambda m: m.group(0).replace(".", marker), text)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    return [s.replace(marker, ".").strip() for s in parts if s.strip()]


def tokens(text: str) -> list[str]:
    return [w.lower() for w in re.findall(r"[A-Za-z’'-]+", text)
            if len(w) > 2 and w.lower() not in STOP]


def idf_score(left: list[str], right: list[str], df: Counter[str]) -> tuple[float, list[str]]:
    overlap = sorted(set(left) & set(right))
    return sum(math.log(101 / (df[w] + 1)) for w in overlap), overlap


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = [(n, q) for n, qs in CHECKS.items() for q in qs if q not in pages[n]]
    if failures:
        raise SystemExit(f"exact quote/page mismatch: {failures!r}")

    starts = {n: sentences(pages[n])[:5] for n in pages}
    ends = {n: sentences(pages[n])[-5:] for n in pages}
    head_tokens = {n: tokens(" ".join(starts[n])) for n in pages}
    tail_tokens = {n: tokens(" ".join(ends[n])) for n in pages}
    head_df = Counter(w for words in head_tokens.values() for w in set(words))
    tail_df = Counter(w for words in tail_tokens.values() for w in set(words))

    lines = [
        "CJ-023 boundary dossier — source: Cains_Jawbone_full_text.md only",
        "Printed-page windows use the first/last five sentences. IDF overlap is candidate discovery, not an adjacency score.",
        f"Exact quote/page assertions: {sum(map(len, CHECKS.values()))} passed; failures: 0.",
        "",
        "ALL PRINTED-PAGE BOUNDARIES (first/last five sentences)",
    ]
    for n in pages:
        lines.append(f"\nPAGE {n:02d} START: {' '.join(starts[n])}")
        lines.append(f"         END:   {' '.join(ends[n])}")

    total_forward = total_reverse = 0
    for seed in SEEDS:
        ranked = []
        for target in pages:
            if target == seed:
                continue
            score, overlap = idf_score(tail_tokens[seed], head_tokens[target], head_df)
            ranked.append((score, target, overlap))
        total_forward += len(ranked)
        ranked.sort(key=lambda row: (-row[0], row[1]))
        lines.append(f"\nFORWARD SCREEN — seed Page {seed} end vs all other page starts ({len(ranked)} pairs; zero-overlap included)")
        for score, target, overlap in ranked:
            lines.append(f"  Page {target:02d} score={score:.3f} overlap={','.join(overlap) or '-'} START: {' '.join(starts[target])}")

    for seed, targets in CANDIDATES.items():
        for target in targets:
            ranked = []
            for predecessor in pages:
                if predecessor == target:
                    continue
                score, overlap = idf_score(head_tokens[target], tail_tokens[predecessor], tail_df)
                ranked.append((score, predecessor, overlap))
            total_reverse += len(ranked)
            ranked.sort(key=lambda row: (-row[0], row[1]))
            lines.append(f"\nREVERSE SCREEN — candidate opening Page {target} (seed {seed}) vs all other page endings ({len(ranked)} pairs; zero-overlap included)")
            for score, predecessor, overlap in ranked:
                lines.append(f"  Page {predecessor:02d} score={score:.3f} overlap={','.join(overlap) or '-'} END: {' '.join(ends[predecessor])}")

    lines += [
        "",
        f"Coverage: {total_forward} forward comparisons (5 seeds × 99 other starts); {total_reverse} reverse comparisons ({sum(map(len, CANDIDATES.values()))} reviewed candidate openings × 99 other endings).",
        "All 100 printed starts and ends are included above. Ranking is lexical only: zero overlap, low rank, or omitted semantic cues cannot exclude continuity.",
        "Candidate lists are review prompts, not retained links or an exhaustive semantic shortlist.",
    ]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
    print(f"100 page boundaries; {total_forward} forward comparisons; {total_reverse} reverse comparisons; {sum(map(len, CHECKS.values()))} quote/page assertions passed")


if __name__ == "__main__":
    main()
