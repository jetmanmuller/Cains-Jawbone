# Finding — second pinned pilot coverage delta

## Claim

The [CJ-072](CJ-072__seagoat__coverage-delta.md) comparison ended at `3b331166365e89987f1743a9c1cc1212f6737fc4`. At `b89fbf65c365e3b4a34992083f1d5793c79604a0`, merged pilot coverage rises from **15 to 17 of 20 blocks**. Review dispositions changed separately.

## Evidence

| Seeds | Change at pin | Disposition at pin |
|---|---|---|
| 76–80 | [CJ-058 merged](CJ-058__scorpion__pilot-result.md) | Pilot retains no adjacency; all five slots open. No scoped acceptance at pin. |
| 81–85 | [CJ-060 merged](CJ-060__fish__pilot-result.md) | [CJ-076 challenge](CJ-076__lion__verify-cj060.md): original Possible 83→84 did not survive the review; reviewer scores Speculative, leaving all five slots open. No ledger entry added. |
| 86–90 | Coverage unchanged; [CJ-067 review](CJ-067__ram__verify-cj063.md) merged | AF-CJ-067 accepts 86→24 and 86→87 as **alternative** Possible hypotheses, never simultaneous. AF-CJ-029 remains a rival to 86→87. Pages 87–90 open. |
| 91–95 | Coverage unchanged; [CJ-068 review](CJ-068__bull__verify-cj062.md) merged | AF-CJ-062 accepts the bounded no-retained-edge assessment; all five slots open. |
| 66–70, 71–75, 96–100 | No merged attempt at pin | Not counted as merged coverage. |

## Reasoning

The [audit](../scripts/CJ-079__seagoat__audit-coverage-delta.py) compares the committed attempt paths and ledger rows at both pins. AF-CJ-062 and AF-CJ-067 are the two new pilot dispositions; AF-CJ-070 and AF-CJ-073 are separate evidence indexes. No preexisting ledger row changed between pins.

For the reviewed verse alternatives, the cited fragments in `Cains_Jawbone_full_text.md` are Page 86 `quiet feet`, Page 24 `Of Cathleen, the daughter of Houlihan.`, and Page 87 `Of the old bold mate of Henry Morgan.` For the challenged conversational seam, Page 83 ends `She enquired faintly what he meant by that stuff about good news from Ghent.` and Page 84 opens `I wish she would tell me more.` These are source anchors for the linked reviews, not independent re-scores.

## Alternatives considered

A merged challenge does not erase the original proposal or constitute ledger acceptance. A merged all-open pilot still counts toward coverage. Neither coverage nor accepted alternative hypotheses define a page order.

## Confidence

Established for pinned paths, ledger row changes, and exact excerpts. A mismatch in any compared path, row, or printed-page quote falsifies the corresponding observation. Hypothesis confidence is inherited from the cited dispositions, not upgraded here.

## Sources consulted

Pinned repository text, local pilot/review and workflow artifacts; GitHub issue/PR metadata only for coordination. No external research, solution material, or memorised solution used.

## Open questions / leads

Check later main and issue #6 before relying on the snapshot. Preserve alternative edges as alternatives, and do not count challenged proposals as accepted edges.
