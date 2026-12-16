#!/usr/bin/env python3
"""Verify every quoted temporal span in the CJ-007 finding against its printed page.

The finding is parsed for table rows of the form

    | “quoted span” | type | note |

under `### Page N` headings.  Quotes may be separated by "; " and may contain an
ellipsis ("..."), in which case each fragment is checked separately.  Apostrophe
and quote glyphs are normalised because the source uses curly forms while the
finding may use either.
"""
import re
import sys
from pathlib import Path

SRC = Path("Cains_Jawbone_full_text.md")
FIND = Path("solving/findings/CJ-007__sgtpepper__temporal-marker-inventory.md")


def norm(s: str) -> str:
    s = (s.replace("\u2019", "'").replace("\u2018", "'")
          .replace("\u201c", '"').replace("\u201d", '"')
          .replace("\u2013", "-"))
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def main() -> int:
    src = SRC.read_text()
    parts = re.split(r"^## Page (\d+)\s*$", src, flags=re.M)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    if len(pages) != 100:
        print(f"ERROR: parsed {len(pages)} pages from source", file=sys.stderr)
        return 2

    text = FIND.read_text()
    sections = re.split(r"^### Page (\d+)\s*$", text, flags=re.M)
    total = 0
    failures = []
    per_page = {}
    for i in range(1, len(sections), 2):
        pno = int(sections[i])
        body = sections[i + 1]
        n = 0
        for line in body.splitlines():
            if not line.startswith("| \u201c"):
                continue
            for m in re.finditer(r"\u201c([^\u201d]*)\u201d", line):
                raw = m.group(1)
                n += 1
                total += 1
                page_norm = norm(pages.get(pno, ""))
                frags = [f.strip() for f in re.split(r"\.\.\.", norm(raw)) if len(f.strip()) >= 3]
                if not frags:
                    failures.append((pno, raw, "empty/too-short fragment"))
                    continue
                for frag in frags:
                    if frag not in page_norm:
                        failures.append((pno, raw, frag))
        per_page[pno] = n

    print(f"pages parsed: {len(pages)}")
    print(f"quoted spans checked: {total}")
    print(f"pages with table rows: {len(per_page)}")
    print(f"failures: {len(failures)}")
    for pno, raw, frag in failures:
        print(f"  PAGE {pno}: {raw!r} -> missing fragment {frag!r}")
    if failures:
        return 1
    missing = sorted(set(range(1, 101)) - set(per_page))
    print(f"pages with no table rows: {missing}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
