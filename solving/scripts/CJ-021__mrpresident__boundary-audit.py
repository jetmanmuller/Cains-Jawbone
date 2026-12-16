#!/usr/bin/env python3
"""Reproduce a bounded lexical boundary-search dossier for CJ-021.

Lexical overlap is candidate discovery only, never an adjacency score. Uses
only the 100 printed page sections in the repository's primary text.
"""
from __future__ import annotations
import math, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
OUT = ROOT / "solving/findings/CJ-021__mrpresident__boundary-audit.txt"
CHECKS = {
    6: ["I used of course to have nightmares of the Speckled Band, and awfully scream down the house."],
    7: ["But I had always found Conrad unreadable, as far from English as the Poles, and did not mean to try again."],
    8: ["Then he twiddled the black knobby thing, and Mr. Hall burst in upon us. The knobby thing was black and red."],
    9: ["I remembered that, when I was returning after a fortnight’s absence during which my assistant Charles Day had deputised for me in my lectures on mineralogy at Peebles University, a tactless hand had left on the blackboard : “Let us work while it is yet Day ; for the Knight cometh when no man can work.”"],
    10: ["My mistress wore them ; was it for that that I had begun to tire of her already?"],
    19: ["He twiddled the polished knob and Mr. Hall came into the room again."],
    90: ["While my mind had been thus far away, a grotesque looking old gentleman had fluttered like a bat to the seat between us"],
    91: ["In my youth I had been worried that I bore the same name as Newbolt’s admiral and Shakespeare’s sergeant"],
    86: ["Next day I let Caroline Jasmine---what a name!---do her very damnedest for my guest."],
    99: ["And she wore a mauve love-knot on her breast, and the ends were unequal."],
}
STOP = set("""a an the and or but if as of to in on at by for from with into about over
under before after then than that this these those it its is was were be been
being have has had do did can could would should will may might must not no nor
so very i me my we us our he him his she her hers they them their you your who
whom what which when where why how all any each every some more most much such
same other another own only also just even still again there here now""".split())

def parse_pages(text):
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): " ".join(parts[i + 1].split()) for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)): raise SystemExit("expected exactly Pages 1–100")
    return pages

def sentences(text):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]

def tokens(text):
    return [w.lower() for w in re.findall(r"[A-Za-z’'-]+", text) if len(w) > 2 and w.lower() not in STOP]

def main():
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    failures = [(page, quote) for page, quotes in CHECKS.items() for quote in quotes if quote not in pages[page]]
    if failures:
        raise SystemExit(f"quote/page mismatch: {failures!r}")
    starts = {n: sentences(pages[n])[:3] for n in pages}
    ends = {n: sentences(pages[n])[-3:] for n in pages}
    st = {n: tokens(" ".join(ends[n])) for n in pages}
    ht = {n: tokens(" ".join(starts[n])) for n in pages}
    hdf = Counter(w for terms in ht.values() for w in set(terms))
    edf = Counter(w for terms in st.values() for w in set(terms))
    lines = ["CJ-021 boundary dossier — Cains_Jawbone_full_text.md only",
             "Printed-page starts/ends and IDF lexical overlap screens. Ranking is a discovery aid, not evidence of adjacency.", ""]
    for n in pages:
        lines += [f"PAGE {n:02d} START: {starts[n][0]}", f"         END:   {ends[n][-1]}"]
    for seed in range(6, 11):
        ranked=[]
        for target in pages:
            if target == seed: continue
            overlap=set(st[seed]) & set(ht[target])
            if overlap:
                score=sum(math.log(101/(hdf[w]+1)) for w in overlap)
                ranked.append((score,target,sorted(overlap)))
        lines += [f"\nFORWARD RANKING — SEED {seed} tail (last 3 sentences) vs other page starts (first 3 sentences)"]
        for score,target,overlap in sorted(ranked,key=lambda r:(-r[0],r[1]))[:15]:
            lines.append(f"Page {target:02d} score={score:.3f} overlap={','.join(overlap)} START: {' '.join(starts[target])}")
    candidates={6:90,7:91,8:19,9:86,10:99}
    for seed,target in candidates.items():
        ranked=[]
        for pred in pages:
            if pred == target: continue
            overlap=set(ht[target]) & set(st[pred])
            if overlap:
                score=sum(math.log(101/(edf[w]+1)) for w in overlap)
                ranked.append((score,pred,sorted(overlap)))
        lines += [f"\nREVERSE RANKING — illustrative candidate Page {target} opening vs all page endings (seed {seed})"]
        for score,pred,overlap in sorted(ranked,key=lambda r:(-r[0],r[1]))[:10]:
            lines.append(f"Page {pred:02d} score={score:.3f} overlap={','.join(overlap)} END: {' '.join(ends[pred])}")
    lines += ["", "Coverage: each of five seed tails compared with 99 other starts (495 forward comparisons); each of five illustrative openings compared with 99 other endings (495 reverse comparisons). All 100 first/last sentences are printed above.", "Limitation: ranking is lexical, not semantic; non-overlap and omitted ranks are not proof against continuity. The attempt manually reviews only the named illustrative candidates and leaves all other outcomes open."]
    OUT.write_text("\n".join(lines)+"\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}; 100 pages, 5 forward × 99, 5 reverse × 99")

if __name__ == '__main__': main()
