#!/usr/bin/env python3
"""CJ-121 (clinton) bounded antecedent screen for Page 11.

Question: does any printed page supply the presuppositions of the Page 11
opening, so that Page 11 follows it *immediately*?

Page 11 opens: "If Henry had been there he could have told me what to do.
His great voice, tuned and broken at the capstan bar, would have breezily put
me right. Tears came to my eyes. I was, I supposed, an emotional old fool. So
I came back and waited in Orchard ..."

Declared families
-----------------
Tier A (specific carriers of the opening's presupposed entities):
  RAVAGER, ORCHARD, CAPSTAN, "tuned and broken", "short legs", "almost pups",
  GRUNDY, SAPPHIC, "queer old Dean", "second dog", "cast up", DE QUINCEY.
Tier B (state/counterfactual families for the opening's core presupposition —
  a narrator who needs Henry's counsel, or who registers Henry's absence):
  counterfactual Henry, "what to do", "I would have to", ordinal + dog,
  weep/tears/emotional, Henry-directed question, BLIND*, IRELAND/IRISH,
  "came back".
Tier C (data-driven seam sweep, not token-designed): every page whose final
  200 characters mention Henry — the one proper name the opening presupposes.

Method: full-page case-insensitive censuses over the 100 printed pages; every
page in the non-self candidate pool (Tier B ∪ Tier C) was read in full and its
tail scored against the Page 11 opening under AF-CJ-010 (recorded in the
attempt). This script asserts the censuses, the pool, and every literal span
displayed in the attempt/finding.

Limits: bounded to the declared families plus the Tier C sweep. It claims no
predecessor absence, no exhaustiveness, no identity, no ordering.

Read-only. `--check` prints a census/assertion summary; exits 1 on failure.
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


parts = re.split(r"^## Page (\d+)$", TEXT.read_text(encoding="utf-8"), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
check(len(pages) == 100, f"printed pages parsed = {len(pages)}")

TIER_A = {
    "RAVAGER": r"ravager",
    "ORCHARD": r"orchard",
    "CAPSTAN": r"capstan",
    "TUNED AND BROKEN": r"tuned and broken",
    "SHORT LEGS": r"short legs",
    "ALMOST PUPS": r"almost pups",
    "GRUNDY": r"grundy",
    "SAPPHIC": r"sapphic",
    "QUEER OLD DEAN": r"queer old dean",
    "SECOND DOG": r"second\s+dog",
    "CAST UP": r"cast up",
    "DE QUINCEY": r"de\s+quincey",
}
TIER_B = {
    "COUNTERFACTUAL HENRY": r"(if|had|would)\s+henry(\s+had)?",
    "WHAT TO DO": r"what to do",
    "I WOULD HAVE TO": r"(I|we)\s+(would|should|must)\s+have\s+to",
    "ORDINAL + DOG": r"\b(first|second|third|fourth)\s+dog\b",
    "WEEP/TEARS/EMOTIONAL": r"\bweep|tears came|\bemotional\b|\bhowled\b",
    "HENRY-DIRECTED QUESTION": r"what would (he|henry)|would he do",
    "BLIND*": r"blind",
    "IRELAND/IRISH": r"ireland|irish",
    "CAME BACK": r"came\s+back",
}

census = {}
for name, pat in list(TIER_A.items()) + list(TIER_B.items()):
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")

# Tier C: pages whose final 200 characters mention Henry.
TierC = [p for p in range(1, 101) if re.search(r"henry", pages[p][-200:], re.I)]
print(f"HENRY AT TAIL (final 200 chars): {TierC}")

print()
# --- Tier A: every specific family is book-unique to Page 11 except DE QUINCEY
for fam in ("RAVAGER", "ORCHARD", "CAPSTAN", "TUNED AND BROKEN", "SHORT LEGS",
            "ALMOST PUPS", "GRUNDY", "SAPPHIC", "QUEER OLD DEAN", "SECOND DOG",
            "CAST UP"):
    check(census[fam] == [11], f"{fam} occurs only on Page 11")
check(census["DE QUINCEY"] == [11, 76], "DE QUINCEY occurs on Pages 11 and 76 only")

pool_a = sorted(set(census["DE QUINCEY"]) - {11})
check(pool_a == [76], f"Tier A non-self pool = {pool_a}")

# --- Tier B: censuses as displayed
check(census["COUNTERFACTUAL HENRY"] == [11, 91],
      "counterfactual Henry occurs on Pages 11 and 91 only")
check(census["WHAT TO DO"] == [11, 95], "'what to do' occurs on Pages 11 and 95 only")
check(census["I WOULD HAVE TO"] == [5, 20, 37, 51, 76, 78, 91, 98],
      "'I would have to' pool is Pages 5, 20, 37, 51, 76, 78, 91, 98")
check(census["ORDINAL + DOG"] == [11, 41, 82],
      "ordinal + dog occurs on Pages 11, 41 and 82")
check(census["WEEP/TEARS/EMOTIONAL"] == [10, 11, 13, 32, 43, 61, 67, 72],
      "weep/tears/emotional pool is Pages 10, 11, 13, 32, 43, 61, 67, 72")
check(census["HENRY-DIRECTED QUESTION"] == [44],
      "Henry-directed question occurs only on Page 44")
check(census["BLIND*"] == [11, 28, 76, 84], "BLIND* occurs on Pages 11, 28, 76, 84")
check(census["IRELAND/IRISH"] == [11, 40], "IRELAND/IRISH occurs on Pages 11 and 40")
check(census["CAME BACK"] == [11, 22], "'came back' occurs on Pages 11 and 22")

check(TierC == [2, 5, 16, 21, 36, 44, 47, 78, 85, 91, 94, 100],
      f"Henry-at-tail sweep = {TierC}")

tier_b_pages = set()
for fam in TIER_B:
    tier_b_pages |= set(census[fam])
pool_bc = sorted((tier_b_pages | set(TierC)) - {11})
check(pool_bc == [2, 5, 10, 13, 16, 20, 21, 22, 28, 32, 36, 37, 40, 41, 43, 44,
                  47, 51, 61, 67, 72, 76, 78, 82, 84, 85, 91, 94, 95, 98, 100],
      f"Tier B ∪ Tier C non-self pool = {pool_bc} ({len(pool_bc)} pages)")

# --- Displayed spans (must be literal in the named pages)
SPANS = [
    (11, "If Henry had been there he could have told me what to do."),
    (11, "His great voice, tuned and broken at the capstan bar, would have breezily put me right."),
    (11, "So I came back and waited in Orchard"),
    (11, "where he cast up blinded that night"),
    (11, "which were my true friend Ravager, which were always good to me since we was almost pups, and never minded of my short legs"),
    (11, "there was no need for me to weep just at the end of the second dog"),
    (11, "Henry had taught me a little of his trade"),
    (11, "the Grundy Sapphic of yesterday had described a more universal taking off in Ireland"),
    (11, "I did not quite agree with de Quincey that murders in Ireland did not count"),
    (11, "when the queer old Dean was alive"),
    (10, "till I could have howled"),
    (10, "My mistress wore them"),
    (76, "Tools must be tooled in the de Quincey sense"),
    (76, "I would have to think it over."),
    (85, "I drove Henry home, and left him. A dog barked and mourned from the next room"),
    (44, "What would he do?"),
    (44, "But I was wrong."),
    (78, "must, as Henry said, learn the hateful art, how to forget. Yes, I would have to learn that."),
    (91, "as if Henry had been playing about with this exhibit. I would have to take steps."),
    (16, "Should I make an effort and go back to Henry?"),
    (2, "Where was Henry?"),
    (2, "Would he appreciate?"),
    (100, "Good-bye, Henry."),
    (41, "But it was still the first dog"),
    (41, "after my husband"),
    (41, "Social Hall"),
    (82, "He was the third dog I had had in London."),
    (51, "I would have to go slow."),
    (95, "Because I had decided what to do."),
    (98, "I would have to think seriously of that."),
    (98, "Whom should I trust with that?"),
    (37, "I realised that I would have to do something."),
    (5, "that irritated me beyond endurance."),
    (93, "And pipes for closets all over, and cutting the frames"),
    (42, "Just broken to twine round they harp-strings"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:58]}")

# --- Seam-shape assertions used in the scoring
check(pages[11].startswith("If Henry had been there he could have told me what to do."),
      "Page 11 opens on the counterfactual wish (no backward anaphora in first sentence)")
check("\n" not in pages[11][:120], "Page 11 opens in continuous prose (no verse line break)")
check(pages[11].endswith("when the queer old Dean was alive."), "Page 11 tail")
check(pages[41].endswith("Social Hall"),
      "Page 41 ends mid-quotation on the M'Cullough list, no closing punctuation")
check("\n" in pages[41][-140:], "Page 41 tail is indented verse layout")
check(pages[93].startswith("And pipes for closets all over"),
      "Page 93 opens by continuing the same M'Cullough list (AF-CJ-042 rival)")
check(pages[10].endswith("I had begun to tire of her already?"), "Page 10 tail (control)")
check(pages[76].endswith("I would have to think it over."), "Page 76 tail")
check(pages[78].endswith("Yes, I would have to learn that."), "Page 78 tail")
check(pages[85].endswith("but I could have all the stuff I wanted for ever."), "Page 85 tail")
check(pages[91].endswith("I would have to take steps."), "Page 91 tail")
check(pages[95].endswith("the culmination of the horrid act."), "Page 95 tail")
check(pages[100].endswith("He drops awa. . . . ."), "Page 100 tail")
check(pages[44].endswith("But I was wrong."), "Page 44 tail")
check(pages[16].endswith("That at least was obvious."), "Page 16 tail")
check(pages[2].endswith("Would he appreciate?"), "Page 2 tail")
check(pages[94].endswith("And Henry was waiting for me."), "Page 94 tail")
check(pages[61].endswith("morbid mistrust of sheep."), "Page 61 tail")
check(pages[67].endswith("In the end I carried on as usual."), "Page 67 tail")
check(pages[32].endswith("My job might prove him right."), "Page 32 tail")
check(pages[13].endswith("But one never knew."), "Page 13 tail")
check(pages[20].endswith("we have arrived home again, we two."), "Page 20 tail")
check(pages[28].endswith("You might not hear of her again."), "Page 28 tail")
check(pages[21].endswith("And he was not so far wrong."), "Page 21 tail")
check(pages[36].endswith("only the eyes showed."), "Page 36 tail")
check(pages[47].endswith("to a Special Orange Supreme."), "Page 47 tail")
check(pages[22].endswith("slept miserably with Flora."), "Page 22 tail")
check(pages[40].endswith("I did not linger to pay court to her."), "Page 40 tail")
check(pages[43].endswith("the lusty breathing of the sun."), "Page 43 tail")
check(pages[72].endswith("It was called Savage Conqueror, and I liked that."), "Page 72 tail")
check(pages[82].endswith("with all the cold weight of my certainty."), "Page 82 tail")
check(pages[84].endswith("She is delightful."), "Page 84 tail")
check(pages[98].endswith("like a bruise on the breast of the evening."), "Page 98 tail")
check(pages[51].endswith("some low person for my dearest friend."), "Page 51 tail")
check(pages[5].endswith("that irritated me beyond endurance."), "Page 5 tail")
check(pages[37].endswith("who would believe me?"), "Page 37 tail")

print(f"\n--check: {NCHECK} assertions; failures={len(FAIL)}")
if FAIL:
    for f in FAIL:
        print("  FAILED:", f)
sys.exit(1 if FAIL else 0)
