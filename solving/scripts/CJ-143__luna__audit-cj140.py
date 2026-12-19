#!/usr/bin/env python3
"""Independent bounded reproduction of CJ-140; no discovery beyond its eight fixed cues."""
from __future__ import annotations
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving/findings/CJ-140__venus__coverage-supplement.md"
SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# Independent expected cue/page/token inventory. This intentionally reproduces
# only CJ-140's declared fixed families; it is not a semantic whole-book screen.
CUES = {
    "SUICIDE": (r"\bsuicid(?:e|es|al)\b", {35: ["suicide"]}),
    "RAZOR": (r"\brazor(?:s)?\b", {61: ["razor"]}),
    "CALABAR_BEAN": (r"\bCalabar Bean\b", {21: ["Calabar Bean"]}),
    "MITHRADATES_INOCULATION": (r"\bMithradates inoculation\b", {86: ["Mithradates inoculation"]}),
    "DO_ME_IN": (r"\bdo me in\b", {70: ["do me in"]}),
    "MURDERER": (r"\bmurderer(?:s)?\b", {85: ["murderer"]}),
    "HUNG": (r"\bhung\b", {66: ["hung"], 73: ["hung"], 85: ["hung"]}),
    "PERISH": (r"\bperish(?:es|ed|ing)?\b", {86: ["Perish"]}),
}

# Full quoted excerpts as displayed in CJ-140's evidence table.
QUOTES = {
    21: "Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea",
    35: "Instead of adding one more to his crimson list, he preferred to trust himself to a limping blimp : almost, it seemed, a certain suicide.",
    61: "Doctor Invincibilis, dear old Bill, he was no mean psychologist ; he had a razor.",
    66: "the solemn old Hall, hung round with",
    70: "Or would he simply try to do me in?",
    73: "the little airless secret rooms hung round with",
    85: "The murderer that is to be hung next day, how does he sleep?",
    86: "Surely such a confirmed old tub-thumper would not have had the wit to think out the Mithradates inoculation for himself, and put it into practice? Perish the thought, and the fellow.",
}

# Whole sentence-like source contexts around each hit, checked after a fresh
# page parse. These also distinguish the prospective P85 wording from P66/P73.
CONTEXTS = {
    (21, "Calabar Bean"): "Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea, though I did not know if the profession prescribe it usually as such, a signal wash out",
    (35, "suicide"): "Instead of adding one more to his crimson list, he preferred to trust himself to a limping blimp : almost, it seemed, a certain suicide",
    (61, "razor"): "Doctor Invincibilis, dear old Bill, he was no mean psychologist ; he had a razor",
    (66, "hung"): "I remembered the place of my initiation into so much that was glowing and splendid ; I remembered the clanging fives courts, and the solemn old Hall, hung round with",
    (70, "do me in"): "Or would he simply try to do me in",
    (73, "hung"): "I remembered the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms hung round with",
    (85, "murderer"): "The murderer that is to be hung next day, how does he sleep",
    (85, "hung"): "The murderer that is to be hung next day, how does he sleep",
    (86, "Mithradates inoculation"): "Surely such a confirmed old tub-thumper would not have had the wit to think out the Mithradates inoculation for himself, and put it into practice",
    (86, "Perish"): "Perish the thought, and the fellow",
}


def parse_pages(raw: str) -> dict[int, str]:
    parts = re.split(r"(?m)^## Page ([0-9]+)\s*$", raw)
    if len(parts) != 201:
        raise ValueError(f"expected 100 page sections; got {(len(parts) - 1) // 2}")
    pages = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    if list(pages) != list(range(1, 101)):
        raise ValueError("printed page headings differ from 1–100")
    return pages


def sentence_like(body: str, start: int, end: int) -> str:
    left = max(body.rfind(ch, 0, start) for ch in ".?!\n") + 1
    ends = [body.find(ch, end) for ch in ".?!\n"]
    ends = [pos for pos in ends if pos >= 0]
    right = min(ends) if ends else len(body)
    return body[left:right].strip()


