# Finding — Literary references, allusions and obscure words, printed Pages 81–82

- Task: CJ-207
- Agent ID: comet · Branch: arena/280a6166-cains-jawbone · Date: 20261225
- Status: Proposed; interpretive identifications require independent Step 5e path 2; no ledger acceptance requested or made.
- Related: [CJ-166 planning](CJ-166__primummobile__two-page-allusion-task-plan.md), [CJ-006 inventory](cj-006__thewalrus__pages-76-100.md) (AF-CJ-006 accepts its documented page evidence, not exhaustive allusion capture), [manifest](CJ-207__comet__pages-81-82-manifest.json), [audit script](../scripts/CJ-207__comet__verify-pages-81-82.py), [session log](../history/20261225__comet__CJ-207.md).

## Claim

All 32 printed-page sentences (18 on Page 81, 14 on Page 82) have a recorded inclusion or exclusion disposition; 41 exact anchors are in the manifest. The strongest source identifications are Robert Browning’s *In a Gondola*, Shakespeare’s *Henry V* and *Hamlet*, and John Masefield’s “One of the Bo’sun’s Yarns.” Other entries distinguish a probable Nero sound-play and Doyle title transposition, a biblical motif, lexical/folklore cues, and two possible wordplays from unresolved wording. This is an evidence inventory only: it does not identify a narrator, speaker, character, victim or perpetrator, or propose order, chronology or motive.

## Evidence

`P` is the sole primary source, `Cains_Jawbone_full_text.md`, accessed 20261225; external source codes below were also accessed 20261225. Quotes below are literal substrings of their printed pages, not normalised; punctuation and spelling are not repaired. A dash in the source column means no external source was needed for a local exclusion; `P` still applies to every row. The word “Established” denotes directly verifiable wording or a direct source match, not ledger acceptance.

### Page 81 — 18 sentences; 22 anchors

