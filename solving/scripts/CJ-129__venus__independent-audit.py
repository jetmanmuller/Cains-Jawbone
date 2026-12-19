#!/usr/bin/env python3
"""Independent audit of CJ-126's declared Page 76 regex census and spans.
Uses an independent parser/check implementation; no source edits."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
raw = (root / "Cains_Jawbone_full_text.md").read_text(encoding="utf-8")
chunks = re.split(r"(?m)^## Page ([0-9]+)\s*$", raw)
assert len(chunks) == 201, f"unexpected section count {len(chunks)}"
pages = {int(chunks[i]): chunks[i + 1].strip() for i in range(1, len(chunks), 2)}
assert list(pages) == list(range(1, 101))
patterns = {
    "smile": re.compile(r"\bsmil(?:e|es|ed|ing)\b", re.I),
    "opposite": re.compile(r"\bopposite\b", re.I),
    "foreground": re.compile(r"\bforeground\b", re.I),
}
expected = {"smile": [37, 66, 76, 100], "opposite": [17, 47, 50, 76], "foreground": [76, 87]}
checks = 0
for family, pattern in patterns.items():
    found = [n for n, body in pages.items() if pattern.search(body)]
    assert found == expected[family], (family, found)
    assert all(len(list(pattern.finditer(pages[n]))) == 1 for n in found)
    checks += 2
assert sorted(set().union(*(set(v) for v in expected.values())) - {76}) == [17, 37, 47, 50, 66, 87, 100]
checks += 1
spans = {
17:("She slips like a blonde lily into the chair opposite.", "Because, perhaps, marriage is in the air?"),
37:("I had seen them, beneath a debonair smile, fumbling so long about their business.", "if I durst open the bores, who would believe me?"),
47:("But, looking across at the figure opposite me, I realise that it is actually she and not Babs that has got me.", "But as a proof that what I say is true, she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme."),
50:("And the wonderful hands at the opposite side of the table were at work with a caseful of strange pens.", "He could undoubtedly have written, if he’d had a mind, like a Chesterton or a Camoens."),
66:("and I wished I could see whether she were smiling or not as she said it.", "I remembered the clanging fives courts, and the solemn old Hall, hung round with"),
87:("and a foreground of exquisitely coloured vegetation with somewhat the consistency of fur stoles", "it must be---worse : a loathsome mass of detestable putrescence."),
100:("The girl is smiling at me.", "Good-bye, Henry. He drops awa. . . . ."),
}
for n, (hit, tail) in spans.items():
    assert hit in pages[n], (n, "hit span")
    assert pages[n].endswith(tail), (n, "terminal suffix")
    assert all(m.end() <= len(pages[n]) - len(tail) for p in patterns.values() for m in p.finditer(pages[n]))
    checks += 3
assert not any(p.search(pages[75]) for p in patterns.values())
assert pages[75].endswith("It seemed almost certain that the blight would be destroyed : the blight on the May, or on the delight that is as wide-eyed as a marigold.")
assert pages[76].startswith("Looking over at the sly sideways smile which seemed to fill all the foreground opposite me, I could not help recalling old Lord Pentarry and his minion.")
checks += 3
print(f"PASS: independent audit; {checks} grouped assertions; 100 pages, exact censuses, pool, candidate hit/tail spans, Page 75 control, Page 76 opening")
