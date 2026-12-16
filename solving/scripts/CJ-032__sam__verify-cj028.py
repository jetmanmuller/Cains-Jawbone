#!/usr/bin/env python3
"""Independent source-quote and reproduction audit for CJ-028.

Checks the author's eleven exact assertions plus cited candidate boundary,
comparison and rival snippets against printed pages. Reruns the generator
and requires byte-identical output. This is not a semantic-completeness test.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
GENERATOR = ROOT / "solving/scripts/CJ-028__mrpresident__boundary-audit.py"
DOSSIER = ROOT / "solving/findings/CJ-028__mrpresident__boundary-audit.txt"
AUTHOR_CHECKS = [
    (16, "Should I make an effort and go back to Henry? He was ready to love. That at least was obvious."),
    (17, "She is very beautiful. Why should I think her beauty somewhat sinister? Because, perhaps, marriage is in the air?"),
    (18, "I have never met any really wicked person before. I feel rather frightened. I am so afraid he will look just like every one else."),
    (19, "Usually he just said William Sydney Porter, which I offended ; but then he said something much worse."),
    (20, "We have circled and circled till we have arrived home again, we two."),
    (26, "The girl had left Henry by this time, thank God."),
    (87, "My guest has, I think, a Byzantine beauty, as of a golden snake."),
    (34, "It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it."),
    (48, "I had always thought that Tate essentially meant sugar."),
    (25, "After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue."),
    (25, "they had, in the words of the old song, gone the same way home."),
]
REVIEW_CHECKS = [
    (16, "Should I make an effort and go back to Henry?"),
    (16, "He was ready to love."), (16, "That at least was obvious."),
    (26, "The girl had left Henry by this time, thank God."),
    (17, "She is very beautiful."),
    (17, "Why should I think her beauty somewhat sinister?"),
    (17, "Because, perhaps, marriage is in the air?"),
    (87, "Of the old bold mate of Henry Morgan."),
    (87, "My guest has, I think, a Byzantine beauty, as of a golden snake."),
    (18, "I have never met any really wicked person before."),
    (18, "I feel rather frightened."),
    (18, "I am so afraid he will look just like every one else."),
    (34, "It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it."),
    (34, "I hope you have not been leading a double life, pretending to be wicked and being really good all the time."),
    (19, "Usually he just said William Sydney Porter, which I offended ; but then he said something much worse."),
    (48, "I had always thought that Tate essentially meant sugar."),
    (48, "But he said to her, as in the game a lot of them played there once, another had begun to-day, and had wormed his way into the Book of Common Prayer."),
    (20, "We have circled and circled till we have arrived home again, we two."),
    (25, "After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue."),
    (25, "they had, in the words of the old song, gone the same way home."),
    (41, "my marriage with Henry"),
    (81, "blocked all the sweet air from the window."),
    (73, "All the artist in me flared up."),
    (89, "I could not love the deer so much"),
    (90, "what such an obvious hermit could be doing"),
    (39, "She said it didn’t matter what they had done"),
    (14, "the woman was saying"),
    (4, "I really think I would have preferred"),
    (37, "I would have to do something."),
    (71, "I would give it till midnight."),
    (51, "England") ,
]


def parse_pages(text: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page (\d+)\s*$", text)
    pages = {int(parts[i]): " ".join(parts[i + 1].split())
             for i in range(1, len(parts), 2)}
    if set(pages) != set(range(1, 101)):
        raise SystemExit(f"expected printed Pages 1–100; got {len(pages)}")
    return pages


def main() -> None:
    pages = parse_pages(SOURCE.read_text(encoding="utf-8"))
    checks = AUTHOR_CHECKS + REVIEW_CHECKS
    failures = [(page, quote) for page, quote in checks if quote not in pages[page]]
    if failures:
        raise SystemExit(f"quote/page mismatch: {failures!r}")

    before = DOSSIER.read_bytes()
    result = subprocess.run([sys.executable, str(GENERATOR)], cwd=ROOT,
                            check=True, capture_output=True, text=True)
    after = DOSSIER.read_bytes()
    if before != after:
        raise SystemExit("author generator output differs from committed dossier")
    dossier = after.decode("utf-8")
    starts = re.findall(r"(?m)^PAGE \d{2,3} START:", dossier)
    ends = re.findall(r"(?m)^         END:", dossier)
    if len(starts) != 100 or len(ends) != 100:
        raise SystemExit(f"expected 100 start/end records; got {len(starts)}/{len(ends)}")

    print(f"CJ-032: {len(AUTHOR_CHECKS)} author and {len(REVIEW_CHECKS)} reviewer exact quote/page checks passed")
    print("CJ-032: 100 start/end records present; author audit regenerated byte-identically")
    print(f"CJ-028 dossier SHA-256: {hashlib.sha256(after).hexdigest()}")
    print(result.stdout.strip())


if __name__ == "__main__":
    main()