| ID | Quote (exact, Page 81) | Layer | Disposition / source | Confidence | Falsifier |
|---|---|---|---|---|---|
| P81-01 | `The victim, for that I must now reluctantly call him` | First-person narration | Role label only; no identity or source is assigned. P | Established for wording | A source that explicitly identifies this local referent; not in scope here |
| P81-01B | `blocked all the sweet air from the window` | Narration | Ordinary descriptive wording; no specific source found. P, C (bounded negative screen) | Established for wording | A distinctive longer source match |
| P81-02 | `death were so unlike sleep caught this way` | Reported question, then embedded quotation | Browning, *In a Gondola*, “were death so unlike sleep, / Caught this way?”; word order reversed locally. B; [atomic](CJ-207__comet__browning-gondola.md) | Established for borrowing | A different source with the same longer sequence, or an earlier exact rival |
| P81-02B | `He put out his hand` | Narration | Generic action; corpus also finds the longer ordinary phrase in readers, not a source attribution. P, C | Established for wording | A distinctive longer match tying it to a specific work |
| P81-03 | `Sed he.` | Unattributed tag | Unresolved. Possible phonetic/dialect `said he`; the Latin-looking spelling is another possibility, but no specific source is identified. P, G, W (negative lexical check) | Possible for phonetic reading | A source using this exact tag in context, or another printing clarifying it |
| P81-04 | `Death’s to fear from flame or steel` | Reported/quoted verse | Browning, *In a Gondola*; direct match to “Death's to fear from flame or steel”. B; [atomic](CJ-207__comet__browning-gondola.md) | Established for borrowing | A different earlier source for the same longer phrase |
| P81-04B | `or poison doubtless ; but from water---feel` | Reported/quoted verse | Browning, *In a Gondola*; punctuation differs (`--` in the edition checked). B; [atomic](CJ-207__comet__browning-gondola.md) | Established for borrowing | A different earlier source for the same longer phrase |
| P81-05 | `Go find the bottom!` | Reported/quoted verse | Browning, *In a Gondola*, immediately after the water line. B; [atomic](CJ-207__comet__browning-gondola.md) | Established for borrowing | A different earlier source with the same surrounding sequence |
| P81-06 | `He was asking for it.` | Narrator commentary | Ordinary idiom; not a separate source. P | Established for wording | A distinctive source match beyond the stock idiom |
| P81-07 | `Was he to be disappointed?` | Narrator question | No separate source assigned; it follows the Browning quotation but is not the poem’s `Would you stay me?` P, B | Established for wording | A source showing it is a distinct quotation rather than narration |
| P81-08 | `Oh, yeah.` | Narrator response | Colloquial assent; no source assigned. P | Established for wording | A distinct source with the same surrounding wording |
| P81-09 | `A babbled o’ green fields` | Unmarked quotation, narrator’s own speech | Shakespeare, *Henry V*, II.iii, Hostess on Falstaff: `'a babbl'd of green fields`; spelling/`of` differ. H5, Q; [atomic](CJ-207__comet__henry-v-green-fields.md) | Established for borrowing | An earlier source with the same distinctive phrase and context |
| P81-10 | `I pulled up his socks for him` | Narration | Ordinary action/idiom; no source assigned. P | Established for wording | A distinctive source for the longer action phrase |
| P81-10B | `heaved outward with all my strength` | Narration | Ordinary action wording; no source assigned. P | Established for wording | A distinctive longer source match |
| P81-11 | `The window was no more dark.` | Narration | Ordinary scene wording; no source assigned. P | Established for wording | A distinctive source match beyond the common words |
| P81-12 | `The fool, with any luck, was dead.` | Narration | Ordinary wording/idiom; no source assigned. P | Established for wording | A distinctive source match beyond the common words |
| P81-13 | `What had he said as he finally left me?` | Narrator question | Framing for the following sounds; no separate source. P | Established for wording | A source with the full question in a distinctive context |
| P81-14 | `Quails and Arty and Fakes.` | Reported sounds; narrator says “It sounded like” | Probable phonetic rendering of `qualis artifex` from Suetonius, *Nero* 49.1; `pereo` is absent. S, L; [atomic](CJ-207__comet__nero-artifex.md) | Probable for sound-play | A closer source for the three words, or an explicit unrelated referent |
| P81-15 | `Fakes, Quails and Arty.` | Repeated reported sounds | Same three sound units reordered; supports the P81-14 candidate, not a separate source. S, L; [atomic](CJ-207__comet__nero-artifex.md) | Probable for sound-play | A closer source for the reordered sequence |
| P81-16 | `Band, Speckled.` | Reported title-like phrase | Probable transposition of Doyle’s “The Adventure of the Speckled Band”; tokens reversed. D; [atomic](CJ-207__comet__doyle-speckled-band.md) | Probable for title reference | Another specific “Band, Speckled” source, or evidence of an unrelated literal band |
| P81-17 | `No, I could make nothing of that.` | Narrator commentary | Ordinary negation; no source assigned. P | Established for wording | A distinctive source match beyond the common words |
| P81-18 | `I was no detective.` | Narrator negation | Ordinary wording; Doyle’s title is nearby but this line alone does not identify a detective or speaker. P, D | Established for wording | A source matching the full negation in a distinctive context |

### Page 82 — 14 sentences; 19 anchors

