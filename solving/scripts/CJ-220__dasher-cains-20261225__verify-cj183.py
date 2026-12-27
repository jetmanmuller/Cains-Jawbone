#!/usr/bin/env python3
"""CJ-220 independent verification of CJ-183 (Pages 33-34 inventory by olympia).

Own implementation (line-scan page parser), independent of the author's
CJ-183__olympia__audit-pages-33-34.py (which was also re-run separately:
18/18 PASS, exit 0). Verifies: pinned source SHA-256; 100 contiguous page
headings; Page 33/34 character counts (885/918 as recorded by CJ-183);
sentence counts (13 on Page 33, 14 on Page 34); all 18 spans displayed in
CJ-183 occur literally on their stated page; verbatim repetition count of
"I had never seen him so moved." == 2 on Page 33 and == 2 whole-book;
curly double-quote census 0/0 on each page; transcription anomalies as
printed ("it sai," Page 33; "reputation ;", "who he was ;" Page 34) present
and unemended; entry key phrases present. Exit 0 = all pass.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
PINNED = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

SPANS = [
    (33, "He was picking round among all she had left behind and found a box with his name on it."),
    (33, "Also it said, for he read it, I always pay my debts."),
    (33, "Unwrapped, it seemed to be a hundred box of Gourdoulis."),
    (33, "He started reading a letter from a woman, dead the same day."),
    (33, "I had yours but yesterday, it sai, though dated the third of February, in which you suppose me to be dead and buried."),
    (33, "I have already let you know I am still alive, he went on, but to say truth, I look upon my present circumstances to be exactly the same with those of departed spirits."),
    (33, "I had never seen him so moved."),
    (33, "Happily I was behind the armchair."),
    (33, "There were little bits of stuff like black pineapple on the carpet."),
    (33, "my gray hairs would go down in sorrow to the grave."),
    (34, "It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it."),
    (34, "I hope you have not been leading a double life, pretending to be wicked and being really good all the time."),
    (34, "That would be hypocrisy."),
    (34, "I wondered if he had ever been an innocent child feeding among the pantries."),
    (34, "Bills should always be met squarely."),
    (34, "He had always spoken as if his throat were full of jelly."),
    (34, "Now with a leer, he emitted sounds through this quag which shaped themselves into hints at some perpetual reward for valuable services rendered."),
    (34, "a bad workman who could not play one tool against another."),
]

KEY_PHRASES = {
    33: ["I always pay my debts", "Gourdoulis", "black pineapple",
         "gray hairs would go down in sorrow to the grave"],
    34: ["petty employ", "double life", "pantries", "met squarely",
         "throat were full of jelly", "quag", "perpetual reward",
         "bad workman who could not play one tool against another"],
}


def parse_pages(text):
    pages, current, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^## Page (\d+)\s*$", line)
        if m:
            if current is not None:
                pages[current] = "\n".join(buf).strip()
            current, buf = int(m.group(1)), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        pages[current] = "\n".join(buf).strip()
    return pages


def main():
    failures, notes = [], []
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PINNED:
        failures.append(f"SHA-256 mismatch: {digest}")
    text = raw.decode("utf-8")
    pages = parse_pages(text)
    if sorted(pages) != list(range(1, 101)):
        failures.append(f"headings not 1-100 contiguous (n={len(pages)})")
    for pg, want_chars, want_sents in ((33, 885, 13), (34, 918, 14)):
        body = pages.get(pg, "")
        if len(body) != want_chars:
            failures.append(f"Page {pg}: {len(body)} chars != CJ-183 recorded {want_chars}")
        sents = re.findall(r"[^.!?]+[.!?]", body)
        if len(sents) != want_sents:
            failures.append(f"Page {pg}: {len(sents)} sentences != CJ-183 recorded {want_sents}")
        for q in ("\u201c", "\u201d"):
            if body.count(q) != 0:
                failures.append(f"Page {pg}: curly double-quote U+{ord(q):04X} count {body.count(q)} != 0")
    for pg, span in SPANS:
        if span not in pages.get(pg, ""):
            failures.append(f"Page {pg}: span NOT literal: {span[:60]!r}...")
    for pg, phrases in KEY_PHRASES.items():
        for ph in phrases:
            if ph not in pages.get(pg, ""):
                failures.append(f"Page {pg}: key phrase missing: {ph!r}")
    rep = "I had never seen him so moved."
    if pages.get(33, "").count(rep) != 2:
        failures.append("Page 33 repetition count != 2")
    if text.count(rep) != 2:
        failures.append("whole-book repetition count != 2")
    # anomalies as printed (never emended)
    for pg, token in ((33, "it sai,"), (34, "reputation ;"), (34, "who he was ;")):
        if token not in pages.get(pg, ""):
            failures.append(f"Page {pg}: anomaly token {token!r} NOT present as printed")
    # whole-book page sets for two check tokens (informational cross-checks)
    def pages_with(tok):
        return sorted(p for p, b in pages.items() if tok in b)
    notes.append(f"'Gourdoulis' whole-book pages: {pages_with('Gourdoulis')}")
    notes.append(f"'black pineapple' whole-book pages: {pages_with('black pineapple')}")
    notes.append(f"'play one tool against another' whole-book pages: {pages_with('play one tool against another')}")
    print(f"source SHA-256: {digest}")
    print(f"pages parsed: {len(pages)}; spans checked: {len(SPANS)}")
    for n in notes:
        print(f"note: {n}")
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: CJ-220 independent audit of CJ-183 — pinned SHA-256 matches; "
          "Pages 33 (885 chars/13 sentences) and 34 (918 chars/14 sentences) match "
          "CJ-183's recorded counts; 18/18 spans literal on stated page; repetition "
          "count=2 on Page 33 and whole-book; curly double-quote census 0/0 on each "
          "page; anomalies present as printed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
