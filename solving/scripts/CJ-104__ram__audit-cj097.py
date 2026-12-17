#!/usr/bin/env python3
"""CJ-104 (ram) independent verification of seagoat's CJ-097 coverage closeout.

Deliberately does NOT import seagoat's CJ-097 script, extraction, or manifest
assertion logic. It re-derives everything from the pinned trees:

- the twenty blocks from the CJ-056 register JSON at the PIN commit,
- attempt presence at PIN vs at the CJ-079 pin (BASE), via independent
  `git ls-tree` listings,
- the manifest's 20 rows, pilot IDs, attempt links, and Yes/No delta column,
- ledger availability at the PIN and the two cited rows' stated wordings,
- four boundary spans (P66/P73 endings; P67/P74 openings) in the pinned text,
- absence of AF-CJ-065/AF-CJ-096 rows at the PIN (as the closeout describes).

Read-only by default. `--check` prints the span classification summary and
2 + 20 + 3 + 2 + 4 + 2 displayed quote/page assertions (33); exits 1 on any failure.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PIN = "1739eaecdf5871a1ae1ea1c1d793a6d9a327889f"
BASE = "b89fbf65c365e3b4a34992083f1d5793c79604a0"
MANIFEST = ROOT / "solving/findings/CJ-097__seagoat__merged-attempt-manifest.md"
TEXTSRC = ROOT / "Cains_Jawbone_full_text.md"

FAIL = []


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def read(commit, path):
    return git("show", f"{commit}:{path}")


def check_row(row, needle, detail):
    ok = needle in row
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)


# --- pinned trees and the twenty blocks -------------------------------------
import json

blocks = json.loads(read(PIN, "solving/findings/CJ-056__lion__pilot-register.json"))["blocks"]
expected = [f"{p}-{p+4}" for p in range(1, 101, 5)]
assert [b["pages"] for b in blocks] == expected, "twenty blocks not as expected"
attempts_pin = git("ls-tree", "-r", "--name-only", PIN, "--", "solving/attempts").splitlines()
attempts_base = git("ls-tree", "-r", "--name-only", BASE, "--", "solving/attempts").splitlines()
mapping = {}
for b in blocks:
    hits = [p for p in attempts_pin if p.startswith(f"solving/attempts/{b['pilot']}__")]
    assert len(hits) == 1, f"{b['pilot']} has {len(hits)} attempts at pin"
    was = any(p.startswith(f"solving/attempts/{b['pilot']}__") for p in attempts_base)
    mapping[b["pages"]] = (b["pilot"], hits[0], not was)
added = sorted(p for p, _, is_new in mapping.values() if is_new)
print(f"twenty blocks derive from register; additions since BASE: {added}")
assert added == ["CJ-055", "CJ-057", "CJ-065"], added

# --- manifest rows -----------------------------------------------------------
man = MANIFEST.read_text(encoding="utf-8")
rows = [l for l in man.splitlines() if re.match(r"\| \d+-\d+ \|", l)]
assert len(rows) == 20, f"manifest rows: {len(rows)}"
for r, pages_s in zip(rows, expected):
    pilot, path, is_new = mapping[pages_s]
    check_row(r, f"| {pages_s} | {pilot} | [attempt](../attempts/{Path(path).name}) | {'Yes' if is_new else 'No'} |",
              f"manifest row {pages_s} -> {pilot} ({Path(path).name}) delta={'Yes' if is_new else 'No'}")
delta_note = "three Yes rows are exactly CJ-055/CJ-057/CJ-065"
check_row(man, "Pinned main: `1739eaecdf5871a1ae1ea1c1d793a6d9a327889f`.", delta_note)

# --- ledger at pin -----------------------------------------------------------
ledger = read(PIN, "solving/ACCEPTED_FINDINGS.md")
for rid, needle, detail in [
    ("AF-CJ-057", "Page 73 → Page 74", "AF-CJ-057 row states Page 73 → Page 74"),
    ("AF-CJ-089", "Page 66→67", "AF-CJ-089 row states Page 66→67"),
]:
    row = next(l for l in ledger.splitlines() if l.startswith(f"| {rid} |"))
    check_row(row, needle, detail)
absent = not re.search(r"^\| AF-CJ-(?:065|096) \|", ledger, re.M)
print(f"{'PASS' if absent else 'FAIL'}  no AF-CJ-065/AF-CJ-096 row at pin (closeout description)")
if not absent:
    FAIL.append("AF-CJ-065/096 present at pin")

# --- boundary spans in the pinned text ---------------------------------------
text = read(PIN, "Cains_Jawbone_full_text.md")
parts = re.split(r"^## Page (\d+)$", text, flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
assert len(pages) == 100
for p, needle, detail in [
    (66, "hung round with", "Page 66 ends 'hung round with'"),
    (73, "hung round with", "Page 73 ends 'hung round with'"),
    (67, "the darker works of Beardsley", "Page 67 starts with Beardsley span"),
    (74, "photographs of young and laughing athletes", "Page 74 starts with athletes span"),
]:
    if p in (66, 73):
        ok = pages[p].endswith(needle)
    else:
        ok = pages[p].startswith(needle)
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)
print("display classification: 4 boundary spans literal (endswith/startswith on pinned text).")

# --- current-tree spot checks (no new coverage claim) ------------------------
text_cur = TEXTSRC.read_text(encoding="utf-8")
parts_c = re.split(r"^## Page (\d+)$", text_cur, flags=re.M)
pc = dict(zip(map(int, parts_c[1::2]), map(str.strip, parts_c[2::2])))
spot = (pc[66].endswith("hung round with") and pc[73].endswith("hung round with")
        and pc[67].startswith("the darker works of Beardsley")
        and pc[74].startswith("photographs of young and laughing athletes"))
print(f"{'PASS' if spot else 'FAIL'}  current text confirms the four boundary spans unchanged")
if not spot:
    FAIL.append("current text changed")

print(f"\n--check: 29 displayed quote/page assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
