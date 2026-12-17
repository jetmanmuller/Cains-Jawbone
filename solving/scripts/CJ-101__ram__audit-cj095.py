#!/usr/bin/env python3
"""CJ-101 verification audit of CJ-095 predecessor screens (independent).

Re-derived from Cains_Jawbone_full_text.md only (lion's script not imported):
(1) whole-book case-insensitive censuses for CJ-095's headline terms;
(2) every curly-quoted span displayed in CJ-095's finding checked as a
literal substring somewhere in the book (display integrity), with the
load-bearing spans also checked on their named pages; (3) position fact for
the Page 36 trial-deadline sentence (lion's "Page 36 ends" wording checked
against the actual position). With --check, also verifies every
page-attributed displayed quote in the CJ-101 verification finding.
Run from the repository root:
    python3 solving/scripts/CJ-101__ram__audit-cj095.py [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING95 = ROOT / "solving/findings/CJ-095__lion__antecedent-screen.md"
MY_FINDING = ROOT / "solving/findings/CJ-101__ram__verify-cj095.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

EXPECTED = {
    "drapery": [71], "religious": [71], "midnight": [71],
    "success": [60, 71],
    "monk": [65], "priest": [49], "pilgrim": [61], "holy": [95], "saint": [94],
    "chapel": [68], "convent": [90],
    "deceased": [84], "know each other": [84], "waspish": [84],
    "barbara": [84], "kismet": [84], "blind sailor": [84],
    "dagenham": [84], "oast-house": [84],
    "tawny": [41, 84], "amber": [37],
    "introduced": [29, 36, 53, 89],
    "by night": [], "till morning": [], "veil": [51],
}

NAMED = [
    (71, "But next day that religious fellow’s head drapery, if I might thus unscientifically express myself, showed signs, it seemed to me, after that initial success, of failing. I would give it till midnight."),
    (84, "I wish she would tell me more. I wish she would give me some hint as to why the deceased wished us to know each other."),
    (41, "not actually, if I could trust myself, there"),
    (60, "my inevitable heliographic record of success"),
    (36, "on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him. I would give him another day"),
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

    for term, exp in EXPECTED.items():
        got = [n for n in range(1, 101) if term in pages[n].lower()]
        mark = "OK" if got == exp else "DIFFERS"
        print(f"census {term!r}: got={got} lion-claimed={exp} [{mark}]")
        if got != exp:
            failures.append(f"census {term!r}: got {got}, expected {exp}")

    for page, span in NAMED:
        ok = span in pages[page]
        print(f"named P{page} span literal: {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(f"P{page} named span missing")

    s36 = NAMED[-1][1]
    pos = pages[36].find(s36)
    print(f"P36 trial-deadline sentence position: start={pos} of {len(pages[36])} chars "
          f"({'near page start, NOT at page end' if pos < len(pages[36]) - 300 else 'near end'})")

    displayed = FINDING95.read_text(encoding="utf-8")
    spans = sorted(set(re.findall(r"“([^”]+)”", displayed)))

    def norm(s: str) -> str:
        return re.sub(r"\s+", " ", s.replace("*", "")).strip()

    def anywhere(s: str) -> bool:
        return any(s in pages[n] for n in range(1, 101))

    cats = {"VERBATIM": [], "ELLIPSIZED": [], "NORMALIZED": [], "OTHER": []}
    for s in spans:
        n = norm(s)
        if anywhere(n):
            cats["VERBATIM"].append(s)
        elif "…" in n and (anywhere(n.split("…")[0].strip())
                            or anywhere(n.split("…")[0].strip().replace("'", "’"))):
            cats["ELLIPSIZED"].append(s)
        elif "supplies page" in n.lower():
            cats.setdefault("AUTHOR-LABEL", []).append(s)  # lion's own lead label, not a source quote
        elif any(n.lower() == pages[p].lower()[i:i + len(n)] for p in range(1, 101) for i in [pages[p].lower().find(n.lower())] if i >= 0):
            cats["NORMALIZED"].append(s)
        elif any(n.replace("'", "’") in pages[p] for p in range(1, 101)):
            cats["NORMALIZED"].append(s)
        else:
            cats["OTHER"].append(s)
    print(f"CJ-095 displayed curly spans: {len(spans)} unique; classification: "
          + ", ".join(f"{k}={len(v)}" for k, v in cats.items()))
    for s in cats["ELLIPSIZED"]:
        print(f"  ELLIPSIZED (prefix literal): {norm(s)[:70]!r}")
    for s in cats["NORMALIZED"]:
        print(f"  NORMALIZED (case/apostrophe): {norm(s)[:70]!r}")
    for s in cats["OTHER"]:
        failures.append(f"CJ-095 displayed span unaccounted: {s!r}")

    if "--check" in sys.argv:
        text = MY_FINDING.read_text(encoding="utf-8")
        rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
        for page, quote in rows:
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-101 displayed quote mismatch: P{page} {quote!r}")
        print(f"\nCJ-101 displayed quote/page checks: {len(rows)} asserted")
        if not rows:
            failures.append("no CJ-101 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-101 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
