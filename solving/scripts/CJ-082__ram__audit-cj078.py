#!/usr/bin/env python3
"""CJ-082 verification audit of CJ-078 Pages 38/46 (independent re-derivation).

Re-derived from Cains_Jawbone_full_text.md only (twin's script not imported):
(1) extract page-local paired curly double-quote spans on printed Pages 38
and 46 and compare them, as displayed, with the span cells in CJ-078's
finding table; (2) verify the framing phrases each proposed label rests on;
(3) per-page delimiter counts for the two pages. With --check, also verifies
every page-attributed displayed quote in the CJ-082 finding.
Run from the repository root:
    python3 solving/scripts/CJ-082__ram__audit-cj078.py
    python3 solving/scripts/CJ-082__ram__audit-cj078.py --check
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
CJ078_FINDING = ROOT / "solving/findings/CJ-078__twin__quote-inventory.md"
MY_FINDING = ROOT / "solving/findings/CJ-082__ram__verify-cj078.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|frame|frames|contains)"

FRAMING = {
    38: ["I cried softly", "as I stabbed once"],
    46: ["said to her, out of a book", "says the murderous doctor"],
}


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def paired_spans(body: str) -> list[str]:
    spans, i = [], 0
    while True:
        o = body.find("“", i)
        if o == -1:
            return spans
        c = body.find("”", o + 1)
        if c == -1:
            return spans
        spans.append(body[o:c + 1])
        i = c + 1


def displayed_table_spans(path: Path, page: int) -> list[str]:
    text = path.read_text(encoding="utf-8")
    m = re.search(rf"^\|\s*{page}\s*\|[^|]*\|[^|]*\|[^|]*\|\s*(.*?)\s*\|", text, re.MULTILINE)
    if not m or m.group(1) in ("", "—"):
        return []
    return [s.strip() for s in m.group(1).split(";")]


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    for page in (38, 46):
        body = pages[page]
        got = paired_spans(body)
        shown = displayed_table_spans(CJ078_FINDING, page)
        print(f"P{page}: source paired spans={got}")
        print(f"P{page}: CJ-078 displayed spans={shown}")
        if got != shown:
            failures.append(f"P{page} displayed/source span mismatch")
        counts = (body.count("“"), body.count("”"), body.count('"'))
        print(f"P{page}: opening/closing/straight counts={counts}")
        if counts[0] != counts[1] or counts[2] != 0:
            failures.append(f"P{page} unexpected delimiter counts {counts}")
        for phrase in FRAMING[page]:
            ok = phrase in body
            print(f"P{page} framing {phrase!r}: {'OK' if ok else 'FAIL'}")
            if not ok:
                failures.append(f"P{page} framing missing: {phrase!r}")

    if "--check" in sys.argv:
        text = MY_FINDING.read_text(encoding="utf-8")
        rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
        for page, quote in rows:
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-082 displayed quote mismatch: P{page} {quote!r}")
        print(f"\nCJ-082 displayed quote/page checks: {len(rows)} asserted")
        if not rows:
            failures.append("no CJ-082 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-082 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
