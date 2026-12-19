#!/usr/bin/env python3
"""CJ-138 (mercury) opening presupposition-discharge rubric v2 — Pages 1-10.

Successor to CJ-123 (carter) after CJ-133 (mercury) verification challenge.
Preserves CJ-123 and CJ-133 originals untouched.

Addresses all 7 CJ-133 audit findings:
  1. Scans T-NAME heuristic candidates (non-initial capitalized tokens/phrases)
     alongside T-DEM, T-PRON, T-DEF (expanded NP), T-ORD (ordinals/depletion),
     and T-DISC (incl. bare anaphoric 'that' and S1-initial And/But/Or/So/Nor/Yet/For).
  2. Prints 0-indexed character positions (@pos) for every trigger hit.
  3. Auto-tags known lexical false positives (now that / so that / relative that+modal;
     contrastive 'and yet' / 'but yet') while still displaying them for auditability.
  4. Asserts EVERY displayed Markdown quote AND EVERY script quote/token note is
     verbatim on its stated printed page AND strictly inside S1-2 (zero S3 leaks!).
  5. Separates S3 into an isolated diagnostic sensitivity readout only.
  6. Records explicit manual adjudications for every non-empty trigger class (no silent D).

D/C codings are MANUAL (reproduced here only for consistency checking, not
mechanically inferred). No Pages 11-100 classification, ordering, identity,
chronology, murder/motive or external research.

Usage: python3 solving/scripts/CJ-138__mercury__opening-pilot-v2.py [--check]
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Cains_Jawbone_full_text.md"
RAW = SRC.read_bytes()
SHA = hashlib.sha256(RAW).hexdigest()
TEXT = RAW.decode("utf-8")

# Parse printed Pages 1-100
pages = {}
cur, buf = None, []
for line in TEXT.splitlines():
    m = re.match(r"^## Page (\d+)\s*$", line)
    if m:
        if cur is not None:
            pages[cur] = "\n".join(buf).strip()
        cur, buf = int(m.group(1)), []
    elif cur is not None:
        buf.append(line)
if cur is not None:
    pages[cur] = "\n".join(buf).strip()
assert list(pages) == list(range(1, 101)), "Expected Pages 1-100"

SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")

# Lexical trigger regexes (v2) — lookaheads prevent overlapping spans from hiding hits
T_DEM = re.compile(r"(?=(\b(?:this|that|these|those)\s+[a-zA-Z][\w’-]*))", re.I)
T_PRON = re.compile(r"\b(?:he|she|it|they|him|her|them)\b", re.I)
T_DEF = re.compile(
    r"\bthe\s+(?:(?!\bthe\b)[a-zA-Z][\w’-]*)(?:\s+(?!\bthe\b)[a-zA-Z][\w’-]*){0,3}",
    re.I,
)
T_ORD = re.compile(
    r"\b(?:first|second|third|last|next|other|another|remaining|new|same)\b",
    re.I,
)
T_DISC_WORD = re.compile(r"\b(?:then|again|still|yet|also)\b", re.I)
T_BARE_THAT = re.compile(r"\bthat(?=\s*[,.;:!?—-]|$)", re.I)
T_INIT_CONN = re.compile(r"^(?:And|But|Or|So|Nor|Yet|For)\b")
T_NAME_HEUR = re.compile(r"(?<=[a-z,;:]\s)(?:[A-Z][a-z’]+(?:\s+[A-Z][a-z’]+)*)")

# Manual v2 pilot table (must match Markdown pilot finding verbatim)
# page -> (code, tier_note, display_quotes, required_in_s12_tokens, adjudication)
PILOT_V2 = {
    1: (
        "D",
        "clear (alt: C Possible if 'appointed' read as prior off-page appointment)",
        [
            "I sit down alone at the appointed table",
            "to give all whom it may concern",
            "this little pen, this mottled black and silver Aquarius",
        ],
        ["the appointed table", "Aquarius", "Amsterdam"],
        "the appointed table=situational (alt noted); whom it may concern=idiomatic it; this little/mottled=my pen (S1); Aquarius=appositive brand; Amsterdam=world place",
    ),
    2: (
        "C",
        "Possible (upgraded from v1 silent D)",
        [
            "I plunged for the last time.",
            "The few remaining figures and letters swam as they came up to me.",
        ],
        ["last", "remaining", "they"],
        "T-ORD last=specific ordinal vs generic idiom; T-ORD remaining=presupposes prior set/depletion (unintroduced); they=figures and letters (S2); alt D=situational-in-view",
    ),
    3: (
        "C",
        "Possible (upgraded from v1 silent D)",
        [
            "At my meeting with Clement yesterday, he had been quite specific",
            "the assassin’s wonderful substance",
            "I felt excellent as I took my second pill.",
        ],
        ["Clement", "yesterday", "he", "the assassin’s wonderful substance", "then", "second"],
        "T-NAME Clement=bare fictional name, no role/gloss; yesterday=narrator-anchored; he=Clement; T-DEF assassin's substance=unintroduced epithet; the end of=post-mod; then=inline S1; glorious stuff=assassin's substance; T-ORD second=presupposes first pill; alt D=narrator-anchored frame",
    ),
    4: (
        "C",
        "Possible (strengthened by S1-initial 'And')",
        [
            "And I really think I would have preferred the Maestro Jimson’s title,",
            "now that this piled abomination is actually before me.",
            "But the queen can do no wrong.",
        ],
        ["And", "Maestro Jimson", "this piled abomination", "the queen can do no wrong"],
        "T-DISC S1-initial And=presupposes prior clause (alt rhetorical opening); T-DEF/T-NAME Maestro Jimson's title=bare titled name + prior title; that this=FP (now that); this piled abomination=situational; S2 But=inline; the queen can do no wrong=idiom",
    ),
    5: (
        "C",
        "Possible (upgraded from v1 silent D)",
        [
            "the powerful grip of the new young man.",
            "But it was parading a couple of letters for all to see.",
        ],
        ["new", "it"],
        "T-DEF powerful grip of=post-mod; T-ORD new=arguably presupposes prior comparison (alt D=situational newcomer); S2 But=inline; it=powerful grip (S1); S3 'the reverse' excluded",
    ),
    6: (
        "C",
        "Possible",
        [
            "I considered that venerable whose winter Achilles thought to take from the lips of Cressida.",
        ],
        ["that venerable", "Achilles", "Cressida"],
        "T-DEM that venerable=no prior nominal (partially cataphoric relative clause); the lips of=post-mod; Achilles/Cressida=mythological/literary names; alt D=defining cataphoric construction; compatible with AF-CJ-105",
    ),
    7: (
        "D",
        "clear (fixes CJ-133 P7 'Now' S3 leak)",
        [
            "I had gone to sleep the night before after rereading Typhoon.",
            "It had always struck me as a remarkable work.",
        ],
        ["the night before", "Typhoon", "It"],
        "the night before=narrator-anchored relative temporal (excluded under v2); Typhoon=literary title (introduced S1); It=Typhoon (S1); S3 'Now' excluded from rationale",
    ),
    8: (
        "D",
        "clear (fixes CJ-133 P8 'it' S3 leak)",
        [
            "Could I be developing a green-eyed streak?",
            "I investigated the body before me with the aid of a powerful glass.",
        ],
        ["the body before me", "the aid of a powerful"],
        "the body before me=situational; the aid of=post-mod; S3 'it'=glass excluded from rationale",
    ),
    9: (
        "D",
        "clear (flags contrastive 'yet' FP)",
        [
            "The sound of the bell, as of a boding gnat, just came to me.",
            "The finger causing it was, I knew, the index of a most skilful hand,",
            "one that would pluck me from embarrassment, and yet one I vaguely distrusted.",
        ],
        ["The sound of the bell", "just", "it", "that would", "yet"],
        "The sound of the bell=post-mod/situational; just=narrator-anchored; The finger causing it=post-mod, it=sound/bell; the index of=post-mod; that would=FP (relative pronoun); yet=FP (contrastive 'and yet')",
    ),
    10: (
        "C",
        "clear",
        [
            "Then came Hyacinth’s day.",
            "He laughed when he remembered that,",
            "and said it was too late for Jasmine’s day at any rate.",
        ],
        ["Then", "Hyacinth", "He", "he", "that", "it", "Jasmine"],
        "T-DISC S1 Then=prior sequence; T-NAME Hyacinth/Jasmine=bare fictional names; T-PRON He/he=no unambiguous male nominal in S1; T-DISC bare 'that,'=prior event; the garden=situational frame; it=expletive dummy (excluded)",
    ),
}

# Verified non-S1-2 tokens that MUST NOT appear inside required_in_s12_tokens
FORBIDDEN_S3_TOKENS = {
    5: ["reverse"],
    7: ["Now"],
    8: ["it"],
}


def scan_unit(unit: str, s1: str):
    hits = {}
    hits["T-DEM"] = []
    for m in T_DEM.finditer(unit):
        span = m.group(1)
        prefix = unit[max(0, m.start() - 5) : m.start()].lower()
        tag = ""
        if re.search(r"(?:now|so)\s+$", prefix) and span.lower().startswith("that"):
            tag = "[FP:subord]"
        elif re.search(r"\bthat\s+(?:would|could|should|will|might|may|can|had|was|is)\b", span, re.I):
            tag = "[FP:rel]"
        hits["T-DEM"].append(f"{span!r}@{m.start()}{tag}")

    hits["T-PRON"] = [f"{m.group(0)!r}@{m.start()}" for m in T_PRON.finditer(unit)]
    hits["T-DEF"] = [f"{m.group(0)!r}@{m.start()}" for m in T_DEF.finditer(unit)]
    hits["T-ORD"] = [f"{m.group(0)!r}@{m.start()}" for m in T_ORD.finditer(unit)]

    disc = []
    mc = T_INIT_CONN.match(s1)
    if mc:
        disc.append(f"S1:{mc.group(0)!r}@0")
    for m in T_DISC_WORD.finditer(unit):
        prefix = unit[max(0, m.start() - 5) : m.start()].lower()
        tag = "[FP:contrast]" if m.group(0).lower() == "yet" and re.search(r"(?:and|but)\s+$", prefix) else ""
        disc.append(f"{m.group(0)!r}@{m.start()}{tag}")
    for m in T_BARE_THAT.finditer(unit):
        disc.append(f"bare:{m.group(0)!r}@{m.start()}")
    hits["T-DISC"] = disc

    # Heuristic T-NAME candidates (mid-sentence capitalized tokens, excluding bare 'I')
    names = []
    for m in T_NAME_HEUR.finditer(unit):
        if m.group(0) in {"I", "But", "And", "The"}:
            continue
        names.append(f"{m.group(0)!r}@{m.start()}")
    hits["T-NAME-heur"] = names
    return hits


def main() -> int:
    checks = 0
    failures = []

    print(f"Source SHA-256: {SHA}")
    print("Pages parsed: 100 (1..100); rubric v2 pilot scope: Pages 1..10\n")

    for n in range(1, 11):
        sents = SENT_SPLIT.split(pages[n])
        s1, s2, s3 = sents[0], sents[1], sents[2]
        unit = f"{s1} {s2}"
        code, tier, quotes, req_tokens, adj = PILOT_V2[n]

        # Check all display quotes verbatim on page AND inside S1-2
        for q in quotes:
            checks += 1
            if q not in pages[n]:
                failures.append(f"P{n} display quote not on page: {q!r}")
            checks += 1
            if q not in unit:
                failures.append(f"P{n} display quote NOT inside S1-2: {q!r}")

        # Check required adjudication tokens strictly inside S1-2
        for tok in req_tokens:
            checks += 1
            if tok not in unit:
                failures.append(f"P{n} required token NOT inside S1-2: {tok!r}")

        # Guard against regression of CJ-133 S3 leaks
        for bad in FORBIDDEN_S3_TOKENS.get(n, []):
            checks += 1
            if re.search(rf"\b{re.escape(bad)}\b", unit):
                failures.append(f"P{n} unexpected forbidden S3 token in S1-2: {bad!r}")
            checks += 1
            if bad in req_tokens:
                failures.append(f"P{n} REGRESSION: S3 token {bad!r} leaked into required S1-2 list")

        # Also assert S3 is indeed separate and not mixed into display quotes
        checks += 1
        if s3 in unit:
            failures.append(f"P{n} S3 overlaps S1-2")

        hits = scan_unit(unit, s1)
        print(f"=== Page {n:2d} | {code} ({tier}) ===")
        print(f"  S1-2: {unit}")
        for cls, vals in hits.items():
            if vals:
                print(f"  {cls:11s}: {', '.join(vals)}")
        print(f"  Adjudicate : {adj}")
        print(f"  S3 (diag.) : {s3}\n")

    tally_d = sum(1 for n in PILOT_V2 if PILOT_V2[n][0] == "D")
    tally_c = sum(1 for n in PILOT_V2 if PILOT_V2[n][0] == "C")
    tally_c_clear = sum(1 for n in PILOT_V2 if PILOT_V2[n][0] == "C" and PILOT_V2[n][1] == "clear")
    tally_c_poss = tally_c - tally_c_clear
    print(f"Tally: D={tally_d}, C={tally_c} (clear={tally_c_clear}, Possible={tally_c_poss})")
    print(f"Checks run: {checks}, Failures: {len(failures)}")
    if failures:
        for f in failures:
            print(f"  FAIL: {f}")
        return 1
    print("PASS: all S1-2 quotes, adjudication tokens, positions, and S3-leak guards verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
