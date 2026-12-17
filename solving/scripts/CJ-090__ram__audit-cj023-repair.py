#!/usr/bin/env python3
"""CJ-090 repair audit: display-derived quote audit of CJ-023 + re-derivation.

Re-derived from Cains_Jawbone_full_text.md only (sam/toby scripts not
imported): (1) every curly-quoted span displayed in CJ-023's attempt (sam's
portion, before the appended CJ-035 verification) is extracted AS DISPLAYED,
attributed to printed pages by the nearest preceding "Page N"/"Pages N-M"
mention on its line, and classified: TOKEN-LIST (slash shorthand, not a
quotation), WORD-MENTION (<4 words; literal vs case/punctuation-normalized),
or EXCERPT (>=4 words; literal substring of an attributed page vs COMPRESSED,
with the two compressed displays resolved to their full source strings);
(2) boundary facts for the Pages 12/13 and 13/14 seams; (3) whole-book census
of seam phrases. With --check, also verifies every page-attributed displayed
quote in the CJ-090 artifacts (compressed displays allowed only when their
parts/prefix are literal, per CJ-087 precedent).
Run from the repository root:
    python3 solving/scripts/CJ-090__ram__audit-cj023-repair.py
    python3 solving/scripts/CJ-090__ram__audit-cj023-repair.py --check
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
CJ023_ATTEMPT = ROOT / "solving/attempts/CJ-023__sam__20261216.md"
ADDENDUM = ROOT / "solving/attempts/CJ-090__ram__20261217.md"
FINDING = ROOT / "solving/findings/CJ-090__ram__repair-cj023.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

CENSUS = ["in the de quincey sense", "stooping over the other body", "henry stooped",
          "that very day", "but one never knew"]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def extract_displayed(path: Path) -> dict[str, set[int]]:
    """Curly spans in sam's portion, attributed by nearest preceding Page mention per line."""
    text = path.read_text(encoding="utf-8").split("## Verification")[0]
    rows: dict[str, set[int]] = {}
    for line in text.split("\n"):
        mentions = [(m.start(), int(m.group(1)), int(m.group(2)) if m.group(2) else int(m.group(1)))
                    for m in re.finditer(r"Pages? (\d+)(?:–(\d+))?", line)]
        for sm in re.finditer(r"“([^”]+)”", line):
            pg: set[int] = set()
            for pos, a, b in mentions:
                if pos < sm.start():
                    pg.update(range(a, b + 1))
            rows.setdefault(sm.group(1), set()).update(pg)
    return rows


def classify_span(pages: dict[int, str], span: str, attributed: set[int]) -> str:
    if "/" in span and " " not in span.strip("/"):
        return "TOKEN-LIST"
    target = attributed or set(range(1, 101))
    literal = any(span in pages[p] for p in target)
    if len(span.split()) < 4:
        return "WORD-LITERAL" if literal else "WORD-NORMALIZED"
    return "EXCERPT-LITERAL" if literal else "EXCERPT-COMPRESSED"


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    rows = extract_displayed(CJ023_ATTEMPT)
    from collections import Counter
    counts: Counter[str] = Counter()
    for span in sorted(rows):
        kind = classify_span(pages, span, rows[span])
        counts[kind] += 1
        if kind in ("EXCERPT-COMPRESSED", "WORD-NORMALIZED"):
            print(f"[{kind}] attributed={sorted(rows[span])} {span[:80]!r}")
    print(f"CJ-023 displayed-span classification (unique spans): {dict(counts)}")
    if counts["EXCERPT-COMPRESSED"] != 2:
        failures.append(f"expected 2 compressed excerpts, got {counts['EXCERPT-COMPRESSED']}")

    resolutions = [
        ("P12 verse line 1 separate", 12, "The golden one is gone from the banquets,"),
        ("P12 verse line 2 separate", 12, "She, beloved of Atimetus,"),
        ("P15 full sentence", 15, "On that very day, I recalled, another terrible thing happened."),
    ]
    for label, page, span in resolutions:
        ok = span in pages[page]
        print(f"resolution {label}: {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(label)

    checks = [
        ("P12 ends with verse line + comma", pages[12].rstrip().endswith("She, beloved of Atimetus,")),
        ("P13 starts with verse question", pages[13].startswith("Rintrah, where has thou hid thy bride?")),
        ("P13 ends 'But one never knew.'", pages[13].rstrip().endswith("But one never knew.")),
        ("P14 starts 'My ears were becoming attuned'", pages[14].startswith("My ears were becoming attuned")),
        ("P14 contains Henry stooped cleanup", "At my sign, Henry stooped and made all clean again." in pages[14]),
        ("P11 contains de Quincey clause", "I did not quite agree with de Quincey that murders in Ireland did not count." in pages[11]),
        ("P76 contains de Quincey sense", "in the de Quincey sense" in pages[76]),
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
        for path in (ADDENDUM, FINDING):
            if not path.exists():
                failures.append(f"missing artifact {path.name}")
                continue
            text = path.read_text(encoding="utf-8")
            for pnum, quote in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text):
                page = int(pnum)
                ok = quote in pages[page]
                if not ok and "..." in quote:
                    ok = quote.split("...")[0] in pages[page]
                if not ok and " / " in quote:
                    ok = all(part in pages[page] for part in quote.split(" / "))
                if not ok or page not in pages:
                    failures.append(f"CJ-090 displayed quote mismatch in {path.name}: P{page} {quote!r}")
                checked += 1
        print(f"\nCJ-090 displayed quote/page checks: {checked} asserted")
        if checked == 0:
            failures.append("no CJ-090 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-090 repair audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
