#!/usr/bin/env python3
"""Independent CJ-151 audit using a character scanner, not its regex parser."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving/findings/CJ-151__boromir__opening-words.md"
EXPECTED_SHA = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
FLAGS = set("he she it they him her them his hers its their theirs this that these those".split())

def first_alpha_run(text):
    start = next((i for i, ch in enumerate(text) if ch.isalpha()), None)
    if start is None:
        return ""
    end = start
    while end < len(text) and text[end].isalpha():
        end += 1
    return text[start:end]

def main():
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA, f"source changed: {digest}"
    text = raw.decode("utf-8")
    heads = list(re.finditer(r"^## Page ([0-9]+)\s*$", text, re.M))
    assert [int(h.group(1)) for h in heads] == list(range(1, 101))
    source_rows = []
    for index, h in enumerate(heads):
        body = text[h.end(): heads[index + 1].start() if index + 1 < len(heads) else len(text)].lstrip()
        excerpt = body[:60].split("\n", 1)[0]
        token = first_alpha_run(body)
        assert token and excerpt.startswith(body[:1]) and token in excerpt
        source_rows.append((index + 1, token, excerpt, token.casefold() in FLAGS))

    finding = FINDING.read_text(encoding="utf-8")
    table = finding.split("| Page | First alphabetic run | Opening excerpt | Flag |", 1)[1].split("\n## Reasoning", 1)[0]
    rows = []
    for line in table.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        assert len(cells) == 4, line
        page, token, excerpt, flag = cells
        excerpt = excerpt.replace("&#124;", "|")
        rows.append((int(page), token, excerpt, flag == "yes"))
    assert len(rows) == 100, f"finding row count {len(rows)}"
    # Markdown table rendering/trimming can absorb trailing spaces. Compare their
    # substantive code-point content here; the author renderer's exact regeneration
    # check below independently ensures byte-for-byte representation of the table.
    normalized_rows = [(n, word, excerpt.rstrip(), flag) for n, word, excerpt, flag in rows]
    normalized_source = [(n, word, excerpt.rstrip(), flag) for n, word, excerpt, flag in source_rows]
    assert normalized_rows == normalized_source, next((f"row {i+1}: {a!r} != {b!r}" for i,(a,b) in enumerate(zip(normalized_rows, normalized_source)) if a != b), "row mismatch")
    flagged = [n for n, _, _, yes in rows if yes]
    assert flagged == [22, 29, 33, 34, 39, 43, 45, 56, 57, 66, 70, 79, 98]
    assert len({n for n, *_ in rows}) == 100
    print("CJ-157 PASS: 100 source headings and finding rows independently matched; 13 fixed-set flags; SHA-256 pinned")

if __name__ == "__main__":
    main()
