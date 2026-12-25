#!/usr/bin/env python3
"""Offline CJ-204 audit for printed Pages 75-76.

Checks the pinned primary-source hash, all 100 page headings, every manifest
quote and sentence against its stated printed page, sentence coverage, and the
page-quote table rows in the CJ-204 findings.  It does not consult or fetch any
external source and never edits the primary text.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
MANIFEST = ROOT / "solving/findings/CJ-204__prancer__pages-75-76-manifest.json"
FINDINGS = ROOT / "solving/findings"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"


def load_pages(text: str) -> dict[int, str]:
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}


def main() -> int:
    ok = True
    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"FAIL source hash: {digest} != {EXPECTED_SHA256}")
        ok = False
    else:
        print("source hash: OK")

    text = raw.decode("utf-8")
    pages = load_pages(text)
    expected_headings = list(range(1, 101))
    if sorted(pages) != expected_headings or len(pages) != 100:
        print(f"FAIL page headings: {sorted(pages)}")
        ok = False
    else:
        print("100 unique printed page headings: OK")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("source_sha256") != digest:
        print("FAIL manifest source hash does not match source")
        ok = False
    entries = data["entries"]
    sentences = data["sentences"]
    entry_ids = [e["id"] for e in entries]
    sentence_ids = [s["id"] for s in sentences]
    if len(entry_ids) != len(set(entry_ids)):
        print("FAIL duplicate entry IDs")
        ok = False
    if len(sentence_ids) != len(set(sentence_ids)):
        print("FAIL duplicate sentence IDs")
        ok = False

    sentence_by_id = {s["id"]: s for s in sentences}
    covered: set[str] = set()
    quote_count = 0
    for entry in entries:
        eid = entry["id"]
        page = entry["page"]
        quote = entry["quote"]
        if page not in pages:
            print(f"FAIL {eid}: page {page} missing")
            ok = False
            continue
        if quote not in pages[page]:
            print(f"FAIL {eid}: quote not literally on Page {page}: {quote!r}")
            ok = False
        else:
            quote_count += 1
        for sid in entry["sentences"]:
            if sid not in sentence_by_id:
                print(f"FAIL {eid}: unknown sentence {sid}")
                ok = False
                continue
            sentence = sentence_by_id[sid]
            if sentence["page"] != page:
                print(f"FAIL {eid}: {sid} is on Page {sentence['page']}, not {page}")
                ok = False
            covered.add(sid)

    sentence_count = 0
    for sentence in sentences:
        sid = sentence["id"]
        page = sentence["page"]
        if sentence["text"] not in pages.get(page, ""):
            print(f"FAIL {sid}: sentence not literally on Page {page}")
            ok = False
        else:
            sentence_count += 1
        if sid not in covered:
            print(f"FAIL {sid}: no inventory disposition covers this sentence")
            ok = False

    # Derive the expected sentence sequence from the source, not from the
    # manifest.  This makes an omitted sentence a real coverage failure.
    for page in data["pages"]:
        expected_sentences = [
            s for s in re.split(r"(?<=[.?!])\s+", pages.get(page, "")) if s
        ]
        manifest_sentences = [s["text"] for s in sentences if s["page"] == page]
        if manifest_sentences != expected_sentences:
            print(
                f"FAIL Page {page}: manifest sentence sequence/count "
                f"({len(manifest_sentences)}) != source ({len(expected_sentences)})"
            )
            ok = False
        expected = {s["id"] for s in sentences if s["page"] == page}
        missing = expected - covered
        print(f"Page {page}: {len(expected_sentences)} source sentences; {len(missing)} uncovered")
        if missing:
            ok = False

    # Check the actual Markdown displays, not only the manifest.  Main inventory
    # rows carry an entry ID; atomic evidence rows carry only the page number.
    main_path = FINDINGS / "CJ-204__prancer__pages-75-76-allusions.md"
    display_count = 0
    if not main_path.exists():
        print(f"FAIL missing main finding: {main_path}")
        ok = False
    else:
        main_text = main_path.read_text(encoding="utf-8")
        main_rows = re.findall(r'^\| (P\d+-\d+) \| (\d+) \| "(.+?)" \|', main_text, flags=re.M)
        for eid, page_text, quote in main_rows:
            display_count += 1
            page = int(page_text)
            if page not in pages or quote not in pages[page]:
                print(f"FAIL main display {eid}: quote not on Page {page}")
                ok = False
        for entry in entries:
            if entry["id"] not in main_text or entry["quote"] not in main_text:
                print(f"FAIL main finding lacks manifest entry/quote: {entry['id']}")
                ok = False

    for path in sorted(FINDINGS.glob("CJ-204__prancer__*.md")):
        if path == main_path:
            continue
        body = path.read_text(encoding="utf-8")
        for page_text, quote in re.findall(r'^\| (\d+) \| "(.+?)" \|', body, flags=re.M):
            display_count += 1
            page = int(page_text)
            if page not in pages or quote not in pages[page]:
                print(f"FAIL {path.name}: quote not on Page {page}: {quote!r}")
                ok = False

    print(f"manifest quote/page anchors: {quote_count}/{len(entries)}")
    print(f"manifest sentence/page anchors: {sentence_count}/{len(sentences)}")
    print(f"finding display quote/page anchors: {display_count}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
