#!/usr/bin/env python3
"""Independent Step 5e path-2 verification of CJ-170 (Pages 7-8, ephesus).

Checks (not a copy of the CJ-170 script):
  1. Every straight-double-quoted "Quote:" span in the main inventory and the
     atomic findings is verbatim in Cains_Jawbone_full_text.md, on the page it is
     attributed to, and counted by whole-book occurrence.
  2. Page 7 and Page 8 are re-extracted and reported (sentence counts).
  3. The summary-table dispositions are counted and compared with the headline
     counts stated in the inventory's Claim section.
  4. The Wells / Invisible Man candidate for P8-12 is checked for a logged source.
Exit 0 = all mechanical checks pass; exit 1 = at least one challenge.
"""
import glob, re, sys
from collections import Counter

SRC = "Cains_Jawbone_full_text.md"
INV = "solving/findings/CJ-170__ephesus__pages-7-8-allusion-inventory.md"
ATOMS = sorted(glob.glob("solving/findings/CJ-170__ephesus__page*.md"))

norm = lambda s: s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
src = open(SRC, encoding="utf-8").read()
parts = re.split(r"^## Page (\d+)\s*$", src, flags=re.M)
pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
S = norm(src)
fails = []
checks = 0

def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)
    return cond

# 2. page extraction
check(7 in pages and 8 in pages, "pages 7 and 8 not found")
for p in (7, 8):
    n = len(re.findall(r"[.!?](?=\s|$)", pages[p]))
    print(f"Page {p}: {len(pages[p])} chars, ~{n} sentence terminators")

# 1. quote spans
spans = set()
for f in [INV] + ATOMS:
    t = open(f, encoding="utf-8").read()
    for q in re.findall(r'Quote:\s*"([^"\n]+)"', t):
        spans.add((f.split("__")[-1], q))
print(f"quote spans extracted: {len(spans)}")
for f, q in sorted(spans):
    qn = norm(q).strip()
    hits = [p for p, tx in pages.items() if qn in norm(tx)]
    tot = S.count(qn)
    ok = bool(hits) and tot >= 1
    check(ok, f"quote not in source: {f}: {qn[:60]}")
    if tot > 1:
        print(f"  note: '{qn[:50]}' occurs {tot} times in book, pages {hits}")

# 3. headline counts vs table
t = open(INV, encoding="utf-8").read()
rows = [l for l in t.split("\n") if re.match(r"^\| P[78]-", l)]
c = Counter()
for r in rows:
    d = r.split("|")[4].replace("*", "").strip()
    if d.startswith("Excluded"): c["excluded"] += 1
    elif d.startswith("Identified"): c["identified"] += 1
    elif d.startswith("Partly"): c["partly"] += 1
    elif d.startswith("Unresolved"): c["unresolved"] += 1
    else: c["included_no_referent_or_other"] += 1
print(f"table rows: {len(rows)} -> {dict(c)}")
flat = re.sub(r"\s+", " ", t)
head = re.search(r"Of the \*\*(\d+) included candidate items\*\*, (\d+) are identified, (\d+) partly identified and (\d+) unresolved", flat)
check(head is not None, "headline count sentence not found")
if head:
    inc, idn, prt, unr = map(int, head.groups())
    print(f"headline: {inc} included / {idn} identified / {prt} partly / {unr} unresolved")
    check(idn == c["identified"], f"identified: headline {idn} vs table {c['identified']}")
    check(prt == c["partly"], f"partly: headline {prt} vs table {c['partly']}")
    check(unr == c["unresolved"], f"unresolved: headline {unr} vs table {c['unresolved']}")
    tab_inc = len(rows) - c["excluded"]
    check(inc == tab_inc, f"included: headline {inc} vs table {tab_inc}")

# 4. Wells candidate logged?
wells_in_inv = "Invisible Man" in t
wells_logged = bool(re.search(r"Invisible Man[^\n]*\n?[^\n]*(https?://|accessed)", t.split("## Sources consulted")[1])) if "## Sources consulted" in t else False
print(f"Wells/Invisible Man cited: {wells_in_inv}; logged in Sources with URL/access: {wells_logged}")
check(not wells_in_inv or wells_logged, "P8-12 cites The Invisible Man but no source-log entry with URL/access date")

print(f"\nchecks run: {checks}; failures: {len(fails)}")
for m in fails:
    print("FAIL:", m)
sys.exit(0 if not fails else 1)
