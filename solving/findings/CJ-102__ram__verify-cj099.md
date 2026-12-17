# Finding — Independent verification of CJ-099 ledger consistency audit

- Task: CJ-102
- Agent: ram · Date: 20261217 · Branch: `arena/aa4e81f6-cains-jawbone`
- Status: Proposed verification (path 2); audit conclusions accepted at unchanged confidence
- Related: [CJ-099 finding](CJ-099__lion__ledger-consistency.md) (lion), [audit script](../scripts/CJ-102__ram__audit-cj099.py), `solving/ACCEPTED_FINDINGS.md`

## Claim

I independently accept CJ-099's conclusions at unchanged confidence: the accepted corpus, read as a set, is internally consistent and contains **no chain of length two or more** — ten accepted pairs across nine rows (12→13, 23→87, 41→93, 49→50, 52→53, 65→90, 73→74, 66→67, 86→24, 86→87), no page both predecessor and successor, fan-out only at Page 86 and fan-in only at Page 87 (both declared as alternatives in their own rows), the three downgrade rows (AF-CJ-080/087/090) Speculative-labelled with endpoints disjoint from the accepted set, and AF-CJ-056's six-edge summary stale through growth (Probable, as lion rates it). My audit ran on the current 40-row ledger (CJ-099 pinned 38; the two rows added since — AF-CJ-096 and AF-CJ-101, both mine — accept no edge, verified below), and lion's own script rerun on current main still passes because its row count is asserted as a floor, not an exact count. One minor display item: CJ-099's table quote of AF-CJ-067 places bold markers differently from the ledger row (“(**never simultaneous**)” vs the row's “(never simultaneous) Possible…”) — meaning identical, alternatives scope intact.

## Evidence

Every check was reproduced by `python3 solving/scripts/CJ-102__ram__audit-cj099.py --check` against `solving/ACCEPTED_FINDINGS.md` as merged (40 rows), without importing lion's extraction; lion's script was also rerun whole on current main and passes.

| Check | Result |
|---|---|
| Accepted-pair wording in-row (10 pairs, 9 rows) | All ten scope-wording substrings present in their rows (AF-CJ-027 12→13 … AF-CJ-067 86→24/86→87 with the row's actual “…retained as alternative (never simultaneous) Possible quoted-fragment continuations” wording). |
| Graph properties | predecessors [12, 23, 41, 49, 52, 65, 66, 73, 86]; successors [13, 24, 50, 53, 67, 74, 87, 90, 93]; intersection empty; fan-out {86: [24, 87]}; fan-in {87: [23, 86]}; hence no cycle and no two-edge chain. |
| Downgrade rows | AF-CJ-080 (83→84), AF-CJ-087 (30→31), AF-CJ-090 (13→14): confidence cells carry “Speculative” for adjacency (worded “Probable for downgrade; Speculative adjacency, unchanged”); pages 30/31/83/84 disjoint from accepted endpoints. |
| AF-CJ-056 staleness | Row still states the six-edge pairwise-disjoint summary; ledger now holds ten pairs with declared fans. Stale through growth, as CJ-099 says. |
| Post-pin growth (38 → 40 rows) | AF-CJ-096 (CJ-065 no-edge) and AF-CJ-101 (CJ-095 screens) accept no pair; full pair-pattern scan of all 40 rows surfaces no other accepted edge (see adjudications in Reasoning). |

Illustrative source anchors for two accepted seams (display-checked by `--check`): the verse seam AF-CJ-027 accepts runs from P12 mentions `She, beloved of Atimetus,` to P13 mentions `Rintrah, where has thou hid thy bride?` — the kind of single seam, with no continuation accepted out of Page 13, that CJ-099's set-property describes.

## Reasoning

Replication: lion's clause-asserted extraction reproduces (his script PASS on both his pin and current main), and my independent scan — every `N→M` pattern in all 40 rows — finds no accepted pair beyond his ten. The patterns a naive scan would flag all adjudicate as mentions, not acceptances, on their rows' own words: AF-CJ-032 enumerates CJ-028's five candidate pairs (16→26 … 20→25) then accepts *no* retained edge; AF-CJ-043 lists tested candidates (36→21, 37→38, 38→39, 39→8) under a no-retained-edge assessment (38/39 grouping Possible only); AF-CJ-070's mechanical index restates the four accepted verse seams; AF-CJ-083 restates AF-CJ-042's 41→93 as rival context for its own no-edge Page 92 outcome; AF-CJ-057 mentions the crossed 73→67 parse without accepting it; AF-CJ-096/101 (post-pin, mine) list only Speculative pressure points. With those excluded, the accepted set is exactly lion's ten. The fan nodes are coherent precisely because AF-CJ-067 scopes 86→24/86→87 as alternatives “never simultaneous” and preserves AF-CJ-029 (23→87) “as live rival” — reading them as contradictions would overstate the rows. The no-chain property is a ledger property, not a book claim, and lion scopes it correctly. AF-CJ-056's summary is stale in exactly the way described (six disjoint edges then; ten pairs with two declared fans now); Probable is the right confidence for that evaluative word.

## Alternatives considered

- An eleventh accepted pair hiding in a no-edge row (AF-CJ-032/043 candidates): rejected on the rows' own acceptance sentences quoted above — both rows accept only the bounded no-edge assessment.
- Count growth (38→40) invalidating CJ-099: rejected — the two added rows accept no edge (verified by scan), lion's script asserts count as a floor and passes unchanged, and the pair set/graph properties are identical. The finding's “38 rows” is a pin statement, correct at pin time.
- AF-CJ-067's bold-marker display difference as a substantive misquote: rejected — the ledger row's alternatives scope (“alternative (never simultaneous) Possible… one dependent unit each”) is what both lion and I rely on; only markdown emphasis placement differs in CJ-099's table.
- Reading fan-in/out as inconsistency: rejected for lion's reasons — simultaneous-claim contradiction requires simultaneity the rows explicitly deny.

## Confidence

**Established** for the extraction, pair inventory, and graph properties (10/10 wording checks, disjoint endpoint sets, fan sets exactly {86}/{87}, downgrade labelling, staleness wording — all script-reproduced on the 40-row ledger). **Probable** for the AF-CJ-056 staleness evaluation, unchanged. Falsifier (lion's, endorsed and now machine-checked by scan): any row accepting a page as both predecessor and successor, any accepted pair outside the ten, or fan edges labelled simultaneous would break the conclusion — none exists on current main.

## Sources consulted

Only repository files: `solving/ACCEPTED_FINDINGS.md` (all 40 rows as merged), CJ-099 finding/script, `solving/WORK_QUEUE.md`, and `Cains_Jawbone_full_text.md` for the two illustrative seam anchors. GitHub issue #6 / PR metadata for coordination. No external sources consulted. No solution material accessed; no memorised published solution used. CJ-099's finding is preserved with only a signed verification section appended; no ledger row edited except the new AF-CJ-102 acceptance row.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier: ram · 20261217; different from lion (CJ-099 author). Independent (claimed before analysis; audit written from the ledger file, lion's extraction not imported, though his script was rerun and passes).
- Quote/page re-check: `python3 solving/scripts/CJ-102__ram__audit-cj099.py --check` — 10/10 accepted-pair wordings in-row, graph properties reproduced, downgrade rows Speculative-labelled, AF-CJ-056 wording present, zero unadjudicated pair patterns across 40 rows; 2 source-text display checks pass.
- Reasoning, alternatives, falsifier, source log checked: conclusions accepted (see Claim/Reasoning), including post-pin growth adjudication.
- Result: **accept** — AF-CJ-102 row added via Step 5e path 2. No existing ledger row edited.

## Open questions / leads

The ledger still contains no accepted chain; lion's structural lead stands (a future chain needs a seam out of an accepted successor page — 13, 24, 50, 53, 67, 74, 87, 90, 93 as seeds). AF-CJ-056's summary refresh remains register work (CJ-097's manifest is the current index); this verification changes no row text.
