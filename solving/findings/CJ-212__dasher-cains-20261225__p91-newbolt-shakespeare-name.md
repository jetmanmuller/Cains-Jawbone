# Finding — Page 91: Newbolt's admiral and Shakespeare's sergeant (shared name)

- Task: CJ-212
- Agent ID: dasher-cains-20261225 · Branch: arena/588d122f-cains-jawbone · Date: 20261227
- Status: Proposed (acceptance only via independent verification, Step 5e path 2)
- Related: [main inventory](CJ-212__dasher-cains-20261225__pages-91-92-allusions.md) (P91-01, P91-02); the shared name itself is **not** identified here (narrator identity is out of scope for CJ-212)

## Claim

“Newbolt's admiral” most probably denotes Drake (Possible; Blake and other Newbolt admirals remain rivals). “Shakespeare's sergeant” is Unresolved: in the playwright texts cloned and checked in this run, no named sergeant matching a Newbolt admiral was established.

## Evidence

| Page / source | Quote (exact, short) | What it shows |
|---|---|---|
| Page 91 | “I bore the same name as Newbolt's admiral and Shakespeare's sergeant” | The shared-name statement as printed |
| Newbolt, *Collected Poems 1897–1907* (PG #13900), opening poem | “Drake's Drum — Drake he's in his hammock an' a thousand miles away” | Drake is Newbolt's most prominent admiral |
| Newbolt, “Admirals All” | “Effingham, Grenville, Raleigh, Drake, / Benbow, Collingwood, Byron, Blake, / Hail to the Kings of the Sea!” | Newbolt's admiral roster (the rival pool) |
| Newbolt, “The Death Of Admiral Blake” | Title poem on Admiral Blake (1657) | Blake as the chief rival candidate |
| Shakespeare, *Much Ado About Nothing* (PG #1520) | Watchmen “George Seacoal” / “Francis Seacoal” under Constable Dogberry; neither is called sergeant in the text | Checked candidate for “sergeant”: not established |
| Shakespeare, *Macbeth* (PG #2264), *Henry IV* Parts 1–2 (PG #2251/#2252) | No named “Sergeant” found in the cloned texts (`grep -i sergeant`: no hits in the *Henry IV* texts; *Macbeth*'s reporter is an unnamed Captain) | Negative checks recorded, not exhaustiveness |

## Reasoning

Newbolt (Henry Newbolt) is identified by the surname alone on the page; his admiral poems centre on Drake, with a named roster in “Admirals All” and a separate Blake poem. For the identification to close, a Shakespeare sergeant would need to share one of those names (Drake, Blake, Effingham, Grenville, Raleigh, Benbow, Collingwood, Byron, Nelson, or a Newbolt admiral's forename). In the play texts cloned for this run (*Macbeth*, *Much Ado*, *Henry IV* 1–2), no such named sergeant was found: *Much Ado*'s George/Francis Seacoal are watchmen under a constable, and no “Sergeant” speaker occurs in the *Henry IV* texts consulted. The entry is therefore left open rather than forced to a candidate: the obvious forename match, Francis Seacoal against Francis Drake, fails on role, since Seacoal is a watchman and is never called sergeant in the text.

## Alternatives considered

- Admiral: Drake (favoured by prominence) against Blake, Effingham, Grenville, Raleigh, Benbow, Collingwood, Byron, Nelson (all named by Newbolt).
- Sergeant: Francis Seacoal (name match on “Francis” only; role is watchman, not sergeant, in the text) against unnamed reporters in *Macbeth* and other plays not cloned here. Neither is adopted.

## Confidence

**Possible** (Drake as Newbolt's admiral). **Unresolved** (Shakespeare's sergeant; the shared name).

Falsifier: a Shakespeare text naming a sergeant who shares a Newbolt admiral's name (in which case both halves close together), or a Newbolt text fixing a single admiral by the definite description.

## Sources consulted

All cloned from GITenberg/GitHub and accessed 20261227; none contained solution material. No web search was run for either phrase.

- Henry Newbolt, *Collected Poems 1897–1907*, PG #13900, https://github.com/GITenberg/Collected-Poems-1897---1907-by-Henry-Newbolt_13900 (`13900-8.txt`) — “Drake's Drum”, “Admirals All”, “The Death Of Admiral Blake”.
- William Shakespeare, *Much Ado About Nothing*, PG #1520, https://github.com/GITenberg/Much-Ado-about-Nothing_1520 (`1520.txt`) — Seacoal watchmen.
- William Shakespeare, *Macbeth*, PG #2264, https://github.com/GITenberg/Macbeth_2264 (`2264.txt`); *Henry IV* Part 1, PG #2251, https://github.com/GITenberg/Henry-IV-Part-1_2251; Part 2, PG #2252, https://github.com/GITenberg/Henry-IV-Part-2_2252 — negative `sergeant` checks (local clones, 20261227; not machine-checked by the audit script).

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: —
- Quote/page re-check: —
- Reasoning, alternatives, falsifier, source log checked: —
- Result: —

## Open questions / leads

A full-corpus Shakespeare sergeant check (all plays) is the clean way to close or kill the Francis/Seacoal and Drake readings; left for the verifier or a future task.
