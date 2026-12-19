#!/usr/bin/env python3
"""CJ-134 (jupiter) — narrator self-attribute index: checker, census and renderer.

Usage (from the repository root):

    python3 solving/scripts/CJ-134__jupiter__narrator-index.py --check
        Verify that every quoted span in the index data file occurs literally
        on its stated printed page, that all 100 pages have a section, that
        every entry carries a known category and discourse-layer tag, and
        that the frozen mechanical censuses below still reproduce.
        Exit status 0 = all assertions pass; 1 = at least one failure.

    python3 solving/scripts/CJ-134__jupiter__narrator-index.py --census
        Print the per-page first-person pronoun census and the fixed
        present/past first-person verb-form census (mechanical only).

    python3 solving/scripts/CJ-134__jupiter__narrator-index.py --render
        Print the Markdown page sections generated from the data file (the
        finding's evidence section is produced from this output).

Inputs: `Cains_Jawbone_full_text.md` (never modified) and
`solving/findings/CJ-134__jupiter__narrator-index-data.json`.

The script asserts nothing about page order, shared narrators, identity,
murder or motive. Pronoun and verb-form censuses are purely lexical: they
count surface forms wherever they occur on the page, including inside
quoted speech and embedded quotations, and are reported as such.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DATA = ROOT / "solving" / "findings" / "CJ-134__jupiter__narrator-index-data.json"

# Frozen mechanical expectations (reproduced from the source by this script).
EXPECTED_PAGE_COUNT = 100

CATEGORIES = {
    "FRAME": "narrating act, tense, addressee or present situation of the telling",
    "GENDER": "gender marker applied to the speaker (strength noted per entry)",
    "NAME": "the speaker's own name, nickname, initials, namesake or form of address",
    "ROLE": "occupation, profession, employment or social role of the speaker",
    "KIN": "kinship, household, pet, servant, friend or companion relationship stated as the speaker's own",
    "BODY": "age, health, physical feature or bodily state of the speaker",
    "HABIT": "distinctive possession, consumption, taste or routine of the speaker",
    "SELF": "self-characterisation of temperament, competence, origin or class",
    "SPECIES": "clause bearing on whether the speaker is human (recorded as a reading, not a conclusion)",
    "QUOTE-I": "first-person wording that belongs to an embedded quotation or another speaker, not to the narrator",
}
LAYERS = {
    "scene": "current narrative action or situation of the telling",
    "memory": "recalled past, explicitly or implicitly earlier than the page's present",
    "speech": "direct speech or reported words of a character",
    "quotation": "embedded literary quotation (marked or unmarked)",
    "reflection": "general commentary, opinion or habit statement by the narrator",
    "hypothetical": "wish, plan, conditional or imagined action",
}
STRENGTHS = {"strong", "moderate", "weak", None}

FP_FORMS = ["I", "me", "my", "mine", "myself"]
# Fixed first-person verb-form families used for the tense census.
PRESENT_FORMS = [
    r"\bI am\b", r"\bI’m\b", r"\bI have\b", r"\bI’ve\b", r"\bI see\b", r"\bI feel\b",
    r"\bI think\b", r"\bI wish\b", r"\bI wonder\b", r"\bI know\b", r"\bI do\b",
    r"\bI hope\b", r"\bI find\b", r"\bI must\b", r"\bI hate\b", r"\bI shake\b",
]
PAST_FORMS = [
    r"\bI was\b", r"\bI had\b", r"\bI felt\b", r"\bI thought\b", r"\bI knew\b",
    r"\bI wondered\b", r"\bI remembered\b", r"\bI saw\b", r"\bI did\b", r"\bI could\b",
    r"\bI wished\b", r"\bI supposed\b", r"\bI realised\b", r"\bI took\b",
]


def load_pages():
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {}
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1].strip()
    return text, pages


def count_word(page_text, form):
    return len(re.findall(r"(?<![\w’])" + re.escape(form) + r"(?![\w’])", page_text))


def pronoun_census(pages):
    out = {}
    for n, body in pages.items():
        out[n] = {f: count_word(body, f) for f in FP_FORMS}
        out[n]["total"] = sum(out[n][f] for f in FP_FORMS)
    return out


def tense_census(pages):
    out = {}
    for n, body in pages.items():
        pres = sum(len(re.findall(p, body)) for p in PRESENT_FORMS)
        past = sum(len(re.findall(p, body)) for p in PAST_FORMS)
        out[n] = {"present_forms": pres, "past_forms": past}
    return out


def load_data():
    return json.loads(DATA.read_text(encoding="utf-8"))


def check(args):
    failures = []
    checks = 0

    def ok(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)

    text, pages = load_pages()
    ok(len(pages) == EXPECTED_PAGE_COUNT, f"expected 100 pages, found {len(pages)}")
    ok(sorted(pages) == list(range(1, 101)), "page headings are not exactly 1..100")
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    data = load_data()
    meta = data["meta"]
    ok(sha == meta["source_sha256"], f"source SHA-256 {sha} != recorded {meta['source_sha256']}")

    sections = {int(k): v for k, v in data["pages"].items()}
    ok(sorted(sections) == list(range(1, 101)), "data file does not have exactly pages 1..100")

    n_entries = 0
    for n in range(1, 101):
        sec = sections.get(n)
        if sec is None:
            continue
        ok(sec.get("tense") in {"present", "past", "mixed"}, f"Page {n}: tense tag missing/unknown")
        ok(isinstance(sec.get("first_person"), bool), f"Page {n}: first_person flag missing")
        for e in sec.get("entries", []):
            n_entries += 1
            q = e["quote"]
            ok(q in pages[n], f"Page {n}: quote not literal on page: {q!r}")
            ok(e["cat"] in CATEGORIES, f"Page {n}: unknown category {e['cat']!r}")
            ok(e["layer"] in LAYERS, f"Page {n}: unknown layer {e['layer']!r}")
            ok(e.get("strength") in STRENGTHS, f"Page {n}: unknown strength {e.get('strength')!r}")
            if e["cat"] in ("GENDER", "SPECIES", "QUOTE-I"):
                ok(e.get("strength") is not None, f"Page {n}: {e['cat']} entry needs a strength label: {q!r}")

    # frozen census expectations
    pc = pronoun_census(pages)
    tc = tense_census(pages)
    ok(all(pc[n]["total"] > 0 for n in pages), "some page has zero first-person pronoun forms")
    frozen = meta.get("frozen_census", {})
    for key, val in frozen.items():
        n = int(key)
        ok(pc[n]["total"] == val["pronouns_total"], f"Page {n}: pronoun total {pc[n]['total']} != frozen {val['pronouns_total']}")
        ok(tc[n] == {"present_forms": val["present_forms"], "past_forms": val["past_forms"]},
           f"Page {n}: tense census {tc[n]} != frozen {val}")
    ok(meta.get("entry_count") == n_entries, f"entry_count {meta.get('entry_count')} != actual {n_entries}")

    print(f"CJ-134 check: {checks} assertions, {len(failures)} failures; {n_entries} entries over {len(sections)} pages")
    for f in failures:
        print("FAIL:", f)
    return 1 if failures else 0


def census(args):
    _, pages = load_pages()
    pc = pronoun_census(pages)
    tc = tense_census(pages)
    print("| Page | I | me | my | mine | myself | total | present-forms | past-forms |")
    print("|---|---|---|---|---|---|---|---|---|")
    for n in range(1, 101):
        c = pc[n]
        print(f"| {n} | {c['I']} | {c['me']} | {c['my']} | {c['mine']} | {c['myself']} | {c['total']} | {tc[n]['present_forms']} | {tc[n]['past_forms']} |")
    return 0


def render(args):
    _, pages = load_pages()
    data = load_data()
    pc = pronoun_census(pages)
    tc = tense_census(pages)
    sections = {int(k): v for k, v in data["pages"].items()}
    for n in range(1, 101):
        sec = sections[n]
        print(f"### Page {n}")
        print(f"- First-person narration present: {'yes' if sec['first_person'] else 'no'} · dominant tense: {sec['tense']} · pronoun census I/me/my/mine/myself = {pc[n]['I']}/{pc[n]['me']}/{pc[n]['my']}/{pc[n]['mine']}/{pc[n]['myself']} · fixed present/past first-person verb forms = {tc[n]['present_forms']}/{tc[n]['past_forms']}")
        if sec.get("note"):
            print(f"- Page note: {sec['note']}")
        print()
        print("| Cat | Layer | Quote (exact) | Observation |")
        print("|---|---|---|---|")
        for e in sec["entries"]:
            strength = f" ({e['strength']})" if e.get("strength") else ""
            print(f"| {e['cat']}{strength} | {e['layer']} | “{e['quote']}” | {e['note']} |")
        print()
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--census", action="store_true")
    ap.add_argument("--render", action="store_true")
    args = ap.parse_args()
    if args.check:
        return check(args)
    if args.census:
        return census(args)
    if args.render:
        return render(args)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
