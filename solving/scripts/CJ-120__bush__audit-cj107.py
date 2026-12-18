#!/usr/bin/env python3
"""CJ-120 (bush): independent audit of ram's merged CJ-107 Page 76 screen.

Read-only.  This script does not import or execute the CJ-107 author script.
It independently parses all 100 printed pages, reproduces the five declared
literal-family censuses and empty non-self pool, checks the Page 75 control,
and audits every curly-quoted display in the original CJ-107 attempt, finding,
and session log.  Exact displays and explicitly ellipsized displays are
reported separately; ellipsized displays must resolve to ordered literal
source fragments on the stated page.  The author's two SPANS literals are
also checked by parsing (not executing) the author's script with ast.

Run from any directory:
    python3 solving/scripts/CJ-120__bush__audit-cj107.py

Exit 0 means every check passed.  This mechanical audit does not prove that
Page 76 has no predecessor and does not evaluate any new candidate family.
"""

from __future__ import annotations

import ast
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
EXPECTED_SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
ATTEMPT = ROOT / "solving/attempts/CJ-107__ram__20261217.md"
FINDING = ROOT / "solving/findings/CJ-107__ram__p76-screen.md"
HISTORY = ROOT / "solving/history/20261217__ram__CJ-107.md"
AUTHOR_SCRIPT = ROOT / "solving/scripts/CJ-107__ram__p76-screen.py"

OPENING = (
    "Looking over at the sly sideways smile which seemed to fill all the "
    "foreground opposite me, I could not help recalling old Lord Pentarry "
    "and his minion."
)
CONTROL_TAIL = (
    "the blight on the May, or on the delight that is as wide-eyed as a marigold."
)

# Every distinct curly-quoted display in the three original prose artifacts,
# mapped to the printed page whose source wording it displays or mentions.
# Generic words in the attempt's Limitations paragraph are term mentions on
# Page 76, not new candidate families and not a widened screen.
DISPLAY_PAGE = {
    OPENING: 76,
    OPENING[:-1]: 76,
    "Looking over at the sly sideways smile which seemed to fill all the foreground opposite me": 76,
    "the sly sideways smile… all the foreground opposite me": 76,
    "sly sideways smile… foreground opposite me": 76,
    "the sly sideways smile": 76,
    "old Lord Pentarry and his minion": 76,
    "I could not help recalling": 76,
    "wiping the billhook on his smalls, over the welter that had once been so incomparable a lieutenant": 76,
    "sideways smile": 76,
    "foreground opposite": 76,
    "Looking over at…": 76,
    "smile": 76,
    "opposite": 76,
    "foreground": 76,
    "…the blight on the May, or on the delight that is as wide-eyed as a marigold.": 75,
    "as wide-eyed as a marigold.": 75,
}

failures: list[str] = []
checks = 0


def check(ok: bool, message: str) -> None:
    global checks
    checks += 1
    if not ok:
        failures.append(message)


