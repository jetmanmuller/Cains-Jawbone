#!/usr/bin/env python3
"""CJ-156 successor of CJ-141: accurately label the frozen ledger census.

Uses CJ-141's parser, row-pair fixtures, and graph checks (not independent),
plus raw-occurrence counting before deduplication. Reads the exact historical
ledger through Git and validates its SHA-256; never treats it as current main.
A shallow clone must fetch commit 6d6fbce4429d4081ddb9ea887dd012596436e5bc.
Run: python3 solving/scripts/CJ-156__sam__ledger-count-repair.py --check
"""
from __future__ import annotations

import re
import sys
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# Pin the exact historical ledger: current main is allowed to evolve.
SNAPSHOT = "6d6fbce4429d4081ddb9ea887dd012596436e5bc"
LEDGER_HASH = "d41e0a5cb70853207e0b30048176b9d780e4f8f2572d08a04e22b3e390f31f1b"

def snapshot_text() -> str:
    data = subprocess.check_output(["git", "show", f"{SNAPSHOT}:solving/ACCEPTED_FINDINGS.md"], cwd=ROOT)
    if hashlib.sha256(data).hexdigest() != LEDGER_HASH:
        raise AssertionError("historical ledger SHA-256 mismatch")
    return data.decode("utf-8")

# Exact row-level pair sets reproduced from literal page-arrow forms in the
# historical ledger. AF-CJ-029's compact `P86 → P24/P87` yields one literal token
# (86→24); the second explicit destination (86→87) is disclosed separately
# below and is already present as a literal pair pattern in AF-CJ-067.
EXPECTED_ROW_PAIRS: dict[str, set[tuple[int, int]]] = {
    "AF-CJ-027": {(12, 13)},
    "AF-CJ-029": {(23, 87), (23, 24), (86, 24)},
    "AF-CJ-032": {(16, 26), (17, 87), (18, 34), (19, 48), (20, 25)},
    "AF-CJ-042": {(41, 93)},
    "AF-CJ-044": {(49, 50)},
    "AF-CJ-043": {(36, 21), (37, 38), (38, 39), (39, 8)},
    "AF-CJ-051": {(52, 53)},
    "AF-CJ-053": {(65, 90)},
    "AF-CJ-067": {(86, 24), (86, 87), (23, 87)},
    "AF-CJ-070": {(12, 13), (23, 87), (41, 93), (49, 50)},
    "AF-CJ-083": {(41, 93)},
    "AF-CJ-057": {(73, 74), (66, 67), (73, 67), (74, 75), (75, 71)},
    "AF-CJ-080": {(83, 84)},
    "AF-CJ-087": {(30, 31)},
    "AF-CJ-090": {(13, 14), (12, 13)},
    "AF-CJ-089": {(66, 67)},
    "AF-CJ-096": {
        (23, 87), (65, 90), (86, 87), (97, 90), (98, 99), (99, 86), (100, 26)
    },
    "AF-CJ-101": {(41, 84)},
    "AF-CJ-102": {
        (12, 13), (23, 87), (41, 93), (49, 50), (52, 53),
        (65, 90), (73, 74), (66, 67), (86, 24), (86, 87)
    },
    "AF-CJ-106": {(21, 36)},
    "AF-CJ-121": {(85, 11), (41, 93), (41, 84)},
    "AF-CJ-132": {(85, 19), (85, 26)},
}

# These are explicit retaining clauses in their own accepted ledger rows.
# AF-CJ-070/083/096/102 repeat or cite them but do not create new edges.
ACCEPTED_ROW_PAIRS: dict[str, set[tuple[int, int]]] = {
    "AF-CJ-027": {(12, 13)},
    "AF-CJ-029": {(23, 87)},
    "AF-CJ-042": {(41, 93)},
    "AF-CJ-044": {(49, 50)},
    "AF-CJ-051": {(52, 53)},
    "AF-CJ-053": {(65, 90)},
    "AF-CJ-057": {(73, 74)},
    "AF-CJ-067": {(86, 24), (86, 87)},
    "AF-CJ-089": {(66, 67)},
}

POST_AF102_ROWS = [
    "AF-CJ-103", "AF-CJ-104", "AF-CJ-109", "AF-CJ-110", "AF-CJ-114",
    "AF-CJ-105", "AF-CJ-106", "AF-CJ-107", "AF-CJ-108", "AF-CJ-121",
    "AF-CJ-126", "AF-CJ-124", "AF-CJ-132", "AF-CJ-127", "AF-CJ-129",
    "AF-CJ-135", "AF-CJ-137",
]

