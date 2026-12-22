#!/usr/bin/env python3
"""Offline mechanical verifier for CJ-186 (printed Pages 39-40 inventory).

Verifies:
- SHA-256 of Cains_Jawbone_full_text.md
- Page 39 and 40 header/body line numbers, char/word/sentence counts,
  apostrophes, double quotes, spaced semicolons, and triple hyphens
- Every manifest entry quote occurs verbatim on the declared page
- Whole-book exact page lists match manifest whole_book_token / whole_book_pages
- CJ-002 and CJ-004 anchor coverage on Pages 39 and 40
- All CJ-186 findings exist and contain no disallowed/contaminated URL fragments
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT_PATH = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST_PATH = ROOT / "solving/findings/CJ-186__levi__pages-39-40-quote-manifest.json"
MAIN_FINDING = ROOT / "solving/findings/CJ-186__levi__pages-39-40-allusion-inventory.md"


def parse_pages(text: str) -> dict[int, tuple[int, int, str]]:
    lines = text.splitlines()
    out: dict[int, tuple[int, int, str]] = {}
    for p in range(1, 101):
        hdr = f"## Page {p}"
        if hdr in lines:
            idx = lines.index(hdr)
            body_idx = idx + 2
            out[p] = (idx + 1, body_idx + 1, lines[body_idx])
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Exit non-zero on any failure")
    parser.parse_args()

    checks = 0
    failures: list[str] = []

    def check(cond: bool, label: str) -> None:
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(label)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    raw = TEXT_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    check(sha == manifest["source_sha256"], f"source SHA-256 mismatch: {sha}")

    text = raw.decode("utf-8")
    pages = parse_pages(text)
    check(len(pages) == 100, f"expected 100 pages, got {len(pages)}")

    for p_str, stats in manifest["pages"].items():
        p = int(p_str)
        hdr_line, body_line, body = pages[p]
        sents = re.split(r"(?<=[.!?])\s+", body.strip())
        check(hdr_line == stats["header_line"], f"P{p} header_line: {hdr_line} != {stats['header_line']}")
        check(body_line == stats["body_line"], f"P{p} body_line: {body_line} != {stats['body_line']}")
        check(len(body) == stats["chars"], f"P{p} chars: {len(body)} != {stats['chars']}")
        check(len(body.split()) == stats["whitespace_words"], f"P{p} words mismatch")
        check(len(sents) == stats["sentences"], f"P{p} sentences: {len(sents)} != {stats['sentences']}")
        check(body.count("\u2019") == stats["curly_apostrophes"], f"P{p} curly_apostrophes mismatch")
        check(body.count("'") == stats["straight_apostrophes"], f"P{p} straight_apostrophes mismatch")
        dq_curly = body.count("\u201c") + body.count("\u201d")
        check(dq_curly == stats["curly_double_quotes"], f"P{p} curly_double_quotes mismatch")
        check(body.count('"') == stats["straight_double_quotes"], f"P{p} straight_double_quotes mismatch")
        check(body.count(" ; ") == stats["spaced_semicolons"], f"P{p} spaced_semicolons mismatch")
        check(body.count("---") == stats["triple_hyphens"], f"P{p} triple_hyphens mismatch")

    seen_ids: set[str] = set()
    for entry in manifest["entries"]:
        eid = entry["id"]
        check(eid not in seen_ids, f"duplicate entry id {eid}")
        seen_ids.add(eid)
        p = entry["page"]
        _, _, body = pages[p]
        sents = re.split(r"(?<=[.!?])\s+", body.strip())
        sidx = entry["sentence"] - 1
        check(0 <= sidx < len(sents), f"{eid} sentence index out of range")
        check(entry["quote"] in body, f"{eid} quote not verbatim on P{p}: {entry['quote']!r}")
        check(entry["quote"] in sents[sidx], f"{eid} quote not in declared S{entry['sentence']:02d}")
        if entry["atomic"] is not None:
            apath = ROOT / entry["atomic"]
            check(apath.exists(), f"{eid} atomic file missing: {entry['atomic']}")
        tok = entry["whole_book_token"]
        pat = re.compile(r"\b" + re.escape(tok) + r"\b", re.IGNORECASE) if tok != "M.D." else re.compile(r"\bM\.D\.")
        hits = sorted(pg for pg, (_, _, b) in pages.items() if pat.search(b))
        check(hits == entry["whole_book_pages"], f"{eid} whole_book_pages for {tok!r}: {hits} != {entry['whole_book_pages']}")

    for a in manifest["cj002_anchors"]:
        _, _, body = pages[a["page"]]
        check(a["name"] in body, f"CJ-002 anchor {a['name']!r} missing from P{a['page']}")

    for a in manifest["cj004_anchors"]:
        _, _, body = pages[a["page"]]
        check(a["text"] in body, f"CJ-004 anchor {a['text']!r} missing from P{a['page']}")

    main_txt = MAIN_FINDING.read_text(encoding="utf-8")
    for entry in manifest["entries"]:
        check(entry["id"] in main_txt, f"{entry['id']} missing from main finding")

    # Verify zero disallowed/contaminated URLs appear as markdown links in any CJ-186 finding.
    disallowed = manifest["disallowed_url_fragments"]
    for fp in sorted((ROOT / "solving/findings").glob("CJ-186__levi__*.md")):
        md = fp.read_text(encoding="utf-8")
        urls = re.findall(r"https?://[^\s)>]+", md)
        for u in urls:
            ul = u.lower()
            if ul.startswith("https://github.com/jetmanmuller/cains-jawbone/"):
                continue
            for bad in disallowed:
                check(bad not in ul, f"disallowed URL fragment {bad!r} in {fp.name}: {u}")

    print(f"CJ-186 verify: {checks} checks, {len(failures)} failures")
    for f in failures:
        print(f"  FAIL: {f}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
