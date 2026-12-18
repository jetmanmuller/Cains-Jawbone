#!/usr/bin/env python3
"""CJ-123 (carter) pilot for the opening-discharge rubric, Pages 1-10.

Reproduces, from Cains_Jawbone_full_text.md only:
  * the opening unit (first two sentences) of each page;
  * a lexical trigger census (T-DEM, T-PRON, T-DEF, T-DISC) with token positions;
  * that every quoted fragment cited in the pilot table is literal on its page.
The D/C codes are MANUAL (see the pilot finding) and are asserted here only for
consistency with the recorded table, not derived mechanically.
Read-only. Usage: python3 solving/scripts/CJ-123__carter__opening-pilot.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = (ROOT / "Cains_Jawbone_full_text.md").read_text(encoding="utf-8")
parts = re.split(r"^## Page (\d+)\s*$", TEXT, flags=re.M)
PAGES = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
assert list(PAGES) == list(range(1, 101))

SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z“‘\"])")

def opening_unit(n):
    sents = SENT.split(PAGES[n])
    return " ".join(sents[:2])

DEM = re.compile(r"\b(this|that|these|those)\s+(\w+)", re.I)
PRON = re.compile(r"\b(he|she|it|they|him|her|them)\b", re.I)
DEF = re.compile(r"\bthe\s+([a-z][\w’-]*)", re.I)
DISC = re.compile(r"\b(then|again|still|yet|also)\b", re.I)

# Manual pilot table: page -> (code, trigger quotes, alternative/note).
# Each quote must be literal on its page (checked below).
TABLE = {
    1: ("D", ["the appointed table", "this little pen"], "situational 'the appointed table'; first sentence self-contained"),
    2: ("D", ["The few remaining figures and letters swam as they came up to me."], "'the last time' is generic, not a trigger; 'they' = figures and letters, introduced"),
    3: ("D", ["At my meeting with Clement yesterday, he had been quite specific"], "Clement introduced in the sentence; 'yesterday' narrator-anchored"),
    4: ("C", ["the Maestro Jimson’s title"], "Possible: the title presupposes an earlier-considered title not on the page; alternative reading: a situational title of the object before me"),
    5: ("D", ["the powerful grip of the new young man"], "'the new young man' introduced in sentence 1; 'the reverse' lies in sentence 3, outside the unit"),
    6: ("C", ["I considered that venerable"], "Possible: 'that venerable' has no antecedent on the page; situational reading not supported by any scene cue in the opening"),
    7: ("D", ["It had always struck me as a remarkable work."], "'It' = Typhoon, introduced in sentence 1; 'Now' narrator-anchored"),
    8: ("D", ["I investigated the body before me with the aid of a powerful glass."], "'the body before me' situational; 'it' = glass, introduced"),
    9: ("D", ["The sound of the bell, as of a boding gnat, just came to me."], "'The sound of the bell' introduced; 'it' = the sound; 'that would' is a relative pronoun (census false positive); 'just' narrator-anchored"),
    10: ("C", ["Then came Hyacinth’s day.", "he remembered that"], "'Then' presupposes an earlier sequence; 'that' = an earlier event not on the page"),
}

def main():
    fails = []
    print("page | code | triggers (lexical census in opening unit)")
    for n in range(1, 11):
        unit = opening_unit(n)
        cens = {
            "T-DEM": [m.group(0) for m in DEM.finditer(unit)],
            "T-PRON": [m.group(0) for m in PRON.finditer(unit)],
            "T-DEF": [m.group(0) for m in DEF.finditer(unit)],
            "T-DISC": [m.group(0) for m in DISC.finditer(unit)],
        }
        code, quotes, note = TABLE[n]
        for q in quotes:
            if q not in PAGES[n]:
                fails.append(f"P{n} quote not literal: {q!r}")
        print(f"{n:>4} | {code}    | " + "; ".join(f"{k}:{v}" for k, v in cens.items() if v))
    print()
    print("manual codes (not derived mechanically):")
    for n in range(1, 11):
        print(f"  P{n}: {TABLE[n][0]} — {TABLE[n][2]}")
    print()
    tally = {c: sum(1 for n in TABLE if TABLE[n][0] == c) for c in "DC"}
    print("tally:", tally)
    if fails:
        print("FAIL", *fails, sep="\n  ")
        return 1
    print("PASS: 10 opening units extracted; all table quotes literal on their pages")
    return 0

if __name__ == "__main__":
    sys.exit(main())
