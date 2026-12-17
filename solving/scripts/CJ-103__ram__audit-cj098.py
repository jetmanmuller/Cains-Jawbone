#!/usr/bin/env python3
"""CJ-103 verification audit of CJ-098 Page 31 antecedent screen (independent).

Re-derived from Cains_Jawbone_full_text.md only (twin's script not imported):
(1) reproduction of the bounded screen from the attempt's stated spec —
last-600-character tails of the 99 non-31 pages tested for reaction-stem and
group-token families (whole-word, case-insensitive) — expecting exactly the
nine co-hits [15, 19, 26, 32, 33, 42, 46, 59, 75] and Page 30 as a non-hit
control; (2) display audit: every curly-quoted cue in CJ-098's attempt/finding
checked verbatim on its named page and inside that page's 600-char tail
(screen scope); (3) Page 31 opening boundary. With --check, also verifies
every page-attributed displayed quote in the CJ-103 verification finding.
Run from the repository root:
    python3 solving/scripts/CJ-103__ram__audit-cj098.py [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-098__twin__20261217.md"
FINDING98 = ROOT / "solving/findings/CJ-098__twin__p31-screen.md"
MY_FINDING = ROOT / "solving/findings/CJ-103__ram__verify-cj098.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

REACTION = re.compile(r"\b(?:impress\w*|affect\w*|surpris\w*|astonish\w*|startl\w*|shock\w*|amaze\w*|stun\w*|pleas\w*|mov(?:e|ed|ing)|admir\w*)\b", re.I)
GROUP = re.compile(r"\b(?:others|they|their|them|both|all|we|us|everybody|everyone|women|men|company|people|she|he)\b", re.I)
EXPECTED_HITS = [15, 19, 26, 32, 33, 42, 46, 59, 75]

CUES = [
    (15, "was demonstrably affected."),
    (19, "I was rather astonished to hear him saying"),
    (26, "I realised that I was impressionable"),
    (32, "My job might prove him right."),
    (33, "I had never seen him so moved."),
    (42, "a little heart, mirabile dictu, were moving inside."),
    (46, "But he was pleased in a way"),
    (59, "It pleasured me, however"),
    (75, "would not have been surprised"),
    (30, "Excellent, my dear Watson."),
    (31, "The others did not seem similarly impressed."),
]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    hits = []
    token_sets = {}
    for page in range(1, 101):
        if page == 31:
            continue
        tail = pages[page][-600:]
        a = sorted({x.lower() for x in REACTION.findall(tail)})
        b = sorted({x.lower() for x in GROUP.findall(tail)})
        token_sets[page] = (a, b)
        if a and b:
            hits.append(page)
    print(f"reproduced double-family co-hits: {hits}")
    if hits != EXPECTED_HITS:
        failures.append(f"co-hits differ: {hits} != {EXPECTED_HITS}")
    for page in EXPECTED_HITS:
        print(f"  P{page} reaction={token_sets[page][0]} group={token_sets[page][1]}")
    p30_reaction = token_sets[30][0]
    print(f"P30 control reaction tokens in tail: {p30_reaction} (empty => not a co-hit, as CJ-098 states)")
    if p30_reaction:
        failures.append("Page 30 unexpectedly satisfies reaction family")

    for page, cue in CUES:
        on_page = cue in pages[page]
        in_tail = cue in pages[page][-600:]
        print(f"cue P{page} {cue[:45]!r}: on-page={on_page} in-tail600={in_tail}")
        if not on_page:
            failures.append(f"cue missing on P{page}: {cue!r}")
        if page != 31 and not in_tail:
            failures.append(f"cue outside tail window on P{page}: {cue!r}")

    # Display integrity: every curly span in attempt/finding verbatim somewhere;
    # table cues above already pin the load-bearing ones to named pages.
    for path in (ATTEMPT, FINDING98):
        spans = sorted(set(re.findall(r"“([^”]+)”", path.read_text(encoding="utf-8"))))
        # Slash-shorthand spans (e.g. twin's own "he/she" label) are author
        # shorthand, not source quotations.
        bad = [s for s in spans if "/" not in s and not any(s in pages[n] for n in range(1, 101))]
        print(f"{path.name}: {len(spans)} unique curly spans; not verbatim anywhere: {bad}")
        for s in bad:
            failures.append(f"{path.name} span not verbatim anywhere: {s!r}")

    checks = [
        ("P31 opens with presupposing sentence", pages[31].startswith("The others did not seem similarly impressed.")),
        ("P30 ends 'Can she be guilty?' (control boundary)", pages[30].rstrip().endswith("Can she be guilty?")),
    ]
    for label, ok in checks:
        print(f"boundary {label}: {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(label)

    if "--check" in sys.argv:
        text = MY_FINDING.read_text(encoding="utf-8")
        rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
        for page, quote in rows:
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-103 displayed quote mismatch: P{page} {quote!r}")
        print(f"\nCJ-103 displayed quote/page checks: {len(rows)} asserted")
        if not rows:
            failures.append("no CJ-103 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-103 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
