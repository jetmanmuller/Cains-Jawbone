#!/usr/bin/env python3
"""Reproducible CJ-065 boundary screen and displayed quote/page audit.

This is a bounded candidate-discovery aid, not an ordering solver. It writes
literal source windows, all five seed-forward lexical comparisons, and full
reverse lexical screens for the selected candidate openings. Run from the
repository root:
    python3 solving/scripts/CJ-065__maiden__boundary-pilot.py
    python3 solving/scripts/CJ-065__maiden__boundary-pilot.py --check
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
ATTEMPT = ROOT / "solving/attempts/CJ-065__maiden__20261217.md"
FINDING = ROOT / "solving/findings/CJ-065__maiden__pilot-result.md"
OUT = ROOT / "solving/findings/CJ-065__maiden__boundary-windows.txt"
SEEDS = tuple(range(96, 101))
# All selected candidate openings receive a complete comparison against the
# other 99 endings. This set contains the close-read lexical leaders/ties plus
# manually noticed openings; it is not a claim of semantic completeness.
REVERSE_TARGETS = (
    7, 8, 14, 17, 26, 31, 32, 33, 34, 37, 39, 41, 42, 45, 49, 50, 52, 53,
    54, 57, 62, 69, 70, 72, 75, 79, 80, 82, 86, 87, 88, 90, 94, 97, 99, 100,
)
STOP = set(
    "that this with from have were been would could should there their them "
    "they when then into about only some".split()
)

# Additional context/rival excerpts. REPORT_QUOTES below enumerates the source
# spans actually displayed in the report; both sets are audited page-locally.
QUOTES = (
    (96, "The whole circumstances of this meeting are so mysterious."),
    (96, "It gars me grue, if I may be permitted the expression."),
    (96, "the possible her"),
    (96, "Catharine is even at this moment turning a Somerset in front of the altar."),
    (96, "I had been reading him my Ode on the Intimations of Immorality in Early Childhood"),
    (79, "It was that day my friend Sandy told me he was sure he wouldn’t sleep all night"),
    (79, "fetch back Lagopus Scoticus"),
    (79, "Also she wore her hair in a cluster of little sly curls"),
    (79, "as flush as May"),
    (32, "his meeting with Clément yesterday"),
    (33, "He started reading a letter from a woman"),
    (33, "He was picking round among all she had left behind"),
    (14, "Are you going to leave everything to me?"),
    (97, "But I wasn’t thinking of John Ayrton."),
    (97, "I looked at Henry, and felt a little sick."),
    (90, "While my mind had been thus far away"),
    (90, "I thought I knew the type : learned in a macabre way, even distinguished"),
    (90, "a grotesque looking old gentleman had fluttered like a bat to the seat between us"),
    (65, "I thought I knew the type : learned in a macabre way, even distinguished."),
    (65, "every muscle of my brain was enthralled until I came to the end."),
    (82, "I had looked upon carnal, bloody and unnatural acts."),
    (98, "He went."),
    (98, "Gone, in a relative sense alas! not positively, finally gone."),
    (98, "I thought of May."),
    (98, "like a bruise on the breast of the evening"),
    (7, "I had gone to sleep the night before"),
    (87, "Of the old bold mate of Henry Morgan."),
    (87, "My guest has, I think, a Byzantine beauty"),
    (63, "My dear guest accepts a Rainbow."),
    (23, "But rum alone’s the tipple, and the heart’s delight"),
    (86, "quiet feet"),
    (99, "And she wore a mauve love-knot on her breast"),
    (99, "Still I had three more left."),
    (99, "Jasmine might so easily have called them"),
    (86, "Next day I let Caroline Jasmine"),
    (100, "The girl is smiling at me."),
    (100, "Good-bye, Henry."),
    (100, "He drops awa."),
    (26, "The girl had left Henry by this time"),
    (72, "sorry to say good-bye to old Medehamstede"),
    (86, "What is removed drops horribly in a pail."),
)


# Primary-text quotation/page pairs displayed in the attempt or finding. The
# audit checks both exact source-page membership and that each span is present
# in at least one of the report files.
REPORT_QUOTES = (
    (96, "The whole circumstances of this meeting are so mysterious."),
    (96, "It gars me grue, if I may be permitted the expression."),
    (96, "I had been reading him my Ode on the Intimations of Immorality in Early Childhood"),
    (96, "Catharine is even at this moment turning a Somerset in front of the altar."),
    (79, "It was that day my friend Sandy told me he was sure he wouldn’t sleep all night"),
    (79, "Also she wore her hair in a cluster of little sly curls"),
    (79, "as flush as May"),
    (32, "his meeting with Clément yesterday"),
    (33, "He started reading a letter from a woman"),
    (96, "the possible her"),
    (14, "Are you going to leave everything to me?"),
    (99, "And she wore a mauve love-knot on her breast"),
    (97, "But I wasn’t thinking of John Ayrton."),
    (97, "But I wasn’t thinking of John Ayrton"),
    (97, "I looked at Henry, and felt a little sick."),
    (82, "I had looked upon carnal, bloody and unnatural acts."),
    (90, "While my mind had been thus far away"),
    (90, "thus far away"),
    (90, "a grotesque looking old gentleman had fluttered like a bat to the seat between us"),
    (65, "I thought I knew the type : learned in a macabre way, even distinguished."),
    (98, "Gone, in a relative sense alas! not positively, finally gone"),
    (98, "I thought of May"),
    (98, "like a bruise on the breast of the evening."),
    (98, "like a bruise on the breast of the evening"),
    (7, "I had gone to sleep the night before"),
    (87, "Of the old bold mate of Henry Morgan."),
    (87, "My guest has, I think, a Byzantine beauty"),
    (63, "My dear guest accepts a Rainbow."),
    (23, "But rum alone’s the tipple, and the heart’s delight"),
    (86, "quiet feet"),
    (99, "Still I had three more left."),
    (33, "He was picking round among all she had left behind"),
    (99, "Jasmine might so easily have called them"),
    (86, "Next day I let Caroline Jasmine"),
    (100, "I dimly guess why the old dead so wanted this"),
    (100, "The girl is smiling at me."),
    (100, "Good-bye, Henry. He drops awa."),
    (100, "Good-bye, Henry."),
    (26, "The girl had left Henry by this time"),
    (72, "Of course I was sorry to say good-bye to old Medehamstede"),
    (72, "sorry to say good-bye to old Medehamstede"),
    (86, "What is removed drops horribly in a pail."),
    (86, "What is removed drops horribly in a pail"),
)
# Deduplicate while retaining the explicit full-span/page checks above.
QUOTES = tuple(dict.fromkeys((*QUOTES, *REPORT_QUOTES)))


def parse_pages(text: str) -> dict[int, str]:
    markers = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    numbers = [int(marker.group(1)) for marker in markers]
    if numbers != list(range(1, 101)):
        raise SystemExit(f"expected ordered printed headings Pages 1–100; found {numbers}")
    pages = {
        int(marker.group(1)): text[
            marker.end():markers[i + 1].start() if i + 1 < len(markers) else len(text)
        ].strip()
        for i, marker in enumerate(markers)
    }
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"expected exactly printed Pages 1–100; found {sorted(pages)}")
    return pages


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower())) - STOP


def ranked_rows(tails: dict[int, str], heads: dict[int, str], fixed: int, *, reverse: bool):
    rows = []
    for other in heads:
        if other == fixed:
            continue
        source, target = (other, fixed) if reverse else (fixed, other)
        shared = tokens(tails[source]) & tokens(heads[target])
        rows.append((len(shared), other, sorted(shared)))
    return sorted(rows, key=lambda row: (-row[0], row[1]))


def expected_dossier(pages: dict[int, str]) -> str:
    heads = {page: body[:600] for page, body in pages.items()}
    tails = {page: body[-600:] for page, body in pages.items()}
    lines = [
        "CJ-065 literal source-boundary dossier — Cains_Jawbone_full_text.md only.",
        "All OPENING-290, HEAD-600, and TAIL-600 entries are literal contiguous substrings (or the whole page if shorter).",
        "Lexical overlap uses distinct lowercase ASCII tokens >=4 letters minus the script STOP set; it is candidate discovery only.",
        "All five seed tails are compared with every other printed start (495 rows, including zero overlaps).",
        f"Reverse targets ({len(REVERSE_TARGETS)} selected candidate openings) each compare all 99 other printed endings ({len(REVERSE_TARGETS) * 99} rows).",
        "The selected reverse set is a bounded rival pool, not a semantic-exhaustiveness claim.",
        f"Declared exact quote/page assertions: {len(QUOTES)}.",
        "",
    ]
    for page, body in pages.items():
        lines.extend((
            f"PAGE {page:02} OPENING-290 {body[:290]!r}",
            f"PAGE {page:02} HEAD-600 {heads[page]!r}",
            f"PAGE {page:02} TAIL-600 {tails[page]!r}",
        ))
    for page, quote in QUOTES:
        lines.append(f"QUOTE P{page}: {quote!r} — exact source-page occurrence")
    for seed in SEEDS:
        lines.append(f"\nFORWARD seed {seed}: all 99 other page starts; ranked overlap rows including zeros.")
        for score, target, shared in ranked_rows(tails, heads, seed, reverse=False):
            lines.append(f"{seed} / {target}: overlap={score} shared={shared!r}")
    for target in REVERSE_TARGETS:
        lines.append(f"\nREVERSE target {target}: all 99 other page endings; ranked overlap rows including zeros.")
        for score, source, shared in ranked_rows(tails, heads, target, reverse=True):
            lines.append(f"{source} / {target}: overlap={score} shared={shared!r}")
    phrase = "I thought I knew the type : learned in a macabre way, even distinguished"
    occurrences = [(page, body.count(phrase)) for page, body in pages.items() if phrase in body]
    lines.append(f"\nREPEATED-PHRASE CONTROL {phrase!r}: {occurrences!r}")
    return "\n".join(lines) + "\n"


def check_quotes(pages: dict[int, str], attempt: str, finding: str) -> None:
    failures = []
    for page, quote in QUOTES:
        if quote not in pages[page]:
            failures.append(f"source page mismatch P{page}: {quote!r}")
    for page, quote in REPORT_QUOTES:
        if quote not in attempt and quote not in finding:
            failures.append(f"report quote missing from attempt/finding: P{page} {quote!r}")
    if failures:
        raise SystemExit("\n".join(failures))


def main() -> int:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    attempt = ATTEMPT.read_text(encoding="utf-8")
    finding = FINDING.read_text(encoding="utf-8")
    check_quotes(pages, attempt, finding)
    dossier = expected_dossier(pages)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != dossier:
            raise SystemExit("boundary dossier is stale; rerun without --check")
    else:
        OUT.write_text(dossier, encoding="utf-8")
    phrase = "I thought I knew the type : learned in a macabre way, even distinguished"
    phrase_pages = [page for page, body in pages.items() if phrase in body]
    print(
        f"PASS: 100 pages; 100 opening screens; 200 head/tail windows; "
        f"{len(SEEDS) * 99} forward and {len(REVERSE_TARGETS) * 99} reverse ranked rows; "
        f"{len(QUOTES)} exact quote/page assertions; repeated phrase on {phrase_pages}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
