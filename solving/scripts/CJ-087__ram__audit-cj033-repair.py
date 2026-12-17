#!/usr/bin/env python3
"""CJ-087 repair audit: display-derived quote audit of CJ-033 + re-derivation.

Re-derived from Cains_Jawbone_full_text.md only (zoe/charlie scripts are not
imported): (1) every backticked span attributed to a printed page in CJ-033's
attempt/finding is extracted as DISPLAYED and classified literal (exact
substring of that page) vs ellipsized (contains "...": prefix before the
ellipsis must be literal, and the source continuation is printed); unattributed
backticked spans are listed separately; (2) boundary facts for Pages 30/31/32;
(3) whole-book census of the seam phrases. With --check, also verifies every
displayed quote in the CJ-080-style CJ-087 addendum/finding.
Run from the repository root:
    python3 solving/scripts/CJ-087__ram__audit-cj033-repair.py
    python3 solving/scripts/CJ-087__ram__audit-cj033-repair.py --check
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
CJ033_ATTEMPT = ROOT / "solving/attempts/CJ-033__zoe__20261216.md"
CJ033_FINDING = ROOT / "solving/findings/CJ-033__zoe__pilot-result.md"
ADDENDUM = ROOT / "solving/attempts/CJ-087__ram__20261217.md"
FINDING = ROOT / "solving/findings/CJ-087__ram__repair-cj033.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts)"


# Displayed CJ-033 spans with non-verb attribution lead-ins (attempt seed rows):
SUPPLEMENT_SPANS = [
    (30, "But the leopard’s eyes do not bat a blink."),
    (32, "My job might prove him right"),
    (36, "on the morning after I had introduced him to the person most concerned"),
]

CENSUS = ["similarly impressed", "the others did not seem", "can she be guilty", "do not bat a blink"]


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def attributed_spans(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
    rows += [(int(p), q) for p, q in re.findall(r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", text, re.MULTILINE)]
    return rows


def unattributed_spans(path: Path, attributed: list[tuple[int, str]]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    caps = {q for _, q in attributed}
    return [s for s in re.findall(r"`([^`]+)`", text) if s not in caps]


def classify(pages: dict[int, str], page: int, span: str) -> tuple[str, str]:
    body = pages[page]
    if "..." in span:
        prefix = span.split("...")[0]
        if prefix in body:
            i = body.find(prefix) + len(prefix)
            return "ELLIPSIZED", body[i:i + 70].replace("\n", " ")
        return "ELLIPSIZED-BADPREFIX", ""
    return ("LITERAL", "") if span in body else ("MISMATCH", "")


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    for path in (CJ033_ATTEMPT, CJ033_FINDING):
        if not path.exists():
            print(f"NOTE {path.name} absent (finding may be named differently); skipped")
            continue
        rows = attributed_spans(path)
        seen = {}
        for page, span in rows:
            seen.setdefault((page, span), []).append(page)
        print(f"\n{path.name}: {len(rows)} attributed displayed spans ({len(seen)} unique)")
        for (page, span), _ in sorted(seen.items()):
            kind, cont = classify(pages, page, span)
            print(f"  P{page} [{kind}] {span[:80]!r}" + (f" -> continuation: {cont!r}" if cont else ""))
            if kind in ("MISMATCH", "ELLIPSIZED-BADPREFIX"):
                failures.append(f"{path.name} P{page} {kind}: {span!r}")
        # Three displayed spans whose attributions use non-verb lead-ins
        # ("immediately before it", "its ending", "contains") escape the regex;
        # they are attributed manually here and classified like the rest.
        if "CJ-033__zoe__20261216" in path.name:
            rows = rows + SUPPLEMENT_SPANS
            seen = {}
            for page, span in rows:
                seen.setdefault((page, span), []).append(page)
            print(f"  incl. 3 manually attributed spans: {len(seen)} unique displayed spans")
            for (page, span) in SUPPLEMENT_SPANS:
                kind, cont = classify(pages, page, span)
                print(f"  P{page} [{kind}] (supplement) {span[:80]!r}")
                if kind in ("MISMATCH", "ELLIPSIZED-BADPREFIX"):
                    failures.append(f"{path.name} P{page} {kind}: {span!r}")
        unatt = unattributed_spans(path, rows)
        quote_like = [s for s in unatt if ".md" not in s and "/" not in s]
        print(f"  unattributed backticked spans: {unatt}")
        print(f"  unattributed quote-like spans remaining: {quote_like}")
        if quote_like:
            failures.append(f"{path.name} unattributed quote-like spans: {quote_like}")

    checks = [
        ("P30 ends 'Can she be guilty?'", pages[30].rstrip().endswith("Can she be guilty?")),
        ("P31 starts 'The others did not seem similarly impressed.'",
         pages[31].startswith("The others did not seem similarly impressed.")),
        ("P32 ends 'My job might prove him right.'", pages[32].rstrip().endswith("My job might prove him right.")),
        ("P29 ends drawing-towards-close sentence",
         pages[29].rstrip().endswith("I felt I ought to be drawing towards a close ; but one never knew.")),
        ("P35 starts drawing-towards-close sentence",
         pages[35].startswith("For this time being, Henry was drawing towards a close.")),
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
            for page, quote in attributed_spans(path):
                if page not in pages or quote not in pages[page]:
                    failures.append(f"CJ-087 displayed quote mismatch in {path.name}: P{page} {quote!r}")
                checked += 1
        print(f"\nCJ-087 displayed quote/page checks: {checked} asserted")
        if checked == 0:
            failures.append("no CJ-087 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-087 repair audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
