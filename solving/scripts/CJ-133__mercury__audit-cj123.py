#!/usr/bin/env python3
"""CJ-133 (mercury) independent verification audit of CJ-123 (carter).

Re-checks CJ-123's opening presupposition-discharge rubric v1 and Pages 1-10
pilot directly against Cains_Jawbone_full_text.md using an independently
written parser:
  1. Verifies source SHA-256 and 100 page headings.
  2. Extracts exact 2-sentence opening units (and compares rubric wording
     vs carter's SENT regex, plus 3-sentence sensitivity units).
  3. Audits every literal quote in the Markdown pilot table AND the author's
     script TABLE for page membership AND opening-unit membership.
  4. Audits out-of-unit tokens referenced in carter's script notes
     (Page 7 'Now', Page 8 'it').
  5. Reproduces all four regex trigger classes WITH character positions and
     flags missing rubric features (T-NAME, anaphoric 'that' in T-DISC,
     sentence-initial 'And'/'But', regex false positives).
  6. Flags Pages 1-10 boundary/coding discrepancies for independent review.

Read-only. Usage: python3 solving/scripts/CJ-133__mercury__audit-cj123.py
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Cains_Jawbone_full_text.md"
PILOT_MD = ROOT / "solving/findings/CJ-123__carter__opening-pilot-p1-10.md"
RUBRIC_MD = ROOT / "solving/findings/CJ-123__carter__opening-rubric.md"
AUTHOR_PY = ROOT / "solving/scripts/CJ-123__carter__opening-pilot.py"

RAW = SRC.read_bytes()
SHA = hashlib.sha256(RAW).hexdigest()
TEXT = RAW.decode("utf-8")

# Independent page parser
lines = TEXT.splitlines()
pages = {}
cur = None
buf = []
for line in lines:
    m = re.match(r"^## Page (\d+)\s*$", line)
    if m:
        if cur is not None:
            pages[cur] = "\n".join(buf).strip()
        cur = int(m.group(1))
        buf = []
    elif cur is not None:
        buf.append(line)
if cur is not None:
    pages[cur] = "\n".join(buf).strip()

assert list(pages) == list(range(1, 101)), "Expected Pages 1-100"

# Rubric-wording sentence splitter vs carter's script SENT regex
RUBRIC_SPLIT = re.compile(r"(?<=[.!?])\s+")
CARTER_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z“‘\"])")

# Author's four lexical trigger regexes
DEM = re.compile(r"\b(this|that|these|those)\s+(\w+)", re.I)
PRON = re.compile(r"\b(he|she|it|they|him|her|them)\b", re.I)
DEF = re.compile(r"\bthe\s+([a-z][\w’-]*)", re.I)
DISC = re.compile(r"\b(then|again|still|yet|also)\b", re.I)

# Markdown pilot table displayed quotes (transcribed from pilot finding)
MD_DISPLAY_QUOTES = {
    1: ["I sit down alone at the appointed table"],
    2: ["The few remaining figures and letters swam as they came up to me."],
    3: ["At my meeting with Clement yesterday, he had been quite specific"],
    4: ["the Maestro Jimson’s title"],
    5: ["the powerful grip of the new young man"],
    6: ["I considered that venerable"],
    7: ["It had always struck me as a remarkable work."],
    8: ["I investigated the body before me with the aid of a powerful glass."],
    9: ["The sound of the bell, as of a boding gnat, just came to me."],
    10: ["Then came Hyacinth’s day.", "he remembered that"],
}

# Author script TABLE quotes
PY_TABLE_QUOTES = {
    1: ["the appointed table", "this little pen"],
    2: ["The few remaining figures and letters swam as they came up to me."],
    3: ["At my meeting with Clement yesterday, he had been quite specific"],
    4: ["the Maestro Jimson’s title"],
    5: ["the powerful grip of the new young man"],
    6: ["I considered that venerable"],
    7: ["It had always struck me as a remarkable work."],
    8: ["I investigated the body before me with the aid of a powerful glass."],
    9: ["The sound of the bell, as of a boding gnat, just came to me."],
    10: ["Then came Hyacinth’s day.", "he remembered that"],
}

# Additional proper names/titles (T-NAME audit) in opening units (manual list verified literally)
OPENING_PROPER_NAMES = {
    1: ["Aquarius", "Amsterdam"],
    2: [],
    3: ["Clement"],
    4: ["Maestro Jimson"],
    5: [],
    6: ["Achilles", "Cressida"],
    7: ["Typhoon"],
    8: [],
    9: [],
    10: ["Hyacinth", "Jasmine"],
}

# Out-of-unit tokens referenced in carter's script notes
NOTE_CLAIMS_OUT_OF_UNIT = [
    (7, "Now", "carter TABLE[7] note cites \"'Now' narrator-anchored\""),
    (8, "it", "carter TABLE[8] note cites \"'it' = glass, introduced\""),
]


def main() -> int:
    checks = 0
    failures = []
    findings = []

    print(f"Source SHA-256: {SHA}")
    print(f"Pages parsed: {len(pages)} (1..100)")

    # 1. Check splitters agree on Pages 1-10 & print exact opening units
    print("\n=== 1. Opening units (first 2 sentences) & splitter check ===")
    for n in range(1, 11):
        u_rub = " ".join(RUBRIC_SPLIT.split(pages[n])[:2])
        u_car = " ".join(CARTER_SPLIT.split(pages[n])[:2])
        checks += 1
        if u_rub != u_car:
            failures.append(f"P{n}: rubric splitter != carter SENT regex")
        s3 = RUBRIC_SPLIT.split(pages[n])[2]
        print(f"P{n:2d} S1-2: {u_car}")
        print(f"P{n:2d} S3  : {s3}")

    # 2. Verify all MD displayed quotes and script TABLE quotes literally & in opening unit
    print("\n=== 2. Quote literalness & opening-unit membership ===")
    for n in range(1, 11):
        u = " ".join(CARTER_SPLIT.split(pages[n])[:2])
        for label, qdict in [("MD", MD_DISPLAY_QUOTES), ("PY", PY_TABLE_QUOTES)]:
            for q in qdict[n]:
                checks += 1
                if q not in pages[n]:
                    failures.append(f"P{n} {label} quote NOT on page: {q!r}")
                checks += 1
                if q not in u:
                    failures.append(f"P{n} {label} quote NOT in opening unit: {q!r}")
        if MD_DISPLAY_QUOTES[n] != PY_TABLE_QUOTES[n]:
            findings.append(f"P{n}: MD display quote != PY TABLE quote ({MD_DISPLAY_QUOTES[n]} vs {PY_TABLE_QUOTES[n]})")

    # 3. Verify out-of-unit claims in carter's script notes
    print("\n=== 3. Out-of-unit tokens cited in author TABLE notes ===")
    for n, tok, msg in NOTE_CLAIMS_OUT_OF_UNIT:
        sents = CARTER_SPLIT.split(pages[n])
        u = " ".join(sents[:2])
        s3 = sents[2]
        in_u = bool(re.search(rf"\b{re.escape(tok)}\b", u))
        in_s3 = bool(re.search(rf"\b{re.escape(tok)}\b", s3))
        checks += 1
        if not in_u and in_s3:
            findings.append(f"P{n}: OUT-OF-UNIT LEAK — token {tok!r} is in S3, NOT in S1-2 ({msg})")
            print(f"  CONFIRMED LEAK P{n}: {tok!r} absent from S1-2, present in S3: {s3!r}")
        else:
            failures.append(f"P{n}: expected {tok!r} in S3 only, got in_u={in_u}, in_s3={in_s3}")

    # 4. Trigger census WITH character positions + missing rubric checks
    print("\n=== 4. Full lexical trigger census WITH positions (0-indexed in opening unit) ===")
    for n in range(1, 11):
        u = " ".join(CARTER_SPLIT.split(pages[n])[:2])
        hits = []
        for tag, rx in [("T-DEM", DEM), ("T-PRON", PRON), ("T-DEF", DEF), ("T-DISC", DISC)]:
            for m in rx.finditer(u):
                hits.append(f"{tag}:{m.group(0)!r}@{m.start()}")
        # Check proper names omitted by script
        pnames = []
        for nm in OPENING_PROPER_NAMES[n]:
            checks += 1
            if nm not in u:
                failures.append(f"P{n}: expected proper name {nm!r} in opening unit")
            else:
                idx = u.index(nm)
                pnames.append(f"{nm!r}@{idx}")
        # Check bare anaphoric 'that' not followed by word (missed by DEM and DISC)
        bare_that = [f"{m.group(0)!r}@{m.start()}" for m in re.finditer(r"\bthat(?=\s*[,.;:!?—-]|$)", u, re.I)]
        # Check sentence-initial coordinating connectives (And/But/Or)
        init_conn = []
        for si, s in enumerate(CARTER_SPLIT.split(pages[n])[:2], 1):
            mc = re.match(r"^(And|But|Or|So|For|Nor|Yet)\b", s)
            if mc:
                init_conn.append(f"S{si}:{mc.group(1)!r}")
        print(f"P{n:2d}: " + "; ".join(hits))
        if pnames:
            print(f"     T-NAME (unscanned by author): {', '.join(pnames)}")
        if bare_that:
            print(f"     bare-'that' (unscanned by author): {', '.join(bare_that)}")
        if init_conn:
            print(f"     sentence-initial connective: {', '.join(init_conn)}")

    # 5. Check rubric-vs-script gaps programmatically
    print("\n=== 5. Rubric-vs-script implementation audit ===")
    author_src = AUTHOR_PY.read_text(encoding="utf-8")
    rubric_src = RUBRIC_MD.read_text(encoding="utf-8")
    checks += 1
    if "T-NAME" in rubric_src and "T-NAME" not in author_src:
        findings.append("Rubric declares T-NAME trigger; author script omits T-NAME scan.")
    checks += 1
    if "with positions" in rubric_src and "m.start" not in author_src and ".span(" not in author_src:
        findings.append("Rubric states script reproduces census 'with positions'; author script omits positions.")
    checks += 1
    if "anaphoric `that`" in rubric_src and "that" not in "then|again|still|yet|also":
        if "bare" not in author_src and r"\bthat\b" not in author_src:
            findings.append("Rubric includes anaphoric 'that' under T-DISC; author DISC regex omits 'that' (and DEM misses 'that,' on P10).")
    # Check if P4 'that this' false positive is noted in pilot finding
    pilot_src = PILOT_MD.read_text(encoding="utf-8")
    checks += 1
    if "that this" not in pilot_src:
        findings.append("Pilot finding flags 'that would' (P9) as a DEM false positive, but omits 'that this' (P4, subordinating 'now that') and contrastive 'yet' (P9).")

    # 6. Check exact Page 1-10 occurrences of borderline definite/ordinal phrases
    print("\n=== 6. Borderline trigger phrases verified literally ===")
    borderlines = [
        (1, "the appointed table"),
        (2, "for the last time"),
        (2, "The few remaining figures and letters"),
        (3, "the assassin’s wonderful substance"),
        (3, "my second pill"),
        (4, "And I really think"),
        (4, "now that this piled abomination"),
        (5, "the new young man"),
        (6, "that venerable whose winter Achilles thought to take from the lips of Cressida"),
        (7, "the night before"),
        (9, "and yet one I vaguely distrusted"),
        (10, "Then came Hyacinth’s day."),
        (10, "He laughed when he remembered that,"),
        (10, "it was too late for Jasmine’s day at any rate."),
    ]
    for n, phrase in borderlines:
        u = " ".join(CARTER_SPLIT.split(pages[n])[:2])
        checks += 1
        if phrase not in u:
            failures.append(f"P{n}: borderline phrase missing from S1-2: {phrase!r}")
        else:
            print(f"  P{n:2d} OK: {phrase!r}")

    print("\n=== SUMMARY ===")
    print(f"Checks run: {checks}, Failures: {len(failures)}, Audit findings: {len(findings)}")
    for f in findings:
        print(f"  FINDING: {f}")
    if failures:
        for fail in failures:
            print(f"  FAILURE: {fail}")
        return 1
    print("PASS: all source/quote/position checks succeeded (see FINDING list for challenge items).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
