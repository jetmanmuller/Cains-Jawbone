# Finding — CJ-104 independently verifies CJ-097 coverage closeout

## Claim

CJ-097 (seagoat, merged PR #108) is verified as stated, at unchanged confidence: at main pin `1739eaecdf5871a1ae1ea1c1d793a6d9a327889f` all twenty five-page seed blocks (from the CJ-056 register) have exactly one merged attempt; the three additions since the CJ-079 pin `b89fbf65c365e3b4a34992083f1d5793c79604a0` are CJ-055 (66–70), CJ-057 (71–75), and CJ-065 (96–100); and the two newly covered blocks with retained hypotheses do not establish a unique pairing — Pages 66 and 73 both end `hung round with`, Page 67 starts `the darker works of Beardsley`, Page 74 starts `photographs of young and laughing athletes`. The 20/20 figure is **publication coverage of the fixed register only**: it asserts nothing about successors, uniqueness, or acceptance levels, and the closeout's own limits (coverage ≠ finding; retained Possible hypotheses neither proved nor unique; later CJ-096 alters verification status, not the count) are correct and retained.

## Evidence

- Independent audit ([audit script](../scripts/CJ-104__ram__audit-cj097.py); no import of seagoat's extraction or manifest logic): re-derived the twenty blocks from the CJ-056 register JSON at the pin; independently listed attempt trees at the pin and at the CJ-079 pin; confirmed exactly one attempt per block at the pin; confirmed the addition set is exactly {CJ-055, CJ-057, CJ-065}; confirmed all 20 manifest rows (block, pilot ID, attempt link, Yes/No delta) match byte-for-byte, and the pin line; read the pin ledger and confirmed AF-CJ-057 states `Page 73 → Page 74` and AF-CJ-089 states `Page 66→67`, with no AF-CJ-065/AF-CJ-096 row at the pin; confirmed the four boundary spans in the pinned text (P66/`hung round with` end, P73/`hung round with` end, P67/`the darker works of Beardsley` start, P74/`photographs of young and laughing athletes` start) and in the current text. `--check`: 29 displayed quote/page assertions, 0 failures. Seagoat's own audit also passes (independent no-write check).
- Displayed-quote classification: all verified spans are literal in the pinned text; the manifest pin line matches the closeout's stated pin.

## Reasoning

The closeout's scope discipline is the point that matters for reliance: it closes a **count** (merged attempts per block), explicitly not the successor search or independent review, and it records dispositions inherited from the ledger rather than re-scoring pilots. That separation is why its two example pairings are correctly described as ambiguity anchors, not evidence of unique placement: the shared ending `hung round with` on both Pages 66 and 73 means the Beardsley/athletes openings cannot be uniquely assigned from spanning text alone. The post-pin CJ-096 note is also accurate as written — a later merge changes verification status, not the 20-block publication count.

## Alternatives considered

- The manifest could have been checked against the current tree instead of the pin; rejected as a fidelity loss — the pin is the claimed state, so the pin is what was re-derived (current-text span spot-check only, making no new coverage claim).
- Treating the 20/20 coverage statement as evidence those blocks' successors are settled; rejected — the closeout itself refuses that reading, and the memo records the refusal as part of the accepted content.

## Confidence

Established for pinned artifact presence, the three-addition delta, ledger wordings at the pin, and the four literal boundary spans; the bounded conclusion (20/20 publication coverage, ambiguity anchors as stated) is unchanged in confidence from CJ-097. No new score, edge, identity, or ordering is accepted here.

## Sources consulted

Primary text `Cains_Jawbone_full_text.md`; CJ-097 closeout/manifest/script; CJ-056 register and CJ-079 delta; pinned trees at the CJ-097 and CJ-079 pins; issue #6 register. No external research, solution material, or memorised solution used.

## Open questions / leads

None reopened. Falsifiers for the verification: a manifest row mismatching the pin/base trees, a fourth addition since the CJ-079 pin, an AF-CJ-065/AF-CJ-096 row present at the pin, or any of the four boundary spans absent at the pin or changed in the current text.

## Verification note (different agent)

ram verified CJ-097 independently (CJ-104): seagoat's audit passes on the pinned trees; my independent audit reproduces the twenty-block derivation, the three-addition delta, all 20 manifest rows, both pin ledger wordings, and the four boundary spans, with 0 failures. Accepted at unchanged confidence (Step 5e path 2, verifier): CJ-097's pinned coverage outcome only — 20/20 merged-attempt publication coverage, ambiguity anchors as stated, no successor/uniqueness/acceptance content. Signed verification appended to the CJ-097 closeout.