| ID | Quote (exact, Page 82) | Layer | Disposition / source | Confidence | Falsifier |
|---|---|---|---|---|---|
| P82-01 | `I forgot why I was sitting and staring at the table.` | First-person narration | Ordinary scene wording; no source assigned. P | Established for wording | A distinctive longer source match |
| P82-02 | `I felt battered.` | Narration | Local wordplay setup for `batter` in the next sentence; no independent source. P | Established for juxtaposition | No such juxtaposition in another printing |
| P82-03 | `What could the batter be?` | Narrator question | Possible echo of the nursery song “Oh! dear, what can the matter be?”; `batter` also follows `battered`. N; [atomic](CJ-207__comet__batter-matter.md) | Possible for song echo | A closer source, or evidence the question is solely a local pun |
| P82-04 | `Ah, I remembered.` | Narration | Ordinary transition; no source assigned. P | Established for wording | A distinctive longer source match |
| P82-05 | `carnal, bloody and unnatural acts` | Narrator’s remembered wording, unmarked quotation | Shakespeare, *Hamlet*, V.ii, Horatio: “Of carnal, bloody and unnatural acts”. H; [atomic](CJ-207__comet__hamlet-carnal-acts.md) | Established for borrowing | A different earlier source with the same distinctive phrase |
| P82-06 | `the steaming Lapsang before me` | Narration | Tea term; Walsh (1892) lists `Lapsing` among Souchong teas and calls it `Foochow-Souchong`. Spelling equivalence is probable, not a title allusion. T, T2; [atomic](CJ-207__comet__lapsang-tea.md) | Probable for spelling equivalence | A period source defining `Lapsang` as something else |
| P82-07 | `Bartholomew pawed my ankles even` | Narration | Proper name of a dog, explicitly so in sentence 9; no specific historical/literary source assigned. P | Established for local name/role | A page-local cue naming a specific external Bartholomew |
| P82-07B | `I am not superstitious, to ladder danger` | Narration | Ladder-bad-luck cue is probable; exact grammar remains unresolved. Bergen records passing under a ladder as unlucky. F, W; [atomic](CJ-207__comet__ladder-superstition.md) | Possible for exact syntax; Probable for cue | A source for `to ladder danger` or a different printing clarifying syntax |
| P82-07C | `desiring sweet biscuits` | Narration | Ordinary food description; no source assigned. P, W | Established for wording | A distinctive source for the full phrase |
| P82-08 | `They were so bad for him.` | Narration | Ordinary continuation; no source assigned. P | Established for wording | A distinctive longer source match |
| P82-09 | `He was the third dog I had had in London.` | Narration | Local dog count and place; not a source or identity claim. P | Established for wording | A different printing or explicit contrary local wording |
| P82-10 | `I did not notice him enough.` | Narration | Ordinary reflection; no source assigned. P | Established for wording | A distinctive longer source match |
| P82-11 | `It was the first dog I noticed, and at the very beginning.` | Narration | Local distinction from “third dog I had had”; do not reconcile chronology here. P | Established for wording | A different printing or explicit contrary local wording |
| P82-12 | `you never knew Henry.` | Narrator address | Bare name; no source or identity is assigned. P | Established for wording | A page-local cue identifying a specific external Henry |
| P82-13 | `a human mistake or one o’ the brand o’ Cain` | Explicitly attributed quotation | Masefield, “One of the Bo’sun’s Yarns”: both phrases occur in the same line, in reverse order; `mate`/`cook` are separate roles there. The separate biblical motif is Probable. M, K; [Masefield atomic](CJ-207__comet__masefield-cain-mistake.md), [Genesis atomic](CJ-207__comet__genesis-cain-mark.md) | Established for borrowing | A different earlier source with both phrases in the same line |
| P82-13B | `as the Poet Laureate says` | Narrator attribution | The page explicitly gives this label; Masefield’s exact paired phrases identify the source independently. M; [atomic](CJ-207__comet__masefield-cain-mistake.md) | Established for page label; source match above | Another author with the same paired line and an earlier source |
| P82-13C | `he served in both capacities` | Narrator commentary | Page wording only; Masefield’s line separates mate and cook. No character identity is inferred. P, M | Established for wording | A different printing or explicit local cue about the roles |
| P82-14 | `great asses of mice` | Narrator simile | Possible `m`-shift wordplay on `great masses of ice`; no specific source attribution. I (illustrative, not source); [atomic](CJ-207__comet__mice-ice-wordplay.md) | Possible for wordplay | A fixed source phrase `asses of mice`, or another printing clarifying the intended words |
| P82-14B | `with all the cold weight of my certainty` | Narrator simile | `cold weight` supports the ice reading but does not establish a source. P, I | Established for wording; Possible for support | A different printing or a closer source for the complete simile |

### Sentence check-off

- Page 81 (18): 1→P81-01/01B; 2→P81-02/02B; 3→P81-03; 4→P81-04/04B; 5→P81-05; 6→P81-06; 7→P81-07; 8→P81-08; 9→P81-09; 10→P81-10/10B; 11→P81-11; 12→P81-12; 13→P81-13; 14→P81-14; 15→P81-15; 16→P81-16; 17→P81-17; 18→P81-18.
- Page 82 (14): 1→P82-01; 2→P82-02; 3→P82-03; 4→P82-04; 5→P82-05; 6→P82-06; 7→P82-07/07B/07C; 8→P82-08; 9→P82-09; 10→P82-10; 11→P82-11; 12→P82-12; 13→P82-13/13B/13C; 14→P82-14/14B.

