#!/usr/bin/env python3
"""CJ-144 independent audit of merged CJ-135 (venus, PR #146).

Does NOT import CJ-135 code. Independently parses Cains_Jawbone_full_text.md,
re-runs the five frozen CJ-135 regex families, checks every row of
CJ-135__venus__hit-dossier.txt and every displayed quote/table value in
CJ-135__venus__fixed-family-baseline.md, and reports exact cross-family
overlaps and notable non-incident / polysemous token occurrences.
"""
from __future__ import annotations

import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DOSSIER = ROOT / "solving/findings/CJ-135__venus__hit-dossier.txt"
FINDING = ROOT / "solving/findings/CJ-135__venus__fixed-family-baseline.md"

EXPECTED_SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# Independently transcribed from CJ-135 finding / dossier spec
FAMILIES = {
    "DEATH_KILLING": r"\b(?:dead|death|deaths|die|dies|died|dying|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|assassin(?:ate|ated|ation|s)?|corpse(?:s)?|body|bodies|mortal|mortality)\b",
    "VIOLENT_ACT": r"\b(?:assassin(?:ate|ated|ation|s)?|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|stab(?:s|bed|bing)?|shoot(?:s|ing)?|shot|strangl(?:e|es|ed|ing)|drown(?:s|ed|ing)?|smother(?:s|ed|ing)?|suffocat(?:e|es|ed|ing)|hang(?:s|ed|ing)?|wound(?:s|ed|ing)?|beat(?:s|en|ing)?|assault(?:s|ed|ing)?|attack(?:s|ed|ing)?|blood|bleed(?:s|ing)?|struck|strike(?:s|n|ing)?|hit)\b",
    "WEAPON": r"\b(?:weapon(?:s)?|gun(?:s)?|pistol(?:s)?|revolver(?:s)?|rifle(?:s)?|shotgun(?:s)?|firearm(?:s)?|knife|knives|dagger(?:s)?|sword(?:s)?|blade(?:s)?|axe|axes|hatchet(?:s)?|billhook(?:s)?|club(?:s)?|bomb(?:s)?|bullet(?:s)?|spear(?:s)?|arrow(?:s)?|steel|flame)\b",
    "POISON_DRUG_DOSE": r"\b(?:poison(?:s|ed|ing)?|venom(?:s|ous)?|arsenic|strychnine|cyanide|chloroform|dose(?:s)?|drug(?:s|ged|ging)?|pill(?:s)?|aspirin|digitalis|vitriol|applejack|absinthe|gelsemium|laudanum|opium|castor oil|narcotic(?:s)?|toxin(?:s)?|substance)\b",
    "GRAVE_FUNERAL_BURIAL": r"\b(?:grave(?:s)?|graveside|bury|buries|buried|burying|burial(?:s)?|funeral(?:s)?|coffin(?:s)?|tomb(?:s)?|inter(?:ment|red|ring))\b",
}

EXPECTED_COUNTS = {
    "DEATH_KILLING": 55,
    "VIOLENT_ACT": 39,
    "WEAPON": 7,
    "POISON_DRUG_DOSE": 16,
    "GRAVE_FUNERAL_BURIAL": 7,
}

EXPECTED_PAGES = {
    "DEATH_KILLING": [1, 2, 3, 5, 8, 11, 13, 20, 21, 22, 26, 27, 28, 30, 33, 35, 36, 37, 45, 46, 47, 59, 60, 62, 66, 67, 68, 69, 77, 78, 81, 86, 87, 89, 93, 99, 100],
    "VIOLENT_ACT": [3, 7, 11, 15, 21, 22, 23, 26, 27, 28, 35, 37, 38, 42, 44, 46, 51, 54, 60, 65, 66, 67, 71, 74, 77, 89, 91, 99, 100],
    "WEAPON": [31, 38, 61, 76, 81, 91],
    "POISON_DRUG_DOSE": [3, 5, 12, 20, 21, 40, 45, 54, 59, 81, 96, 97],
    "GRAVE_FUNERAL_BURIAL": [1, 12, 33, 36, 52, 93],
}

FINDING_QUOTES = [
    (21, "bending over the body of his latest victim"),
    (38, "as I stabbed once"),
    (76, "wiping the billhook on his smalls"),
    (54, "To pestle a poisoned poison behind his crimson lights."),
    (36, "He had buried the corpse ; only the eyes showed."),
    (12, "Ah, are you digging on my grave?"),
    (26, "Killing time"),
    (26, "a good murder"),  # prose writes “a good murder,” (period in source)
    (47, "dead, hot, close air"),
]

PROSE_PUNCT_NOTES = [
    (26, "“a good murder,”", "a good murder."),
]

# Also note regex design check: verify no overlapping tokens are matched in finding prose
HEADING_RE = re.compile(r"(?m)^## Page ([0-9]+)\s*$")
DOSSIER_FAMILY_RE = re.compile(r"^- ([A-Z_]+): `(.+)`$", re.M)
DOSSIER_ROW_RE = re.compile(
    r"^### Page (\d+) · ([A-Z_]+) · `([^`]+)` · offsets (\d+)–(\d+)\n> (.+)$",
    re.M,
)


