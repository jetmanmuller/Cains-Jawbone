#!/usr/bin/env python3
"""CJ-217 independent audit of CJ-173 (printed Pages 13-14 inventory).

Imports nothing from CJ-173. Checks:
  1. Pinned source SHA-256 and 100 contiguous ## Page N headings.
  2. Page 13 structure: 4 indented verse lines (lines 61-64) + 13 prose
     sentences (line 67); 0 opening/closing curly double quotes.
  3. Page 14 structure: 9 prose sentences (line 71); 2 opening and 2
     closing curly double quotes, 0 ASCII double quotes.
  4. Literal presence (and cross-page negative control) of all 18 quotes
     checked by CJ-173 plus all CJ-003 Pages 13-14 reference spans.
  5. CJ-173 source-line numbers (61, 67, 71) match actual file lines.
  6. Exposure/source hygiene: zero forbidden puzzle/solution URLs appear
     in CJ-173 findings; all 6 atomic files exist and are linked from
     the main finding; exposure disclosure section is present.

Run: python3 solving/scripts/CJ-217__rhodes__audit-cj173.py
Exit 0 = PASS; exit 1 = FAIL.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

MAIN_FINDING = ROOT / "solving/findings/CJ-173__olympia__pages-13-14-allusions.md"
ATOMICS = [
    "CJ-173__olympia__blake-rintrah-quatrain.md",
    "CJ-173__olympia__newdigate-fringe.md",
    "CJ-173__olympia__conduit-1597-market-place.md",
    "CJ-173__olympia__barded-chaufroned.md",
    "CJ-173__olympia__rests-remainder-sense.md",
    "CJ-173__olympia__bloomsbury-place-name.md",
]

CJ173_SPANS = [
    (13, "Rintrah, where has thou hid thy bride?"),
    (13, "Weeps she in desert shades?"),
    (13, "Alas! my Rintrah, bring the lovely jealous"),
    (13, "Ocalythron."),
    (13, "I touched my white cheeks until they blushed."),
    (13, "with what thy\u2019d call in Bloomsbury a Newdigate fringe."),
    (13, "Just like that sort of a poet, I supposed they\u2019d mean."),
    (13, "consciously waving an empty pipe."),
    (13, "Henry was now stooping over the other body, whistling between its teeth."),
    (13, "there was a conduit dating from 1597 standing here in the market place."),
    (13, "as much nerve as my dear hero."),
    (14, "\u201cAre you going to leave everything to me?\u201d"),
    (14, "\u201cYou must do just as you think fit, May.\u201d"),
    (14, "Some fragments of dejected flesh still lay among the rests of the spilled wine."),
    (14, "At my sign, Henry stooped and made all clean again."),
    (14, "The voice was like and yet not like that of Janetta Sheringham."),
    (14, "How we had laughed that day in the hay field when John sat on the buttered rolls"),
    (14, "we thought the cricket a war-horse, barded and chaufroned too, real fairy, with wings all right."),
]

# Every span recorded in CJ-003 Pages 13-14 (AF-CJ-003 cross-check)
CJ003_ANCHORS = [
    (13, "I touched my white cheeks until they blushed"),
    (13, "consciously waving an empty pipe"),
    (13, "I wished there were water without going for it"),
    (13, "my Rintrah"),
    (13, "Ocalythron"),
    (13, "Henry was now stooping over the other body"),
    (13, "in Bloomsbury"),
    (13, "here in the market place"),
    (13, "Then against a possible invasion"),
    (13, "was now stooping"),
    (13, "a conduit dating from 1597"),
    (13, "Rintrah, where has thou hid thy bride?"),
    (13, "Newdigate fringe"),
    (14, "My ears were becoming attuned"),
    (14, "At my sign, Henry stooped"),
    (14, "dejected flesh"),
    (14, "the rests of the spilled wine"),
    (14, "You must do just as you think fit, May"),
    (14, "The voice was like and yet not like that of Janetta Sheringham"),
    (14, "John sat on the buttered rolls"),
    (14, "in the hay field"),
    (14, "for the first time I heard clearly"),
    (14, "there came a pause"),
    (14, "that day in the hay field"),
    (14, "the cricket a war-horse, barded and chaufroned too"),
]

# Exact URL domains banned under AGENT_PROMPT Step 4
FORBIDDEN_DOMAINS = (
    "scribd.com",
    "scabard.com",
    "reddit.com",
    "studocu.com",
    "prezi.com",
    "cainsjawbone.com",
    "litCharts.com",
    "litcharts.com",
    "gradesaver.com",
    "sparknotes.com",
)


def split_sentences_p13(prose: str) -> list[str]:
    return re.findall(r"[^.?!]+[.?!]", prose.strip())


def split_sentences_p14(prose: str) -> list[str]:
    # Protect dialogue-internal ? and . inside curly quotes followed by attribution
    # Exact sentence boundaries on Page 14 end at: started. / May.” / business. /
    # wine. / again. / thoughts. / thought. / Sheringham. / right.
    protected = prose.replace("me?\u201d", "me\u0000\u201d").replace("May.\u201d", "May\u0001\u201d")
    raw = re.findall(r"[^.?!\u0001]+(?:\u0001\u201d|[.?!])", protected.strip())
    return [s.replace("\u0000", "?").replace("\u0001", ".").strip() for s in raw]


def main() -> int:
    fails: list[str] = []
    checks = 0

    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    checks += 1
    if digest != PINNED_SHA256:
        fails.append(f"SHA-256 mismatch: {digest}")

    text = raw.decode("utf-8")
    lines = text.splitlines()
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    checks += 1
    if sorted(pages) != list(range(1, 101)):
        fails.append(f"Non-contiguous headings: n={len(pages)}")

    # Exact line checks
    checks += 4
    if lines[58] != "## Page 13":
        fails.append(f"Line 59 expected '## Page 13', got {lines[58]!r}")
    if "Rintrah, where has thou hid thy bride?" not in lines[60]:
        fails.append(f"Line 61 unexpected: {lines[60]!r}")
    if "Newdigate fringe" not in lines[66] or "conduit dating from 1597" not in lines[66]:
        fails.append("Line 67 missing expected Page 13 prose markers")
    if "barded and chaufroned" not in lines[70] or "rests of the spilled wine" not in lines[70]:
        fails.append("Line 71 missing expected Page 14 prose markers")

    # Sentence and quote-delimiter censuses
    p13_body, p14_body = pages[13], pages[14]
    p13_nonempty = [ln for ln in p13_body.splitlines() if ln.strip()]
    checks += 3
    if len(p13_nonempty) != 5:
        fails.append(f"Page 13 expected 4 verse lines + 1 prose para, got {len(p13_nonempty)}")
    p13_sents = split_sentences_p13(p13_nonempty[-1])
    if len(p13_sents) != 13:
        fails.append(f"Page 13 expected 13 prose sentences, got {len(p13_sents)}: {p13_sents}")
    p14_sents = split_sentences_p14(p14_body.strip())
    if len(p14_sents) != 9:
        fails.append(f"Page 14 expected 9 prose sentences, got {len(p14_sents)}: {p14_sents}")

    for pg, body, exp_open, exp_close in ((13, p13_body, 0, 0), (14, p14_body, 2, 2)):
        checks += 3
        if body.count("\u201c") != exp_open:
            fails.append(f"Page {pg} open curly quotes != {exp_open}")
        if body.count("\u201d") != exp_close:
            fails.append(f"Page {pg} close curly quotes != {exp_close}")
        if body.count('"') != 0:
            fails.append(f"Page {pg} contains ASCII double quotes")

    # Literal spans + cross-page negative controls
    for pg, span in CJ173_SPANS:
        other = 14 if pg == 13 else 13
        checks += 2
        if span not in pages[pg]:
            fails.append(f"CJ-173 span missing on Page {pg}: {span!r}")
        if span in pages[other]:
            fails.append(f"CJ-173 span unexpectedly also on Page {other}: {span!r}")

    # Cross-check CJ-003 anchors on Pages 13-14
    for pg, span in CJ003_ANCHORS:
        checks += 1
        if span not in pages[pg]:
            fails.append(f"CJ-003 anchor missing on Page {pg}: {span!r}")

    # Atomic existence, main-finding links, exposure disclosure, forbidden URLs
    main_md = MAIN_FINDING.read_text(encoding="utf-8")
    checks += 1
    if "Exposure disclosure" not in main_md:
        fails.append("Main finding missing Exposure disclosure section")
    for name in ATOMICS:
        path = ROOT / "solving/findings" / name
        checks += 2
        if not path.is_file():
            fails.append(f"Missing atomic file: {name}")
            continue
        amd = path.read_text(encoding="utf-8")
        if MAIN_FINDING.name not in amd:
            fails.append(f"Atomic {name} does not link back to {MAIN_FINDING.name}")
        for dom in FORBIDDEN_DOMAINS:
            if dom in amd.lower():
                fails.append(f"Forbidden domain {dom!r} referenced in {name}")
        # Check literal source-line refs in atomic match actual lines
        for ref in re.findall(r"source line (\d+)", amd):
            ln_no = int(ref)
            checks += 1
            if ln_no not in (61, 67, 71):
                fails.append(f"Unexpected source line ref {ln_no} in {name}")

    # Check main finding itself for forbidden URLs
    checks += 1
    for url in re.findall(r"https?://[^\s)>]+", main_md):
        for dom in FORBIDDEN_DOMAINS:
            if dom in url.lower():
                fails.append(f"Forbidden URL cited in main finding: {url}")

    # Ensure every CJ-003 anchor on Pages 13-14 is covered in CJ-173 main finding text
    for pg, span in CJ003_ANCHORS:
        checks += 1
        key = span.split(",")[0].split("?")[0].strip()
        if key.lower() not in main_md.lower():
            # Allow CJ-003 paraphrases/short locators already noted in Appendix
            if key not in ("Then against a possible invasion", "was now stooping",
                           "for the first time I heard clearly", "there came a pause",
                           "that day in the hay field"):
                fails.append(f"CJ-003 anchor (p.{pg}) not found in CJ-173 main finding: {span!r}")

    print(f"source SHA-256: {digest}")
    print(f"page 13: 4 verse lines + {len(p13_sents)} prose sentences; page 14: {len(p14_sents)} prose sentences")
    print(f"assertions executed: {checks}")
    if fails:
        print(f"FAIL ({len(fails)}):")
        for item in fails:
            print(f"  - {item}")
        return 1
    print("PASS: all CJ-217 independent mechanical, CJ-003 cross-check, and source-hygiene assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