# Plain `Page`/`P` forms and unprefixed numeral arrows appear in existing rows.
# Page 0 cannot be one of the printed pages (AF-CJ-001; source has Pages 1-100),
# so the two 1→0 / 0→1 score-change tokens in AF-CJ-121 are logged separately.
PAIR = re.compile(
    r"(?<!\w)(?:Page\s*|P)?(?P<a>\d{1,3})\s*(?:→|->)\s*"
    r"(?:Page\s*|P)?(?P<b>\d{1,3})(?!\d)", re.IGNORECASE
)
INVALID_RANGE_PAIR = {(1, 0), (0, 1)}

RETAIN_NEEDLES = {
    "AF-CJ-027": "retain Page 12 → Page 13 as one Possible quoted-verse continuation",
    "AF-CJ-029": "Page 23 → Page 87 retained as a **Possible**",
    "AF-CJ-042": "Page 41 → Page 93 seam only as a bounded Possible",
    "AF-CJ-044": "retain Page 49 → Page 50 as one Possible quoted-verse continuation",
    "AF-CJ-051": "bounded Possible Page 52→53 interview-continuation hypothesis",
    "AF-CJ-053": "P65→P90 remains Possible",
    "AF-CJ-057": "accept **only** Page 73 → Page 74",
    "AF-CJ-067": "Page 86 → Page 24 and Page 86 → Page 87 retained as alternative (never simultaneous)",
    "AF-CJ-089": "bounded Possible, non-exclusive Page 66→67 syntactic-continuation hypothesis",
}


