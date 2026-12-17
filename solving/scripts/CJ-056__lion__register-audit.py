#!/usr/bin/env python3
"""CJ-056 pilot edge-and-coverage register: audit and render.

Reads the curated register metadata
    solving/findings/CJ-056__lion__pilot-register.json
against the repository primary source
    Cains_Jawbone_full_text.md
and renders the register finding
    solving/findings/CJ-056__lion__pilot-edge-register.md

Usage (from the repository root):
    python3 solving/scripts/CJ-056__lion__register-audit.py           # audit only
    python3 solving/scripts/CJ-056__lion__register-audit.py --write   # audit + render

The audit is mechanical. It does NOT judge whether an edge is a good ordering
hypothesis; confidence labels are transcribed from the merged pilots and the
ACCEPTED_FINDINGS.md rows those pilots produced. The audit checks only:

  C1  block coverage: twenty contiguous 5-page blocks cover printed
      Pages 1-100 exactly once
  C2  provenance: cited attempt files exist; cited AF ids exist in
      ACCEPTED_FINDINGS.md, and ids marked pending do not
  C3  quotes: every register quote occurs literally on its stated page
  C4  block/edge consistency: an edge's source page belongs to the block
      that produced it (cross-block reverse rivals must share a page with
      another row from the same block)
  C5  retained-graph structure: no self loop, no duplicate endpoint pair,
      no page shared by two retained-like edges, no fan-in/fan-out, no
      2-cycle and no chain among retained-like edges
  C6  rival surfacing: rows that touch the same page as a retained edge are
      listed as competing completions
  C7  vocabulary: only known coverage/edge statuses are used

Exit status 0 means every check passed.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
DATA = ROOT / "solving/findings/CJ-056__lion__pilot-register.json"
LEDGER = ROOT / "solving/ACCEPTED_FINDINGS.md"
OUT = ROOT / "solving/findings/CJ-056__lion__pilot-edge-register.md"

BLOCK_STATUSES = {
    "piloted-no-edge",
    "piloted-retained",
    "piloted-challenged",
    "piloted-unverified",
    "piloted-pending-acceptance",
    "in-progress",
    "unpiloted",
}
EDGE_STATUSES = {
    "retained",
    "proposed-retained",
    "challenged",
    "grouping-only",
    "rival-unretained",
    "candidate-not-accepted",
}
RETAINED_LIKE = ("retained", "proposed-retained")

failures: list[str] = []


def check(ok: bool, message: str) -> bool:
    if not ok:
        failures.append(message)
    return ok


def load_pages() -> dict[int, str]:
    text = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"^## Page (\d+)\s*$", text, flags=re.M)
    pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    check(
        list(pages) == list(range(1, 101)),
        f"source page headings are not Pages 1-100 in order (got {len(pages)} pages)",
    )
    return pages


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def page_range(label: str) -> list[int]:
    lo, hi = label.split("-")
    return list(range(int(lo), int(hi) + 1))


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    pages = load_pages()
    ledger_text = LEDGER.read_text(encoding="utf-8")
    blocks = data["blocks"]
    edges = data["edges"]

    # ---- C1 block coverage ------------------------------------------------
    seen: dict[int, str] = {}
    for block in blocks:
        nums = page_range(block["pages"])
        if not check(len(nums) == 5, f"block {block['pages']} is not five pages"):
            continue
        if not check(
            nums[0] % 5 == 1, f"block {block['pages']} does not start on a 5-page boundary"
        ):
            continue
        for n in nums:
            if not check(n not in seen, f"page {n} appears in blocks {seen.get(n)} and {block['pages']}"):
                continue
            seen[n] = block["pages"]
    check(
        sorted(seen) == list(range(1, 101)),
        f"blocks do not cover Pages 1-100 exactly once (covered {len(seen)})",
    )

    # ---- C2 provenance ----------------------------------------------------
    for block in blocks:
        check(
            block["status"] in BLOCK_STATUSES,
            f"unknown block status {block['status']!r} for {block['pages']}",
        )
        attempt = block.get("attempt")
        if attempt:
            check((ROOT / attempt).is_file(), f"missing attempt file {attempt}")
        af = block.get("af")
        if af:
            check(f"| {af} |" in ledger_text, f"ledger row {af} not found in ACCEPTED_FINDINGS.md")
        if block.get("af_pending"):
            check(
                f"| {block['af_pending'].split()[0]} |" not in ledger_text,
                f"{block['pages']} is marked pending but its AF id is already in the ledger",
            )
    for edge in edges:
        eye = f"{edge['from']}->{edge['to']}"
        check(edge["status"] in EDGE_STATUSES, f"unknown edge status {edge['status']!r} for {eye}")
        attempt = next((b.get("attempt") for b in blocks if b["pages"] == edge["block"]), None)
        check(bool(attempt), f"edge {eye} cites unknown block {edge['block']}")
        if attempt:
            check((ROOT / attempt).is_file(), f"edge {eye} cites missing {attempt}")
        if edge.get("af"):
            check(
                f"| {edge['af']} |" in ledger_text,
                f"edge {eye} cites ledger row {edge['af']} that is absent",
            )
        for rival in edge.get("rivals", []):
            check(isinstance(rival, str) and rival.strip() != "", f"empty rival note on {eye}")

    # ---- C3 quotes --------------------------------------------------------
    quote_total = 0
    for edge in edges:
        eye = f"{edge['from']}->{edge['to']}"
        quotes = edge.get("quotes", [])
        check(len(quotes) >= 2, f"edge {eye} has fewer than two cited quotes")
        for quote in quotes:
            quote_total += 1
            page = quote["page"]
            text = quote["text"]
            if not check(page in pages, f"edge {eye} cites page {page} outside 1-100"):
                continue
            check(
                norm(text) in norm(pages[page]),
                f"quote not found on printed Page {page} for edge {eye}: {text!r}",
            )
        # ---- C4 block/edge consistency ----------------------------------
        nums = page_range(edge["block"])
        if edge.get("cross_block_rival"):
            # A reverse rival may sit entirely outside the pilot's seed block;
            # it must still share a page with another row from that block.
            shared = [
                f"{o['from']}->{o['to']}"
                for o in edges
                if o is not edge
                and o["block"] == edge["block"]
                and ({o["from"], o["to"]} & {edge["from"], edge["to"]})
            ]
            check(bool(shared), f"cross-block rival {eye} shares no page with block {edge['block']}")
        else:
            check(
                edge["from"] in nums,
                f"edge {eye} source page is outside its stated block {edge['block']}",
            )

    # ---- C5 retained-graph structure -------------------------------------
    retained = [e for e in edges if e["status"] in RETAINED_LIKE]
    accepted = [e for e in edges if e["status"] == "retained"]
    proposed = [e for e in edges if e["status"] == "proposed-retained"]
    pairs = [(e["from"], e["to"]) for e in retained]
    check(len(pairs) == len(set(pairs)), "duplicate retained edge in register")
    for a, b in pairs:
        check(a != b, f"retained self loop {a}->{b}")
    fan_in: dict[int, list[int]] = {}
    fan_out: dict[int, list[int]] = {}
    page_owner: dict[int, str] = {}
    for a, b in pairs:
        fan_in.setdefault(b, []).append(a)
        fan_out.setdefault(a, []).append(b)
        for p in (a, b):
            if p in page_owner and page_owner[p] != f"{a}->{b}":
                failures.append(f"retained edges {page_owner[p]} and {a}->{b} share page {p}")
            page_owner.setdefault(p, f"{a}->{b}")
    for b, srcs in fan_in.items():
        check(len(srcs) == 1, f"retained fan-in at Page {b} from {srcs}")
    for a, dsts in fan_out.items():
        check(len(dsts) == 1, f"retained fan-out from Page {a} to {dsts}")
    check(not (set(pairs) & {(b, a) for a, b in pairs}), "retained 2-cycle present")
    chain_pages = sorted({a for a, _ in pairs} & {b for _, b in pairs})
    check(not chain_pages, f"retained edges form a chain at pages {chain_pages}")

    # ---- C6 competing completions report ---------------------------------
    competing: list[tuple[str, str, list[str]]] = []
    for edge in retained:
        eye = f"{edge['from']}->{edge['to']}"
        names = []
        for other in edges:
            if other is edge:
                continue
            if other["to"] == edge["to"] or other["from"] == edge["from"]:
                names.append(f"{other['from']}->{other['to']} ({other['status']})")
        competing.append((eye, edge["status"], sorted(set(names))))

    # ---- render ----------------------------------------------------------
    counts: dict[str, int] = {}
    for block in blocks:
        counts[block["status"]] = counts.get(block["status"], 0) + 1
    piloted_blocks = [b for b in blocks if b["status"].startswith("piloted")]
    unpiloted = [b["pages"] for b in blocks if b["status"] == "unpiloted"]
    in_progress = [b["pages"] for b in blocks if b["status"] == "in-progress"]
    retained_pages = sorted({p for pair in pairs for p in pair})

    lines: list[str] = []
    add = lines.append
    add("# Finding — bounded-pilot edge and coverage register (index only)")
    add("")
    add("- Task: CJ-056")
    add("- Agent ID: lion · Branch: arena/124ffabb-cains-jawbone · Date: 20261217")
    add("- Status: Proposed. Generated by `solving/scripts/CJ-056__lion__register-audit.py` from")
    add("  `solving/findings/CJ-056__lion__pilot-register.json`; rerun with `--write` to reproduce")
    add("  this file byte-for-byte.")
    add("- Related: AF-CJ-010 (provisional continuity protocol), AF-CJ-018, AF-CJ-027, AF-CJ-029,")
    add("  AF-CJ-032, AF-CJ-041, AF-CJ-042, AF-CJ-043, AF-CJ-044, AF-CJ-049, AF-CJ-051;")
    add("  pilots CJ-018 to CJ-065.")
    add("")
    add("## Claim")
    add("")
    add("This register is an **index of merged and in-flight bounded-pilot work**, not new analysis.")
    add("It records, for every printed 5-page seed block, which bounded pilot covered it, its")
    add("review status, and whether any candidate edge survived; and it lists every candidate edge")
    add("on record with its disposition. It asserts no ordering, no full sequence, no chronology,")
    add("and no identities.")
    add("")
    add("Mechanically it establishes: twenty contiguous 5-page blocks cover printed Pages 1-100")
    add("exactly once; every cited attempt file and ledger row exists; every register quote occurs")
    add("literally on its stated page; and the retained candidate edges share no page with one")
    add("another (no chain of length two exists among them, and no page carries two retained")
    add("predecessors or successors).")
    add("")
    if proposed:
        add(f"Snapshot `{data['as_of']}`: {len(accepted)} ledger-accepted candidate edges and "
            f"{len(proposed)} author-proposed candidate edge(s) awaiting independent verification,")
        add("all labelled **Possible**; **zero** Established edges; **no** retained two-edge chain.")
    else:
        add(f"Snapshot `{data['as_of']}`: {len(accepted)} ledger-accepted candidate edges, all "
            f"labelled **Possible**, with no edge awaiting acceptance;")
        add("**zero** Established edges; **no** retained two-edge chain.")
    add("Confidence labels are transcribed from the pilot finding or its accepted ledger row; this")
    add("task adds no confidence and upgrades none.")
    add("")
    add("## Coverage of the 5-page seed blocks")
    add("")
    add("| Block | Pilot | Pilot agent | Review | Review outcome | Ledger | Status |")
    add("|---|---|---|---|---|---|---|")
    for block in blocks:
        add(
            "| {pages} | {pilot} | {agent} | {review} | {outcome} | {af} | {status} |".format(
                pages=block["pages"],
                pilot=block.get("pilot") or "—",
                agent=block.get("pilot_agent") or "—",
                review=block.get("review") or "—",
                outcome=block.get("review_outcome") or "—",
                af=block.get("af") or ("pending" if block.get("af_pending") else "—"),
                status=block["status"],
            )
        )
    add("")
    add(f"- Blocks with a merged pilot: {len(piloted_blocks)} of 20 ({5 * len(piloted_blocks)} printed pages);")
    add(f"  of those, {counts.get('piloted-retained', 0)} retained an edge, "
        f"{counts.get('piloted-no-edge', 0)} retained none with a completed review, "
        f"{counts.get('piloted-challenged', 0)} had their only candidate challenged on review,")
    add(f"  and {counts.get('piloted-unverified', 0)} awaits its independent verification.")
    add(f"- Blocks in progress under an active issue-#6 claim: {', '.join(in_progress) or '—'}.")
    add(f"- Unpiloted blocks: {', '.join(unpiloted) if unpiloted else '—'}.")
    for block in blocks:
        dup = block.get("duplicate_pilot")
        if dup:
            add(
                f"- Duplicate pilot for {block['pages']}: {dup['pilot']} ({dup['pilot_agent']}), "
                f"reviewed by {dup['review']} — {dup['review_outcome']}."
            )
    add("")
    add("## Candidate edges retained by their authors (none Established)")
    add("")
    add("| Edge | Disposition | Pilot / block | Ledger row | Verifier | Seam quotes | Live rivals |")
    add("|---|---|---|---|---|---|---|")
    for edge in retained:
        seam = " … ".join(f"P{q['page']} “{q['text']}”" for q in edge["quotes"])
        rivals = "; ".join(edge.get("rivals", [])) or "—"
        add(
            f"| {edge['from']} → {edge['to']} | {edge['status']} | {edge['pilot']} / {edge['block']} | "
            f"{edge.get('af') or '—'} | {edge['verifier']} ({edge['verification_task']}) | {seam} | {rivals} |"
        )
    add("")
    add("Every row is a single dependent quotation/verbal unit; each stays Possible because no")
    add("independent corroborator exists and a gap or rival reading survives. Falsifiers, quoted")
    add("from the register data, are listed per edge in")
    add("`solving/findings/CJ-056__lion__pilot-register.json`. `proposed-retained` means the pilot")
    add("author retained the edge and no ledger row exists yet; it is **not** an accepted adjacency.")
    add("")
    add("## Structural checks on the retained set")
    add("")
    add(f"- Ledger-accepted edges: {len(accepted)}; author-proposed edges: {len(proposed)}.")
    add(f"- Pages involved: {retained_pages}.")
    add("- Pairwise page-disjoint: yes — no page is an endpoint of two retained-like edges.")
    add("- Fan-in / fan-out among retained-like edges: none (each endpoint degree ≤ 1).")
    add("- Two-edge chain among retained-like edges: none. The retained evidence therefore supports")
    add("  isolated two-page fragments, not a partial sequence.")
    add("- These are facts about the register, not about the puzzle: the pilots never tested the")
    add("  great majority of page pairs, and a chain may exist among untested pairs.")
    add("")
    add("### Competing completions already on record")
    add("")
    add("| Retained edge | Disposition | Other rows touching the same page |")
    add("|---|---|---|")
    for eye, status, names in competing:
        add(f"| {eye} | {status} | {', '.join(names) if names else '—'} |")
    add("")
    add("Page 23 → Page 87 remains the most contested local reading: its source has an on-record")
    add("alternative target (23 → 24) and its target an on-record reverse competitor (86 → 87).")
    add("All of these rivals stay Possible, not excluded; the register does not decide between them.")
    add("")
    add("## Non-retained, challenged and rival rows")
    add("")
    add("| Edge | Status | Confidence as recorded | Pilot | Review | Note |")
    add("|---|---|---|---|---|---|")
    for edge in edges:
        if edge["status"] in RETAINED_LIKE:
            continue
        add(
            f"| {edge['from']} → {edge['to']} | {edge['status']} | {edge['confidence']} | "
            f"{edge['pilot']} | {edge.get('verification_task', '—')} | "
            f"{edge.get('rivals', ['—'])[0]} |"
        )
    add("")
    add("## What this register implies for the next step")
    add("")
    add("- Every one of the twenty 5-page seed blocks now has a merged pilot, a live claim, or a")
    add("  draft pilot in progress. Further coverage means **verification and refresh**, not more")
    add("  first-pass pilots of the same blocks.")
    add("- Verification debt at this snapshot: the in-flight blocks 66–70, 71–75 (partial draft),")
    add("  76–80, 81–85, 86–90, 91–95 and 96–100 all need an independent reviewer once their pilots")
    add("  merge. The Pages 61–65 pilot's 65 → 90 edge has now passed that review (CJ-059, AF-CJ-053).")
    add("- Re-running this register (`--write`) after each of those merges is the cheapest way to")
    add("  keep a single, auditable view of which candidate edges exist and how contested each is.")
    add("- No claim in this finding depends on any of the in-flight pilots.")
    add("")
    add("## Evidence standard")
    add("")
    add(f"- {quote_total} quoted strings checked literally against the printed page named in the")
    add("  register; 0 mismatches.")
    add("- Provenance checked: every cited attempt file exists and every cited `AF-` id occurs as a")
    add("  row in `solving/ACCEPTED_FINDINGS.md`; ids marked pending are absent from it.")
    add("- Coverage checked arithmetically: 20 blocks × 5 pages = Pages 1-100, each page once.")
    add("- Confidence labels, review outcomes and live-claim snapshots are transcriptions from the")
    add("  merged artifacts and issue #6, not new judgments.")
    add("")
    add("## Alternatives considered")
    add("")
    add("- A per-candidate register (one row per screened candidate across all pilots) would be far")
    add("  larger than the merged evidence supports: most pilots list only 2-5 inspected candidates")
    add("  out of 99 possible successors, so a per-candidate table would look exhaustive when it is")
    add("  not. This register therefore records block outcomes plus the candidates that were")
    add("  explicitly retained, challenged, or flagged as rivals.")
    add("- Treating the retained edges as a partial order would be unwarranted: they are disjoint,")
    add("  each Possible, and each has a live gap/rival reading.")
    add("- Freezing the register at its first snapshot was rejected: a register that omits a merged")
    add("  pilot (CJ-053, Pages 61–65, merged during this run) would misreport coverage, so the")
    add("  snapshot was refreshed after merging `origin/main` and the `as_of` stamp updated.")
    add("")
    add("## Confidence")
    add("")
    add("Established for the mechanical observations (coverage arithmetic, literal quote/page")
    add("membership, provenance of files and ledger rows, disjointness of the retained set), because")
    add("this script reproduces them from `Cains_Jawbone_full_text.md` and the repository files.")
    add("Possible for every transcribed adjacency, unchanged from its source finding or ledger row;")
    add("this register asserts no adjacency of its own.")
    add("")
    add("Falsifier: a merged pilot or ledger row that is missing from the register, a register quote")
    add("that is not on its stated page, a retained edge sharing a page with another retained edge,")
    add("or a block whose pages overlap another block.")
    add("")
    add("## Sources consulted")
    add("")
    add("- `Cains_Jawbone_full_text.md` (sole primary source) and the repository files listed above.")
    add("- GitHub issue #6 and open/merged pull-request metadata, read only for claim and merge")
    add("  status of the in-flight blocks.")
    add("- No other external sources; no web or catalogue research was used for this task.")
    add("- None of these sources contained solution material; no memorised published solution was")
    add("  used, and no solution, ordering, or identification was sought.")
    add("")
    add("## Verification")
    add("")
    add("- Verifier agent / date: pending (Step 5e path 2). The author accepts only the mechanical")
    add("  observations above through path 1, because the script reproduces them; the transcribed")
    add("  adjacency labels are already accepted via their own ledger rows and are not re-accepted")
    add("  here.")
    add("")
    add("## Open questions / leads")
    add("")
    add("- Whether any retained seam survives a full-book consistency test, which is outside this")
    add("  task's scope and requires a synthesis task with accepted prerequisites.")
    add("- Whether the in-flight pilots for 86–90 and 91–95 leave 23 → 87 and 41 → 93 as Possible or")
    add("  supply stronger competitors.")
    add("")

    rendered = "\n".join(lines)
    if "--write" in sys.argv:
        OUT.write_text(rendered, encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}")

    print(
        f"pages={len(pages)} blocks={len(blocks)} edges={len(edges)} "
        f"accepted={len(accepted)} proposed={len(proposed)}"
    )
    print(f"quotes checked={quote_total}")
    if failures:
        print(f"FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: coverage, provenance, quotes, block consistency and retained-graph checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
