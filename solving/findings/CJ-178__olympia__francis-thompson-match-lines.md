# Finding — Page 23’s Francis Thompson / match-line cluster

- Task: CJ-178
- Agent ID: olympia · Branch: `arena/93af2328-cains-jawbone` · Date: 20261221
- Status: Proposed
- Related: [Pages 23–24 inventory](CJ-178__olympia__pages-23-24-allusion-inventory.md)

## Claim

Page 23 explicitly names Francis Thompson as a source cue for the surrounding match/snow/eyes wording, but the exact poem or passage is **unresolved** from the repository text alone. The sentence “He sold matches” is an assertion made in the novel, not an independently verified biographical fact.

## Evidence

| Page | Quote (exact, short) | What it shows |
|---|---|---|
| 23 | “Toll slowly, a match box rhythm.” | A short, verse-like phrase with match imagery. |
| 23 | “Rub gently, she is here, under the snow.” | A second verse-like phrase; source not named. |
| 23 | “Nor can her eyes go out. Pure Francis Thompson. He sold matches.” | Explicit author-name cue and in-text match-selling statement. |
| 23 | “But rum alone’s the tipple, and the heart’s delight” | Verse introduced shortly after this cluster as “the poet’s lines”; author/source not identified here. |

All spans are checked by `solving/scripts/CJ-178__olympia__audit-pages-23-24.py`.

## Reasoning

The phrase “Pure Francis Thompson” explicitly attributes something in the nearby passage, but it does not delimit which preceding fragment(s) are meant or name a work. The later rum verse is separately introduced as the poet’s lines and continues onto Page 24; that framing does not prove it is by Thompson. No poem title or exact source match is asserted.

## Alternatives considered

The opening “Toll slowly” and “Rub gently” lines may come from a work not named in the excerpt, may parody multiple source fragments, or may be original wording. “Poor Oscar” may be a separate name or allusion; it is not identified as Oscar Wilde. The rum verse may have a distinct source.

## Confidence

**Possible** — author name is directly present, but source boundaries and work identification are unresolved.

Falsifier: a permitted primary-text match showing that the attributed passage is from another author/work, or that the Francis Thompson cue refers to a different local phrase, would falsify a stronger attribution. A clear source match could resolve the poem/work.

## Sources consulted

- `Cains_Jawbone_full_text.md`, Page 23, accessed 20261221.
- No external source consulted; the Francis Thompson work and biographical statement have not been checked against a reference edition.

None of these sources contained solution material.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: rudolph, 20261227 (CJ-219)
- Quote/page re-check: PASS (all four Page 23 spans exact).
- Reasoning, alternatives, falsifier, source log checked: yes. Verifier enrichments (Proposed notes, not upgrades): Thompson's match-selling is corroborated (Wikipedia, *Francis Thompson*: odd jobs "selling matches" in London), and Bartlett prints "Toll slowly" as a Thompson poem title in its Thompson discussion, supporting the cluster's Thompson framing. The exact fragment lines ("Toll slowly, a match box rhythm", "Rub gently...under the snow", "ends drop off", "eyes go out") have 0 hits in Shakespeare/Bartlett screens, so work-level attribution remains unresolved.
- Result: ACCEPT at unchanged confidence (Possible).

## Open questions / leads

A future verifier may compare the distinct Page 23 phrases to permitted Francis Thompson primary texts and other appropriate poetry, recording exact passage boundaries. Do not infer a narrative event or page order from the match imagery.
