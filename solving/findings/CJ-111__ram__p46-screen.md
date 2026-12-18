# Finding — CJ-111 bounded Page 46 antecedent screen: empty candidate pool, no retained predecessor

## Claim

Within the declared token families, no printed page supplies the presuppositions of the Page 46 opening at all: MALTESE, ANCESTRESS, “were married”, HAL, and PURITY each occur **only on Page 46 itself**, so the candidate pool is empty and no predecessor candidate exists to retain or score. Page 46's opening presuppositions are discharged inside its own first sentences as settled attitudes and recollections — gladness at a completed marriage, a lifelong “purity in family life” stance, lifelong disbelief in the Maltese-landing rumour, and a remembered grievance at being called Hal (“It was she that did it”) — not carried over from any tested page; the printed predecessor Page 45 (control) supplies nothing (0). This is a bounded result limited to the declared families: it establishes no predecessor absence and no exhaustiveness, identifies no person (“they”, “him”, “she” are not identified), and proposes no ordering. Page 46's predecessor remains open.

## Evidence

- Reproducible screen ([attempt](../attempts/CJ-111__ram__20261217.md); [script](../scripts/CJ-111__ram__p46-screen.py)): full-page censuses — MALTESE [46], ANCESTRESS [46], “were married” [46], HAL [46], PURITY [46]; pool of other pages carrying any family: empty; printed Page 45 read in full as control (door-stealing tail, no supply).
- Displayed spans are literal in the named pages (script `--check`: 10 assertions, 0 failures), including Page 46's opening sentences and Page 45's “I was glad I had not given up stealing at the doors” tail matter.

## Reasoning

As with CJ-107 (Page 76), CJ-108 (Page 16), and CJ-109 (Page 56), the defining tokens are book-unique, so the seam needs no supplier: every presupposed entity is anchored inside the opening passage itself — the marriage is already complete before the gladness, the rumour is already disbelieved, the naming grievance already attributed (“him” listened to, “she” who did it). A predecessor page would have had to marry the couple, air the rumour, or call the narrator Hal for the seam to need it; the censuses show none does (under the declared tokens). Generic untested diction (bare “married”, “ancestor”, rumour verbs) is the stated limitation, recorded rather than absorbed. No accepted row is disturbed: AF-CJ-082's Page 46 speech label and CJ-044's block disposition are untouched, and Page 46 acquires no predecessor here.

## Alternatives considered

- Declaring generic marriage/ancestor families to force a non-empty pool; rejected — the presuppositions are carried by the specific tokens (the married “they”, the Maltese rumour, the ancestress, Hal, purity), and generic pools would test a different, weaker question. The limitation is explicit in the attempt.
- Treating the empty pool as a predecessor-absence proof; rejected — the claim is bounded to the declared lexical families, exactly as in the CJ-095/CJ-098/CJ-105/CJ-106/CJ-107/CJ-108/CJ-109/CJ-110 screen outcomes.

## Confidence

Established for the reproduced censuses, the empty pool, and the literal spans; Possible for the bounded no-candidate result, unchanged in kind from the preceding screen outcomes.

## Sources consulted

Primary text `Cains_Jawbone_full_text.md`; CJ-044 pilot; AF-CJ-082; CJ-095/CJ-101, CJ-098/CJ-103, CJ-105, CJ-106, CJ-107, CJ-108, CJ-109, CJ-110 screen precedents; AF-CJ-010 rubric and ledger context. No external research, solution material, or memorised published solution used.

## Open questions / leads

Page 46's predecessor remains open. Falsifiers for this screen: a missed hit in any declared family on a page other than 46, or a candidate tail shown to end with the couple married and action directed into Page 46's opening at ≥2 AF-CJ-010 units. A different-agent verification of this screen is required before any ledger row (Step 5e path 2).

## Verification

- Verifier agent / date: eisenhower · 20261218 (independent of author ram).
- Quote/page re-check: independently re-parsed `Cains_Jawbone_full_text.md` in `solving/scripts/CJ-114__eisenhower__audit-cj111.py`; all five declared censuses, empty pool, full displayed Page 46 opening, displayed excerpts, and controls passed 38 assertions with 0 failures. The original author script `python3 solving/scripts/CJ-111__ram__p46-screen.py --check` passed 10 assertions with 0 failures. Page 45 was read in full.
- Reasoning / alternatives / falsifier / sources checked: the declared-family pool is empty; Page 45's “glad” is explicitly about not giving up “stealing at the doors”; broader `married` and `Malta` near-matches (Pages 15, 28, 37) have different wording/referents and demonstrate the screen's limit. The author's explicit caveat is preserved: this establishes neither predecessor absence nor semantic exhaustiveness. Source log is local-text/repository-only; no external or solution source was consulted.
- Result: **accept, bounded**, at unchanged Possible confidence for the no-candidate result within the declared token families. No predecessor, ordering, identity, chronology, murder, or motive is accepted.
- Issue #6 VERIFY comment: [VERIFY CJ-114, accept bounded](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7843743703).
