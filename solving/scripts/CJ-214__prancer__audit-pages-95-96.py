#!/usr/bin/env python3
"""CJ-214 offline and optional source/corpus audit for printed Pages 95–96.

Default: no network.  It pins the immutable novel hash, checks all 100 page
headings, derives the source sentence sequence independently (protecting the
abbreviation “Mr.” and retaining closing quotation marks), checks every
manifest quote/page and sentence disposition, and checks the displays in the
main and atomic findings.

Optional:
  --sources DIR  use an existing directory containing wordsworth-anthology,
                 marlowe, and holbrook GITenberg clones.
  --fetch        clone those three public-domain texts into a temporary
                 directory, then run the same source-needle checks.
  --corpus DIR   rerun the exact-phrase negative screens in a directory of
                 the 1,426-file general poetry/prose XML corpus.

The script never edits Cains_Jawbone_full_text.md.  A zero corpus hit is only
a screen result, not proof that no source can exist.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDINGS = ROOT / "solving/findings"
MANIFEST = FINDINGS / "CJ-214__prancer__pages-95-96-manifest.json"
MAIN = FINDINGS / "CJ-214__prancer__pages-95-96-allusions.md"
INDEX = FINDINGS / "CJ-214__prancer__atomic-index.json"
EXPECTED_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# These are source-text needles, not novel quotations.  Whitespace and case
# are normalized because the Gutenberg files use line wrapping and CR/LF.
SOURCE_NEEDLES = {
    "wordsworth-anthology": [
        "INTIMATIONS OF IMMORTALITY FROM RECOLLECTIONS OF EARLY CHILDHOOD",
        "The Child is father",
    ],
    "marlowe": [
        "Stole some from Hebe (Hebe Jove's cup filled)",
        "A draught of flowing nectar she requested",
    ],
    "holbrook": [
        "Arachne showed Leda and the swan",
        "Fair Hebe, the goddess of youth, was their cupbearer",
    ],
}
CLONES = {
    "wordsworth-anthology": "https://github.com/GITenberg/Six-Centuries-of-English-Poetry--Tennyson-to-Chaucer_30235.git",
    "marlowe": "https://github.com/GITenberg/Hero-and-Leander_18781.git",
    "holbrook": "https://github.com/GITenberg/-Round-the-Year-in-Myth-and-Song_44765.git",
}
# Every pattern below was run against the retained general corpus during the
# author run and returned zero exact hits.  Keep the list explicit so a new
# corpus cannot silently make a “no exact hit” statement look verified.
NEGATIVE_PATTERNS = [
    "Holy Mr. Herbert",
    "John Montagu",
    "Jifjaffa",
    "Leda and Hebe",
    "Loganberry Kiss",
    "Plover's Lunch",
    "Plover’s Lunch",
    "gars me grue",
    "gars us grue",
    "Still gars",
    "I would rather have written that poem",
    "Meed kissing laces",
    "kissing laces",
    "uninterrupted session",
    "I gave my swan a drink",
    "a find young Tippy Tea",
    "the possible her",
    "that hurts and is desired",
    "turning a Somerset",
    "outside Jifjaffa",
    "my Ode on the Intimations",
    "whenever I adventure on stew",
    "Man's inhumanity to man",
]


def fail(_ok: bool, message: str) -> bool:
    # Every call is a failure path; returning False is essential so a printed
    # error cannot be hidden by an otherwise successful audit.
    print("FAIL " + message)
    return False


def load_pages(text: str) -> dict[int, str]:
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}


def source_sentences(page: str) -> list[str]:
    # “Mr.” is the only abbreviation protected here.  The lookbehind includes
    # closing curly/straight quotes so Page 96 sentence 8 remains one sentence.
    protected = page.replace("Mr.", "Mr<ABBR>")
    return [
        s.replace("Mr<ABBR>", "Mr.")
        for s in re.split(r"(?<=[.?!…”\"'])\s+", protected)
        if s
    ]


def normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text).casefold()


def text_files(directory: Path) -> list[Path]:
    return [p for p in directory.rglob("*") if p.is_file() and p.suffix.lower() in {".txt", ".xml", ".htm", ".html"}]


def check_sources(base: Path, ok: bool) -> bool:
    for name, needles in SOURCE_NEEDLES.items():
        directory = base / name
        if not directory.is_dir():
            ok = fail(ok, f"missing source clone: {directory}")
            continue
        files = text_files(directory)
        if not files:
            ok = fail(ok, f"no text files in {directory}")
            continue
        bodies = [(p, normalized(p.read_text(encoding="utf-8", errors="replace"))) for p in files]
        for needle in needles:
            hits = [str(p) for p, body in bodies if normalized(needle) in body]
            if not hits:
                ok = fail(ok, f"{name}: source needle absent: {needle!r}")
            else:
                print(f"source needle: OK ({name}: {needle})")
    return ok


def fetch_sources(ok: bool) -> bool:
    with tempfile.TemporaryDirectory(prefix="cj214-sources-") as tmp:
        base = Path(tmp)
        for name, url in CLONES.items():
            destination = base / name
            print(f"cloning {name}")
            result = subprocess.run(
                ["git", "clone", "--depth", "1", url, str(destination)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
            )
            if result.returncode:
                ok = fail(ok, f"clone failed for {name}: {result.stderr.strip()}")
        if ok:
            ok = check_sources(base, ok)
    return ok


def check_corpus(base: Path, ok: bool) -> bool:
    files = text_files(base)
    if not files:
        return fail(ok, f"no corpus text/XML files in {base}")
    bodies = [p.read_text(encoding="utf-8", errors="replace") for p in files]
    print(f"corpus files: {len(files)}")
    for pattern in NEGATIVE_PATTERNS:
        count = sum(body.casefold().count(pattern.casefold()) for body in bodies)
        print(f"negative screen {pattern!r}: {count} exact hit(s)")
        if count:
            ok = fail(ok, f"negative screen no longer zero: {pattern!r} ({count} hits)")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, help="existing source-clone directory")
    parser.add_argument("--fetch", action="store_true", help="clone the three retained public-domain texts")
    parser.add_argument("--corpus", type=Path, help="general corpus directory for exact-phrase negative screens")
    parser.add_argument("--check", action="store_true", help="explicit offline check (default)")
    args = parser.parse_args()
    ok = True

    raw = SOURCE.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        ok = fail(ok, f"source hash {digest} != {EXPECTED_SHA256}")
    else:
        print("source hash: OK")

    text = raw.decode("utf-8")
    pages = load_pages(text)
    if sorted(pages) != list(range(1, 101)) or len(pages) != 100:
        ok = fail(ok, f"page headings: {sorted(pages)}")
    else:
        print("100 unique printed page headings: OK")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("source_sha256") != digest:
        ok = fail(ok, "manifest source hash does not match source")
    if data.get("pages") != [95, 96]:
        ok = fail(ok, "manifest pages must be exactly [95, 96]")
    entries = data["entries"]
    sentences = data["sentences"]
    entry_ids = [e["id"] for e in entries]
    sentence_ids = [s["id"] for s in sentences]
    if len(entry_ids) != len(set(entry_ids)):
        ok = fail(ok, "duplicate entry IDs")
    if len(sentence_ids) != len(set(sentence_ids)):
        ok = fail(ok, "duplicate sentence IDs")
    if len(entries) != 26 or len(sentences) != 24:
        ok = fail(ok, f"expected 26 entries and 24 sentences, got {len(entries)} and {len(sentences)}")

    required = {
        "id", "page", "quote", "sentences", "discourse_layer", "disposition",
        "source", "source_date", "confidence", "falsifier",
    }
    sentence_by_id = {s["id"]: s for s in sentences}
    covered: set[str] = set()
    quote_count = 0
    for entry in entries:
        eid = entry["id"]
        missing = required - set(entry)
        if missing:
            ok = fail(ok, f"{eid}: missing manifest fields {sorted(missing)}")
            continue
        page = entry["page"]
        quote = entry["quote"]
        if page not in pages or quote not in pages[page]:
            ok = fail(ok, f"{eid}: quote not literally on Page {page}: {quote!r}")
        else:
            quote_count += 1
        if entry["source_date"] != "20261225":
            ok = fail(ok, f"{eid}: wrong source access date")
        for sid in entry["sentences"]:
            if sid not in sentence_by_id:
                ok = fail(ok, f"{eid}: unknown sentence {sid}")
                continue
            sentence = sentence_by_id[sid]
            if sentence["page"] != page:
                ok = fail(ok, f"{eid}: {sid} is on Page {sentence['page']}, not {page}")
            covered.add(sid)

    sentence_count = 0
    for sentence in sentences:
        sid = sentence["id"]
        page = sentence["page"]
        if sentence["text"] not in pages.get(page, ""):
            ok = fail(ok, f"{sid}: sentence not literally on Page {page}")
        else:
            sentence_count += 1
        if sid not in covered:
            ok = fail(ok, f"{sid}: no inventory disposition covers this sentence")

    # Re-derive every source sentence and compare the complete sequence, not
    # merely the number of manifest rows.
    for page_number in data["pages"]:
        expected = source_sentences(pages[page_number])
        actual = [s["text"] for s in sentences if s["page"] == page_number]
        if actual != expected:
            ok = fail(ok, f"Page {page_number}: manifest sentence sequence/count ({len(actual)}) != source ({len(expected)})")
        expected_ids = {s["id"] for s in sentences if s["page"] == page_number}
        missing = expected_ids - covered
        print(f"Page {page_number}: {len(expected)} source sentences; {len(missing)} uncovered")
        if missing:
            ok = fail(ok, f"Page {page_number}: uncovered {sorted(missing)}")

    # Check the actual Markdown displays, not only the JSON.
    if not MAIN.exists():
        ok = fail(ok, "missing main finding")
        main_text = ""
    else:
        main_text = MAIN.read_text(encoding="utf-8")
    display_count = 0
    for entry in entries:
        if entry["id"] not in main_text or entry["quote"] not in main_text:
            ok = fail(ok, f"main finding lacks manifest entry/quote: {entry['id']}")
        else:
            display_count += 1
    main_rows = re.findall(r"^\| (P\d+-\d+) \| (\d+) \| \"(.*?)\" \|", main_text, flags=re.M)
    if len(main_rows) != len(entries):
        ok = fail(ok, f"main table row count {len(main_rows)} != {len(entries)}")
    for eid, page_text, quote in main_rows:
        page = int(page_text)
        if page not in pages or quote.replace("\\|", "|") not in pages[page]:
            ok = fail(ok, f"main display {eid}: quote not on Page {page}")

    # Atomic files use labeled curly-quote blocks rather than table rows.
    atomic_groups: dict[str, list[dict]] = {}
    for entry in entries:
        if entry.get("atomic"):
            atomic_groups.setdefault(entry["atomic"], []).append(entry)
    atomic_count = 0
    for filename, group in sorted(atomic_groups.items()):
        path = FINDINGS / filename
        if not path.exists():
            ok = fail(ok, f"missing atomic finding: {filename}")
            continue
        body = path.read_text(encoding="utf-8")
        blocks = re.findall(r"\*\*Exact quotes? \(Page (\d+)\):\*\*(.*?)(?:\n\n|\Z)", body, flags=re.S)
        displayed: list[tuple[int, str]] = []
        for page_text, block in blocks:
            displayed.extend((int(page_text), q) for q in re.findall(r"“([^”]+)”", block))
        for entry in group:
            page = entry["page"]
            quote = entry["quote"]
            if (page, quote) not in displayed:
                ok = fail(ok, f"{filename}: labeled exact quote missing/mismatched: {quote!r}")
            else:
                atomic_count += 1
            if quote not in body:
                ok = fail(ok, f"{filename}: manifest quote absent: {quote!r}")
        for page, quote in displayed:
            if page not in pages or quote not in pages[page]:
                ok = fail(ok, f"{filename}: displayed quote not on Page {page}: {quote!r}")

    if INDEX.exists():
        index = json.loads(INDEX.read_text(encoding="utf-8"))
        index_entries = index.get("entries", [])
        if len(index_entries) != 8:
            ok = fail(ok, f"atomic index should have 8 rows, got {len(index_entries)}")
        for row in index_entries:
            path = FINDINGS / row["file"]
            if not path.exists():
                ok = fail(ok, f"atomic index missing file: {row['file']}")
            if row["quote"] not in path.read_text(encoding="utf-8", errors="replace") if path.exists() else True:
                ok = fail(ok, f"atomic index quote absent: {row['file']}")
    else:
        ok = fail(ok, "missing atomic index")

    print(f"manifest quote/page anchors: {quote_count}/{len(entries)}")
    print(f"manifest sentence/page anchors: {sentence_count}/{len(sentences)}")
    print(f"main/atomic display quote/page anchors: {display_count + atomic_count}")

    if args.fetch:
        ok = fetch_sources(ok)
    elif args.sources:
        ok = check_sources(args.sources, ok)
    if args.corpus:
        ok = check_corpus(args.corpus, ok)

    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
