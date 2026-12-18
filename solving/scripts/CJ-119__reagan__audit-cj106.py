#!/usr/bin/env python3
"""Independent CJ-119 verification of the merged CJ-106 Page 36 screen.

Written from Cains_Jawbone_full_text.md; does not import or reuse CJ-106's
script. Reproduces the declared case-insensitive substring censuses and
candidate pool, checks the literal/near-literal status of every displayed
span in the CJ-106 attempt and finding, and adds one narrow morphological
robustness check (introduc*) because the event token is definitional.

Read-only. Prints PASS/FAIL lines; exits 1 on any failure.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-106__ram__20261217.md"
FINDING = ROOT / "solving/findings/CJ-106__ram__p36-screen.md"

failures = []
checks = 0


def check(ok, label):
    global checks
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'}  {label}")
    if not ok:
        failures.append(label)


# Independent line-based parser; requires exactly the printed 1..100 sequence.
pages = {}
current = None
for line in SOURCE.read_text(encoding="utf-8").splitlines():
    m = re.fullmatch(r"## Page (\d+)", line)
    if m:
        current = int(m.group(1))
        assert current not in pages, f"duplicate Page {current}"
        pages[current] = []
    elif current is not None:
        pages[current].append(line)
assert list(pages) == list(range(1, 101)), "printed page sequence is not 1..100"
text = {p: "\n".join(lines).strip() for p, lines in pages.items()}

# Declared families, casefolded substring semantics (same declared definition,
# independently implemented).
families = {
    "CALABAR": "calabar",
    "INTRODUCED": "introduced",
    "MOST CONCERNED": "most concerned",
    "FAIL ME": "fail me",
    "RELY ON HIM": "rely on him",
}
census = {name: [p for p in range(1, 101) if needle in text[p].casefold()]
          for name, needle in families.items()}
expected = {
    "CALABAR": [21, 36],
    "INTRODUCED": [29, 36, 53, 89],
    "MOST CONCERNED": [36],
    "FAIL ME": [36],
    "RELY ON HIM": [36],
}
for name in families:
    print(f"CENSUS {name}: {census[name]}")
    check(census[name] == expected[name], f"{name} census = {expected[name]}")

pool = sorted((set(census["CALABAR"]) | set(census["INTRODUCED"])) - {36})
check(pool == [21, 29, 53, 89], f"candidate pool = {pool}")

# Literal displayed spans in the attempt's opening block, candidate table,
# family-level discussion, and the finding's claim/reasoning.
spans = [
    (36, "Strange that old Calabar, as I called him, should fail me ; yet on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him."),
    (36, "old Calabar"),
    (36, "as I called him"),
    (36, "the person most concerned"),
    (36, "I would give him another day"),
    (21, "I brought in my rough old friend Calabar Bean to help me"),
    (21, "my rough old friend Calabar Bean to help me"),
    (21, "in making friends with Henry"),
    (21, "making friends with Henry"),
    (21, "the fountain Ponce de Leon sought"),
    (21, "to help me"),
    (29, "introduced him to my lobelia and to my pretty lords and ladies"),
    (29, "but one never knew."),
    (53, "this well-fed swine that had just been introduced to me"),
    (53, "that had just been introduced to me"),
    (89, "anyone to whom one has just been introduced is almost unbearable"),
    (89, "the man"),
    (35, "I collected myself and mine, and went out to sniff the new air."),
]
for p, span in spans:
    check(span in text[p], f"Page {p} literal span: {span[:68]}")

# Boundary/control claims and the one typographic normalization in the
# attempt's opening display (source spaces the ellipsis dots).
check(text[36].startswith("Strange that old Calabar"), "Page 36 opens with a complete 'Strange that...' clause")
check("I would give him another day, and then. . . ." in text[36],
      "Page 36 source ellipsis is spaced '. . . .' after 'and then'")
check("and then…." in ATTEMPT.read_text(encoding="utf-8"),
      "attempt display normalizes that ellipsis to 'and then….' (recorded, not literal)")
check(text[29].endswith("but one never knew."), "Page 29 tail boundary")
check(text[35].endswith("went out to sniff the new air."), "Page 35 control tail boundary")
check("calabar" not in text[35].casefold() and "introduced" not in text[35].casefold(),
      "Page 35 control contains neither CALABAR nor INTRODUCED")

# Candidate-table displays: all quoted spans in each candidate row must be
# literal after removing only the table's leading editorial ellipsis.
attempt = ATTEMPT.read_text(encoding="utf-8")
table_displays = 0
for p, row in re.findall(r"^\| (21|29|53|89|35)(?: \([^|]+\))? \| ([^|]+) \|", attempt, re.M):
    for quote in re.findall("“([^”]+)”", row):
        literal = quote
        if literal.startswith("…"):
            literal = literal[1:]
        check(literal in text[int(p)], f"attempt table Page {p} display literal: {literal[:58]}")
        table_displays += 1
check(table_displays >= 8, f"candidate-table display count = {table_displays}")

# Finding's substantive excerpt displays are checked above; assert the
# finding retains them rather than silently dropping any during review.
finding = FINDING.read_text(encoding="utf-8")
for needle in ["my rough old friend Calabar Bean to help me", "in making friends with Henry",
               "that had just been introduced to me", "as I called him",
               "I would give him another day", "making friends with Henry",
               "on the morning after"]:
    check(needle in finding, f"finding retains display: {needle}")

# Verifier-added narrow robustness check: the introduction-event morphology.
# This adds Page 49 only. Its context is a first introduction *to Henry*,
# not a narrator-performed Calabar introduction; its tail is verse.
introduc_hits = [p for p in range(1, 101) if re.search(r"introduc\w*", text[p], re.I)]
print(f"CENSUS introduc*: {introduc_hits}")
check(introduc_hits == [29, 36, 49, 53, 89], "introduc* adds only Page 49")
check("this was my first introduction to him" in text[49],
      "Page 49 added near-match is 'my first introduction to him'")
check("calabar" not in text[49].casefold() and "most concerned" not in text[49].casefold(),
      "Page 49 supplies neither Calabar nor the most-concerned reference")
check(text[49].rstrip().endswith("the silver-bowed queen,"),
      "Page 49 tail is the Elynittria verse line, not a seam into Page 36")

print(f"\n--check: {checks} assertions; failures={len(failures)}")
raise SystemExit(1 if failures else 0)