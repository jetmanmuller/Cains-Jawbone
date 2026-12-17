#!/usr/bin/env python3
"""Reproduce CJ-062's bounded 91–95 lexical boundary screen and quote checks.

Run from repository root: python3 solving/scripts/CJ-062__archer__boundary-audit.py
This is a candidate-retrieval aid, not a semantic-completeness or ordering test.
"""
import re
from pathlib import Path

SOURCE = Path("Cains_Jawbone_full_text.md")
TEXT = SOURCE.read_text(encoding="utf-8")
parts = re.split(r"^## Page (\d+)\s*$", TEXT, flags=re.M)
pages = {int(n): body.strip() for n, body in zip(parts[1::2], parts[2::2])}
assert list(pages) == list(range(1, 101)), "Expected printed Pages 1–100 exactly"

# Every quote displayed in the attempt/finding must be a literal substring of
# the cited printed page. Ellipses are avoided: each excerpt is independently
# exact and page-bounded.
QUOTES = {
    91: ["It looked, though, as if Henry had been playing about with this exhibit.",
         "I would have to take steps."],
    11: ["If Henry had been there he could have told me what to do."],
    37: ["I realised that I would have to do something."],
    100: ["If I could get up, as, believe me, I cannot, I would have a thing to say to her."],
    92: ["Yet now my heart leaps, O beloved!", "On they gracious gold hair, and those lilies still", "living and blue"],
    93: ["And pipes for closets all over, and cutting the frames", "But M’Cullough he died in the sixties, and---well,", "I’m dying to-night.", "That his thought process, when I tapped its wire, had been calling her a Cambridge week, helped me, surely, not at all."],
    84: ["Sitting here, stung by those wild gold waspish eyes, I wonder terribly."],
    10: ["He laughed when he remembered that"],
    48: ["I had always thought that Tate essentially meant sugar."],
    94: ["And Henry was waiting for me."],
    58: ["Henry was in desperate case", "The former was stooping over the cooling remains of his fourth"],
    95: ["In clear terse phrase, utterly neglecting my contact with his infancy, I told him all, hour by hour, day by day", "from the inception to the culmination of the horrid act."],
    29: ["I first arranged with Flora that there should be seven of the long stout shapes"],
    22: ["He always talked to me about murder, when we were alone together."],
}
for page, excerpts in QUOTES.items():
    for excerpt in excerpts:
        assert excerpt in pages[page], f"Quote missing from Page {page}: {excerpt!r}"


def words(text):
    return set(re.findall(r"\b[a-z]{4,}\b", text.lower()))


def rank(seed, reverse=False):
    rows = []
    for other in pages:
        if other == seed:
            continue
        left, right = (other, seed) if reverse else (seed, other)
        shared = words(pages[left][-220:]) & words(pages[right][:220])
        rows.append((-len(shared), other, sorted(shared)))
    return sorted(rows)

print("CJ-062 lexical boundary audit")
print("Windows: final/initial 220 characters; distinct ASCII words >=4 letters; ties by page number.")
print("Forward: all 99 other page starts ranked for each seed; top 12 shown (all tied-at-cutoff included).")
for seed in range(91, 96):
    rows = rank(seed)
    cutoff = rows[min(11, len(rows) - 1)][0]
    shown = [row for row in rows if row[0] <= cutoff]
    print(f"\nSEED {seed}; END {pages[seed][-220:]!r}")
    for score, target, shared in shown:
        print(f"  -> P{target}: {-score} {','.join(shared)} | START {pages[target][:220]!r}")

# Reverse rivals include every printed-page ending for every tested target.
targets = [11, 37, 100, 84, 93, 10, 48, 58, 29, 22]
print("\nReverse controls: all 99 other page endings ranked for each listed target; top 6 shown (ties included).")
for target in targets:
    rows = rank(target, reverse=True)
    cutoff = rows[min(5, len(rows) - 1)][0]
    shown = [row for row in rows if row[0] <= cutoff]
    print(f"\nTARGET P{target}; START {pages[target][:220]!r}")
    for score, predecessor, shared in shown:
        print(f"  P{predecessor} ->: {-score} {','.join(shared)} | END {pages[predecessor][-220:]!r}")

print(f"\nPASS: {len(pages)} pages; {sum(map(len, QUOTES.values()))} literal quote/page assertions; 5 x 99 forward ranks; {len(targets)} x 99 reverse ranks.")
