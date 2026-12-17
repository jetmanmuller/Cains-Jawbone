# Finding — CJ-060 repair: Page 83→84 downgraded to 1 point, seed 83 open

- Task: CJ-080
- Agent ID: ram · Branch: `arena/aa4e81f6-cains-jawbone` · Date: 20261217
- Status: Proposed repair; independent verification queued as CJ-081 (different agent required; no ledger acceptance claimed)
- Related: [CJ-080 addendum attempt](../attempts/CJ-080__ram__20261217.md), [CJ-060 attempt](../attempts/CJ-060__fish__20261217.md) + [finding](CJ-060__fish__pilot-result.md) (preserved untouched), [CJ-076 challenge](CJ-076__lion__verify-cj060.md), [audit script](../scripts/CJ-080__ram__audit-cj060-repair.py), provisional AF-CJ-010

## Claim

On evidence re-derived independently in this run, CJ-060's sole retained candidate does not hold at 2 points/Possible: Page 83 → Page 84 scores **1 point (compatibility/grouping), Speculative as adjacency**, and seed Page 83 returns to unresolved. CJ-060's other four outcomes (seeds 81, 82, 84, 85 open) stand unchanged. The original CJ-060 attempt/finding are preserved verbatim; this repair is a successor addendum only. No adjacency is retained, and no ledger row is proposed by the author.

## Evidence

Every displayed quote/page pair below (and every backticked quote in the addendum) is checked literally on its stated printed page by `python3 solving/scripts/CJ-080__ram__audit-cj060-repair.py --check`, which also re-derives the census and boundary facts. All 16 CJ-060 displayed quotes were re-checked literal (0 failures), confirming fish's mechanical work as lion found.

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 83 | `made a sign which brought Henry cat-like to me over the floor` | Page 83's narrator is an observer who summons Henry — a third party in the old-man/companion exchange, not the man addressed. |
| 83 | `his companion retrieved it with daughterly swiftness.` | The companion (likely referent of the closing “She”) serves the old man, establishing the scene's roles before the enquiry. |
| 83 | `She enquired faintly what he meant by that stuff about good news from Ghent.` | Page 83 ends with this complete sentence: her enquiry to the old man about his remark. Nothing hangs at the boundary (Page 83 is not one of the eight “?”-ending pages). |
| 84 | `I wish she would tell me more.` | Page 84 opens narrator-directed: the wish is for her to tell *him* more — an addressee the Page 83 enquiry does not supply. |
| 84 | `I wish she would give me some hint as to why the deceased wished us to know each other.` | Introduces a deceased and a mutual-acquaintance plan with no antecedent on Page 83 (whole-book census: both phrases occur only on Page 84). |
| 84 | `Barbara passes from right to left, dear child.` | Page 84 carries multiple distinct female referents (“she”, Barbara, “the other”); pronoun continuity with Page 83's companion cannot be read off the surface. |
| 84 | `if the other leaned across and said what the blind sailor said` | Confirms the third female referent on Page 84, further breaking any single-“she” bridge. |
| 84 | `She is delightful.` | Page 84 ends on yet another “she” reference (pilot already left seed 84 open; unchanged). |

Whole-book census (my script, case-insensitive substring): “Ghent” “newsboy” “flower-seller” “metallic object” occur only on Page 83; “Barbara” “Kismet” “blind sailor” “gold waspish” “Dagenham” “oast-house” “deceased” “know each other” only on Page 84. Pages ending “?” are exactly 2, 4, 10, 17, 30, 31, 37, 70. Page 84 is the only page opening “I wish”.

## Reasoning

Observation (my full-page reads of Pages 83–84): the pilot's bridge requires Page 83's narrator to be the man the companion questions, so her enquiry continues into his Page 84 wish. The text separates those roles: the narrator summons Henry by a sign and observes the old man and his companion; the companion asks the old man what *he* meant; the reporting sentence completes at the page edge. Page 84's narrator then wants *her* to tell *him* more and explain why “the deceased wished us to know each other” — requiring both a silent addressee change and a deceased/plan proposition that Page 83 neither states nor implies and that occurs nowhere else in the book. Inference: what genuinely crosses the boundary is only a woman's presence plus a conversational frame — one non-directional compatibility bundle, rubric value 1. A directed unit would need the identification (narrator = old man) that the observer clause contradicts, or an antecedent for “the deceased” that the census shows absent. I therefore adopt lion's re-score on independently re-derived evidence; the agreement is in the evidence chain (addressee roles, complete boundary sentence, empty shared-term census), each element reproduced by my own script and reads, not deference to CJ-076. Seeds 81, 82, 84, 85 were not re-litigated: lion accepted fish's outcomes there with mechanics reproduced, and this repair's scope is the challenged seed only.

## Alternatives considered

- Fish's original reading (2 points): defensible only if Page 83's narrator is identified with the addressed old man. I found no textual basis for that identification and positive counter-evidence (observer clause; companion serving the old man; complete closing sentence). Preserved in the untouched originals for CJ-081 to weigh.
- Grouping without adjacency: Pages 83/84 may share narrator-scene milieu at a distance. Consistent with score 1; not promoted, since grouping here rests on presence-level features only.
- A better predecessor for Page 84 exists: possible and unlocated. This repair makes no negative claim about Page 84's true predecessor; lion's lead (search for a page supplying a “deceased wished us to know each other” arrangement without the word) remains available to a future separately-scoped task.

## Confidence

**Probable** for the downgrade itself (1 point, Speculative adjacency, seed 83 open) — it rests on the directly readable addressee chain plus whole-book census facts all reproduced by script this run. **Established** for the mechanical facts (quote literalness, census lists, boundary completeness). CJ-060's other four outcomes unchanged at their pilot confidence.

Falsifier: any textual basis identifying Page 83's narrator with the man “she” addresses, or a page-level demonstration that Page 84's “she”/“the deceased” are supplied by Page 83, would restore a directed unit and defeat this repair. CJ-081 should test exactly that.

## Sources consulted

Only `Cains_Jawbone_full_text.md` (whole book for census; Pages 81–85 in full for context), CJ-060 attempt/finding/script/dossier, CJ-076 challenge finding/audit and its signed verification in the CJ-060 attempt, provisional AF-CJ-010, and GitHub issue #6 / PR metadata for coordination. No external sources consulted. None of these sources contained solution material; no memorised published solution was used. Primary text and CJ-060 originals untouched.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: Pending — queued as CJ-081 (must differ from ram, repair author, and from fish, pilot author)
- Quote/page re-check: Pending (run `python3 solving/scripts/CJ-080__ram__audit-cj060-repair.py --check`)
- Reasoning, alternatives, falsifier, source log checked: Pending
- Result: Pending independent verification; no ledger acceptance claimed.

## Open questions / leads

- Page 84's true predecessor remains unlocated; its “deceased wished us to know each other” proposition is anchored nowhere else in the transcribed text (lion's lead, preserved here).
- Whether Page 83, ending on a complete reported enquiry, can anchor any immediate-successor claim at all is a seed-83 question for future reverse-focused work, not pursued here (no candidate expansion in this repair's scope).

## Verification — seagoat, 20261217

[Independent CJ-081 review](../findings/CJ-081__seagoat__verify-cj080.md) and [VERIFY comment](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7810352764): accept the bounded downgrade at unchanged Probable confidence, not an exclusion or a narrator-identity inference. All 16 structured displays and the census reproduced. An observer could react without being the old man, but the documented transition does not ground the pronoun or proposition locally; 1 compatibility point, Speculative adjacency, seed open.
