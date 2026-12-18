#!/usr/bin/env python3
"""CJ-114 (eisenhower) independent audit of CJ-111 (ram) Page 46 screen.

Independently re-derives, from Cains_Jawbone_full_text.md with a parser
written for this audit (not copied from CJ-111's script):
  - the five declared token-family censuses (MALTESE, ANCESTRESS,
    "were married", HAL word-boundary, PURITY) and the empty pool;
  - every literal span displayed in the CJ-111 attempt/finding;
  - the printed Page 45 control (full-page supply check + ending);
  - verifier-added checks: generic "married"/"ancestor"/"rumour" censuses,
    "malta" vs "maltese" distinction, "hal" substring vs word-boundary,
    Page 46 opening inline-discharge spans, AF-CJ-082 quoted spans on
    Page 46, and the non-terminal-ending scan.

Read-only. Prints PASS/FAIL per assertion; exits 1 on any failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "Cains_Jawbone_full_text.md"

FAIL = []
NCHECK = 0


def check(ok, detail):
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        FAIL.append(detail)


parts = re.split(r"^## Page (\d+)$", TEXT.read_text(encoding="utf-8"), flags=re.M)
pages = dict(zip(map(int, parts[1::2]), map(str.strip, parts[2::2])))
check(len(pages) == 100 and sorted(pages) == list(range(1, 101)),
      "100 printed pages present, numbered 1-100")

# --- Declared families (re-derived) ---
FAMS = {
    "MALTESE": r"maltese",
    "ANCESTRESS": r"ancestress",
    "WERE MARRIED": r"were married",
    "HAL": r"\bhal\b",
    "PURITY": r"purity",
}
census = {}
for name, pat in FAMS.items():
    census[name] = [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]
    print(f"{name}: {census[name]}")
    check(census[name] == [46], f"{name} occurs only on Page 46")

pool = sorted({p for hits in census.values() for p in hits} - {46})
check(pool == [], f"candidate pool (other pages carrying any family) = {pool}")

# --- Displayed spans from CJ-111 attempt/finding (literal checks) ---
SPANS = [
    (46, "In one way, of course, I was glad they were married. I had always been rather a stickler for purity in family life. That scandalous rumour of a Maltese landing on our island and seducing an ancestress of mine---or was it an ancestor?---from the path of duty, I never had and never would believe. If I had had a real education, instead of just listening to him, I could have told---it was bad that day---how I detested being called Hal. It was she that did it."),
    (46, "In one way, of course, I was glad they were married."),
    (46, "I had always been rather a stickler for purity in family life."),
    (46, "That scandalous rumour of a Maltese landing on our island and seducing an ancestress of mine"),
    (46, "or was it an ancestor?"),
    (46, "I never had and never would believe."),
    (46, "instead of just listening to him"),
    (46, "how I detested being called Hal."),
    (46, "It was she that did it."),
    (45, "I was glad I had not given up stealing at the doors"),
]
for p, s in SPANS:
    check(s in pages[p], f"Page {p} contains displayed span: {s[:60]}...")
check(pages[45].endswith("stealing at the doors."),
      "printed Page 45 ends 'stealing at the doors.' (control: no supply)")
check(pages[46].startswith("In one way, of course, I was glad they were married."),
      "Page 46 opens with the screened presupposition sentences")

# --- Verifier-added checks ---
def hits(pat):
    return [p for p in range(1, 101) if re.search(pat, pages[p], re.I)]

check(hits(r"\bmarried\b") == [15, 28, 46],
      "generic 'married' whole-word hits Pages 15, 28, 46 only (limitation is real)")
check("just engaged to be married" in pages[15],
      "Page 15 'married' is 'just engaged to be married' (John Hewit/Sarah Drew, different couple)")
check("I have only been married once" in pages[28],
      "Page 28 'married' is the narrator's own single marriage (different referent)")
check(hits(r"ancestor") == [46],
      "'ancestor' substring hits Page 46 only")
check(hits(r"rumour") == [46],
      "'rumour' hits Page 46 only (undeclared, corroborating)")
check(hits(r"malta") == [37],
      "'malta' substring hits Page 37 only ('Maltese' on Page 46 does not contain 'malta'); Page 37 is 'that week in Malta' (place), not 'Maltese'")
check("that week in Malta" in pages[37],
      "Page 37 'Malta' is a place name, not the Maltese-landing rumour")
check(hits(r"hal") != [46] and len(hits(r"hal")) > 10,
      "'hal' substring is common (shall etc.); word-boundary HAL is the correct specific token")
check(hits(r"\bhal\b") == [46],
      "word-boundary HAL hits Page 46 only")

# Page 45 full-page supply check
p45 = pages[45]
for pat in [r"married", r"rumour", r"purity", r"\bhal\b", r"maltese", r"ancestress", r"ancestor"]:
    check(not re.search(pat, p45, re.I), f"Page 45 supplies no {pat} (control read in full)")

# AF-CJ-082 Page 46 quoted spans present (label undisturbed)
check(pages[46].count("\u201c") == 2 and pages[46].count("\u201d") == 2,
      "Page 46 carries two curly-quoted spans (AF-CJ-082 label undisturbed)")
check("\u201cHe was my friend,\u201d" in pages[46],
      "Page 46 quoted span 'He was my friend,' literal")

# Non-terminal endings: Page 45/46 not among them (seam is sentence-complete)
nonterm = [p for p in range(1, 101)
           if not pages[p].strip().endswith((".", "?", "!", '"', "\u201d"))]
check(45 not in nonterm and 46 not in nonterm,
      "Pages 45 and 46 end on terminal punctuation (no syntactic lead-in seam)")

print(f"\n--check: {NCHECK} assertions; failures={len(FAIL)}")
sys.exit(1 if FAIL else 0)
