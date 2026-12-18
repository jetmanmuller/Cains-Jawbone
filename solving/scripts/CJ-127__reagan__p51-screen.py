#!/usr/bin/env python3
"""CJ-127 (reagan) bounded antecedent screen for printed Page 51.

Question: does any other printed page supply Page 51's opening
presuppositions so that Page 51 follows it immediately?

Declared exact opening families are distinct phrases from Page 51's first
movement (passing through; the All England eleven; the yets; another man's
work; the favourite author's remembered description). Because exact phrases
can make a pool empty by construction, six disclosed component families
(ELEVEN, FAVOURITE, AUTHOR, MOTHER, DANC, CALLED HIM) are also censused. The
candidate pool is the union of all declared exact and component families,
excluding Page 51. Page 50 is the printed-neighbour control.

The script asserts every census, the exact-only and combined pools, literal
opening/hit/tail spans, and candidate tail boundaries. It makes no
predecessor-absence or exhaustiveness claim beyond the declared families,
and identifies neither the author, the team, nor "him".

Read-only. `--check` prints censuses and assertions; exits 1 on failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "Cains_Jawbone_full_text.md"

FAIL = []
NCHECK = 0


def check(ok, detail):
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)


# Independent line-based page parser.
pages = {}
current = None
for line in TEXT.read_text(encoding="utf-8").splitlines():
    m = re.fullmatch(r"## Page (\d+)", line)
    if m:
        current = int(m.group(1))
        assert current not in pages, f"duplicate Page {current}"
        pages[current] = []
    elif current is not None:
        pages[current].append(line)
assert list(pages) == list(range(1, 101)), "printed page sequence is not 1..100"
text = {p: "\n".join(lines).strip() for p, lines in pages.items()}

EXACT = {
    "ALL ENGLAND": r"all england",
    "GUINEA": r"guinea\w*",
    "TWENTY-NINE": r"twenty-nine",
    "YETS": r"yets",
    "PASSING THROUGH": r"passing through",
    "ANOTHER MAN'S WORK": r"another man[’']s work",
    "FAVOURITE AUTHOR": r"favourite author",
    "LOVELY AND SOOTHING": r"lovely and soothing",
    "COOL-ENFOLDING": r"cool-enfolding",
    "DARK MOTHER": r"dark mother",
    "WELL-VEIL'D": r"well-veil[’']d",
    "GLAD SERENADES": r"glad serenades",
    "DANCES FOR THEE": r"dances for thee",
    "TEN YEARS": r"ten years",
}
COMPONENT = {
    "ELEVEN": r"\beleven\w*",
    "FAVOURITE": r"favourite",
    "AUTHOR": r"author",
    "MOTHER": r"mother",
    "DANC": r"danc\w*",
    "CALLED HIM": r"called him",
}

census = {}
for group, families in (("EXACT", EXACT), ("COMPONENT", COMPONENT)):
    for name, pattern in families.items():
        census[name] = [p for p in range(1, 101) if re.search(pattern, text[p], re.I)]
        print(f"{group} {name}: {census[name]}")

expected_unique = [
    "ALL ENGLAND", "GUINEA", "TWENTY-NINE", "YETS", "PASSING THROUGH",
    "ANOTHER MAN'S WORK", "FAVOURITE AUTHOR", "LOVELY AND SOOTHING",
    "COOL-ENFOLDING", "DARK MOTHER", "WELL-VEIL'D", "GLAD SERENADES",
    "DANCES FOR THEE", "TEN YEARS",
]
for name in expected_unique:
    check(census[name] == [51], f"exact family {name} occurs only on Page 51")
check(census["ELEVEN"] == [36, 51], "ELEVEN occurs on Pages 36 and 51 (36 is time, not team)")
check(census["FAVOURITE"] == [41, 51], "FAVOURITE occurs on Pages 41 and 51")
check(census["AUTHOR"] == [51, 67, 93], "AUTHOR occurs on Pages 51, 67 and 93")
check(census["MOTHER"] == [3, 10, 51, 65, 71, 84],
      "MOTHER occurs on Pages 3, 10, 51, 65, 71 and 84")
check(census["DANC"] == [51, 88], "DANC occurs on Pages 51 and 88")
check(census["CALLED HIM"] == [18, 36, 39, 51, 61, 64, 66, 67, 74],
      "CALLED HIM occurs on Pages 18, 36, 39, 51, 61, 64, 66, 67 and 74")

exact_pool = sorted(set().union(*(set(census[n]) for n in EXACT)) - {51})
combined_pool = sorted(set().union(*(set(v) for v in census.values())) - {51})
check(exact_pool == [], f"exact-family pool is empty: {exact_pool}")
check(combined_pool == [3, 10, 18, 36, 39, 41, 61, 64, 65, 66, 67, 71, 74, 84, 88, 93],
      f"combined candidate pool = {combined_pool}")

# Page 51 opening displays (literal).
opening_spans = [
    "As I was not staying, but only passing through, I raised my hat to the eleven that played All England for a thousand guineas, and beat them twenty-nine times in ten years.",
    "I paid respect also to a couple of exceptionally large yets.",
    "After all, I was doing another man’s work for him.",
    "As I progressed, I began to remember what my favourite author had called him.",
    "He had called him lovely and soothing, and delicate.",
    "He had called him cool-enfolding and a dark mother.",
    "From me to thee, he had said, glad serenades, dances for thee I propose saluting thee.",
    "Also vast and well-veil’d.",
]
for span in opening_spans:
    check(span in text[51], f"Page 51 opening display literal: {span[:64]}")

# Literal hit-context displays for the widened component families.
hit_spans = [
    (41, "Then I remembered Henry’s favourite quotation"),
    (67, "the author of the Land of Mist played cricket for it"),
    (93, "the author of Wails of a Tayside Inn"),
    (36, "At eleven in the forenoon"),
    (36, "Strange that old Calabar, as I called him"),
    (3, "O my mother was loath to have her go away"),
    (10, "Ear-drops, as my mother had called them"),
    (65, "All women become like their mothers"),
    (71, "the Spartan mother with emotion"),
    (84, "the converted oast-house where his mother lives"),
    (88, "mice were dancing on my little slab"),
    (18, "would I have called him to me had it not been for money?"),
    (39, "He called him a Free Knowledgist"),
    (39, "two all for that year"),
    (41, "M’Cullough"),
    (61, "the Great Lexicographer, as we, not unnaturally, called him in the family"),
    (64, "the other called him a demure hypocrite or a blockhead"),
    (66, "the find old Head, as we called him"),
    (67, "the Head, as we called him"),
    (74, "the Head, as we called him"),
]
for p, span in hit_spans:
    check(span in text[p], f"Page {p} hit context literal: {span[:60]}")

# Candidate tails: final 650 characters read in full; boundary assertions
# preserve the exact ending used in the assessment table.
tail_endings = {
    3: "No friend of mine takes his ease in my chair. I have no chair.",
    10: "was it for that that I had begun to tire of her already?",
    18: "I am so afraid he will look just like every one else.",
    36: "He had buried the corpse ; only the eyes showed.",
    39: "They made a bet.",
    41: "Social Hall",
    61: "one could really almost weep at his morbid mistrust of sheep.",
    64: "To give all---as I had given all to him---was very bone of my bone.",
    65: "learned in a macabre way, even distinguished.",
    66: "hung round with",
    67: "In the end I carried on as usual.",
    71: "express my duty in his eye.”",
    74: "came the wise old reply.",
    84: "Yes, what would I feel like? She is delightful.",
    88: "mice were dancing on my little slab.",
    93: "helped me, surely, not at all.",
    50: "He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens.",
}
for p, ending in tail_endings.items():
    check(text[p].endswith(ending), f"Page {p} tail boundary literal: {ending[:58]}")
check("author" not in text[50].casefold() and "favourite" not in text[50].casefold()
      and "called him" not in text[50].casefold(),
      "Page 50 control has no AUTHOR/FAVOURITE/CALLED HIM declared hit")
check("He could undoubtedly have written" in text[50],
      "Page 50 control supplies only a writing/author thematic echo")

print(f"\n--check: {NCHECK} assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)