def load_pages() -> dict[int, str]:
    """Line-parser implementation independent of the author's re.split parser."""
    raw = SOURCE.read_text(encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    check(digest == EXPECTED_SOURCE_SHA256, f"source SHA256 changed: {digest}")
    collected: dict[int, list[str]] = {}
    current: int | None = None
    for line in raw.splitlines():
        match = re.fullmatch(r"## Page (\d+)", line)
        if match:
            current = int(match.group(1))
            check(current not in collected, f"duplicate Page {current} heading")
            collected[current] = []
        elif current is not None:
            collected[current].append(line)
    check(sorted(collected) == list(range(1, 101)),
          f"page headings are not exactly 1–100: {sorted(collected)}")
    return {number: "\n".join(lines).strip() for number, lines in collected.items()}


def original_prose(path: Path) -> str:
    """Exclude any later signed Verification appendix from the display census."""
    text = path.read_text(encoding="utf-8")
    return re.split(r"(?m)^## Verification\b", text, maxsplit=1)[0]


def ordered_fragments(display: str, body: str) -> tuple[bool, str]:
    """Resolve an ellipsized display to ordered literal source fragments."""
    fragments = [fragment for fragment in display.split("…") if fragment]
    if not fragments:
        return False, ""
    cursor = 0
    start: int | None = None
    end = 0
    for fragment in fragments:
        found = body.find(fragment, cursor)
        if found < 0:
            return False, ""
        if start is None:
            start = found
        end = found + len(fragment)
        cursor = end
    assert start is not None
    return True, body[start:end]


def audit_displays(pages: dict[int, str]) -> None:
    totals: Counter[str] = Counter()
    for label, path in (("attempt", ATTEMPT), ("finding", FINDING), ("history", HISTORY)):
        prose = original_prose(path)
        displays = re.findall(r"“([^”]+)”", prose)
        check(bool(displays), f"no curly-quoted displays extracted from {label}")
        local: Counter[str] = Counter()
        unmapped = sorted({display for display in displays if display not in DISPLAY_PAGE})
        check(not unmapped, f"unmapped {label} displays: {unmapped}")
        for display in displays:
            if display not in DISPLAY_PAGE:
                continue
            page = DISPLAY_PAGE[display]
            body = pages[page]
            if display in body:
                local["exact"] += 1
                totals["exact"] += 1
            elif "…" in display:
                resolved, source_span = ordered_fragments(display, body)
                check(resolved, f"{label} Page {page} ellipsized display does not resolve: {display}")
                if resolved:
                    local["ellipsized-resolved"] += 1
                    totals["ellipsized-resolved"] += 1
                    print(f"RESOLVED {label} Page {page}: {display}  =>  {source_span}")
            else:
                check(False, f"{label} Page {page} display is not literal: {display}")
        print(f"{label} displays: {dict(local)} (total {sum(local.values())})")
    check(totals["exact"] > 0, "no exact displays found")
    check(totals["ellipsized-resolved"] > 0, "no ellipsized displays found; extraction may be incomplete")
    print(f"all prose displays: {dict(totals)} (total {sum(totals.values())})")


def audit_author_spans(pages: dict[int, str]) -> None:
    """Literal-check the author's SPANS without importing/executing his script."""
    tree = ast.parse(AUTHOR_SCRIPT.read_text(encoding="utf-8"), filename=str(AUTHOR_SCRIPT))
    span_values: list[tuple[int, str]] | None = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "SPANS" for target in node.targets
        ):
            span_values = ast.literal_eval(node.value)
            break
    check(span_values is not None, "author SPANS assignment not found")
    if span_values is None:
        return
    check(len(span_values) == 2, f"author SPANS count changed: {len(span_values)}")
    for page, span in span_values:
        check(span in pages[page], f"author SPANS Page {page} span is not literal")
    print(f"author SPANS parsed without execution: {len(span_values)} literal spans checked")


def main() -> int:
    pages = load_pages()

    declared = {
        "PENTARRY": "pentarry",
        "MINION": "minion",
        "sideways smile": "sideways smile",
        "BILLHOOK": "billhook",
        "foreground opposite": "foreground opposite",
    }
    census = {
        name: [page for page, body in pages.items() if needle in body.casefold()]
        for name, needle in declared.items()
    }
    for name, hits in census.items():
        check(hits == [76], f"declared family {name} hits {hits}, expected [76]")
    pool = sorted({page for hits in census.values() for page in hits} - {76})
    check(pool == [], f"non-self candidate pool is not empty: {pool}")
    print("declared censuses:", census)
    print("non-self candidate pool:", pool or "empty")

    # Sensitivity check for the three single-word families: whole-word matching
    # must not change the reported Page-76-only result.
    for name, needle in (("PENTARRY", "pentarry"), ("MINION", "minion"), ("BILLHOOK", "billhook")):
        pattern = rf"(?<![A-Za-z]){re.escape(needle)}(?![A-Za-z])"
        whole_word = [page for page, body in pages.items() if re.search(pattern, body, re.I)]
        check(whole_word == census[name], f"whole-word sensitivity differs for {name}: {whole_word}")

    check(pages[76].startswith(OPENING), "Page 76 does not start with the displayed opening")
    check(pages[75].endswith(CONTROL_TAIL), "Page 75 does not end with the displayed control tail")
    for term in ("pentarry", "minion", "sideways smile", "billhook", "foreground opposite", "smile", "companion"):
        check(term not in pages[75].casefold(), f"Page 75 control unexpectedly contains {term!r}")
    check("I could not help recalling old Lord Pentarry and his minion." in pages[76],
          "Page 76 recall framing is not literal")
    check("he had said" in pages[76] and "as he stood wiping the billhook" in pages[76],
          "Page 76 recalled-scene framing is not literal")

    attempt = original_prose(ATTEMPT)
    opening_match = re.search(r"^Page 76 opens: “([^”]+)”", attempt, re.M)
    check(opening_match is not None, "attempt opening display not found")
    if opening_match:
        check(opening_match.group(1) == OPENING, "attempt opening display changed")
        check(pages[76].startswith(opening_match.group(1)), "attempt opening is not a Page 76 prefix")

    audit_displays(pages)
    audit_author_spans(pages)

    if failures:
        print(f"FAIL: {len(failures)} of {checks} checks failed")
        for failure in failures:
            print(" -", failure)
        return 1
    print(f"PASS: {checks} checks; 100 pages, five declared censuses, empty pool, "
          "Page 75 control, all original prose displays, and author SPANS reproduced")
    return 0


if __name__ == "__main__":
    sys.exit(main())