def main() -> int:
    raw = SOURCE.read_text(encoding="utf-8")
    finding = FINDING.read_text(encoding="utf-8")
    pages = parse_pages(raw)
    checks = 0
    errors: list[str] = []

    def check(ok: bool, label: str) -> None:
        nonlocal checks
        checks += 1
        if not ok:
            errors.append(label)

    check(hashlib.sha256(raw.encode("utf-8")).hexdigest() == SHA256, "source SHA-256 differs")
    check(len(pages) == 100, "page count differs")
    for page, quote in QUOTES.items():
        check(quote in pages[page], f"P{page} displayed quote is not literal")
        check(quote in finding, f"P{page} displayed quote absent from CJ-140 finding")

    all_hits: list[tuple[str, int, str, str]] = []
    for family, (pattern, expected) in CUES.items():
        found: dict[int, list[str]] = {}
        for page, body in pages.items():
            tokens = [m.group(0) for m in re.finditer(pattern, body, re.I)]
            if tokens:
                found[page] = tokens
                for match in re.finditer(pattern, body, re.I):
                    all_hits.append((family, page, match.group(0), sentence_like(body, match.start(), match.end())))
        check(found == expected, f"{family} census {found!r} != {expected!r}")

    for family, page, token, context in all_hits:
        check((page, token) in CONTEXTS, f"unexpected hit context key P{page} {token!r}")
        if (page, token) in CONTEXTS:
            check(context == CONTEXTS[(page, token)], f"P{page} {token!r} full context differs")
    check(len(all_hits) == 10, f"expected 10 fixed-family occurrences, got {len(all_hits)}")

    # Direct lexical separation from the five frozen CJ-135 families: verify
    # each supplement hit span is outside their literal token expressions.
    base = {
        "DEATH_KILLING": r"\b(?:dead|death|deaths|die|dies|died|dying|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|assassin(?:ate|ated|ation|s)?|corpse(?:s)?|body|bodies|mortal|mortality)\b",
        "VIOLENT_ACT": r"\b(?:assassin(?:ate|ated|ation|s)?|kill(?:s|ed|ing)?|murder(?:s|ed|ing|ous)?|stab(?:s|bed|bing)?|shoot(?:s|ing)?|shot|strangl(?:e|es|ed|ing)|drown(?:s|ed|ing)?|smother(?:s|ed|ing)?|suffocat(?:e|es|ed|ing)|hang(?:s|ed|ing)?|wound(?:s|ed|ing)?|beat(?:s|en|ing)?|assault(?:s|ed|ing)?|attack(?:s|ed|ing)?|blood|bleed(?:s|ing)?|struck|strike(?:s|n|ing)?|hit)\b",
        "WEAPON": r"\b(?:weapon(?:s)?|gun(?:s)?|pistol(?:s)?|revolver(?:s)?|rifle(?:s)?|shotgun(?:s)?|firearm(?:s)?|knife|knives|dagger(?:s)?|sword(?:s)?|blade(?:s)?|axe|axes|hatchet(?:s)?|billhook(?:s)?|club(?:s)?|bomb(?:s)?|bullet(?:s)?|spear(?:s)?|arrow(?:s)?|steel|flame)\b",
        "POISON_DRUG_DOSE": r"\b(?:poison(?:s|ed|ing)?|venom(?:s|ous)?|arsenic|strychnine|cyanide|chloroform|dose(?:s)?|drug(?:s|ged|ging)?|pill(?:s)?|aspirin|digitalis|vitriol|applejack|absinthe|gelsemium|laudanum|opium|castor oil|narcotic(?:s)?|toxin(?:s)?|substance)\b",
        "GRAVE_FUNERAL_BURIAL": r"\b(?:grave(?:s)?|graveside|bury|buries|buried|burying|burial(?:s)?|funeral(?:s)?|coffin(?:s)?|tomb(?:s)?|inter(?:ment|red|ring))\b",
    }
    for family, page, token, _context in all_hits:
        span = re.escape(token)
        check(not any(re.search(expr, token, re.I) for expr in base.values()), f"{family} token {token!r} overlaps CJ-135 vocabulary")

    if errors:
        print(f"FAIL: {len(errors)} of {checks} checks")
        print("\n".join(errors))
        return 1
    print(f"PASS: {checks} independent source, cue/page/token, complete-context and exact-quote checks; 0 failures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