def ledger_rows(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in text.splitlines():
        if not line.startswith("| AF-CJ-"):
            continue
        rid = line.split("|")[1].strip()
        if rid in result:
            raise AssertionError(f"duplicate ledger ID: {rid}")
        result[rid] = line
    return result


def scan_row(line: str) -> tuple[set[tuple[int, int]], set[tuple[int, int]]]:
    valid: set[tuple[int, int]] = set()
    invalid: set[tuple[int, int]] = set()
    for hit in PAIR.finditer(line):
        pair = (int(hit.group("a")), int(hit.group("b")))
        if 1 <= pair[0] <= 100 and 1 <= pair[1] <= 100:
            valid.add(pair)
        else:
            invalid.add(pair)
    return valid, invalid


def main() -> int:
    rows = ledger_rows(snapshot_text())
    if len(rows) != 58:
        raise AssertionError(f"expected the historical 58-row ledger, found {len(rows)}")

    matches: dict[str, set[tuple[int, int]]] = {}
    invalid: dict[str, set[tuple[int, int]]] = {}
    for rid, line in rows.items():
        valid, out_of_range = scan_row(line)
        if valid:
            matches[rid] = valid
        if out_of_range:
            invalid[rid] = out_of_range
    if matches != EXPECTED_ROW_PAIRS:
        raise AssertionError(f"row-pair census drift:\nexpected={EXPECTED_ROW_PAIRS}\nactual={matches}")
    if invalid != {"AF-CJ-121": INVALID_RANGE_PAIR}:
        raise AssertionError(f"unexpected out-of-range arrow tokens: {invalid}")

    # The slash shorthand names two rival destinations but is not a literal
    # arrow token to P87. Preserve it as a separately verified rival mention.
    if "P86 → P24/P87 reverse completions" not in rows["AF-CJ-029"]:
        raise AssertionError("AF-CJ-029 compact rival phrase changed")

    for rid, needle in RETAIN_NEEDLES.items():
        if rid not in rows or needle not in rows[rid]:
            raise AssertionError(f"retaining clause missing from {rid}: {needle!r}")
    accepted = set().union(*ACCEPTED_ROW_PAIRS.values())
    snapshot = {
        (12, 13), (23, 87), (41, 93), (49, 50), (52, 53),
        (65, 90), (73, 74), (66, 67), (86, 24), (86, 87),
    }
    if accepted != snapshot:
        raise AssertionError(f"retained set differs from AF-CJ-102 snapshot: {accepted}")

    # All rows added after AF-CJ-102 were inspected. Only these three contain
    # page-arrow references; each row expressly leaves them unretained/rival.
    positions = list(rows)
    after_snapshot = positions[positions.index("AF-CJ-102") + 1:]
    if after_snapshot != POST_AF102_ROWS:
        raise AssertionError(f"post-snapshot ledger rows changed: {after_snapshot}")
    post_pair_rows = {rid: matches[rid] for rid in after_snapshot if rid in matches}
    expected_post = {
        "AF-CJ-106": {(21, 36)},
        "AF-CJ-121": {(85, 11), (41, 93), (41, 84)},
        "AF-CJ-132": {(85, 19), (85, 26)},
    }
    if post_pair_rows != expected_post:
        raise AssertionError(f"post-snapshot pair references changed: {post_pair_rows}")
    if "at most 1/Speculative" not in rows["AF-CJ-106"] or "unretained" not in rows["AF-CJ-106"]:
        raise AssertionError("AF-CJ-106 disposition wording changed")
    if "Speculative structural lead" not in rows["AF-CJ-121"] or "41→84 remains unretained" not in rows["AF-CJ-121"]:
        raise AssertionError("AF-CJ-121 disposition wording changed")
    if "Neither tested seam meets" not in rows["AF-CJ-132"] or "Speculative/unretained" not in rows["AF-CJ-132"]:
        raise AssertionError("AF-CJ-132 disposition wording changed")

    preds = {a for a, b in accepted}
    succs = {b for a, b in accepted}
    fan_out = {a: sorted(b for x, b in accepted if x == a) for a in preds if sum(x == a for x, _ in accepted) > 1}
    fan_in = {b: sorted(a for a, y in accepted if y == b) for b in succs if sum(y == b for _, y in accepted) > 1}
    if preds & succs or fan_out != {86: [24, 87]} or fan_in != {87: [23, 86]}:
        raise AssertionError(f"accepted-set graph changed: preds={preds}, succs={succs}, out={fan_out}, in={fan_in}")

    old_regex = re.compile(r"(\d{1,3})\s*(?:→|->)\s*(\d{1,3})")
    old_af029_pairs = {(int(a), int(b)) for a, b in old_regex.findall(rows["AF-CJ-029"])}
    if old_af029_pairs != {(23, 87)}:
        raise AssertionError(f"original CJ-102 regex behavior changed for AF-CJ-029: {old_af029_pairs}")

    print(f"ledger rows: {len(rows)}; post-AF-CJ-102 rows: {len(after_snapshot)}")
    # Count raw occurrences BEFORE the per-row set in scan_row collapses them.
    raw_occurrences = sum(
        1 for line in rows.values() for hit in PAIR.finditer(line)
        if 1 <= int(hit.group("a")) <= 100 and 1 <= int(hit.group("b")) <= 100
    )
    distinct_row_pairs = sum(map(len, matches.values()))
    unique_pairs = len(set().union(*matches.values()))
    if (raw_occurrences, distinct_row_pairs, unique_pairs, len(matches)) != (75, 59, 35, 22):
        raise AssertionError("snapshot arrow census drift")
    # The shorthand expansion is one inferred destination mention, not an
    # additional literal arrow token; it also does not enlarge unique pairs.
    print(f"bounded arrow census: {raw_occurrences} literal in-range occurrences; {distinct_row_pairs} distinct row/pair combinations; {unique_pairs} unique pairs across {len(matches)} rows")
    print(f"shorthand: {distinct_row_pairs} distinct row/pair combinations + 1 additional destination mention = {distinct_row_pairs + 1} expanded row/destination mentions; not raw occurrence count")
    print(f"out-of-range score tokens excluded as page pairs: {sorted(invalid['AF-CJ-121'])}")
    print("accepted retained edges (9 rows, 10 unique pairs):")
    for rid, edges in ACCEPTED_ROW_PAIRS.items():
        print(f"  {rid}: {sorted(edges)}")
    print(f"post-snapshot pair-bearing rows: {post_pair_rows}")
    print(f"accepted graph: predecessors={sorted(preds)} successors={sorted(succs)} intersection={sorted(preds & succs)} fan-out={fan_out} fan-in={fan_in}")
    print("AF-CJ-102 snapshot pair set unchanged; no new post-snapshot accepted edge.")
    print("COVERAGE CAVEAT: original CJ-102 unprefixed-arrow regex finds only the repeated confidence-cell 23→87 in AF-CJ-029; it misses the row's Page/P-prefixed candidate/rival arrows and shorthand P87 destination.")
    if "--check" in sys.argv:
        print("PASS: all snapshot, literal-row, disposition, and graph assertions")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