def main() -> int:
    checks = 0
    failures: list[str] = []

    def check(cond: bool, msg: str) -> None:
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)

    raw = SOURCE.read_text(encoding="utf-8")
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    check(sha == EXPECTED_SHA, f"SHA mismatch: {sha}")

    # Independent page parse
    parts = HEADING_RE.split(raw)
    check(len(parts) == 201, f"Expected 201 split parts (100 pages), got {len(parts)}")
    pages = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    check(list(pages) == list(range(1, 101)), "Page headings not exact 1..100")

    # Verify dossier regex headers match our frozen definitions verbatim
    dossier_text = DOSSIER.read_text(encoding="utf-8")
    d_fams = dict(DOSSIER_FAMILY_RE.findall(dossier_text))
    check(d_fams == FAMILIES, "Dossier family regexes do not match expected FAMILIES")

    # Independently scan all 100 pages
    indep_rows = []
    span_to_fams: dict[tuple[int, int, int, str], list[str]] = {}
    for pg, body in pages.items():
        for fam, expr in FAMILIES.items():
            for m in re.finditer(expr, body, re.I):
                key = (pg, m.start(), m.end(), m.group(0).casefold())
                span_to_fams.setdefault(key, []).append(fam)
                indep_rows.append((pg, fam, m.group(0), m.start(), m.end()))

    indep_counts = {f: sum(1 for r in indep_rows if r[1] == f) for f in FAMILIES}
    indep_pages = {f: sorted({r[0] for r in indep_rows if r[1] == f}) for f in FAMILIES}
    indep_union = sorted({r[0] for r in indep_rows})

    check(indep_counts == EXPECTED_COUNTS, f"Counts mismatch: {indep_counts}")
    check(len(indep_rows) == 124, f"Total rows mismatch: {len(indep_rows)}")
    check(indep_pages == EXPECTED_PAGES, f"Page sets mismatch: {indep_pages}")
    check(len(indep_union) == 57, f"Unique pages mismatch: {len(indep_union)}")

    # Parse every dossier row and verify exact match against independent scan + source
    d_rows = [
        (int(pg), fam, tok, int(s), int(e), ctx)
        for pg, fam, tok, s, e, ctx in DOSSIER_ROW_RE.findall(dossier_text)
    ]
    check(len(d_rows) == 124, f"Parsed dossier rows != 124 (got {len(d_rows)})")

    d_tuples = [(pg, fam, tok, s, e) for pg, fam, tok, s, e, _ in d_rows]
    check(sorted(d_tuples) == sorted(indep_rows), "Dossier row tuples != independent scan")

    for pg, fam, tok, s, e, ctx in d_rows:
        body = pages[pg]
        sliced = body[s:e]
        check(sliced == tok, f"P{pg} {fam} offset slice mismatch: {sliced!r} != {tok!r} at {s}:{e}")
        check(ctx in body, f"P{pg} {fam} context not literal in page body: {ctx!r}")
        check(tok.casefold() in ctx.casefold(), f"P{pg} {fam} token missing from its own context")

    # Verify every displayed example quote in the finding Markdown
    finding_text = FINDING.read_text(encoding="utf-8")
    for pg, q in FINDING_QUOTES:
        check(q in finding_text, f"Finding missing expected quote check P{pg}: {q!r}")
        check(q in pages[pg], f"Finding quote not literal on P{pg}: {q!r}")
    for pg, md_form, src_form in PROSE_PUNCT_NOTES:
        check(md_form in finding_text, f"Expected prose form missing P{pg}: {md_form!r}")
        check(src_form in pages[pg], f"Expected source form missing P{pg}: {src_form!r}")
        print(f"Note (minor prose punctuation): P{pg} finding has {md_form} vs source {src_form!r}")

    # Cross-family overlap analysis
    overlaps = {k: v for k, v in span_to_fams.items() if len(v) > 1}
    unique_spans = len(span_to_fams)
    overlap_tokens = Counter(k[3] for k in overlaps)

    # Check notable polysemous / non-incident token counts across hits
    tok_counts = Counter(r[2].casefold() for r in indep_rows)
    by_fam_tok = {
        fam: Counter(r[2].casefold() for r in indep_rows if r[1] == fam)
        for fam in FAMILIES
    }

    print(f"Source SHA-256: {sha}")
    print(f"Independent counts: {indep_counts} (sum={len(indep_rows)})")
    print(f"Unique pages: {len(indep_union)}")
    print(f"Unique (page, start, end, token) spans: {unique_spans}")
    print(f"Cross-family overlapping spans: {len(overlaps)} -> {dict(overlap_tokens)}")
    print("  Overlap pages:", sorted({k[0] for k in overlaps}))
    print(f"Dossier rows verified: {len(d_rows)}")
    print("Top tokens per family:")
    for fam in FAMILIES:
        print(f"  {fam} ({indep_counts[fam]}): {dict(by_fam_tok[fam].most_common(15))}")
    print(f"Total assertions: {checks}; Failures: {len(failures)}")

    if failures:
        print("FAILURES:")
        for msg in failures[:30]:
            print("  -", msg)
        return 1
    print("PASS: all independent CJ-135 mechanical checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