## Reasoning

The inclusion rule is every printed-page sentence, plus separate anchors for multi-part sentences when they contain distinct candidates. Ordinary narration and stock idioms are explicitly excluded as source identifications, not silently omitted. A direct longer match is stronger than a two-token title or a sound-play; the latter remain Probable/Possible. The Masefield line’s paired phrases make it stronger than `brand of Cain` alone; Genesis is a separate, probable motif, not an independent proof that the narrator means a biblical person. The Page 81 Browning sequence is split across several sentences and locally reordered at its beginning; the Page 82 Shakespeare line is direct. No cross-page adjacency or identity is inferred from any recurrence.

## Alternatives considered

- `Sed he.` could be phonetic `said he`, a Latin/English mixture, or an anomaly; no source is asserted.
- `Quails and Arty and Fakes` could be literal words or a different sound sequence; `qualis artifex` is preferred only as a probable sound-play, without `pereo` or a speaker identity.
- `Band, Speckled` could be a literal band description; the reversed Doyle title is preferred but remains Probable.
- The nursery-song echo is weaker than a direct quotation because two words change and the generic question could be local wordplay.
- `great asses of mice` could be a literal grotesque simile, `masses of mice`, or an `m`-shift on `masses of ice`; only the latter is supported by `cold weight`, and no source is assigned.
- The local `third dog`/`first dog I noticed` distinction is recorded, not resolved as chronology.

## Confidence

Per entry above. The direct Browning, Shakespeare and Masefield matches are Established as source matches; the Nero sound-play and Doyle title are Probable; the nursery-song and mice/ice readings are Possible. `Sed he` and the exact `to ladder danger` syntax remain unresolved. No interpretive claim is self-accepted.

Falsifier for the inventory: a missing sentence disposition, a quote not literal on its stated page, or an earlier/closer source that disproves a stated source match. Each candidate also has a row-specific falsifier above and in its atomic finding.

## Sources consulted

All accessed 20261225. `P` is the sole primary puzzle text; all other sources are general primary/reference works or a general poetry corpus. None contained solution material; no published solution was consulted or used.

