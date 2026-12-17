#!/usr/bin/env python3
"""CJ-080 repair audit: independent re-derivation for the CJ-060/CJ-076 dispute.

Re-derived from Cains_Jawbone_full_text.md only (fish and lion scripts are not
imported): (1) all 16 quotes displayed by CJ-060 are checked literally on
their stated printed pages; (2) boundary facts for Pages 83/84; (3) whole-book
census of the distinctive terms both agents used; (4) unique opening/endmark
censuses. Also checks every displayed quote in the CJ-080 addendum/finding.
Run from the repository root:
    python3 solving/scripts/CJ-080__ram__audit-cj060-repair.py
    python3 solving/scripts/CJ-080__ram__audit-cj060-repair.py --check
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ADDENDUM = ROOT / "solving/attempts/CJ-080__ram__20261217.md"
FINDING = ROOT / "solving/findings/CJ-080__ram__repair-cj060.md"

# CJ-060 displayed quotes (attempt Checked-excerpts table): (page, quote)
CJ060_QUOTES = [
    (81, "But, thank goodness, I was no detective."),
    (82, "I forgot why I was sitting and staring at the table."),
    (82, "I had looked upon carnal, bloody and unnatural acts."),
    (83, "Here the old man dropped some metallic object"),
    (83, "his companion retrieved it with daughterly swiftness."),
    (83, "She enquired faintly what he meant by that stuff about good news from Ghent."),
    (84, "I wish she would tell me more."),
    (84, "I wish she would give me some hint as to why the deceased wished us to know each other."),
    (84, "She is delightful."),
    (85, "I was true to time."),
    (85, "I looked across the table and saw that she was asleep."),
    (85, "A dog barked and mourned from the next room"),
    (14, "My ears were becoming attuned, and for the first time I heard clearly what the woman was saying"),
    (17, "She is very beautiful."),
    (23, "I must say I envy Alexander having his first, and perhaps his second, in there."),
    (92, "I felt perhaps sillily ready for some sort of cardiac revelation, or revaluation at least."),
]

# Addressee-chain contexts re-derived this run: (page, quote)
CHAIN_QUOTES = [
    (83, "made a sign which brought Henry cat-like to me over the floor"),
    (83, "Here the old man dropped some metallic object and his companion retrieved it with daughterly swiftness."),
    (84, "Barbara passes from right to left, dear child."),
    (84, "if the other leaned across and said what the blind sailor said"),
]

CENSUS_ONLY = {
    "ghent": [83], "newsboy": [83], "flower-seller": [83], "metallic object": [83],
    "barbara": [84], "kismet": [84], "blind sailor": [84], "gold waspish": [84],
    "dagenham": [84], "oast-house": [84], "deceased": [84], "know each other": [84],
}
EXPECT_END_Q = [2, 4, 10, 17, 30, 31, 37, 70]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def cited_quotes(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    rows = [(int(p), q) for p, q in re.findall(
        r"\bP(\d+)(?:\s+(?:opens|closes|says|ends|describes|mentions))?:?\s*`([^`]+)`", text)]
    rows += [(int(p), q) for p, q in re.findall(
        r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", text, re.MULTILINE)]
    return rows


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    for page, q in CJ060_QUOTES + CHAIN_QUOTES:
        if q not in pages.get(page, ""):
            failures.append(f"CJ-060/chain quote mismatch P{page}: {q!r}")
    print(f"CJ-060 displayed quotes + chain contexts checked: {len(CJ060_QUOTES)+len(CHAIN_QUOTES)}; failures: {sum(f.startswith('CJ-060') for f in failures)}")

    checks = [
        ("P83 ends with complete enquiry sentence",
         pages[83].rstrip().endswith("She enquired faintly what he meant by that stuff about good news from Ghent.")),
        ("P84 starts with wish sentence",
         pages[84].startswith("I wish she would tell me more.")),
        ("P83 is not a '?' page", not pages[83].rstrip().endswith("?")),
    ]
    for label, ok in checks:
        print(f"boundary {label}: {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(label)

    for term, expect in CENSUS_ONLY.items():
        got = [n for n in range(1, 101) if term in pages[n].lower()]
        print(f"census {term!r}: pages={got} expect={expect} {'OK' if got == expect else 'FAIL'}")
        if got != expect:
            failures.append(f"census {term!r}: {got} != {expect}")

    end_q = [n for n in range(1, 101) if pages[n].rstrip().endswith("?")]
    print(f"pages ending '?': {end_q} expect={EXPECT_END_Q} {'OK' if end_q == EXPECT_END_Q else 'FAIL'}")
    if end_q != EXPECT_END_Q:
        failures.append("end-? census mismatch")
    iwish = [n for n in range(1, 101) if pages[n].startswith("I wish")]
    print(f"pages opening 'I wish': {iwish} expect=[84] {'OK' if iwish == [84] else 'FAIL'}")
    if iwish != [84]:
        failures.append("I-wish census mismatch")

    if "--check" in sys.argv:
        checked = 0
        for path in (ADDENDUM, FINDING):
            for page, quote in cited_quotes(path):
                if page not in pages or quote not in pages[page]:
                    failures.append(f"displayed quote/page mismatch in {path.name}: P{page} {quote!r}")
                checked += 1
        print(f"CJ-080 displayed quote/page checks: {checked} asserted")
        if checked == 0:
            failures.append("no CJ-080 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-080 repair audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
