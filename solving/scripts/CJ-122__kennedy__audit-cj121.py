#!/usr/bin/env python3
"""Independent reproduction/audit of CJ-121's bounded Page 11 screen.

Uses a separate parser and explicit verification cases rather than importing
or invoking the author's screen implementation. Read-only against the source.
Run from any directory: python3 solving/scripts/CJ-122__kennedy__audit-cj121.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-121__clinton__20261218.md"
LEDGER = ROOT / "solving/ACCEPTED_FINDINGS.md"

failures = []
checks = 0


def check(condition, description):
    global checks
    checks += 1
    if not condition:
        failures.append(description)
    print(f"{'PASS' if condition else 'FAIL'} {description}")


# Parse headings as independent line-delimited records (not the author's split).
text = SOURCE.read_text(encoding="utf-8")
headings = list(re.finditer(r"(?m)^## Page\s+(\d+)\s*$", text))
pages = {}
for i, heading in enumerate(headings):
    start = heading.end()
    end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
    pages[int(heading.group(1))] = text[start:end].strip()
check(sorted(pages) == list(range(1, 101)), "source parses to printed Pages 1–100 exactly")


def hits(pattern):
    rx = re.compile(pattern, re.IGNORECASE)
    return [n for n, body in pages.items() if rx.search(body)]


# Independent whole-page censuses of the published families.
expected = {
    "RAVAGER": ([11], r"ravager"),
    "ORCHARD": ([11], r"orchard"),
    "CAPSTAN": ([11], r"capstan"),
    "TUNED AND BROKEN": ([11], r"tuned\s+and\s+broken"),
    "SHORT LEGS": ([11], r"short\s+legs"),
    "ALMOST PUPS": ([11], r"almost\s+pups"),
    "GRUNDY": ([11], r"grundy"),
    "SAPPHIC": ([11], r"sapphic"),
    "QUEER OLD DEAN": ([11], r"queer\s+old\s+dean"),
    "SECOND DOG": ([11], r"second\s+dog"),
    "CAST UP": ([11], r"cast\s+up"),
    "DE QUINCEY": ([11, 76], r"de\s+quincey"),
    "COUNTERFACTUAL HENRY": ([11, 91], r"(?:if|had|would)\s+henry(?:\s+had)?"),
    "WHAT TO DO": ([11, 95], r"what\s+to\s+do"),
    "I WOULD HAVE TO": ([5, 20, 37, 51, 76, 78, 91, 98], r"\b(?:i|we)\s+(?:would|should|must)\s+have\s+to\b"),
    "ORDINAL + DOG": ([11, 41, 82], r"\b(?:first|second|third|fourth)\s+dog\b"),
    "WEEP/TEARS/EMOTIONAL": ([10, 11, 13, 32, 43, 61, 67, 72], r"\bweep|tears\s+came|\bemotional\b|\bhowled\b"),
    "HENRY-DIRECTED QUESTION": ([44], r"what\s+would\s+(?:he|henry)|would\s+he\s+do"),
    "BLIND*": ([11, 28, 76, 84], r"blind"),
    "IRELAND/IRISH": ([11, 40], r"ireland|irish"),
    "CAME BACK": ([11, 22], r"came\s+back"),
}
for label, (wanted, pattern) in expected.items():
    found = hits(pattern)
    check(found == wanted, f"{label}: {found} (expected {wanted})")

# Independent data-driven Henry-at-tail sweep and candidate-pool union.
tier_c = [n for n, body in pages.items() if re.search(r"henry", body[-200:], re.I)]
check(tier_c == [2, 5, 16, 21, 36, 44, 47, 78, 85, 91, 94, 100],
      f"final-200-character Henry sweep: {tier_c}")
tier_b = set()
for label in ["COUNTERFACTUAL HENRY", "WHAT TO DO", "I WOULD HAVE TO",
              "ORDINAL + DOG", "WEEP/TEARS/EMOTIONAL", "HENRY-DIRECTED QUESTION",
              "BLIND*", "IRELAND/IRISH", "CAME BACK"]:
    tier_b.update(hits(expected[label][1]))
pool = sorted((tier_b | set(tier_c)) - {11})
wanted_pool = [2, 5, 10, 13, 16, 20, 21, 22, 28, 32, 36, 37, 40, 41, 43, 44,
               47, 51, 61, 67, 72, 76, 78, 82, 84, 85, 91, 94, 95, 98, 100]
check(pool == wanted_pool and len(pool) == 31,
      f"Tier B ∪ Tier C minus Page 11: {pool} ({len(pool)} pages)")

# Literal source support for the opening bundles, plus their page-boundary shape.
opening_spans = [
    "If Henry had been there he could have told me what to do.",
    "His great voice, tuned and broken at the capstan bar, would have breezily put me right.",
    "So I came back and waited in Orchard",
    "where he cast up blinded that night",
    "which were my true friend Ravager, which were always good to me since we was almost pups, and never minded of my short legs",
    "there was no need for me to weep just at the end of the second dog",
    "Henry had taught me a little of his trade",
    "the Grundy Sapphic of yesterday had described a more universal taking off in Ireland",
    "I did not quite agree with de Quincey that murders in Ireland did not count",
    "when the queer old Dean was alive",
]
for span in opening_spans:
    check(span in pages[11], f"Page 11 literal opening evidence: {span}")
check(pages[11].startswith(opening_spans[0]), "Page 11 begins with complete counterfactual sentence")
check("\n" not in pages[11][:120], "Page 11 opening is prose, not a lineated continuation")

# Table display anchors and full endings. Anchors cover every candidate-table row;
# ellipsis omissions are represented by separately checked exact fragments.
anchors = {
    2: ["Where was Henry?", "Ah, he was standing by her", "Would he appreciate?"],
    5: ["Henry, the angel, was plying his intended fifth", "that irritated me beyond endurance."],
    10: ["till I could have howled.", "My mistress wore them ; was it for that that I had begun to tire of her already?"],
    13: ["Henry was now stooping over the other body", "I thought I would have as much nerve as my dear hero. But one never knew."],
    16: ["Should I make an effort and go back to Henry? He was ready to love."],
    20: ["We have circled and circled till we have arrived home again, we two."],
    21: ["Already he felt that I was leading him to the fountain Ponce de Leon sought", "And he was not so far wrong."],
    22: ["He always talked to me about murder", "It was quite late when he came back with her", "I was banished and slept miserably with Flora."],
    28: ["blind-tooled on the green", "Forging ahead, I supposed they would call it", "You might not hear of her again."],
    32: ["Henry had also gone to-day", "My job might prove him right."],
    36: ["Henry was always made up too. He had buried the corpse ; only the eyes showed."],
    37: ["I realised that I would have to do something.", "who would believe me?"],
    40: ["the Irishman’s malapropism", "Long she was ; but I did not linger to pay court to her."],
    41: ["it was still the first dog", "after my husband’s training", "Social Hall"],
    43: ["Emotional stuff.", "thicks the lusty breathing of the sun."],
    44: ["What would he do? We couldn’t stop at this point, surely, I thought. But I was wrong."],
    47: ["Henry does not like it at all", "she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme."],
    51: ["I would have to go slow.", "I pick out some low person for my dearest friend."],
    61: ["one could really almost weep at his morbid mistrust of sheep."],
    67: ["should I merely weep?", "The balance was too hard to strike. In the end I carried on as usual."],
    72: ["Those emotional times were trying to us all.", "It was called Savage Conqueror, and I liked that."],
    76: ["Tools must be tooled in the de Quincey sense", "I would have to think it over."],
    78: ["must, as Henry said, learn the hateful art, how to forget. Yes, I would have to learn that."],
    82: ["He was the third dog I had had in London.", "with all the cold weight of my certainty."],
    84: ["What would I do now, if the other leaned across and said what the blind sailor said?", "She is delightful."],
    85: ["I drove Henry home, and left him. A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever."],
    91: ["as if Henry had been playing about with this exhibit. I would have to take steps."],
    94: ["How could I concentrate? And Henry was waiting for me."],
    95: ["Because I had decided what to do.", "In clear terse phrase, utterly neglecting my contact with his infancy, I told him all"],
    98: ["I would have to think seriously of that.", "Whom should I trust with that?", "like a bruise on the breast of the evening."],
    100: ["Henry, I feel it, is for the first and last time getting out of hand.", "Good-bye, Henry. He drops awa. . . . ."],
}
tails = {
    2: "Would he appreciate?", 5: "that irritated me beyond endurance.",
    10: "My mistress wore them ; was it for that that I had begun to tire of her already?",
    13: "But one never knew.", 16: "That at least was obvious.",
    20: "We have circled and circled till we have arrived home again, we two.",
    21: "And he was not so far wrong.", 22: "I was banished and slept miserably with Flora.",
    28: "You might not hear of her again.", 32: "My job might prove him right.",
    36: "Henry was always made up too. He had buried the corpse ; only the eyes showed.",
    37: "who would believe me?", 40: "Long she was ; but I did not linger to pay court to her.",
    41: "Social Hall", 43: "thicks the lusty breathing of the sun.",
    44: "What would he do? We couldn’t stop at this point, surely, I thought. But I was wrong.",
    47: "she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme.",
    51: "I pick out some low person for my dearest friend.",
    61: "one could really almost weep at his morbid mistrust of sheep.",
    67: "The balance was too hard to strike. In the end I carried on as usual.",
    72: "It was called Savage Conqueror, and I liked that.",
    76: "I would have to think it over.",
    78: "must, as Henry said, learn the hateful art, how to forget. Yes, I would have to learn that.",
    82: "with all the cold weight of my certainty.", 84: "She is delightful.",
    85: "I drove Henry home, and left him. A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever.",
    91: "I would have to take steps.", 94: "How could I concentrate? And Henry was waiting for me.",
    95: "In clear terse phrase, utterly neglecting my contact with his infancy, I told him all, hour by hour, day by day, from the inception to the culmination of the horrid act.",
    98: "Sunset was already reddish-purple above the Quarry hills, like a bruise on the breast of the evening.",
    100: "Good-bye, Henry. He drops awa. . . . .",
}
for page_no in wanted_pool:
    check(page_no in anchors and all(s in pages[page_no] for s in anchors[page_no]),
          f"Page {page_no}: all assigned candidate-table fragments occur literally")
    check(pages[page_no].endswith(tails[page_no]),
          f"Page {page_no}: candidate tail excerpt matches the printed-page ending")

# Human reassessment recorded in the independent review: scores are rubric
# judgments, not mechanically inferred from text; this asserts the disclosed
# tally only. P2 is lowered and P67 raised relative to the author's row scores.
review_scores = {
    2: 0, 5: 0, 10: 1, 13: 0, 16: 1, 20: 1, 21: 0, 22: 1, 28: 0, 32: 1,
    36: 0, 37: 0, 40: 0, 41: 0, 43: 0, 44: 1, 47: 0, 51: 0, 61: 0, 67: 1,
    72: 0, 76: 1, 78: 1, 82: 0, 84: 1, 85: 1, 91: 1, 94: 0, 95: 0, 98: 1,
    100: 1,
}
check(sorted(review_scores) == wanted_pool, "independent scores cover exactly the 31 candidate pages")
check(list(review_scores.values()).count(1) == 14 and list(review_scores.values()).count(0) == 17,
      "independent review tally = fourteen 1-point / seventeen 0-point candidates")
check(max(review_scores.values()) == 1, "no candidate reaches AF-CJ-010's 2-point directed threshold")

# Page 41's open quotation and its accepted rival; Page 85's structural cue.
check(pages[41].endswith("Social Hall"), "Page 41 ends on open M’Cullough list")
check(pages[93].startswith("And pipes for closets all over, and cutting the frames"),
      "Page 93 begins with AF-CJ-042's matching quotation continuation")
ledger = LEDGER.read_text(encoding="utf-8")
check("| AF-CJ-042 |" in ledger and "Page 41 → Page 93" in ledger,
      "AF-CJ-042 records the bounded Possible, non-exclusive 41→93 seam")
check("| AF-CJ-101 |" in ledger and "Page 41→84" in ledger,
      "AF-CJ-101 records the separate unretained 41→84 rival")
check("A dog barked and mourned from the next room" in pages[85],
      "Page 85 contains the exact mourning-dog phrase used for the structural lead")
check(pages[85].endswith("A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever."),
      "Page 85's dog phrase occurs at the seam but ends in a completed satisfaction clause")

# Re-read the attempt being verified to catch a missing/extra candidate row.
attempt = ATTEMPT.read_text(encoding="utf-8")
rows = re.findall(r"(?m)^\|\s*(\d+)\s*→\s*11(?:\s+\(printed control\))?\s*\|", attempt)
check(len(rows) == 31 and sorted(map(int, rows)) == wanted_pool,
      f"attempt has one evidence row for each of 31 pool members (found {len(rows)})")

print(f"\nIndependent audit: {checks} assertions; {len(failures)} failures")
if failures:
    print("Failures:")
    for failure in failures:
        print(f" - {failure}")
sys.exit(1 if failures else 0)