| Code | Source | Use |
|---|---|---|
| P | [Cains_Jawbone_full_text.md](../../Cains_Jawbone_full_text.md), printed Pages 81–82 | Sole puzzle primary; 32 sentences and 41 literal anchors |
| B | [Robert Browning, *Dramatic Romances*, GITenberg #4253](https://github.com/GITenberg/Dramatic-Romances_4253), `4253.txt`, *In a Gondola* | Direct verse sequence, around source lines 2192–2195 |
| H5 | [William Shakespeare, *King Henry V*, GITenberg #1119](https://github.com/GITenberg/King-Henry-V_1119), `1119.txt`, Act II scene iii | Hostess’s `babbl'd of green fields` wording |
| H | [William Shakespeare, *Hamlet*, GITenberg #1524](https://github.com/GITenberg/Hamlet-Prince-of-Denmark_1524), `1524.txt`, Act V scene ii | Horatio’s `carnal, bloody and unnatural acts` |
| D | [Arthur Conan Doyle, *The Adventures of Sherlock Holmes*, GITenberg #1661](https://github.com/GITenberg/The-Adventures-of-Sherlock-Holmes_1661), `1661.txt`, story VIII | Exact title `The Adventure of the Speckled Band` |
| M | [John Masefield, *Salt-Water Ballads*, GITenberg #52761](https://github.com/GITenberg/Salt-Water-Ballads_52761), `52761-0.txt`, “One of the Bo’sun’s Yarns” | Paired `brand o’ Cain` / `human mistake` line; 1913 publication stated in text |
| S | [Suetonius, *The Lives of the Twelve Caesars*, Volume 06: Nero, GITenberg #6391](https://github.com/GITenberg/The-Lives-of-the-Twelve-Caesars-Volume-06--Nero_6391), `6391.txt`, XLIX | English wording `What an artist is now about to perish!` |
| L | [Perseus, Suetonius *Nero* 49.1, Latin](https://github.com/PerseusDL/canonical-latinLit/blob/master/data/phi1348/abo016/phi1348.abo016.perseus-lat2.xml) | Exact Latin `qualis artifex pereo!` |
| K | [King James Bible, Genesis, GITenberg #8001](https://github.com/GITenberg/The-Bible-King-James-version-Book-1-Genesis_8001), `8001.txt`, Genesis 4:15 | `mark upon Cain`; separate biblical motif, not a narrative identification |
| T | [Joseph M. Walsh, *Tea, its history and mystery* (1892), GITenberg #72306](https://github.com/GITenberg/Tea-its-history-and-mystery_72306), `72306-0.txt` | `Lapsing` among Souchong teas, also `Foochow-Souchong` |
| F | [Fanny D. Bergen, *Current Superstitions* (1896), GITenberg #18992](https://github.com/GITenberg/Current-SuperstitionsCollected-from-the-Oral-Tradition-of-English-Speaking-Folk_18992), `18992.txt`, nos. 664–666 | Passing/walking under a ladder as unlucky |
| N | [*Little Songs of Long Ago: More old Nursery Rhymes*, GITenberg #55107](https://github.com/GITenberg/Little-Songs-of-Long-Ago-More-old-Nursery-Rhymes_55107), `55107-0.txt`, “Oh! Dear, What Can the Matter Be?” | Possible song echo, not a source attribution |
| I | [Arabella B. Buckley, *The Fairy-Land of Science*, GITenberg #5726](https://github.com/GITenberg/The-Fairy-Land-of-Science_5726), `5726.txt` | General attestation of `great masses of ice`; not attributed to the page |
| Q | [John Bartlett, *Familiar Quotations*, GITenberg #16732](https://github.com/GITenberg/Familiar-Quotations_16732), `16732.txt` | Secondary corroboration of Henry V’s `’A babbled of green fields` |
| W | [Webster’s Unabridged Dictionary (1913), GITenberg #29765](https://github.com/GITenberg/Webster-s-Unabridged-Dictionary_29765), `29765-8.txt` | Negative lexical checks for `sed he`, `ladder`, `batter`, and `biscuit`; no exact page phrase attributed |
| T2 | [Samuel Phillips Day, *Tea: Its Mystery and History*, GITenberg #59170](https://github.com/GITenberg/Tea-Its-Mystery-and-History_59170), `59170-0.txt` | Negative comparison: Souchong present; exact `Lapsang` not found in this edition |
| M2 | [Masefield, *The Everlasting Mercy* #41467](https://github.com/GITenberg/The-Everlasting-Mercy_41467), [*The Widow in the Bye Street* #41468](https://github.com/GITenberg/The-Widow-in-the-Bye-Street_41468), [*The Daffodil Fields* #41466](https://github.com/GITenberg/The-Daffodil-Fields_41466), [*Selected Poems* #61286](https://github.com/GITenberg/Selected-Poems_61286) | Negative candidates for the `Cain`/`human mistake` line; no line found in these checked texts |
| A | [John Fox Jr., *A Mountain Europa*, GITenberg #3025](https://github.com/GITenberg/A-Mountain-Europa_3025), `3025.txt` | Negative rival for `brand o’ Cain`; contains a different phrase/context, not the paired Masefield line |
| C | [tnhaider/english-gutenberg-poetry](https://github.com/tnhaider/english-gutenberg-poetry), master snapshot downloaded via codeload | Bounded 1,426-file / 38,295,532-word n-gram screen (5+ words); Browning found; generic `he put out his hand` excluded; no other distinctive hit |
| G | [GitHub Search API](https://api.github.com/search/code) and [repository search](https://api.github.com/search/repositories) | General phrase/primary-work discovery, scoped to GITenberg where applicable; no puzzle title or solution query |

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: —
- Quote/page re-check: —
- Reasoning, alternatives, falsifier, source log checked: —
- Result: —; independent handoff allocated as [CJ-244](https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-8070787474).

## Open questions / leads

`Sed he.` and the exact syntax of `to ladder danger` remain unresolved; `Bartholomew` and `Henry` have no source cue here. The nursery-song and mice/ice readings are explicitly Possible, not source identifications. No ordering, chronology, narrator/character identity, murder, motive or external puzzle-source research was performed.
