#!/usr/bin/env python3
"""CJ-070 verse-boundary index and continuation screen.

Mechanically classifies every printed page of Cains_Jawbone_full_text.md by the
typographic form of its boundaries, then lists the candidate continuations that
form-class alone generates.

Classes (derived only from the repository transcription):

  verse-page      page contains at least one indented verse/quotation line
                  (a line beginning with four or more spaces after the page body)
  verse-tail      page's last non-empty line is visibly mid-verse: the last text
                  block contains an indented line and does not end with terminal
                  punctuation . ! ? ”
  verse-head      page's first text block begins with a flush (unindented) line and
                  continues with at least one indented line, i.e. the page opens
                  inside a verse quotation whose first line lost its indent
  single-line-head  page's first text block is a single short line followed by a
                  blank-line-separated prose block, i.e. a leftover verse line
                  followed by narrative
  prose-tail      page's last text block is unindented prose and does not end with
                  terminal punctuation (mid-sentence break)
  lower-head      page opens with a lowercase word (mid-sentence break)
  plain           none of the above

Usage (repository root):
    python3 solving/scripts/CJ-070__lion__verse-boundary-index.py          # audit
    python3 solving/scripts/CJ-070__lion__verse-boundary-index.py --write  # + dossier

The audit checks: page count/order, the classification counts the finding states,
and every quote the finding displays. It does not score or retain any adjacency;
candidate pairs are listed so a human/agent reviewer can assess semantics.
Exit 0 means every mechanical check passed.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
OUT = ROOT / "solving/findings/CJ-070__lion__verse-boundary-index.txt"

TERMINAL = ".!?”"

# Seams already on record in the repository (accepted ledger rows or retained
# rivals). Listed so the dossier shows which of the mechanically generated pairs
# have been assessed before; this script does not judge them.
ON_RECORD = {
    (12, 13): "accepted AF-CJ-027 (Possible)",
    (23, 87): "accepted AF-CJ-029 (Possible)",
    (23, 24): "rival to AF-CJ-029, unretained",
    (86, 87): "rival, unretained (CJ-031/CJ-063)",
    (86, 24): "rival, unretained (CJ-031/CJ-063)",
    (41, 93): "accepted AF-CJ-042 (Possible)",
    (49, 50): "accepted AF-CJ-044 (Possible)",
}

# Every quote the finding displays, by printed page. Verified literally below.
QUOTES = {
    12: ["The golden one is gone from the banquets,", "She, beloved of Atimetus,"],
    13: ["Rintrah, where has thou hid thy bride?", "Weeps she in desert shades?", "Ocalythron."],
    23: ["But rum alone’s the tipple, and the heart’s delight", "I think wistfully of the poet’s lines:"],
    41: ["But M’Cullough ‘e wanted cabins with marble", "Social Hall"],
    49: ["Bring Palamabron, horned priest, skipping upon", "And silent Elynittria, the silver-bowed queen,"],
    42: ["Just broken to twine round they harp-strings, as if", "Were now raging to torture the desert!"],
    50: ["The swallow, the bright Homonoea."],
    86: ["But we have all bent low and low and kissed the", "quiet feet"],
    87: ["Of the old bold mate of Henry Morgan."],
    92: ["Yet now my heart leaps, O beloved!", "On they gracious gold hair, and those lilies still", "living and blue"],
    93: ["And pipes for closets all over, and cutting the frames", "too light,"],
    24: ["Of Cathleen, the daughter of Houlihan."],
    66: ["the solemn old Hall, hung round with"],
    67: ["the darker works of Beardsley and Felicien Rops", "the Head, as we called him"],
    73: ["the little airless secret rooms hung round with"],
    74: ["photographs of young and laughing athletes", "the Head, as we called him"],
}

failures: list[str] = []


def check(ok: bool, msg: str) -> bool:
    if not ok:
        failures.append(msg)
    return ok


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def load_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(list(pages) == list(range(1, 101)), f"page headings not Pages 1-100 (got {len(pages)})")
    return pages


def blocks(body: str) -> list[str]:
    """Text blocks, raw (leading indentation preserved so verse form survives)."""
    return [b for b in re.split(r"\n\s*\n", body.strip()) if b.strip()]


def indented(page: str) -> list[str]:
    return [line for line in page.splitlines() if line.startswith("    ")]


def classify(pages: dict[int, str]) -> dict[str, list[int]]:
    verse_pages, verse_tail, verse_head, single_head, prose_tail, lower_head = (
        [],
        [],
        [],
        [],
        [],
        [],
    )
    for n in sorted(pages):
        page = pages[n]
        bs = blocks(page)
        if indented(page):
            verse_pages.append(n)
        last_raw = bs[-1]
        last = last_raw.strip()
        first = bs[0].strip()
        if last and last[-1] not in TERMINAL:
            if last_raw.startswith("    ") or indented(last_raw):
                verse_tail.append(n)
            else:
                prose_tail.append(n)
        first_lines = first.splitlines()
        if (
            len(first_lines) >= 2
            and not first_lines[0].startswith("    ")
            and any(line.startswith("    ") for line in first_lines[1:])
        ):
            verse_head.append(n)
        if "\n" not in first and len(bs) > 1 and len(first) < 90:
            single_head.append(n)
        if page[:1].islower():
            lower_head.append(n)
    return {
        "verse-page": verse_pages,
        "verse-tail": verse_tail,
        "verse-head": verse_head,
        "single-line-head": single_head,
        "prose-tail": prose_tail,
        "lower-head": lower_head,
    }


def main() -> int:
    pages = load_pages()
    cls = classify(pages)

    expected = {
        "verse-page": [12, 13, 23, 41, 42, 49, 86, 92, 93],
        "verse-tail": [12, 23, 41, 49, 86, 92],
        "verse-head": [13, 42, 93],
        "single-line-head": [24, 50, 87],
        "prose-tail": [66, 73],
        "lower-head": [67, 74],
    }
    for key, want in expected.items():
        check(cls[key] == want, f"{key}: expected {want}, derived {cls[key]}")

    # indented-line census and class closure
    ind_lines = {n: indented(page) for n, page in pages.items()}
    total_ind = sum(len(v) for v in ind_lines.values())
    check(total_ind == 25, f"expected 25 indented verse lines, found {total_ind}")
    check(
        sorted(set(cls["verse-tail"]) | set(cls["verse-head"])) == cls["verse-page"],
        "verse pages are not exactly the union of mid-verse tails and mid-verse heads",
    )

    # quote checks
    quote_total = 0
    for page, quotes in QUOTES.items():
        if not check(page in pages, f"quote page {page} outside 1-100"):
            continue
        for q in quotes:
            quote_total += 1
            check(
                norm(q) in norm(pages[page]),
                f"quote not found on printed Page {page}: {q!r}",
            )

    # every accepted seam must be generated by the class screen
    heads = cls["verse-head"] + cls["single-line-head"]
    for (a, b), status in ON_RECORD.items():
        if a in cls["verse-tail"]:
            check(b in heads, f"on-record pair {a}->{b} is not in the class-generated target set")
            check((a, b) in ON_RECORD, f"on-record pair {a}->{b} missing from map")

    # dossier
    lines: list[str] = []
    add = lines.append
    add("CJ-070 verse-boundary index — mechanically derived from Cains_Jawbone_full_text.md")
    add("=" * 78)
    for key in ("verse-page", "verse-tail", "verse-head", "single-line-head", "prose-tail", "lower-head"):
        add(f"{key:<17} n={len(cls[key]):<3} {cls[key]}")
    add("")
    add("Verse-continuing tails (last line visibly mid-verse):")
    for n in cls["verse-tail"]:
        add(f"  P{n}: {blocks(pages[n])[-1].strip()!r}")
    add("")
    add("Verse-opening pages (de-indented first verse line, or leftover single line):")
    for n in heads:
        add(f"  P{n}: {blocks(pages[n])[0].strip()!r}")
    add("")
    add("Class-generated candidate matrix (no pair is retained by this script):")
    add(f"{'tail':>5} {'head':>5}  {'on record':<34} tail last line / head first line")
    for a in cls["verse-tail"]:
        for b in heads:
            status = ON_RECORD.get((a, b), "—")
            add(
                f"{a:>5} {b:>5}  {status:<34} "
                f"{norm(blocks(pages[a])[-1])[-40:]!r} / {norm(blocks(pages[b])[0])[:40]!r}"
            )
    add("")
    add("Mid-sentence prose class (mechanical; retains no edge):")
    for a in cls["prose-tail"]:
        add(f"  tail P{a}: …{norm(pages[a])[-60:]!r}")
    for b in cls["lower-head"]:
        add(f"  head P{b}: {norm(pages[b])[:60]!r}…")
    add("")
    add(f"pairs generated: {len(cls['verse-tail']) * len(heads)}; "
        f"on record: {sum(1 for a in cls['verse-tail'] for b in heads if (a, b) in ON_RECORD)}")

    dossier = "\n".join(lines) + "\n"
    if "--write" in sys.argv:
        OUT.write_text(dossier, encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}")

    print(
        f"pages={len(pages)} verse-pages={len(cls['verse-page'])} tails={len(cls['verse-tail'])} "
        f"heads={len(heads)} indented_lines={total_ind} quote_spans={quote_total}"
    )
    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: page order, class counts, quote spans and on-record membership")
    return 0


if __name__ == "__main__":
    sys.exit(main())
