#!/usr/bin/env python3
"""Reproduce CJ-075's bounded Page 92 verse-candidate set and quote checks.

Reads only the repository transcription. It derives the six target openings
from the AF-CJ-070 indentation classes and reports the two lower-case prose
openings as a bounded non-verse comparison. It does not infer or retain edges.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

# Exact excerpts displayed in the attempt/finding, grouped by printed page.
QUOTES = {
    13: ["Rintrah, where has thou hid thy bride?", "Weeps she in desert shades?", "Ocalythron."],
    24: ["Of Cathleen, the daughter of Houlihan."],
    42: ["Just broken to twine round they harp-strings, as if", "no wild beat", "Were now raging to torture the desert!"],
    50: ["The swallow, the bright Homonoea."],
    67: ["the darker works of Beardsley and Felicien Rops", "the Head, as we called him"],
    74: ["photographs of young and laughing athletes", "the Head, as we called him"],
    87: ["Of the old bold mate of Henry Morgan."],
    92: ["I felt perhaps sillily ready for some sort of cardiac revelation, or revaluation at least.",
         "Yet now my heart leaps, O beloved!", "God’s child with his dew",
         "On they gracious gold hair, and those lilies still", "living and blue"],
    93: ["And pipes for closets all over, and cutting the frames", "too light,",
         "But M’Cullough he died in the sixties, and---well,",
         "I’m dying to-night. . . .",
         "Had not the author of Wails of a Tayside Inn said of them that they were the living poems"],
}


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def load_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    pieces = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(n): body.strip() for n, body in zip(pieces[1::2], pieces[2::2])}
    assert list(pages) == list(range(1, 101)), f"expected printed Pages 1–100, got {len(pages)}"
    return pages


def blocks(body: str) -> list[str]:
    return [b for b in re.split(r"\n\s*\n", body.strip()) if b.strip()]


def classes(pages: dict[int, str]) -> tuple[list[int], list[int], list[int]]:
    tails, verse_heads, single_heads, lower_heads = [], [], [], []
    for n, body in pages.items():
        bs = blocks(body)
        last_raw = bs[-1]
        last = last_raw.strip()
        if last and last[-1] not in ".!?”" and (last_raw.startswith("    ") or any(
            line.startswith("    ") for line in last_raw.splitlines()
        )):
            tails.append(n)
        first = bs[0]
        lines = first.splitlines()
        if len(lines) >= 2 and not lines[0].startswith("    ") and any(
            line.startswith("    ") for line in lines[1:]
        ):
            verse_heads.append(n)
        if "\n" not in first and len(bs) > 1 and len(first.strip()) < 90:
            single_heads.append(n)
        if body[:1].islower():
            lower_heads.append(n)
    return tails, verse_heads + single_heads, lower_heads


def main() -> None:
    pages = load_pages()
    tails, verse_openings, prose_openings = classes(pages)
    assert 92 in tails, f"Page 92 not derived as a mid-verse tail: {tails}"
    assert verse_openings == [13, 42, 93, 24, 50, 87], verse_openings
    assert prose_openings == [67, 74], prose_openings
    assert set(QUOTES).issubset(pages)

    quote_count = 0
    for n, excerpts in QUOTES.items():
        body = norm(pages[n])
        for excerpt in excerpts:
            quote_count += 1
            assert norm(excerpt) in body, f"quote missing on printed Page {n}: {excerpt!r}"

    print(f"pages={len(pages)} Page92_mid_verse_tail=yes")
    print("verse-opening candidates=" + ",".join(map(str, verse_openings)))
    print("lowercase prose openings=" + ",".join(map(str, prose_openings)))
    print("generated Page92 verse pairs=" + ",".join(f"92->{n}" for n in verse_openings))
    print(f"literal_quote_checks={quote_count}")
    print("PASS: classes, candidate set, page headings and displayed excerpts")


if __name__ == "__main__":
    main()
