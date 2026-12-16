#!/usr/bin/env python3
"""Independent audit of CJ-029 quote spans and boundary-search dossier.

Run from the repository root:
    python3 solving/scripts/CJ-031__mattsantos__audit-cj029.py

This checks source-derived 600-character windows, the completeness and lexical
counts/order of all 495 forward / 297 reverse rows, and every displayed backtick
quotation in the attempt and its atomic finding. It does not infer adjacency.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DOSSIER = ROOT / "solving/findings/CJ-029__charlie__boundary-windows.txt"
ATTEMPT = ROOT / "solving/attempts/CJ-029__charlie__20261216.md"
FINDING = ROOT / "solving/findings/CJ-029__charlie__pilot-result.md"
STOP = set("that this with from have were been would could should there their them they when then into about only some".split())
SEEDS = range(21, 26)
REVERSE_TARGETS = (24, 87, 36)


def source_pages(text: str) -> dict[int, str]:
    heads = list(re.finditer(r"^## Page (\d+)\s*$", text, re.MULTILINE))
    return {
        int(head.group(1)): text[head.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        for i, head in enumerate(heads)
    }


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower())) - STOP


def main() -> int:
    errors: list[str] = []
    pages = source_pages(SOURCE.read_text(encoding="utf-8"))
    expected_pages = set(range(1, 101))
    if set(pages) != expected_pages:
        errors.append(f"primary headings differ from Pages 1–100: {sorted(pages)}")

    heads = {n: body[:600] for n, body in pages.items()}
    tails = {n: body[-600:] for n, body in pages.items()}
    dossier = DOSSIER.read_text(encoding="utf-8")
    recorded_windows: dict[tuple[int, str], str] = {}
    for line in dossier.splitlines():
        match = re.fullmatch(r"PAGE (\d+) (HEAD|TAIL) (.+)", line)
        if match:
            key = (int(match.group(1)), match.group(2))
            if key in recorded_windows:
                errors.append(f"duplicate window row: {key}")
                continue
            try:
                recorded_windows[key] = json.loads(match.group(3))
            except json.JSONDecodeError as exc:
                errors.append(f"invalid JSON window {key}: {exc}")
    expected_windows = {(n, side) for n in expected_pages for side in ("HEAD", "TAIL")}
    if set(recorded_windows) != expected_windows:
        errors.append(f"expected 200 window records; found {len(recorded_windows)}")
    for n in sorted(expected_pages):
        for side, expected in (("HEAD", heads[n]), ("TAIL", tails[n])):
            if recorded_windows.get((n, side)) != expected:
                errors.append(f"Page {n} {side}: dossier window differs from source substring")

    forward_seen: dict[int, set[int]] = {seed: set() for seed in SEEDS}
    reverse_seen: dict[int, set[int]] = {target: set() for target in REVERSE_TARGETS}
    section = None
    previous_rank = None
    forward_pattern = re.compile(r"^(\d+) / (\d+): overlap=(\d+) review=([UGC])$")
    reverse_pattern = re.compile(r"^(\d+) / (\d+): overlap=(\d+)$")
    for line in dossier.splitlines():
        sm = re.fullmatch(r"SEED (\d+):.*", line)
        rm = re.fullmatch(r"REVERSE target (\d+):.*", line)
        if sm:
            section = ("forward", int(sm.group(1)))
            previous_rank = None
            continue
        if rm:
            section = ("reverse", int(rm.group(1)))
            previous_rank = None
            continue
        if not line or section is None:
            continue
        kind, primary = section
        pattern = forward_pattern if kind == "forward" else reverse_pattern
        match = pattern.fullmatch(line)
        if not match:
            continue
        left, right, overlap = map(int, match.groups()[:3])
        rank_page = right if kind == "forward" else left
        rank_key = (-overlap, rank_page)
        if previous_rank is not None and rank_key < previous_rank:
            errors.append(f"candidate rows not in descending-overlap/page order: {line}")
        previous_rank = rank_key
        if kind == "forward":
            seed, page = left, right
            if seed != primary or seed not in forward_seen:
                errors.append(f"forward row under wrong seed section: {line}")
                continue
            if page in forward_seen[seed]:
                errors.append(f"duplicate forward alternative: {line}")
            forward_seen[seed].add(page)
            expected_overlap = len(tokens(tails[seed]) & tokens(heads[page]))
        else:
            page, target = left, right
            if target != primary or target not in reverse_seen:
                errors.append(f"reverse row under wrong target section: {line}")
                continue
            if page in reverse_seen[target]:
                errors.append(f"duplicate reverse alternative: {line}")
            reverse_seen[target].add(page)
            expected_overlap = len(tokens(tails[page]) & tokens(heads[target]))
        if overlap != expected_overlap:
            errors.append(f"token overlap mismatch ({overlap} vs {expected_overlap}): {line}")

    for seed, candidates in forward_seen.items():
        expected = expected_pages - {seed}
        if candidates != expected:
            errors.append(f"seed {seed}: expected 99 forward rows, got {len(candidates)}")
    for target, candidates in reverse_seen.items():
        expected = expected_pages - {target}
        if candidates != expected:
            errors.append(f"target {target}: expected 99 reverse rows, got {len(candidates)}")

    quote_checks = 0
    for path in (ATTEMPT, FINDING):
        text = path.read_text(encoding="utf-8")
        for page_s, quote in re.findall(r"P(\d+) `([^`]+)`", text):
            page = int(page_s)
            quote_checks += 1
            if page not in pages or quote not in pages[page]:
                errors.append(f"{path.name}: displayed quote not literal on Page {page}: {quote!r}")
    if quote_checks != 29:
        errors.append(f"expected 29 displayed quote/page checks, found {quote_checks}")

    if errors:
        print(f"FAIL: {len(errors)} issue(s); {len(recorded_windows)} windows, "
              f"{sum(map(len, forward_seen.values()))} forward rows, "
              f"{sum(map(len, reverse_seen.values()))} reverse rows, "
              f"{quote_checks} displayed quotes checked")
        for error in errors:
            print("-", error)
        return 1
    print("PASS: 200 exact 600-character source windows; 495 forward and 297 reverse "
          "rows, ranked by overlap then page, with independently reproduced overlaps; 29 displayed quote spans "
          "occur on their cited printed pages; zero mismatches.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
