#!/usr/bin/env python3
"""CJ-096 verification audit of CJ-065 Pages 96-100 pilot (independent).

Re-derived from Cains_Jawbone_full_text.md only (maiden's script not imported
for extraction): (1) every page-attributed backticked span displayed in
CJ-065's attempt/finding is extracted AS DISPLAYED and checked as a literal
substring of its attributed page (three attempt spans whose lead-ins escape
the pattern — "ends with", interior mentions — are supplemented explicitly;
unattributed spans are classified token-list / word-mention / metadata);
(2) boundary facts for seeds 96-100 and pressure-point openings 26/79/90/99;
(3) whole-book census of seam phrases. With --check, also verifies every
page-attributed displayed quote in the CJ-096 verification finding.
Run from the repository root:
    python3 solving/scripts/CJ-096__ram__audit-cj065.py [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-065__maiden__20261217.md"
FINDING65 = ROOT / "solving/findings/CJ-065__maiden__pilot-result.md"
MY_FINDING = ROOT / "solving/findings/CJ-096__ram__verify-cj065.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

# Attempt spans whose attribution lead-ins escape the regex (verified manually):
SUPPLEMENT = [
    (96, "The whole circumstances of this meeting are so mysterious."),
    (96, "It gars me grue, if I may be permitted the expression."),
    (32, "his meeting with Clément yesterday"),
    (96, "I had been reading him my Ode on the Intimations of Immorality in Early Childhood"),
    (33, "He started reading a letter from a woman"),
    (96, "the possible her"),
    (96, "Catharine is even at this moment turning a Somerset in front of the altar."),
    (14, "Are you going to leave everything to me?"),
    (90, "a grotesque looking old gentleman had fluttered like a bat to the seat between us"),
    (65, "I thought I knew the type : learned in a macabre way, even distinguished."),
    (90, "thus far away"),
    (98, "Gone, in a relative sense alas! not positively, finally gone"),
    (98, "like a bruise on the breast of the evening."),
    (87, "My guest has, I think, a Byzantine beauty"),
    (98, "I thought of May"),
    (63, "My dear guest accepts a Rainbow."),
    (23, "But rum alone’s the tipple, and the heart’s delight"),
    (86, "quiet feet"),
    (79, "as flush as May"),
    (100, "Good-bye, Henry. He drops awa."),
]

CENSUS = ["sly curls", "mauve love-knot", "thus far away", "had left henry by this time",
          "i thought i knew the type", "still i had three more left", "it gars me grue"]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def attributed(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
    rows += [(int(p), q) for p, q in re.findall(r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", text, re.MULTILINE)]
    return rows


def unattributed_quote_like(path: Path, rows: list[tuple[int, str]], supplement: list[tuple[int, str]]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    caps = {q for _, q in rows} | {q for _, q in supplement}
    out = []
    for s in re.findall(r"`([^`]+)`", text):
        if s in caps or ".md" in s:
            continue  # attributed already, or a filename
        if "/" in s and " " not in s.strip("/"):
            continue  # token-list shorthand
        if len(s.split()) < 4:
            continue  # word mention (incl. capitalized single words)
        if s.startswith(("arena/", "python3 ", "7, 8,")):
            continue  # metadata
        out.append(s)
    return out


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    for path, supp in ((ATTEMPT, SUPPLEMENT), (FINDING65, [])):
        rows = attributed(path) + supp
        seen = {}
        for page, quote in rows:
            seen.setdefault((page, quote), None)
        bad = [(p, q) for p, q in seen if q not in pages[p]]
        print(f"{path.name}: {len(rows)} attributed spans ({len(seen)} unique), mismatches: {len(bad)}")
        for p, q in bad:
            print(f"  MISMATCH P{p} {q[:80]!r}")
            failures.append(f"{path.name} P{p} {q!r}")
        rest = unattributed_quote_like(path, rows, supp)
        print(f"  unattributed quote-like remainder: {rest}")
        if rest:
            failures.append(f"{path.name} unattributed quote-like: {rest}")

    checks = [
        ("P96 ends 'It gars me grue...'", pages[96].rstrip().endswith("It gars me grue, if I may be permitted the expression.")),
        ("P97 ends 'But I wasn’t thinking of John Ayrton.'", pages[97].rstrip().endswith("But I wasn’t thinking of John Ayrton.")),
        ("P98 ends breast-of-evening image", pages[98].rstrip().endswith("like a bruise on the breast of the evening.")),
        ("P99 ends 'Still I had three more left.'", pages[99].rstrip().endswith("Still I had three more left.")),
        ("P100 ends 'Good-bye, Henry. He drops awa.'", "Good-bye, Henry. He drops awa." in pages[100]),
        ("P26 opens girl-left-Henry", pages[26].startswith("The girl had left Henry by this time")),
        ("P90 opens 'While my mind had been thus far away'", pages[90].startswith("While my mind had been thus far away")),
        ("P99 opens love-knot", pages[99].startswith("And she wore a mauve love-knot on her breast")),
        ("P79 ends sly curls", pages[79].rstrip().endswith("Also she wore her hair in a cluster of little sly curls, a thing which in our family emphatically was not done.")),
    ]
    print()
    for label, ok in checks:
        print(f"boundary {label}: {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(label)

    for term in CENSUS:
        got = [n for n in range(1, 101) if term in pages[n].lower()]
        print(f"census {term!r}: pages={got}")

    if "--check" in sys.argv:
        checked = 0
        for page, quote in attributed(MY_FINDING):
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-096 displayed quote mismatch: P{page} {quote!r}")
            checked += 1
        print(f"\nCJ-096 displayed quote/page checks: {checked} asserted")
        if checked == 0:
            failures.append("no CJ-096 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-096 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
