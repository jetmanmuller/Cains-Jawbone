#!/usr/bin/env python3
"""Reproduce a bounded literal food/beverage/ingestion cue census for Pages 51–75.

This is a frozen lexical screen, not an event or semantic-exhaustiveness detector.
Run with --write to create its JSON hit dossier and finding; --check to verify them.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
FINDING = ROOT / "solving/findings/CJ-163__merry__food-cue-census.md"
DOSSIER = ROOT / "solving/findings/CJ-163__merry__food-cue-hits.json"
START, END = 51, 75
EXPECTED_SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"

# Deliberately finite, disclosed families. Inflectional groups are literal regex
# suffix alternatives. Some forms (e.g., fish, taste, swallow, feed, glass,
# water, port, sweet) are polysemous; hits require context review and do not
# establish an eating/drinking event.
FAMILIES = {
    "INGESTION_VERBS": r"eat(?:s|en|ing)?|ate|feed(?:s|ing)?|fed|drink(?:s|ing)?|drank|drunk|swallow(?:s|ed|ing)?|bite|bites|bit|bitten|chew(?:s|ed|ing)?|sip(?:s|ped|ping)?|dine(?:s|d)?|sup(?:s|ped|ping)?|devour(?:s|ed|ing)?|taste(?:s|d|ing)?",
    "APPETITE": r"appetite|appetites|hungry|hunger|thirst|thirsty|mouthful|mouthfuls|morsel|morsels",
    "MEALS": r"meal|meals|breakfast|luncheon|lunch|dinner|supper|feast|banquet|repast|picnic",
    "FOODSTUFF": r"food|foods|dish|dishes|bread|loaf|loaves|meat|beef|mutton|pork|bacon|ham|sausage|sausages|chicken|fish|fishes|egg|eggs|cheese|butter|milk|cream|fruit|fruits|apple|apples|pear|pears|orange|oranges|lemon|lemons|banana|bananas|grape|grapes|plum|plums|cherry|cherries|peach|peaches|medlar|medlars|nut|nuts|bean|beans|potato|potatoes|vegetable|vegetables|soup|stew|salad|cake|cakes|pudding|pie|pies|tart|tarts|biscuit|biscuits|toast|jam|honey|sugar|salt|pepper|mustard|sauce|oil|chocolate|sweet|sweets|savoury|savory|flavour|flavor|savour|savor",
    "BEVERAGES": r"beverage|beverages|tea|teas|coffee|coffees|cocoa|wine|wines|champagne|brandy|whisky|whiskey|gin|beer|ale|stout|port|sherry|liqueur|rum|lemonade|soda|tonic|cocktail|cocktails|water|waters|drink|drinks|drinking",
    "VESSELS_AND_MEASURES": r"cup|cups|glass|glasses|bottle|bottles|flask|flasks|jug|jugs|pint|pints|draught|draft",
}
COMPILED = {name: re.compile(r"(?<!\w)(?:" + expr + r")(?!\w)", re.IGNORECASE) for name, expr in FAMILIES.items()}
HEAD = re.compile(r"^## Page (\d+)\s*$", re.MULTILINE)
# Manual page-local review notes flag representative ambiguity/figurative use;
# they do not remove hits or assert that other matches are events.
REVIEW_NOTES = {
    (51, "drink"): "‘drink with the drinkers’: generic/idiomatic phrasing; no beverage is named.",
    (53, "fed"): "‘well-fed’: adjectival description rather than a narrated feeding event.",
    (53, "drink"): "‘in drink’: idiom for intoxication; no specific beverage is named.",
    (55, "medlar"): "tree in a landscape description, not a prepared food.",
    (55, "water"): "landscape and vine context; not an ingestion/drinking event.",
    (55, "sweet"): "part of the botanical phrase ‘sweet water grape vine’.",
    (55, "grape"): "grape vine in a garden/landscape description.",
    (55, "bit"): "‘bit one ear’: figurative sensory description, not ingestion.",
    (56, "sausage"): "‘bursting into pang in the sausage’: figurative/unclear phrasing; no event inferred.",
    (58, "bit"): "‘a bit on the spectacular side’: degree idiom.",
    (58, "nuts"): "‘distinctly nuts’ / ‘Nuts in May’: idiom and wordplay, not food in this context.",
    (60, "bit"): "‘have a bit in’: idiomatic/unclear expression; no ingestion inferred.",
    (64, "tasted"): "‘tasted Lotus’: possible allusive or figurative use; no specific food event classified.",
    (66, "fed"): "‘fed my brain’: metaphorical language.",
    (68, "feast"): "‘Alexander’s Ragtime Wedding Feast’: title/phrase in a musical reference.",
    (68, "fed"): "‘fed up’: idiom, not eating.",
    (69, "eggs"): "‘collected eggs’: collection, not consumption.",
    (73, "port"): "‘old Port at Marseille’: likely a place/harbour reference, not the drink.",
    (75, "orange"): "‘orange tinted documents’: colour term, not fruit.",
}


def page_bodies(text):
    heads = list(HEAD.finditer(text))
    numbers = [int(h.group(1)) for h in heads]
    assert numbers == list(range(1, 101)), f"page headings invalid: {numbers}"
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        yield int(head.group(1)), text[head.end():end].lstrip("\r\n")


def census():
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SOURCE_SHA256, f"primary text fingerprint changed: {digest}"
    hits = []
    for page, body in page_bodies(text):
        if not START <= page <= END:
            continue
        for family, pattern in COMPILED.items():
            for match in pattern.finditer(body):
                a, b = match.span()
                hits.append({
                    "page": page,
                    "family": family,
                    "start_zero_based": a,
                    "end_exclusive": b,
                    "term": match.group(0),
                    "review_note": REVIEW_NOTES.get((page, match.group(0).lower()), ""),
                    "context_start_zero_based": max(0, a - 65),
                    "context_end_exclusive": min(len(body), b + 65),
                    "context": body[max(0, a - 65):min(len(body), b + 65)],
                })
    hits.sort(key=lambda h: (h["page"], h["start_zero_based"], h["family"]))
    return digest, hits


def render_finding(digest, hits):
    page_counts = {p: sum(1 for h in hits if h["page"] == p) for p in range(START, END + 1)}
    families = {f: sum(1 for h in hits if h["family"] == f) for f in FAMILIES}
    lines = [
        "# Finding — bounded food, beverage and ingestion cue census, Pages 51–75", "",
        "- Task: CJ-163 · Agent: merry · Branch: arena/248e3fab-cains-jawbone · Date: 20261220",
        "- Status: Proposed mechanical lexical inventory; no event interpretations or acceptance asserted.",
        "- Related: CJ-153 (separate Pages 1–25 tranche); CJ-162 (separate Pages 26–50 tranche; in progress); AF-CJ-001 page boundaries.", "",
        "## Claim", "",
        f"**Established (mechanical, bounded):** the frozen regex families below emit {len(hits)} occurrence records on printed Pages 51–75 ({sum(1 for p in page_counts.values() if p)} pages with one or more hits). The dossier preserves each matched span, page-relative offsets, and a literal context. This is a lexical candidate inventory only; a match does not establish that anyone ate or drank, nor does it claim semantic completeness.", "",
        "## Evidence", "",
        "Source: `Cains_Jawbone_full_text.md`, printed Pages 51–75 only. Offsets are zero-based Python Unicode code-point offsets within each page body after heading and leading newline removal; end offset is exclusive. Contexts are exact source slices, not normalized prose.", "",
        "| Family | Regex-defined lexical scope | Occurrences |", "|---|---|---:|",
    ]
    for family, expr in FAMILIES.items():
        lines.append(f"| `{family}` | `{expr}` | {families[family]} |")
    lines += ["", "Per-page family-occurrence totals (overlapping families count separately):", "", "| Page | Family-occurrence rows |", "|---:|---:|"]
    lines += [f"| {p} | {n} |" for p, n in page_counts.items()]
    unique_spans = {(h["page"], h["start_zero_based"], h["end_exclusive"], h["term"].casefold()) for h in hits}
    overlaps = len(hits) - len(unique_spans)
    flagged_map = {}
    for h in hits:
        if h["review_note"]:
            flagged_map.setdefault((h["page"], h["start_zero_based"], h["end_exclusive"], h["term"].casefold()), h)
    flagged = list(flagged_map.values())
    lines += ["", f"The machine-readable dossier `solving/findings/CJ-163__merry__food-cue-hits.json` contains {len(hits)} family-occurrence rows corresponding to {len(unique_spans)} distinct matched spans ({overlaps} cross-family duplicate rows). Exact matched spans and contexts are reproduced and checked by `python3 solving/scripts/CJ-163__merry__food-cue-census.py --check`.", "", "## Context review flags", "", f"The following {len(flagged)} distinct spans were manually flagged for polysemy, idiom, metaphor, title/place use, or non-consumption context. A span matched by two families is shown once here; all family records remain in the dossier. These are cautions about the word occurrence, not definitive event classifications.", "", "| Page | Matched form | Exact local snippet | Caution |", "|---:|---|---|---|"]
    for h in flagged:
        snippet = h["context"].replace("\n", " ").replace("|", "&#124;")
        lines.append(f"| {h['page']} | `{h['term']}` | {snippet} | {h['review_note']} |")
    lines += ["", "## Reasoning", "", "The script pins the source SHA-256 (`" + digest + "`), checks all 100 page headings are unique and in printed order, then applies the explicit case-insensitive word-boundary patterns only to pages 51–75. Distinct families can overlap at the same span; dossier records are per-family matches and are not a deduplicated count of food events. The hand-reviewed cautions are local lexical ambiguity notes only; no event classification is encoded.", "", "## Alternatives considered", "", "The cue families are intentionally bounded and may omit valid food/drink language or include non-food senses. `fish`, `taste`, `swallow`, `feed`, `water`, `port`, `sweet`, `glass`, `toast`, `oil`, and similar words may be literal, figurative, proper-name/place, or unrelated uses depending on context. Some hits may be quotation, idiom, metaphor, negation, hypothetical, or discussion rather than an event. Accordingly, all rows are evidence handles, not event assertions; no cross-page linkage or narrative role is inferred.", "", "## Confidence", "", "Established for the exact frozen regex occurrence sets, offsets, and literal contexts on printed Pages 51–75 only. No claim of semantic exhaustiveness or event classification.", "", "Falsifier: any missing/out-of-range/duplicated heading in the declared page range, a hit not produced by its frozen regex, an omitted regex match, a wrong page-relative offset/context, or a source-hash mismatch.", "", "## Sources consulted", "", "Only `Cains_Jawbone_full_text.md` and repository workflow files. No external sources were consulted; no solution material or remembered published solution was used.", "", "## Open questions / leads", "", "Potential literal senses and false positives remain to be manually discussed if this evidence is used downstream. Pages 1–50 and 76–100 are outside scope; no whole-book absence or completeness claim is made.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    digest, hits = census()
    dossier = {"task": "CJ-163", "source": "Cains_Jawbone_full_text.md", "source_sha256": digest, "pages": [START, END], "offset_convention": "zero-based Unicode code points within page body after heading and leading newlines; end exclusive", "families": FAMILIES, "hits": hits}
    json_text = json.dumps(dossier, ensure_ascii=False, indent=2) + "\n"
    finding_text = render_finding(digest, hits)
    if args.write:
        DOSSIER.write_text(json_text, encoding="utf-8")
        FINDING.write_text(finding_text, encoding="utf-8")
        print(f"Wrote {len(hits)} family-occurrence rows across Pages {START}–{END}; SHA-256 {digest}")
    else:
        assert DOSSIER.read_text(encoding="utf-8") == json_text, "dossier differs from regenerated census"
        assert FINDING.read_text(encoding="utf-8") == finding_text, "finding differs from regenerated census"
        print(f"PASS: {len(hits)} family-occurrence rows, pages {START}–{END}, {sum(1 for p in range(START, END + 1) if any(h['page'] == p for h in hits))} hit pages; source SHA-256 {digest}")

if __name__ == "__main__":
    main()
