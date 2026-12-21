#!/usr/bin/env python3
"""Deterministic exact-quote, offset, coverage, and structure audit for CJ-171 (Pages 9-10).

Standard library only. Usage:
    python3 solving/scripts/CJ-171__rhodes__audit-pages-9-10.py --generate
    python3 solving/scripts/CJ-171__rhodes__audit-pages-9-10.py --check
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

EXPECTED_SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

MAIN_FINDING = "solving/findings/CJ-171__rhodes__pages-9-10-allusion-inventory.md"
AUDIT_JSON = "solving/findings/CJ-171__rhodes__pages-9-10-audit.json"
ATOMIC_FINDINGS = [
    "solving/findings/CJ-171__rhodes__p9-wilde-earnest-lower-orders.md",
    "solving/findings/CJ-171__rhodes__p9-john-9-4-day-knight.md",
    "solving/findings/CJ-171__rhodes__p9-peebles-university.md",
    "solving/findings/CJ-171__rhodes__p10-hyacinth-jasmine-calendar.md",
    "solving/findings/CJ-171__rhodes__p10-gourdoulis-cigarettes.md",
    "solving/findings/CJ-171__rhodes__p10-etam-hosiery.md",
    "solving/findings/CJ-171__rhodes__p10-boots-singular-plural.md",
]

REQUIRED_HEADINGS = [
    "## Claim",
    "## Evidence",
    "## Reasoning",
    "## Alternatives considered",
    "## Confidence",
    "## Sources consulted",
    "## Verification",
]

FORBIDDEN_URL_HOSTS = (
    "reddit.com",
    "studocu.com",
    "prezi.com",
    "scribd.com",
    "fandom.com",
)

# Exact candidate specifications (sentence coverage must partition all text of Pages 9 and 10).
ENTRIES_SPEC = [
    # Page 9
    (9, "S1", "The sound of the bell, as of a boding gnat, just came to me.", "narrative_prose", "included_unresolved", None, "Possible (lexical) / Unresolved (source)", True),
    (9, "S2", "The finger causing it was, I knew, the index of a most skilful hand,", "narrative_prose", "excluded_ordinary_lexical", None, "Established (literal)", False),
    (9, "S2", "one I had commanded, one that would pluck me from embarrassment, and yet one I vaguely distrusted.", "narrative_prose", "excluded_ordinary_idiom", None, "Established (idiom)", False),
    (9, "S3-S4", "Really, if the lower orders don’t set us a good example, what on earth is the use of them? They seem, as a class, to have absolutely no sense of responsibility….", "unmarked_embedded_quotation", "included_identified", "solving/findings/CJ-171__rhodes__p9-wilde-earnest-lower-orders.md", "Probable", False),
    (9, "S5", "One had to be in the key for such things.", "narrative_prose", "included_unresolved", None, "Unresolved (if allusive) / Possible (idiom)", True),
    (9, "S6", "I felt I should enjoy it as I got used to it.", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (9, "S7", "The bell again, and then a far sensation of feet.", "narrative_prose", "included_unresolved", None, "Unresolved", True),
    (9, "S8", "I was glad the man had come ; time was not unlimited.", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (9, "S9", "I remembered that, when I was returning", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (9, "S9", "after a fortnight’s absence", "narrative_prose", "excluded_ordinary_british", None, "Established (lexical)", False),
    (9, "S9", "during which my assistant Charles Day had deputised for me in my lectures on mineralogy", "narrative_prose", "included_name_lexical_note", None, "Possible (local name echo)", False),
    (9, "S9", "at Peebles University,", "narrative_prose", "included_identified_toponym", "solving/findings/CJ-171__rhodes__p9-peebles-university.md", "Possible", False),
    (9, "S9", "a tactless hand had left on the blackboard :", "narrative_prose", "excluded_framing_prior_af", None, "Established (span) / Probable (AF-CJ-074 framing)", False),
    (9, "S9", "“Let us work while it is yet Day ; for the Knight cometh when no man can work.”", "double_quoted_recalled_inscription", "included_identified", "solving/findings/CJ-171__rhodes__p9-john-9-4-day-knight.md", "Probable", False),
    # Page 10
    (10, "S1", "Then came Hyacinth’s day.", "narrative_prose", "included_identified_multi_candidate", "solving/findings/CJ-171__rhodes__p10-hyacinth-jasmine-calendar.md", "Possible", True),
    (10, "S2", "He laughed when he remembered that, as we were walking round the garden,", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (10, "S2", "and said it was too late for Jasmine’s day at any rate.", "indirect_speech", "included_identified_multi_candidate", "solving/findings/CJ-171__rhodes__p10-hyacinth-jasmine-calendar.md", "Possible", True),
    (10, "S3", "I liked to hear him laugh,", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (10, "S3", "and thought it was absurd for him to be called after what the man Boots didn’t understand.", "narrative_prose", "included_unresolved", "solving/findings/CJ-171__rhodes__p10-boots-singular-plural.md", "Unresolved", True),
    (10, "S4", "The latter’s way of expressing himself seemed to me childish ; why should we, of all people, use singular for plural and plural for singular?", "narrative_prose_rhetorical_question", "included_unresolved", "solving/findings/CJ-171__rhodes__p10-boots-singular-plural.md", "Unresolved", True),
    (10, "S5", "They went back two days and formulated their bet, till I could have howled.", "narrative_prose", "excluded_ordinary_idiom", None, "Established (literal)", False),
    (10, "S6", "If he got the third point,", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (10, "S6", "she’d owe him a box of a hundred Egyptian cigarettes---Gourdoulis,", "narrative_prose", "included_identified_commercial", "solving/findings/CJ-171__rhodes__p10-gourdoulis-cigarettes.md", "Probable", False),
    (10, "S6", "and if she won, he’d give her three pairs of Etam dawn mist, ten inches.", "narrative_prose", "included_identified_partial_unresolved", "solving/findings/CJ-171__rhodes__p10-etam-hosiery.md", "Probable (Etam) / Possible (size) / Unresolved (shade)", True),
    (10, "S7", "They looked so bright about it all.", "narrative_prose", "excluded_ordinary", None, "Established (ordinary)", False),
    (10, "S8", "She drooped long seed pearl things right over the soup.", "narrative_prose", "included_lexical_note", None, "Established (lexical)", False),
    (10, "S9", "Ear-drops, as my mother had called them, I never could abide ;", "narrative_prose", "included_lexical_note", None, "Established (lexical)", False),
    (10, "S9", "probably because I belonged to the other side of the family.", "narrative_prose", "excluded_ordinary_idiom", None, "Established (idiom)", False),
    (10, "S10", "My mistress wore them ; was it for that that I had begun to tire of her already?", "narrative_prose", "included_lexical_ambiguity", None, "Established (polysemous noun)", False),
]


def load_source(root: Path):
    source_path = root / "Cains_Jawbone_full_text.md"
    raw = source_path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_SOURCE_SHA256:
        raise ValueError(f"Source SHA-256 mismatch: {sha} != {EXPECTED_SOURCE_SHA256}")
    text = raw.decode("utf-8")
    pages = {}
    for m in re.finditer(r"^## Page (\d+)\n\n(.+?)(?=\n\n## Page |\Z)", text, flags=re.M | re.S):
        pages[int(m.group(1))] = m.group(2).strip("\n")
    return sha, pages


def build_payload(root: Path):
    sha, pages = load_source(root)
    page_meta = {}
    for pnum in (9, 10):
        body = pages[pnum]
        anomalies = [
            {
                "offset": m.start(),
                "token": m.group(0),
                "context": body[max(0, m.start() - 10) : m.end() + 10],
            }
            for m in re.finditer(r" [;:,!?]|---|…\.|\.\.\.", body)
        ]
        non_ascii = [
            {"char": ch, "codepoint": f"U+{ord(ch):04X}", "count": body.count(ch)}
            for ch in sorted({c for c in body if ord(c) > 127})
        ]
        page_meta[str(pnum)] = {
            "char_length": len(body),
            "word_count": len(body.split()),
            "sentence_count": 9 if pnum == 9 else 10,
            "anomalies": anomalies,
            "non_ascii": non_ascii,
        }

    records = []
    cursors = {9: 0, 10: 0}
    for pnum, sent, quote, layer, disposition, atomic_path, confidence, unresolved in ENTRIES_SPEC:
        body = pages[pnum]
        pos = body.find(quote, cursors[pnum])
        if pos == -1:
            raise ValueError(f"Quote not found sequentially on Page {pnum} from offset {cursors[pnum]}: {quote!r}")
        between = body[cursors[pnum] : pos]
        if between.strip():
            raise ValueError(f"Uncovered non-whitespace text on Page {pnum} before {quote!r}: {between!r}")
        cursors[pnum] = pos + len(quote)
        records.append(
            {
                "page": pnum,
                "sentence": sent,
                "start_offset": pos,
                "end_offset": cursors[pnum],
                "quote": quote,
                "discourse_layer": layer,
                "disposition": disposition,
                "atomic_finding": atomic_path,
                "confidence": confidence,
                "unresolved": unresolved,
            }
        )

    for pnum in (9, 10):
        trailing = pages[pnum][cursors[pnum] :]
        if trailing.strip():
            raise ValueError(f"Uncovered trailing text on Page {pnum}: {trailing!r}")

    return {
        "task": "CJ-171",
        "agent": "rhodes",
        "source_file": "Cains_Jawbone_full_text.md",
        "source_sha256": sha,
        "pages_covered": [9, 10],
        "page_metrics": page_meta,
        "entries": records,
    }


def extract_table_quotes(md_path: Path):
    """Extract (page, quote) pairs from markdown tables of shape `| 9 | "..." | ... |`."""
    pairs = []
    for lineno, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^\|\s*(9|10)\s*\|\s*\"(.+?)\"\s*\|", line)
        if m:
            pairs.append((lineno, int(m.group(1)), m.group(2)))
    return pairs


def check_all(root: Path) -> int:
    errors = []
    try:
        expected = build_payload(root)
    except Exception as exc:
        print(f"ERROR building payload from source: {exc}", file=sys.stderr)
        return 1

    json_path = root / AUDIT_JSON
    if not json_path.exists():
        errors.append(f"Missing audit JSON: {AUDIT_JSON}")
    else:
        actual = json.loads(json_path.read_text(encoding="utf-8"))
        if actual != expected:
            errors.append(f"{AUDIT_JSON} does not match deterministic output from --generate")

    _, pages = load_source(root)
    all_md_paths = [MAIN_FINDING] + ATOMIC_FINDINGS
    total_table_quotes = 0
    for rel in all_md_paths:
        path = root / rel
        if not path.exists():
            errors.append(f"Missing finding file: {rel}")
            continue
        content = path.read_text(encoding="utf-8")
        for heading in REQUIRED_HEADINGS:
            if not re.search(rf"^{re.escape(heading)}\b", content, flags=re.M):
                errors.append(f"{rel}: missing required heading `{heading}`")
        if "Falsifier:" not in content:
            errors.append(f"{rel}: missing `Falsifier:`")
        if "Exposure disclosure" not in content:
            errors.append(f"{rel}: missing Step 4 `Exposure disclosure`")
        for url in re.findall(r"https?://[^\s)>`\"']+", content):
            low = url.lower()
            for bad in FORBIDDEN_URL_HOSTS:
                if bad in low:
                    errors.append(f"{rel}: forbidden URL host `{bad}` in `{url}`")
        pairs = extract_table_quotes(path)
        if not pairs:
            errors.append(f"{rel}: no `| N | \"...\" |` evidence quotes found")
        for lineno, pnum, quote in pairs:
            total_table_quotes += 1
            if quote not in pages[pnum]:
                errors.append(f"{rel}:{lineno}: quote not verbatim on Page {pnum}: {quote!r}")

    # Verify atomic finding references in JSON exist.
    for entry in expected["entries"]:
        ap = entry["atomic_finding"]
        if ap and not (root / ap).exists():
            errors.append(f"Audit JSON references missing atomic finding: {ap}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(
        f"CJ-171 audit OK: SHA-256 verified, 2/2 pages 100% character-covered "
        f"({len(expected['entries'])} contiguous spans; "
        f"P9={expected['page_metrics']['9']['sentence_count']} sentences/"
        f"{expected['page_metrics']['9']['char_length']} chars, "
        f"P10={expected['page_metrics']['10']['sentence_count']} sentences/"
        f"{expected['page_metrics']['10']['char_length']} chars), "
        f"{len(all_md_paths)} findings checked, {total_table_quotes} table quotes verbatim, "
        f"0 forbidden URLs."
    )
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", action="store_true", help="Write deterministic audit JSON.")
    mode.add_argument("--check", action="store_true", help="Verify audit JSON and all CJ-171 findings.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    if args.generate:
        payload = build_payload(root)
        out = root / AUDIT_JSON
        out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {AUDIT_JSON} ({len(payload['entries'])} contiguous spans covering Pages 9-10).")
        return 0
    return check_all(root)


if __name__ == "__main__":
    sys.exit(main())
