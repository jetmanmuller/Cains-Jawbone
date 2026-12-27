#!/usr/bin/env python3
"""Audit CJ-210 (cupid-20261225): printed Pages 87-88 quote/page manifest.

Offline by default: verifies the pinned source fingerprint, the 100 page
headings, every manifest quote literally on its stated printed page, and
that every manifest quote is displayed in the main CJ-210 finding.

Optional --corpus DIR: also verifies the long source match relied on in
the finding (the Masefield refrain line) occurs, case-insensitively and
punctuation-insensitively via a simple token run search, in a local
public-domain corpus directory such as the CJ-188 English Gutenberg
poetry corpus. The corpus itself is never committed; without --corpus
that check is reported as skipped. Corpus XML tags are stripped before
tokenizing (CJ-203 lesson).

Exit 0 = all performed checks pass; 1 = failures.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = ROOT / "solving/findings/CJ-210__cupid-20261225__pages-87-88-manifest.json"
FINDING = ROOT / "solving/findings/CJ-210__cupid-20261225__pages-87-88-allusions.md"

LONG_MATCHES = [
    ("Masefield Captain Stratton's Fancy refrain (Page 87)",
     "of the old bold mate of henry morgan"),
]


def tokens(text):
    return re.findall(r"[a-z']+", text.lower().replace("’", "'"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--corpus", default=None,
                    help="optional local corpus dir for the long-match check")
    args = ap.parse_args()

    failures = []
    checks = 0

    def check(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    raw = SOURCE.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == data["source_sha256"],
          "source SHA-256 differs from manifest pin")

    text = raw.decode("utf-8")
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {}
    order = []
    for i in range(1, len(parts), 2):
        n = int(parts[i])
        pages[n] = parts[i + 1].strip()
        order.append(n)
    check(order == list(range(1, 101)), "page headings are not exactly 1-100 in order")
    check(87 in pages and 88 in pages, "Pages 87/88 missing")

    finding_text = FINDING.read_text(encoding="utf-8") if FINDING.exists() else ""
    check(bool(finding_text), "main CJ-210 finding missing (needed for display check)")

    for e in data["quotes"]:
        q = e["quote"]
        check(q in pages[e["page"]],
              f"{e['id']} quote not literal on Page {e['page']}: {q[:60]}...")
        check(q in finding_text,
              f"{e['id']} quote not displayed verbatim in main finding: {q[:60]}...")

    if args.corpus:
        corpus = Path(args.corpus)
        files = [f for f in corpus.rglob("*") if f.suffix in (".txt", ".xml") and f.is_file()]
        check(bool(files), f"corpus dir {corpus} contains no .txt/.xml files")
        needle_tokens = {name: tokens(phrase) for name, phrase in LONG_MATCHES}
        found = {name: False for name, _ in LONG_MATCHES}
        for path in files:
            if all(found.values()):
                break
            try:
                raw_ct = path.read_text(encoding="utf-8", errors="replace")
                ctoks = tokens(re.sub(r"<[^>]+>", " ", raw_ct))
            except OSError:
                continue
            for name, nt in needle_tokens.items():
                if found[name]:
                    continue
                n = len(nt)
                for i in range(len(ctoks) - n + 1):
                    if ctoks[i:i + n] == nt:
                        found[name] = True
                        break
        for name, ok in found.items():
            check(ok, f"long match not found in corpus: {name}")
    else:
        print("SKIP corpus long-match checks (pass --corpus DIR to run them)")

    print(f"CJ-210 audit: {checks} checks, {len(failures)} failures")
    for f in failures:
        print("FAIL:", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
