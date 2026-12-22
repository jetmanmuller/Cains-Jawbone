#!/usr/bin/env python3
"""Offline quotation screen: find runs of words that a printed page shares with
a local corpus of public-domain texts (CJ-188, agent issachar).

Why: web searches for phrases from the book tend to return puzzle/solution
pages in the result list. This tool needs no web search, so it cannot expose
the user to them. It works for any page, not only Pages 43-44.

Corpus used for CJ-188 (download outside the repository; never commit it):
  curl -sL https://codeload.github.com/tnhaider/english-gutenberg-poetry/tar.gz/refs/heads/master | tar xz -C DIR
  (1,426 English poetry files from Project Gutenberg, about 320 MB unpacked)
Single Project Gutenberg books can be added from github.com/GITenberg/<repo>.

Usage:
  python3 CJ-188__issachar__ngram-quote-screen.py --pages 43 44 --corpus DIR [--corpus DIR2]
  options: --min-run 5 (words), --min-content 2 (words outside the stop list)

Matching ignores case, punctuation, hyphens and markup. A hit is a lead to be
checked in the edition itself, not an identification. No hit does not show that
a page has no allusion: paraphrase, short tags and works outside the corpus are
invisible to it.
"""

import argparse
import collections
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
STOP = set("""a about again all am an and any are as at back be been but by can
could did do does done down for from had has have he her here him his how i if in
into is it its just may me might more most must my never no nor not now of on one
only or other our out over own same shall she should so some such than that the
their them then there these they this those to too up upon us very was we were
what when where which who whom will with would yes you your""".split())


def tokens(text):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text)).replace("’", "'").lower()
    return [w.strip("'") for w in re.findall(r"[a-z']+", text) if w.strip("'")]


def read_pages():
    parts = re.split(r"(?m)^## Page (\d+)\s*$", SOURCE.read_text(encoding="utf-8"))
    return {int(parts[i]): tokens(parts[i + 1]) for i in range(1, len(parts), 2)}


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", type=int, nargs="+", required=True)
    ap.add_argument("--corpus", action="append", required=True)
    ap.add_argument("--min-run", type=int, default=5)
    ap.add_argument("--min-content", type=int, default=2)
    args = ap.parse_args()
    n = args.min_run

    pages = read_pages()
    index = collections.defaultdict(list)
    for page in args.pages:
        for i in range(len(pages[page]) - n + 1):
            index[tuple(pages[page][i:i + n])].append((page, i))

    files = [f for c in args.corpus for f in sorted(Path(c).rglob("*"))
             if f.suffix in (".txt", ".xml") and f.is_file()]
    runs, total = collections.defaultdict(set), 0
    for path in files:
        text = tokens(path.read_text(encoding="utf-8", errors="replace"))
        total += len(text)
        for j in range(len(text) - n + 1):
            for page, i in index.get(tuple(text[j:j + n]), ()):
                if i and j and pages[page][i - 1] == text[j - 1]:
                    continue  # not the start of the run
                k = n
                while (i + k < len(pages[page]) and j + k < len(text)
                       and pages[page][i + k] == text[j + k]):
                    k += 1
                runs[(page, i, k)].add(path.name)

    print(f"pages {args.pages}; {len(files)} files, {total} words; "
          f"runs of {n}+ words with {args.min_content}+ content words:")
    shown = 0
    for (page, i, k), names in sorted(runs.items(), key=lambda r: (-r[0][2], r[0])):
        run = pages[page][i:i + k]
        if sum(w not in STOP for w in run) < args.min_content:
            continue
        shown += 1
        sample = ", ".join(sorted(names)[:3])
        print(f"  Page {page}, {k} words, {len(names)} file(s): {' '.join(run)}  [{sample}]")
    if not shown:
        print("  none")


if __name__ == "__main__":
    main()
