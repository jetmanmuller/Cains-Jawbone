#!/usr/bin/env python3
"""Independent Step 5e path-2 VERIFY checks for CJ-186 (Pages 39-40, levi).

1. Reruns the levi script (407 checks) and reports its exit code.
2. Independently checks the book-side quote spans cited in the CJ-186 findings
   against Cains_Jawbone_full_text.md Pages 39-40 (exact match, page, whole-book count).
3. Checks the Eric Parker phrase against the saved Gutenberg #28057 excerpt.
4. Checks that the Irishman malapropism is NOT found in the excerpt (Chapter XXIII only).
Exit 0 if all mechanical checks pass; 1 otherwise. Interpretive results are NOT
decided by this script (they are recorded in the findings' verification sections).
"""
import glob, re, subprocess, sys

norm = lambda s: s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
src = open("Cains_Jawbone_full_text.md", encoding="utf-8").read()
parts = re.split(r"^## Page (\d+)\s*$", src, flags=re.M)
pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
S = norm(src)
fails = []

r = subprocess.run([sys.executable, "solving/scripts/CJ-186__levi__verify-pages-39-40-inventory.py", "--check"],
                   capture_output=True, text=True)
print("levi script exit:", r.returncode, "|", r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")
if r.returncode != 0:
    fails.append("levi script failed")

# book-side spans (double-quoted inside the 39-40 finding files, excluding external quotes)
book_spans = ["M.D.", "delicate undercoats, all raw liver colour", "Combe, I had always thought, was where one pottered after rabbits.",
              "they were two all for that year", "vicarious", "What chemistry!", "That the winds are really not infectious.",
              "The bean bursts noiselessly through the mould in the garden.", "the dear old bean.",
              "Out of its little hill faithfully rise the potato\u2019s dark green leaves.",
              "Thames Ditton\u2019s sister", "Long she was ; but I did not linger to pay court to her.",
              "Now that I was approaching journey\u2019s end", "It would be terrible if she turned out to be Flecker\u2019s one.",
              "supposing she came of the family of Jack\u2019s visitor, with Thornhill, who promised the opera?"]
for q in book_spans:
    qn = norm(q)
    hits = [p for p in (39, 40) if qn in norm(pages[p])]
    tot = S.count(qn)
    if not (hits and tot == 1):
        # apostrophes/dash variants are the only expected misses; record, do not hide
        fails.append(f"span not unique/verbatim on 39-40: {q[:50]!r} hits={hits} total={tot}")
print(f"book spans checked: {len(book_spans)}; failures so far: {len(fails)}")

ex = open("solving/findings/CJ-224__blitzen__parker-highways-surrey-ch23-excerpt.txt", encoding="utf-8").read()
check_parker = "Thames Ditton's sister, Long Ditton" in ex
print("Parker phrase 'Thames Ditton's sister, Long Ditton' in saved excerpt:", check_parker)
if not check_parker:
    fails.append("Parker phrase not in excerpt")
verbatim = ex.split("Verbatim passage")[1].split("Chapter XXIII text read")[0]
irish = re.search(r"Irish|malapropism", verbatim, re.I)
print("Irishman/malapropism in the verbatim passage:", bool(irish))

print(f"\nmechanical checks: failures {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
