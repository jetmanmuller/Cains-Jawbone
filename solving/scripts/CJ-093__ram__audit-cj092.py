#!/usr/bin/env python3
"""CJ-093 verification audit of CJ-092 Pages 76-100 census (independent).

Re-derived from Cains_Jawbone_full_text.md only (bull's script not imported):
(1) per-page curly/straight delimiter counts and page-local paired spans for
printed Pages 76-100, compared as displayed against CJ-092's finding table
(span strings and bull's [start,end) offsets); (2) the nine framing phrases
the proposed context labels rest on. With --check, also verifies every
page-attributed displayed quote in the CJ-093 finding.
Run from the repository root:
    python3 solving/scripts/CJ-093__ram__audit-cj092.py [--check] [finding-path]
The optional finding-path defaults to solving/findings/CJ-092__bull__quote-inventory.md
(on main after CJ-092 merges; a branch-tip copy may be passed before that).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DEFAULT_FINDING = ROOT / "solving/findings/CJ-092__bull__quote-inventory.md"
MY_FINDING = ROOT / "solving/findings/CJ-093__ram__verify-cj092.md"
VERBS = r"(?:opens|closes|says|ends|describes|mentions|begins|starts|contains)"

FRAMING = {
    76: ["I could not help recalling old Lord Pentarry and his minion.", "he had said"],
    80: ["I wanted to do my best for this hopeful newcomer.", "I said."],
    89: ["I asked.", "he answered."],
    96: ["The whole business reminds me of the time", "the Padre said to me",
         "I had been reading him my Ode on the Intimations of Immorality in Early Childhood."],
}
BLOCK = range(76, 101)


def parse_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    if [int(h.group(1)) for h in heads] != list(range(1, 101)):
        raise SystemExit("expected exactly printed Pages 1-100 in order")
    return {
        int(h.group(1)): text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, h in enumerate(heads)
    }


def paired_spans(body: str) -> list[tuple[int, int, str]]:
    spans, i = [], 0
    while True:
        o = body.find("“", i)
        if o == -1:
            return spans
        c = body.find("”", o + 1)
        if c == -1:
            return spans
        spans.append((o, c + 1, body[o:c + 1]))
        i = c + 1


def displayed_rows(path: Path) -> dict[int, tuple[list[str], list[tuple[int, int]]]]:
    text = path.read_text(encoding="utf-8")
    rows = {}
    for page in BLOCK:
        m = re.search(rf"^\|\s*{page}\s*\|[^|]*\|[^|]*\|[^|]*\|\s*(.*?)\s*\|\s*(.*?)\s*\|", text, re.MULTILINE)
        if not m:
            raise SystemExit(f"CJ-092 table row for Page {page} not found")
        spans = [] if m.group(1) == "—" else [s.strip() for s in m.group(1).split(";")]
        offsets = [] if m.group(2) == "—" else [(int(a), int(b)) for a, b in re.findall(r"\[(\d+),(\d+)\)", m.group(2))]
        rows[page] = (spans, offsets)
    return rows


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    finding_path = Path(args[0]) if args else DEFAULT_FINDING
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = []

    shown = displayed_rows(finding_path)
    total = 0
    for page in BLOCK:
        body = pages[page]
        got = paired_spans(body)
        counts = (body.count("“"), body.count("”"), body.count('"'))
        exp_spans, exp_offsets = shown[page]
        got_spans = [s for _, _, s in got]
        got_offsets = [(a, b) for a, b, _ in got]
        total += len(got_spans)
        if got_spans != exp_spans or got_offsets != exp_offsets:
            failures.append(f"P{page} span/offset mismatch: source={got_spans} {got_offsets} displayed={exp_spans} {exp_offsets}")
        if counts[0] != counts[1] or counts[2] != 0 or counts[0] != len(got_spans):
            failures.append(f"P{page} unexpected delimiter counts {counts}")
    print(f"Pages 76-100 source paired spans: {total} (CJ-092 displayed table compared per page)")

    for page, phrases in FRAMING.items():
        for phrase in phrases:
            ok = phrase in pages[page]
            print(f"P{page} framing {phrase[:60]!r}: {'OK' if ok else 'FAIL'}")
            if not ok:
                failures.append(f"P{page} framing missing: {phrase!r}")

    if "--check" in sys.argv:
        text = MY_FINDING.read_text(encoding="utf-8")
        rows = [(int(p), q) for p, q in re.findall(rf"\bP(\d+)(?:\s+{VERBS})?:?\s*`([^`]+)`", text)]
        for page, quote in rows:
            if page not in pages or quote not in pages[page]:
                failures.append(f"CJ-093 displayed quote mismatch: P{page} {quote!r}")
        print(f"\nCJ-093 displayed quote/page checks: {len(rows)} asserted")
        if not rows:
            failures.append("no CJ-093 displayed quotes found")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("\nAll CJ-093 audit assertions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
