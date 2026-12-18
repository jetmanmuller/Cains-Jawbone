#!/usr/bin/env python3
"""CJ-117 (carter) independent audit of the merged CJ-105 Page 6 antecedent screen.

Re-derives the declared censuses from the primary source (the CJ-105 script is NOT
imported), asserts the candidate pool, checks every displayed quote/page pair and the
Page 5 control literally, and adds verifier-side checks the original screen did not run:
a widened near-synonym census (fire, candle, gentleman, old fellow/boy/chap, aged/ancient/
elderly, gloat, one end of), and a scan of the widened-census hits that the attempt did not
score. Read-only. Usage (repository root):  python3 solving/scripts/CJ-117__carter__audit-cj105.py
Exit 0 means every assertion reproduces.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"

failures: list[str] = []
n_checks = 0


def check(ok: bool, msg: str) -> None:
    global n_checks
    n_checks += 1
    if not ok:
        failures.append(msg)


def load() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(list(pages) == list(range(1, 101)), "page headings are not exactly 1-100")
    return pages


def hits(pages: dict[int, str], pattern: str) -> list[int]:
    return [n for n in sorted(pages) if re.search(pattern, pages[n], re.I)]


def main() -> int:
    pages = load()

    # 1. Declared families (CJ-105), independently re-derived.
    declared = {
        "ACHILLES": (r"achilles", [6]),
        "CRESSIDA": (r"cressida", [6]),
        "VENERABLE": (r"venerable", [6, 73]),
        "set fire": (r"set fire", [6]),
        "WINTER": (r"winter", [6]),
        "OLD MAN": (r"old man", [1, 43, 45, 54, 68, 69, 74, 83]),
    }
    census = {}
    for name, (pat, expected) in declared.items():
        census[name] = hits(pages, pat)
        check(census[name] == expected, f"{name}: {census[name]} != {expected}")
    pool = sorted((set(census["VENERABLE"]) | set(census["OLD MAN"])) - {6})
    check(pool == [1, 43, 45, 54, 68, 69, 73, 74, 83], f"candidate pool {pool}")

    # 2. Displayed spans (literal on stated page) and boundary/control checks.
    spans = [
        (6, "I considered that venerable whose winter Achilles thought to take from the lips of Cressida."),
        (6, "I set fire to one end of him, gloatingly, and my nerves benefited."),
        (73, "gabled and venerable, unmodernised and unambitious"),
        (1, "flew so nimbly for the dead old man"),
        (43, "has disappeared in the Dawn"),
        (45, "leading the old man up the garden"),
        (54, "the old man would be coming to-day"),
        (54, "Poor old man ; but everyone must bump up against his Waterloo"),
        (68, "my last crucial meeting with the old man"),
        (69, "poor old man done slowly to death before my eyes"),
        (74, "came the wise old reply"),
        (83, "the old man dropped some metallic object"),
    ]
    for p, s in spans:
        check(s in pages[p], f"Page {p} missing displayed span: {s[:50]}")
    check(pages[73].endswith("hung round with"), "Page 73 does not end 'hung round with'")
    check(pages[68].endswith("It distracted."), "Page 68 does not end 'It distracted.'")
    check(pages[69].endswith("done slowly to death before my eyes."), "Page 69 end mismatch")
    check(pages[5].endswith("that irritated me beyond endurance."), "Page 5 control end mismatch")
    check(pages[6].startswith("I considered that venerable whose winter Achilles"), "Page 6 opening mismatch")

    # 3. Verifier-added widened census (near-synonyms and old-man-like tokens not in the declared families).
    widened = {
        "fire": r"\bfire\b",
        "candle": r"\bcandle",
        "gentleman": r"\bgentleman",
        "old fellow/boy/chap": r"old (fellow|boy|chap)",
        "aged/ancient/elderly": r"\b(aged|ancient|elderly)\b",
        "gloat": r"gloat",
        "one end of": r"one end of",
    }
    wide = {k: hits(pages, v) for k, v in widened.items()}
    check(wide["one end of"] == [6], f"'one end of' census {wide['one end of']}")
    check(wide["gloat"] == [6, 67, 100], f"'gloat' census {wide['gloat']}")
    check(wide["candle"] == [38], f"'candle' census {wide['candle']}")
    check(wide["gentleman"] == [90], f"'gentleman' census {wide['gentleman']}")
    check(wide["old fellow/boy/chap"] == [53, 80], f"'old fellow' census {wide['old fellow/boy/chap']}")
    check(wide["aged/ancient/elderly"] == [89], f"aged/ancient census {wide['aged/ancient/elderly']}")
    check(wide["fire"] == [6, 48, 68], f"'fire' census {wide['fire']}")

    # Widened old-man-like hits that the attempt did not score: each must be a non-supply
    # (present-at-seam directed continuation is what would matter). Literal spans checked.
    wide_spans = [
        (90, "a grotesque looking old gentleman had fluttered like a bat to the seat between us"),
        (53, "The old fellow’s face seemed vaguely familiar"),
        (80, "An old fellow who would be young again!"),
        (89, "The ancient had then sat down among the heather"),
        (48, "under the gas fire"),
        (68, "the fire here in the Latham Chapel in 1906"),
        (38, "the dim light of the candle"),
    ]
    for p, s in wide_spans:
        check(s in pages[p], f"Page {p} widened span not literal: {s[:50]}")
    check(pages[80].endswith("nor ever drank the inviolate spring where nighest heaven."),
          "Page 80 tail mismatch (widened Sir Paul candidate)")
    check("He drank my health." in pages[80], "Page 80 'He drank my health.' not literal")
    check("Sir Paul Trinder" in pages[53], "Page 53 'Sir Paul Trinder' not literal")

    print("declared census:", census)
    print("candidate pool:", pool)
    print("widened census:", wide)
    print(f"checks run: {n_checks}; failures: {len(failures)}")
    if failures:
        for f in failures:
            print("FAIL", f)
        return 1
    print("PASS: declared censuses, pool, displayed spans, controls and widened-census spans reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
