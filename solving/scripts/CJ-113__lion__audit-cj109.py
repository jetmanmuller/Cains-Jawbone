#!/usr/bin/env python3
"""CJ-113 independent audit of the merged CJ-109 Page 56 antecedent screen.

Re-derives the censuses from the primary source (the CJ-109 script is not imported),
asserts the two displayed spans, and adds three checks the original screen did not run:
a widened 'silk'/'mill' census, a census of Page 56's other distinctive tokens, and a
scan for any page whose printed text *ends* on a syntactic lead-in that Page 56's opening
could complete.

Usage (repository root): python3 solving/scripts/CJ-113__lion__audit-cj109.py
Exit 0 means every census, both displayed spans and all three added checks reproduce.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

OPENING = "It was just when the girl from the Asolo silk mills contended that morning was."
CONTROL_TAIL = "It had been a pretty smell."

failures: list[str] = []


def check(ok: bool, msg: str) -> None:
    if not ok:
        failures.append(msg)


def load() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(list(pages) == list(range(1, 101)), f"page headings not 1-100 (got {len(pages)})")
    return pages


def pages_with(pages: dict[int, str], pattern: str) -> list[int]:
    return [n for n in sorted(pages) if re.search(pattern, pages[n], re.I)]


def main() -> int:
    pages = load()

    # 1. the screen's declared families
    declared = {
        "ASOLO": r"asolo",
        "silk mills": r"silk mills",
        "silk mill": r"silk mill",
    }
    census = {name: pages_with(pages, pat) for name, pat in declared.items()}
    for name, hits in census.items():
        check(hits == [56], f"declared family {name!r} hits {hits}, expected [56]")
    pool = sorted({n for hits in census.values() for n in hits} - {56})
    check(pool == [], f"candidate pool not empty: {pool}")

    # 2. displayed spans and the control tail
    check(OPENING in pages[56], "Page 56 opening sentence is not literal")
    check(CONTROL_TAIL in pages[55], "control span not literal on Page 55")
    check(pages[55].endswith(CONTROL_TAIL), "printed Page 55 does not end on the control sentence")

    # 3. added check A: widened census (whole-word 'silk', whole-word 'mill')
    silk = pages_with(pages, r"\bsilk\b|\bsilken\b|\bsilks\b")
    mill = pages_with(pages, r"\bmill\b|\bmills\b")
    check(silk == [56], f"widened 'silk' census hits {silk}, expected [56]")
    check(55 in mill and 56 in mill, f"widened 'mill' census {mill} should include Pages 55 and 56")
    old_mill = re.search(r"[^.]{0,60}Old Mill at Bramley[^.]{0,40}", pages[55])
    check(old_mill is not None, "Page 55's 'Old Mill at Bramley' near-miss not found")

    # 4. added check B: Page 56's other distinctive tokens
    distinct = {t: pages_with(pages, t) for t in
                (r"contended", r"it was just", r"just when", r"morning was", r"asolo")}
    for token, hits in distinct.items():
        check(hits == [56], f"token {token!r} hits {hits}, expected [56]")
    generic = pages_with(pages, r"that morning")
    check(56 in generic and len(generic) > 1,
          f"'that morning' should be generic but include 56; hits {generic}")

    # 5. added check C: does any page END on a lead-in Page 56's opening could complete?
    leads = [n for n in sorted(pages) if re.search(r"(just|when|was)\s*$", pages[n][-70:].rstrip())]
    check(leads == [], f"pages ending on a syntactic lead-in: {leads}")

    print("declared families:", census)
    print("candidate pool:", pool or "empty")
    print("widened 'silk':", silk, "| widened 'mill':", mill)
    print("Page 56 tokens:", distinct, "| 'that morning':", generic)
    print("pages ending on just/when/was:", leads or "none")

    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: declared censuses, empty pool, both displayed spans, the widened silk/mill census, "
          "Page 56's distinctive tokens and the lead-in scan all reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
