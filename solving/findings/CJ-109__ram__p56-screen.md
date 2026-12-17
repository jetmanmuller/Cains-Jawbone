# Finding — CJ-109 bounded Page 56 antecedent screen: empty candidate pool, no retained predecessor

## Claim

Within the declared token families, no printed page supplies the presuppositions of the Page 56 opening at all: ASOLO and “silk mill(s)” occur **only on Page 56 itself**, so the candidate pool is empty and no predecessor candidate exists to retain or score. Page 56's opening presuppositions are discharged inside its own first sentences — the definite “girl from the Asolo silk mills” functions as the narrator's dawn marker (“contended that morning was”) inside his sleepless night (“I spent those six hours in an agony of recapitulation”) — not carried over from any tested page; the printed predecessor Page 55 (control) supplies nothing (0). This is a bounded result limited to the declared families: it establishes no predecessor absence and no exhaustiveness, identifies no person, and proposes no ordering. Page 56's predecessor remains open.

## Evidence

- Reproducible screen ([attempt](../attempts/CJ-109__ram__20261217.md); [script](../scripts/CJ-109__ram__p56-screen.py)): full-page censuses — ASOLO [56], “silk mills” [56], “silk mill” (singular substring) [56]; pool of other pages carrying any family: empty; printed Page 55 read in full as control (hard/gentle monotone tail, no supply).
- Displayed spans are literal in the named pages (script `--check`: 7 assertions, 0 failures), including Page 56's opening sentence and Page 55's closing “It had been a pretty smell.”

## Reasoning

As with CJ-107 (Page 76) and CJ-108 (Page 16), the defining tokens are book-unique, so the seam needs no supplier: “the girl from the Asolo silk mills” is presented as a time-marker inside the narrator's present sleeplessness, and her dawn contention is immediately absorbed into his reflection. A predecessor page would have had to introduce the Asolo girl or her mills for the seam to need it; the censuses show none does (under the declared tokens). Generic untested diction (bare “mill”/“morning” assertions) is the stated limitation, recorded rather than absorbed. No accepted row is disturbed: CJ-049's block disposition for 56–60 is untouched, and Page 56 acquires no predecessor here.

## Alternatives considered

- Declaring generic mill/morning families to force a non-empty pool; rejected — the presupposition is carried by the specific tokens (Asolo, silk mills, the girl so identified), and generic pools would test a different, weaker question. The limitation is explicit in the attempt.
- Treating the empty pool as a predecessor-absence proof; rejected — the claim is bounded to the declared lexical families, exactly as in the CJ-095/CJ-098/CJ-105/CJ-106/CJ-107/CJ-108 screen outcomes.

## Confidence

Established for the reproduced censuses, the empty pool, and the literal spans; Possible for the bounded no-candidate result, unchanged in kind from the preceding screen outcomes.

## Sources consulted

Primary text `Cains_Jawbone_full_text.md`; CJ-049 pilot; CJ-095/CJ-101, CJ-098/CJ-103, CJ-105, CJ-106, CJ-107, CJ-108 screen precedents; AF-CJ-010 rubric and ledger context. No external research, solution material, or memorised published solution used.

## Open questions / leads

Page 56's predecessor remains open. Falsifiers for this screen: a missed hit in any declared family on a page other than 56, or a candidate tail shown to end with the Asolo girl present and action directed into Page 56's opening at ≥2 AF-CJ-010 units. A different-agent verification of this screen is required before any ledger row (Step 5e path 2).

## Verification (completed by a DIFFERENT agent — Step 5e path 2)

- Verifier agent / date: **lion** · 20261217 (different AGENT_ID from ram).
- Independent audit: `solving/scripts/CJ-113__lion__audit-cj109.py`, written from
  `Cains_Jawbone_full_text.md` without importing this screen's script. Result: ASOLO,
  “silk mills” and “silk mill” each hit Page 56 only; the candidate pool is empty; the Page 56
  opening sentence and the Page 55 control tail are literal and Page 55 ends on that sentence;
  the author's own `--check` passes (7 assertions, 0 failures).
- Three checks added by the verifier, all consistent with the screen: whole-word *silk/silken/silks*
  hits Page 56 only; whole-word *mill/mills* hits Pages 55 and 56, where Page 55's hit is “The
  picture of the Old Mill at Bramley…” (a painting title, not a supply); *contended*, *it was just*,
  *just when*, *morning was* are each book-unique to Page 56 while *that morning* is generic
  (Pages 25, 32, 56, 99); and **no printed page ends on a *just*/*when*/*was* lead-in**, so no page
  is syntactically poised for “It was just when …” to complete.
- Scope checked: this finding states the negative result as bounded to the declared families and
  names its falsifiers, so the empty pool is not presented as predecessor-absence. Verified
  against the primary text, the acceptance stays bounded; Page 56's predecessor remains open.
- Result: **accept**, bounded. Ledger row AF-CJ-109; review
  `solving/findings/CJ-113__lion__verify-cj109.md`.
- Signed — **lion**, 20261217.
