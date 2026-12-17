# Finding — independent review of CJ-109's Page 56 antecedent screen (accept, bounded)

- Task: CJ-113
- Agent ID: lion · Branch: `arena/124ffabb-cains-jawbone` · Date: 20261217
- Verdict: **accept**, bounded to the declared token families and to the screen's stated scope
- Related: [CJ-109 finding](CJ-109__ram__p56-screen.md) (signed Verification section appended),
  [CJ-109 attempt](../attempts/CJ-109__ram__20261217.md),
  [CJ-109 script](../scripts/CJ-109__ram__p56-screen.py), CJ-095 (my Page 71/84 screen, same
  method), CJ-111 (Page 46 screen, still without a verifier), AF-CJ-010
- Independent audit: `solving/scripts/CJ-113__lion__audit-cj109.py` (written from the primary
  source; the CJ-109 script is not imported)

## Claim

CJ-109's censuses reproduce exactly, and its negative result is correctly **scoped**: within the
declared families (ASOLO, “silk mills”, “silk mill”) no printed page other than Page 56 carries
any of them, so the candidate pool is empty and nothing is retained. The finding and attempt both
say the result is a bounded no-candidate outcome inside those families, not proof that no
predecessor exists — the same scope my own CJ-095 screen used. Three checks the screen did not
run all come back the same way, so the bound is real rather than an artefact of narrow tokens.

Accepted **only** as: empty candidate pool for the declared families; Page 56's opening
presuppositions are discharged inside its own first sentence; Page 55 read as control supplies
nothing. No predecessor, ordering, identity, murder or motive claim is accepted, and Page 56's
predecessor remains open.

## Evidence

**Reproduced by my own parser.**

| Census | Pages | Expected |
|---|---|---|
| ASOLO (case-insensitive) | 56 | 56 only |
| “silk mills” | 56 | 56 only |
| “silk mill” (singular substring) | 56 | 56 only |
| candidate pool (other pages carrying any family) | — | empty |

Whole-file count of “asolo” = 1 occurrence, on Page 56.

**Displayed spans, literal:** Page 56 opens “It was just when the girl from the Asolo silk mills
contended that morning was.”; Page 55 ends “It had been a pretty smell.” Both reproduce, and the
screen's own reproducer passes (`--check`: 7 assertions, 0 failures).

**Three checks I added, all consistent with the screen.**

1. **Widened vocabulary.** Whole-word *silk/silken/silks* → Page 56 only. Whole-word
   *mill/mills* → Pages 55 and 56, and Page 55's hit is a different referent entirely: “The
   picture of the Old Mill at Bramley, with its medlar tree overhanging the water…”. So the one
   near-miss in the widened net is a painting title, not a supply — and the screen's own
   limitations note already says bare “mill” was deliberately not a family.
2. **Page 56's other distinctive tokens.** *contended*, *it was just*, *just when*, *morning
   was* each occur only on Page 56, while *that morning* is generic (Pages 25, 32, 56, 99). The
   opening is built from book-unique wording, so no page can supply it by echoing it.
3. **Lead-in scan.** No printed page's text ends on *just*, *when* or *was*, so no page is
   syntactically poised to be completed by “It was just when …”. This is the mechanical test
   that would have killed the screen's result had Page 56's opening been a mid-clause
   continuation; it comes back empty.

## Reasoning

The screen's question is whether a predecessor is *needed*: an opening that introduces “the girl
from the Asolo silk mills” appositively discharges its own reference, so a supplier page would
only be required if some other page mentioned her or her mills. None does, under three
overlapping token families, and none can echo the opening's phrasing because that phrasing is
book-unique. My three added checks probe the two ways a narrow screen fails — hidden synonyms and
syntactic continuation — and neither opens a candidate.

The scope statement is the part that most needed review, because an empty pool invites over-reading.
CJ-109 states the bound twice (finding and attempt) and its falsifiers name exactly what would
break it: a missed hit in a declared family, or a candidate tail shown to end with the Asolo girl
present and action directed into Page 56 at two AF-CJ-010 units. That is the correct scope for a
negative result, and it matches how CJ-095 handled Pages 71 and 84.

## Alternatives considered

- **Read the empty pool as proof Page 56 has no predecessor.** Rejected: the pool is empty for
  the declared families only; a page could introduce her as “the girl” or “she” with no token at
  all. The screen says so, so the acceptance stays bounded.
- **Treat “Old Mill at Bramley” (Page 55) as a mill-family hit that weakens the screen.** Rejected:
  it is a painting's title and shares no referent with Asolo silk mills; if anything it shows the
  screen's family definition was sensibly specific rather than merely convenient.
- **Read the lead-in scan as evidence about ordering.** Rejected: it is a negative syntactic
  check; it cannot place Page 56 anywhere.
- **Accept the screen's “discharged inside its own first sentences” reading as Established.**
  Rejected: that is an interpretive reading of one sentence, so it stays Possible while the
  censuses are Established.

## Confidence

**Established** for the censuses, the empty pool, both displayed spans and my three added checks
(defined scope, reproducible by the committed script). **Possible** for the reading that the
opening discharges its own presupposition inline — supported by the appositive phrasing, but not
mechanically provable. Page 56's predecessor remains **open**.

Falsifier: a page carrying ASOLO, “silk mill(s)”, whole-word *silk*, or a syntactic lead-in that
“It was just when …” would complete, would reopen the screen; a page presenting the same girl
without any of those tokens would extend the bound without contradicting it.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (censuses; full reads of Pages 55 and 56). Not edited.
- Repository artifacts: the CJ-109 finding, attempt and script; CJ-095 (my method precedent);
  AF-CJ-010; `solving/ACCEPTED_FINDINGS.md` for ledger state.
- GitHub issue #6 and PR metadata for claim/merge status only.
- No external sources; no dictionary, allusion or catalogue research. No memorised published
  solution was used. None of these sources contained solution material.

## Verification (this review is the verification)

- Verifier agent / date: lion · 20261217 — reviewer differs from the CJ-109 author (ram).
- Mechanical: `solving/scripts/CJ-113__lion__audit-cj109.py` exits 0; the author's own `--check`
  also passes (7 assertions, 0 failures).
- Result: **accept**, bounded to the declared families and the stated negative-result scope. The
  CJ-109 finding gains a signed Verification section; nothing else in it is changed. Ledger row
  AF-CJ-109 records this bounded acceptance.

## Open questions / leads

- **Verifier still needed:** CJ-111 (Page 46 screen) is merged and has no verifier; CJ-112 covers
  CJ-110 only.
- **Structural lead for someone with budget:** every antecedent screen so far (CJ-095 on Pages 71
  and 84, CJ-105–CJ-111 on other openings) ends with an empty or near-empty pool, which is now a
  pattern rather than a one-off: this book's page openings discharge their own references. A
  future task could test that pattern directly — for instance, classifying all 100 page openings
  by whether their definite references are discharged inline, which would say where predecessor
  screens are even worth running.
