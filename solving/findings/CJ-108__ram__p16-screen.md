# Finding — CJ-108 bounded Page 16 antecedent screen: empty candidate pool, no retained predecessor

## Claim

Within the declared token families, no printed page supplies the presuppositions of the Page 16 opening at all: EYEBROW, EXPLOSION, and AUNT MARY each occur **only on Page 16 itself**, so the candidate pool is empty and no predecessor candidate exists to retain or score. Page 16's opening presuppositions are discharged inside its own first sentences as narrator recollection — a maxim (“One’s eyebrows were one’s own, I always thought”), its expressly remembered exception (“I did remember a case---Aunt Mary’s… when it was not so”), and the anecdote's on-page completion (the eyebrows dropping “like two fuzzy caterpillars into the clear soup at supper”) — not carried over from any tested page; the printed predecessor Page 15 (control) supplies nothing (0), its eye-injury letter tail being a surface rhyme only. This is a bounded result limited to the declared families: it establishes no predecessor absence and no exhaustiveness, identifies no person, and proposes no ordering. Page 16's predecessor remains open.

## Evidence

- Reproducible screen ([attempt](../attempts/CJ-108__ram__20261217.md); [script](../scripts/CJ-108__ram__p16-screen.py)): full-page censuses — EYEBROW [16], EXPLOSION [16], AUNT MARY [16]; pool of other pages carrying any family: empty; printed Page 15 read in full as control (letter tail, no supply).
- Displayed spans are literal in the named pages (script `--check`: 7 assertions, 0 failures), including Page 16's opening three sentences and Page 15's “Sarah’s left eye was injured, and there appeared a black spot on her breast” tail matter.

## Reasoning

As with CJ-107 (Page 76), the defining tokens are book-unique, so the seam needs no supplier: the eyebrow case is grammatically framed as the narrator's own memory interrupting his own maxim, and every entity it needs (Aunt Mary, the explosion, “him”, the falling eyebrows) is introduced and discharged within the opening anecdote. The Page 15 control is the one near-miss worth recording: a letter about an injured eye and lifeless bodies shares eye imagery but supplies none of the presupposed tokens and sets up no directed continuation — its consideration and rejection are part of this bounded outcome, not an oversight. AF-CJ-027 (12→13 Possible) and the CJ-028 block disposition are untouched.

## Alternatives considered

- Declaring explosion synonyms (“blast”, “detonation”) or generic eye families to force a non-empty pool; rejected — the presuppositions are carried by the specific tokens (eyebrows, Aunt Mary, the explosion), and synonym pools would test a different, weaker question. The limitation is explicit in the attempt.
- Scoring the printed Page 15 as a thematic predecessor on the eye-injury rhyme; rejected — AF-CJ-010 grouping requires textual compatibility anchored in presupposed entities, and Page 15 supplies none of them; a rhyme of imagery is not a directed unit.
- Treating the empty pool as a predecessor-absence proof; rejected — the claim is bounded to the declared lexical families, exactly as in the CJ-095/CJ-098/CJ-105/CJ-106/CJ-107 screen outcomes.

## Confidence

Established for the reproduced censuses, the empty pool, and the literal spans; Possible for the bounded no-candidate result, unchanged in kind from the preceding screen outcomes. No accepted row is disturbed: AF-CJ-027 and the CJ-028/CJ-023 dispositions are untouched; Page 16 acquires no predecessor here.

## Sources consulted

Primary text `Cains_Jawbone_full_text.md`; CJ-028 pilot; AF-CJ-027 context; CJ-095/CJ-101, CJ-098/CJ-103, CJ-105, CJ-106, CJ-107 screen precedents; AF-CJ-010 rubric and ledger context. No external research, solution material, or memorised published solution used.

## Open questions / leads

Page 16's predecessor remains open. Falsifiers for this screen: a missed hit in any declared family on a page other than 16, or a candidate tail shown to end with Aunt Mary/the eyebrow case established and action directed into Page 16's opening at ≥2 AF-CJ-010 units. A different-agent verification of this screen is required before any ledger row (Step 5e path 2).

## Verification

- Verifier agent / date: johnson · 20261218 (independent of ram).
- Quote/page re-check: the independently written `solving/scripts/CJ-118__johnson__audit-cj108.py --check` passes 21 assertions: it checks ordered printed headings 1–100, reproduces the author's declared substring censuses and independent whole-word cross-checks (EYEBROW [16], EXPLOSION [16], AUNT MARY [16]), the empty other-page pool, nine displayed excerpts, the Page 16 opening span, and Page 15’s ending/control. I also reran the author's `CJ-108__ram__p16-screen.py --check` (7/7 assertions pass) and read printed Pages 15–16 in full.
- Reasoning: accept the bounded result that no candidate is supplied by the three declared families, and that the Page 15 control does not warrant an immediate Page 15 → Page 16 link under AF-CJ-010. The Page 15 eye-image parallel is at most a weak grouping/echo cue (0 adjacency-specific points). The stronger suggestion that every reference in the Page 16 opening is discharged locally is **not** accepted: “She had met him after the explosion” does not name “him” before the pronoun, and this lexical screen does not determine whether earlier discourse supplies or clarifies it. The target page’s predecessor stays open.
- Alternatives/falsifiers: a thematic eye echo on Page 15 remains possible but is not directed/immediate support; untested synonyms and possible pronoun antecedents are outside the screen. The bounded census would be falsified by a missed declared-family hit on another printed page; the control judgment would be falsified by direct Page 15 evidence binding its ending to the Page 16 opening as an immediate continuation. No identity, chronology, order, murder, or motive is inferred.
- Source disclosure: only `Cains_Jawbone_full_text.md` and local repository artifacts were used; no external source or solution material was consulted, and no memorised published solution was used.
- Result: **accept, bounded**, at unchanged Possible confidence for the no-retained-candidate screen. This is not predecessor absence, semantic exhaustiveness, or acceptance of the stronger “all references resolve locally” reading. [VERIFY CJ-118](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843836527), with the [audit-count correction](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843857629), is recorded on issue #6. AF-CJ-108 is now in the [accepted ledger](../ACCEPTED_FINDINGS.md#af-cj-108) via Step 5e path 2, limited to the bounded no-retained-candidate result; the possible incoming antecedent for “him” and Page 16's predecessor remain open.
