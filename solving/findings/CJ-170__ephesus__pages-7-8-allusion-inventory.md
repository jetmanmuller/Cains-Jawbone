# Finding — Printed Pages 7–8: literary references, allusions and obscure phrases (page-local inventory)

- Task: CJ-170
- Agent ID: ephesus · Branch: arena/925b5210-cains-jawbone · Date: 20261221
- Status: Proposed. Mechanical parts (quote/page membership, whole-book
  occurrence counts, declared-literal page sets) are self-accepted under
  AGENT_PROMPT Step 5e path 1 via
  [`CJ-170__ephesus__verify-pages-7-8-inventory.py`](../scripts/CJ-170__ephesus__verify-pages-7-8-inventory.py);
  **every identification below is interpretive and needs Step 5e path 2
  (a different agent's VERIFY).**
- Related: parent plan [CJ-166](CJ-166__primummobile__two-page-allusion-task-plan.md);
  accepted page-local inventory [AF-CJ-003](CJ-003__rubbersoul__pages-1-25.md)
  (Pages 7–8 sections) and name index [AF-CJ-002](CJ-002__michelle__character-name-index.md);
  AF-CJ-154 (Page 7 `odour` olfactory census); historical umbrella task CJ-008 (BLOCKED).
  Atomic findings split out of this inventory:
  [Conrad cluster](CJ-170__ephesus__page7-conrad-cluster.md),
  [Baker Street](CJ-170__ephesus__page7-baker-street.md),
  [black cap](CJ-170__ephesus__page7-black-cap.md),
  [Firth of Forth / coal dust](CJ-170__ephesus__page7-firth-of-forth-coal-dust.md),
  [Jew's lime (unresolved)](CJ-170__ephesus__page7-jews-lime-unresolved.md),
  [Renard-Beinsky (unresolved)](CJ-170__ephesus__page7-renard-beinsky-unresolved.md),
  [green-eyed](CJ-170__ephesus__page8-green-eyed-othello.md),
  [Kilmarnock and Belmerino](CJ-170__ephesus__page8-kilmarnock-belmerino.md),
  [Guido / "the sausage place" (unresolved)](CJ-170__ephesus__page8-guido-sausage-place-unresolved.md).

## Claim

Printed Pages 7 and 8 were read in full, sentence by sentence, and every
candidate literary reference, quotation/title, allusion, obscure word, name
and phrase on them is recorded below with an exact verified quote, its
discourse layer, a disposition (identified / partly identified / unresolved /
excluded), a candidate source or an explicit unresolved reason, a confidence
label and a falsifier. **25 quoted spans** carry the inventory; each occurs
exactly once on its stated page and nowhere else in the book. Of the
**23 included candidate items**, 9 are identified, 4 partly identified and 10
unresolved; 2 further spans are recorded as reviewed-and-excluded.

This is evidence only. It proposes **no** page order or adjacency, **no**
chronology, **no** narrator or character identity, and **no**
victim/perpetrator/motive. "Identified" means *what is being alluded to*, never
*where the page belongs*.

## Summary table

| ID | Page | Item | Disposition | Confidence |
|---|---|---|---|---|
| P7-01 | 7 | `Typhoon` (title) | Identified — Joseph Conrad, *Typhoon* | Probable |
| P7-02 | 7 | "a remarkable work" (comment on the title) | Included, no external referent | Established (observation) |
| P7-03 | 7 | `Charles Victor Hugo Renard-Beinsky` | Partly identified — components only | Possible / composite Unresolved |
| P7-04 | 7 | "the investigating judge" | Identified — Continental examining magistrate (*juge d'instruction*) | Probable |
| P7-05 | 7 | `Firth of Forth` | Identified — estuary of the River Forth, east Scotland | Established (place name) |
| P7-06 | 7 | "the coal dust" on the shore | Identified (referent class) — coal-waste-blackened Forth beaches | Possible |
| P7-07 | 7 | `Baker Street` | Identified — Sherlock Holmes's street (Conan Doyle) | Probable |
| P7-08 | 7 | "no sombre little cap" | Identified — the judicial black cap | Probable |
| P7-09 | 7 | "no machinery to make my judgements effective" | **Excluded** — no referent beyond ordinary idiom | Established (exclusion) |
| P7-10 | 7 | "a Jew's lime and the concomitant odour" | **Unresolved** — three rival senses listed | Speculative |
| P7-11 | 7 | "I tried, and felt relieved." | Partly identified — disambiguating clause for P7-10 | Possible |
| P7-12a | 7 | "in search of his Youth" | Identified — Conrad's "Youth" + literal pun | Probable |
| P7-12b | 7 | "in Search of a Father" (capitalised) | **Unresolved** — title-shaped, referent open | Speculative |
| P7-13 | 7 | "as far from English as the Poles" | Identified — pun on Conrad's Polish origin | Probable |
| P7-14 | 7 | "Now was the hour when …" | **Unresolved** — possible epic time-formula | Speculative |
| P7-15 | 7 | "the slap of the Firth of Forth" (`slap`) | **Unresolved** — standard vs Scots sense | Possible |
| P8-01 | 8 | "a green-eyed streak" | Identified — Shakespeare's green-eyed jealousy | Probable |
| P8-02 | 8 | "a powerful glass" | Identified (sense) — `glass` = lens/magnifier | Probable |
| P8-03 | 8 | "ought to have the body" | **Unresolved** — possible *habeas corpus* pun | Speculative |
| P8-04 | 8 | "a good forty inches" | **Excluded** — measurement, no referent | Established (exclusion) |
| P8-05a | 8 | `Guido` | **Unresolved** — name, no referent established | Speculative |
| P8-05b | 8 | "looked his last" | Partly identified — common poetic formula | Possible |
| P8-05c | 8 | "the sausage place" | **Unresolved** — periphrasis, referent open | Speculative |
| P8-06 | 8 | "furtively I knew how excellent" | **Unresolved** — disjointed parenthesis | Speculative |
| P8-07 | 8 | `Kilmarnock and Belmerino` … "lost their heads" | Identified — the 1746 Jacobite beheadings (spelling anomaly flagged) | Probable |
| P8-08 | 8 | "the same bow" / "bows" | **Unresolved** — homograph, sense undetermined | Possible |
| P8-09 | 8 | "trimmed the left end" | **Unresolved** — obscure action | Speculative |
| P8-10 | 8 | "turned what he was holding a bit" | **Unresolved** — possible brace-and-bit pun | Speculative |
| P8-11 | 8 | "the black knobby thing" (and black-and-red restatement) | **Unresolved** — object undetermined | Speculative |
| P8-12 | 8 | `Mr. Hall` | **Unresolved** — name, no referent established | Speculative |

## Evidence — Page 7

Every quote is verbatim from `Cains_Jawbone_full_text.md`, Page 7 (source
line 33), and occurs exactly once in the whole book (script-checked).

**P7-01 — `Typhoon` (literary title).**
Quote: "after rereading Typhoon".
Layer: narration; the narrator's own reported reading.
Disposition: **Identified** — Joseph Conrad, *Typhoon* (begun 1899, serialised
in *Pall Mall Magazine* January–March 1902; first book publication Putnam, New
York, 1902).
Support: internal — the same page names the author twice ("to read Conrad",
"found Conrad unreadable") and names a second Conrad title ("his Youth"), so the
page itself supplies the attribution; external bibliographic confirmation in
the source log.
Alternatives: the common noun *typhoon*, or Typhon of Greek myth. Both are
weakened by the capital initial, the article-less treatment as a readable
object ("rereading Typhoon"), and the same-page Conrad frame.
Falsifier: evidence that the capitalised word is used elsewhere in the book as
a weather event, or that the page's "Conrad" is a person other than the
novelist. Detail: [atomic finding](CJ-170__ephesus__page7-conrad-cluster.md).

**P7-02 — "It had always struck me as a remarkable work".**
Layer: narration, evaluative.
Disposition: **Included, no external referent.** Recorded because it is the
clause that classifies P7-01 as a *work* rather than a weather event.
Confidence: Established as an observation about the text.
Falsifier: a reading on which "work" refers to something other than the thing
just named.

**P7-03 — `Charles Victor Hugo Renard-Beinsky` (composite proper name).**
Quote: "Now was the hour when Charles Victor Hugo Renard-Beinsky had risen untimely".
Layer: narration; the only occurrence of this name in the book.
Disposition: **Partly identified.** Component "Victor Hugo" is the name of the
French writer (1802–1885); "Renard" is French for *fox* and also a French
surname (e.g. the writer Jules Renard, 1864–1910); the ending "-insky/-sky" is
a Slavic-style surname formation, consistent with the same page's Polish motif
("as far from English as the Poles"). The composite as a whole has **no
established referent**.
Alternatives: a purely invented cosmopolitan name; a chain of writers' names;
an encoded phrase. None is preferred on the present evidence.
Confidence: Possible for the components, Speculative/Unresolved for the whole.
Falsifier: any occurrence of a recognised person, character or work bearing the
full composite; or a decoding that accounts for all five elements at once.
Detail: [atomic finding](CJ-170__ephesus__page7-renard-beinsky-unresolved.md).

**P7-04 — "the investigating judge" (legal office).**
Quote: "for the sake of the investigating judge".
Layer: narration.
Disposition: **Identified (institution).** The phrase renders the Continental
examining magistrate (French *juge d'instruction*), the officer who conducts a
judicial investigation; it is not an English judicial office. The following
sentences play the two halves against each other: "I had investigated" and "I
was a judge".
Alternatives: a loose English description of any judge who investigates.
Confidence: Probable.
Falsifier: a demonstration that period English usage applied "investigating
judge" to an English office.

**P7-05 — `Firth of Forth` (place name).**
Quote: "the slap of the Firth of Forth above the heart".
Layer: narration, inside a simile ("struck chill like …").
Disposition: **Identified.** The estuary of the River Forth on the east coast of
Scotland.
Confidence: Established as a place name (the name is unambiguous); what the
simile is *about* is not claimed here.
Falsifier: evidence the phrase names something other than the Scottish estuary.
Detail: [atomic finding](CJ-170__ephesus__page7-firth-of-forth-coal-dust.md).

**P7-06 — "the coal dust" on the shore.**
Quote: "wading out over the coal dust in the morning".
Layer: narration, same simile as P7-05.
Disposition: **Identified (referent class).** Beaches on the Firth of Forth were
blackened by colliery waste — for example at Buckhaven in Fife, where "coal
waste blackened its beaches" — so the detail is a recognisable feature of that
shore rather than a figure of speech.
Alternatives: coal dust in a non-coastal sense carried over from another image.
Confidence: Possible (the general fact is documented; that this exact shore is
meant rests on the adjacent place name).
Falsifier: evidence that the Forth shore had no such coal-waste beaches in the
period, or that "wading out" attaches to a different location in the sentence.

**P7-07 — `Baker Street`.**
Quote: "who would believe an investigator who had not stirred from Baker Street?".
Layer: narration, rhetorical question.
Disposition: **Identified (allusion).** The street of Sherlock Holmes's lodgings
(221B Baker Street) in Arthur Conan Doyle's detective stories; the page's
investigator/judge framing and the "who would believe" scepticism make the
detective-fiction sense the salient one.
Alternatives: Baker Street as a plain London address, with no literary
reference intended; this cannot be excluded.
Confidence: Probable.
Falsifier: evidence the narrator's Baker Street is given a non-detective
context elsewhere, or that the address is used in the book as a simple
residence without investigative colouring.
Detail: [atomic finding](CJ-170__ephesus__page7-baker-street.md).

**P7-08 — "no sombre little cap" (judicial custom).**
Quote: "I was a judge, but with no sombre little cap".
Layer: narration.
Disposition: **Identified.** The *black cap* — a plain black fabric square laid
on the judicial wig by English, Welsh and Irish judges when passing sentence of
death. "Sombre little cap" plus "judge" plus "no machinery to make my
judgements effective" (i.e. no power to carry a sentence out) fits that custom.
Alternatives: a skull-cap or an academic cap; a purely invented detail.
Confidence: Probable.
Falsifier: evidence the phrase names a different headgear, or that the
"judgements" in question are non-judicial in a way that removes the capital
sentence sense.
Detail: [atomic finding](CJ-170__ephesus__page7-black-cap.md).

**P7-09 — "no machinery to make my judgements effective".**
Layer: narration.
Disposition: **Excluded** from the reference inventory: an ordinary figurative
use of "machinery" (apparatus/means) with no identifiable source. Recorded
because it supports P7-08's reading.
Confidence: Established as an exclusion decision.
Falsifier: a located source using this wording in a judicial context.

**P7-10 — "a Jew's lime and the concomitant odour" (obscure phrase).**
Quote: "Would I be comforted by a Jew’s lime and the concomitant odour?".
Layer: narration, rhetorical question.
Disposition: **Unresolved.** No standard English term "Jew's lime" was located.
English does have a family of "Jew's …" names for plants and substances —
Jew's ear (1544), Jew's mallow (1640), Jew's frankincense (1760), Jew's myrtle
(1775), Jew's apple (1838), Jew plum (1880), Jews thorn (1597), per the Oxford
English Dictionary's compound list — so the phrase is *formed on a real
pattern* without being a recorded member of it. Three rival senses of "lime"
remain open: (i) lime-blossom (linden) infusion, the comforting *tilleul* of
Proust's madeleine episode — attractive because the same page jokes about
books "in search of" something, and Proust's mother was Jewish, but entirely
circumstantial; (ii) a citrus fruit, on the "Jew's apple" pattern, smelled for
comfort; (iii) quicklime, whose use in earth-closets would chime with "I tried,
and felt relieved".
Confidence: **Speculative**; no candidate is preferred.
Falsifier: a dictionary, trade or dialect record of "Jew's lime" as a real
term, which would settle it at once.
Detail: [atomic finding](CJ-170__ephesus__page7-jews-lime-unresolved.md).

**P7-11 — "I tried, and felt relieved."**
Layer: narration.
Disposition: **Partly identified** — not an allusion, but the clause that
decides between the P7-10 senses, because "relieved" carries both "comforted"
and "having relieved oneself".
Confidence: Possible (as a disambiguator); Established as an observation that
the clause is adjacent to P7-10.
Falsifier: a reading of P7-10 on which "tried" refers to something else
entirely in the paragraph.

**P7-12a — "in search of his Youth" (title + pun).**
Quote: "to read Conrad in search of his Youth, or in Search of a Father, was it?".
Layer: reported advice ("Someone had advised me, a few days before").
Disposition: **Identified.** Conrad's "Youth" (written 1898, published in
*Blackwood's Magazine* 1898; collected in *Youth: A Narrative, and Two Other
Stories*, 1902), with a simultaneous literal sense of looking for one's lost
youth.
Confidence: Probable.
Falsifier: evidence that the capitalised "Youth" is not treated as a work.

**P7-12b — "in Search of a Father" (title-shaped phrase).**
Same quote; note the capital "S", which the parallel "in search of his Youth"
lacks.
Disposition: **Unresolved.** The capitalisation marks it as a title, but no
work of that exact name is identified. Open candidates, none preferred:
a joke on Pirandello's *Six Characters in Search of an Author* (1921); the
father-quest of *Ulysses*/Telemachus; a garbling of Proust's *À la recherche du
temps perdu* (English "In Search of Lost Time"); or an invented title whose
only point is the narrator's muddle.
Confidence: Speculative.
Falsifier: a located work titled (or widely known as) "In Search of a Father",
or a demonstration that the capital "S" is a compositor's artefact.

**P7-13 — "as far from English as the Poles" (pun).**
Quote: "But I had always found Conrad unreadable, as far from English as the Poles".
Layer: narration.
Disposition: **Identified (wordplay).** Conrad was born Józef Teodor Konrad
Korzeniowski in Poland and wrote in English as a third language, so "the Poles"
names both the Polish people and the geographical poles (maximum distance).
Confidence: Probable.
Falsifier: evidence that "Poles" is capitalised for some other reason, or that
the page's "Conrad" is not the novelist.

**P7-14 — "Now was the hour when …" (possible formula).**
Quote: as P7-03.
Disposition: **Unresolved.** The inverted "Now was the hour when X had …"
resembles the epic time-formula (e.g. the famous opening of *Purgatorio* VIII,
"Era già l'ora che …", in English "It was now the hour that …"), but there is no
verbal match beyond the formula itself.
Confidence: Speculative.
Falsifier: a located source with a closer verbal parallel, or evidence that the
construction is unremarkable in the book's own idiom.

**P7-15 — `slap` (word sense).**
Quote: "the slap of the Firth of Forth above the heart".
Disposition: **Unresolved** between the ordinary sense (a blow of cold water
striking the chest as one wades out) and the Scots noun *slap* (a gap or breach,
e.g. in a wall), which would suit the Scottish setting.
Confidence: Possible for the ordinary sense; the Scots sense is not excluded.
Falsifier: a Scots dictionary citation showing the dialect noun is used of
water, or another occurrence in the book fixing the sense.

## Evidence — Page 8

Every quote is verbatim from `Cains_Jawbone_full_text.md`, Page 8 (source
line 37), and occurs exactly once in the whole book (script-checked).

**P8-01 — "a green-eyed streak".**
Quote: "Could I be developing a green-eyed streak?".
Layer: narration, self-questioning.
Disposition: **Identified.** Shakespeare's association of green eyes with
jealousy: *Othello* III.iii, "It is the green-eyed monster which doth mock /
The meat it feeds on", anticipated by "green-eyed jealousy" in *The Merchant of
Venice* III.ii.
Alternatives: the phrase had become an ordinary idiom for jealousy by 1934, so
the wording need not be a deliberate literary gesture; the *referent* (jealousy)
is the same either way.
Confidence: Probable for the referent; Possible that a specific play is meant.
Falsifier: a context on the page requiring "green-eyed" to mean eye colour.
Detail: [atomic finding](CJ-170__ephesus__page8-green-eyed-othello.md).

**P8-02 — "a powerful glass" (word sense).**
Quote: "I investigated the body before me with the aid of a powerful glass."
Layer: narration.
Disposition: **Identified (sense).** "Glass" in the period sense of a lens —
a magnifying glass or similar optical instrument — the stock instrument of the
fiction detective; the following sentence ("I never could quite understand how
it worked") confirms an instrument, not a drinking vessel or mirror.
Alternatives: a telescope or a spyglass; the generic sense does not decide
which.
Confidence: Probable.
Falsifier: a reading on which "glass" is a vessel or mirror that one could
"investigate with".

**P8-03 — "ought to have the body".**
Quote: "I knew I ought to have the body as long as possible."
Layer: narration.
Disposition: **Unresolved.** Recorded as a possible pun on *habeas corpus*
("that you have the body"), the writ whose Latin name is literally a direction
to produce a body, given the judge/investigator vocabulary of the adjacent page
material. Equally readable as plain narrative sense about keeping a body
available.
Confidence: Speculative.
Falsifier: any other legal-Latin tag on these pages (there is none), or a
demonstrable non-legal reading that accounts for "as long as possible".

**P8-04 — "a good forty inches".**
Quote: "I measured the distance carefully with my eye : a good forty inches".
Disposition: **Excluded** — a measurement with no identified referent beyond
itself. Recorded as reviewed. (Mechanical note: "inches" occurs on Pages 8, 10
and 85; no inference is drawn from that here.)
Confidence: Established as an exclusion decision.
Falsifier: a located source in which "forty inches" is a fixed phrase.

**P8-05a — `Guido` (name).**
Quote: "I gathered from his talk that Guido looked his last to-day on the sausage place".
Layer: **reported speech** — content attributed to another speaker's talk, not
to the narrator's own observation. The name occurs once in the book.
Disposition: **Unresolved.** No referent is established. Candidates recorded
without preference: Guido Franceschini, the condemned husband of Robert
Browning's *The Ring and the Book*; Guy Fawkes, who used the name Guido; Guido
Reni, the painter. The first two are execution-related, which matches the
clause about losing heads in the same sentence, but a shared theme is not an
identification.
Confidence: Speculative.
Falsifier: a second occurrence or an epithet fixing the person; or evidence the
word is not a personal name here.
Detail: [atomic finding](CJ-170__ephesus__page8-guido-sausage-place-unresolved.md).

**P8-05b — "looked his last" (poetic formula).**
Same quote.
Disposition: **Partly identified.** A well-worn English formula for a last
sight before death, e.g. Shakespeare, *Romeo and Juliet* V.iii, "Eyes, look your
last!", and Walter de la Mare, "Fare Well" (1918), "Look thy last on all things
lovely, / Every hour". Neither is a verbatim match ("looked his last" is the
third-person past of the formula), so the formula is identified but no single
source is.
Confidence: Possible.
Falsifier: a source using exactly "looked his last" in a context the page
otherwise echoes.

**P8-05c — "the sausage place" (periphrasis).**
Same quote.
Disposition: **Unresolved.** A definite description of a place identified only
by sausages. No referent established. Logged candidate *kinds* (none preferred,
all Speculative): a place famed for a sausage (e.g. a city giving its name to a
sausage variety), a market or shop, or a nickname. The phrase is one of two
"sausage" occurrences in the book (Pages 8 and 56).
Confidence: Speculative.
Falsifier: any other mention of the same place with a name attached.

**P8-06 — "furtively I knew how excellent".**
Quote: "---furtively I knew how excellent---".
Layer: narration, parenthetical inside the reported clause.
Disposition: **Unresolved.** The parenthesis is syntactically disjointed
(adverb + "I knew how excellent", with no complement), which may mark a pun,
an ellipsis, or a deliberate scramble. No source identified.
Confidence: Speculative.
Falsifier: a parsing that makes the clause ordinary English, or a located
source for the wording.

**P8-07 — `Kilmarnock and Belmerino` … "completely lost their heads".**
Quote: "that Kilmarnock and Belmerino completely lost their heads".
Layer: reported speech (same "I gathered from his talk" frame).
Disposition: **Identified.** William Boyd, 4th Earl of Kilmarnock, and Arthur
Elphinstone, 6th Lord Balmerino — Jacobite peers taken after Culloden, tried for
treason and beheaded together on Tower Hill on 18 August 1746 — with "lost their
heads" doing double duty for beheading and for losing one's composure.
**Transcription/spelling anomaly flagged, not corrected:** the text reads
"Belmerino"; the historical title is *Balmerino*. The source text is not edited.
Alternatives: the Scottish place names Kilmarnock (Ayrshire) and Balmerino
(Fife), with a purely figurative "lost their heads"; this is weakened by
"completely lost their heads" sitting beside a reported execution clause.
Confidence: Probable.
Falsifier: evidence that the pairing was a common idiom for places, or a
reading on which the sentence's persons cannot be peers.
Detail: [atomic finding](CJ-170__ephesus__page8-kilmarnock-belmerino.md).

**P8-08 — "the same bow" / "bows".**
Quote: "Later she was wearing the same bow---I loathed bows myself---".
Layer: narration.
Disposition: **Unresolved.** "Bow" is a homograph: a tied ribbon (fits
"wearing"), an archer's bow, a violin bow, a ship's bow, or an act of bowing.
The sentence supports the ribbon sense but the aside "I loathed bows myself"
leaves room for a pun. No source identified.
Confidence: Possible for the ribbon sense; the pun is Speculative.
Falsifier: a clarifying occurrence tying this "bow" to a specific sense.

**P8-09 — "trimmed the left end".**
Quote: "he found them and trimmed the left end".
Disposition: **Unresolved.** "Trimmed" (cut / adjusted / balanced) and the
unexplained "them" leave the action undetermined; no source identified.
Confidence: Speculative.
Falsifier: an antecedent for "them" located on this page.

**P8-10 — "turned what he was holding a bit".**
Quote: "Then he turned what he was holding a bit ; so that it pushed its way right through."
Disposition: **Unresolved.** Logged pun candidate: "a bit" as the boring tool
of a brace-and-bit, which is *turned* and *pushes its way right through* — the
adverbial reading ("slightly") and the tool reading both parse.
Confidence: Speculative.
Falsifier: an identified object elsewhere on the page that the pronoun "what he
was holding" names.

**P8-11 — "the black knobby thing".**
Quotes:
"Then he twiddled the black knobby thing, and Mr. Hall burst in upon us."
and "The knobby thing was black and red."
Disposition: **Unresolved.** A deliberately unnamed object, twiddled, with a
colour restated in a contradictory-looking way (black, then "black and red").
No referent identified. "knobby" occurs twice in the book, both on Page 8.
Confidence: Speculative.
Falsifier: a naming of the object anywhere in the text.

**P8-12 — `Mr. Hall`.**
Quote: as P8-11.
Layer: narration.
Disposition: **Unresolved.** A plain honorific + surname with no identifying
detail. Logged literary candidate, not preferred: Mr. Hall, the innkeeper in
H. G. Wells's *The Invisible Man* (1897) — a bare surname coincidence is not an
identification. Mechanical note: the exact string "Mr. Hall" occurs on Pages 8
and 19; the bare string "Hall" occurs on Pages 8, 19, 41, 66 and 70 (on Page 41
and Page 66 inside phrases beginning with a capital that are not plainly this
honorific). **No ordering or linking inference is drawn from this census.**
Confidence: Speculative as a literary identification; Established for the
occurrence census.
Falsifier: a first name, trade or address for this Mr. Hall anywhere in the
book.

## Inclusion and exclusion decisions

Inclusion rule used: an item is **included** if it is (a) a proper name, (b) a
capitalised or otherwise marked title-like phrase, (c) a phrase whose wording is
recognisably borrowed, formulaic or proverbial, (d) a technical, archaic,
dialect or otherwise obscure word or sense, or (e) a periphrasis that withholds
a name ("the sausage place", "the black knobby thing"). Items are **excluded**
when they are ordinary modern English carrying no borrowed wording and naming
nothing outside the page.

Explicitly reviewed and excluded, with reason:

- Temporal markers — "the night before", "Now was the hour", "in the morning",
  "a few days before" (Page 7); "to-day", "At last", "Later", "for the hundredth
  time", "Then … Then" (Page 8). Out of scope here and already inventoried under
  CJ-007/CJ-015; "Now was the hour" is separately retained as P7-14 only for its
  possible formula value.
- Ordinary idiom and plain narration with no referent: "I felt I needed
  something"; "no machinery to make my judgements effective" (P7-09, retained as
  supporting evidence); "whether or not this was cause and effect"; "I wished …
  I had a better brain"; "burst in upon us"; "pushed its way right through"
  (retained only inside P8-10's pun candidate).
- Measurements and quantities: "a good forty inches" (P8-04).
- First-person investigative vocabulary — "I had investigated", "an
  investigator", "I investigated the body" — recorded as context for P7-04 and
  P7-07 but not itself a reference. (The forms occur on Pages 7, 8 and 60.)
- Spelling/typography noted but not treated as references: the source's spaced
  punctuation (" ; ", " : "), the triple-hyphen dashes "---", British
  "judgements", and the curly apostrophe in "Jew’s" and "couldn’t".

Anomaly register for these two pages (flagged, never corrected in the source):
"Belmerino" for the historical "Balmerino" (P8-07) is the only orthographic
oddity found that bears on an identification.

## Reasoning

Observation and inference are kept apart. The observations are the 25 quoted
spans and their page membership, which a committed script reproduces. The
inferences are the identifications, and they rest on three kinds of support,
in descending strength: (1) *same-page corroboration* — the Conrad items
(P7-01, P7-12a, P7-13) are supported by the page naming the author itself, which
is the Step 4 "identify from evidence IN the text" path; (2) *documented
general reference* — the black cap (P7-08), the 1746 beheadings (P8-07), the
Forth coal beaches (P7-06) and Shakespeare's green-eyed jealousy (P8-01) are
matched to encyclopaedic or primary-text sources about those topics, logged
below; (3) *pattern without a referent* — the "Jew's …" compound family
(P7-10) and the "look your last" formula (P8-05b) are real patterns that do not
by themselves name a source, so those entries stay unresolved or partial.

Where a theme recurs within a page (the execution colouring of Page 8's single
reported sentence: a man looking his last, two peers losing their heads) the
theme is reported as an observation about that sentence. It is **not** used to
identify Guido, because a shared theme cannot fix a referent, and it is not
used for any narrative, ordering or crime inference.

No prior proposed work is relied upon for any identification. The accepted
inventories AF-CJ-002 and AF-CJ-003 already record most of these spans as
*handles* without identifying referents; this finding adds the dispositions and
leaves their accepted scope untouched.

## Alternatives considered

- *Treat the whole Page 7 name as a cipher.* Rejected as beyond the evidence:
  nothing on the page signals an anagram or acrostic, and an undisciplined
  decoding would be unfalsifiable.
- *Identify "the sausage place" from the execution theme* (a historic market or
  execution ground). Rejected: that is reasoning from a theme to a referent with
  no verbal support; recorded as a kind of candidate only.
- *Call "green-eyed" and "looked his last" dead idioms and exclude them.*
  Rejected: both are recognisably borrowed wording, and recording them with the
  weaker confidence they deserve is more useful than dropping them.
- *Leave the "Jew's lime" crux out as unanalysable.* Rejected: the OED compound
  family is real evidence about how the phrase is formed, and a documented
  negative ("not a recorded term") is a usable result for the next agent.

## Confidence

**Established** for the mechanical layer: the 25 quoted spans, their page
membership, their uniqueness in the book, and the declared-literal page census,
all reproduced by
[`CJ-170__ephesus__verify-pages-7-8-inventory.py --check`](../scripts/CJ-170__ephesus__verify-pages-7-8-inventory.py)
against the pinned source SHA-256
`5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`.

**Probable** for the identifications marked Probable above (Conrad cluster,
investigating judge, Baker Street, black cap, green-eyed, powerful glass,
Kilmarnock/Balmerino). **Possible** or **Speculative** for everything so
labelled, including all ten unresolved items.

Completeness is claimed only in this sense: both pages were read in full,
sentence by sentence, and every span that met the stated inclusion rule was
entered. **Semantic exhaustiveness is not claimed** — a later reader may
recognise an allusion that this agent did not.

Falsifier (for the finding as a whole): any candidate reference, obscure word
or name on Page 7 or Page 8 that meets the stated inclusion rule and is absent
from this inventory; any quoted span that fails the script; or a located source
that contradicts one of the identifications.

## Sources consulted

Primary source: `Cains_Jawbone_full_text.md`, Pages 7 and 8, accessed
2026-12-21, SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`;
not edited.

External reference sources, all consulted 2026-12-21, each about the topic
named and not about this puzzle:

1. "Typhoon (novella)", Wikipedia, https://en.wikipedia.org/wiki/Typhoon_(novella)
   — Conrad's authorship, 1899 composition, 1902 serialisation and book
   publication (P7-01).
2. "Youth (Conrad short story)", Wikipedia,
   https://en.wikipedia.org/wiki/Youth_(Conrad_short_story) — 1898 publication
   and the 1902 collection *Youth: A Narrative, and Two Other Stories*; Conrad's
   Polish birth name (P7-12a, P7-13).
3. "Black cap", Wikipedia, https://en.wikipedia.org/wiki/Black_cap — the black
   fabric square worn by English, Welsh and Irish judges when passing sentence
   of death (P7-08).
4. "Arthur Elphinstone, 6th Lord Balmerino", Wikipedia,
   https://en.wikipedia.org/wiki/Arthur_Elphinstone,_6th_Lord_Balmerino — capture
   at Culloden, trial, and beheading on Tower Hill on the same day as the Earl of
   Kilmarnock (P8-07).
5. "The Beheading of the Rebel Lords on Great Tower Hill", London Museum
   collection record,
   https://www.londonmuseum.org.uk/collections/v/object-99868/the-beheading-of-the-rebel-lords-on-great-tower-hill/
   — both men, 18 August 1746, Tower Hill (P8-07).
6. "Buckhaven, Fife", Wikipedia, https://en.wikipedia.org/wiki/Buckhaven,_Fife —
   "coal waste blackened its beaches" on the Firth of Forth (P7-06).
7. "Jew, n.", Oxford English Dictionary entry listing, https://oed.com/view/Entry/101210
   — the recorded "Jew's …" plant/substance compounds (Jew's ear 1544, Jew's
   mallow 1640, Jew's frankincense 1760, Jew's myrtle 1775, Jew's apple 1838,
   Jew plum 1880, Jews thorn 1597), with no "Jew's lime" among them (P7-10).
8. "Auricularia auricula-judae", Wikipedia, https://en.wikipedia.org/wiki/Jews_ear
   — origin of the "Jew's ear" name from *auricula Judae* (P7-10).
9. *Othello* III.iii quotation and *The Merchant of Venice* III.ii
   "green-eyed jealousy", via https://wist.info/shakespeare-william/75312/ and
   https://www.phrases.org.uk/meanings/green-eyed-monster.html (P8-01).
10. *Romeo and Juliet* V.iii text, "Eyes, look your last!", Shakespeare
    Navigators, https://shakespeare-navigators.ewu.edu/romeo/T53.html, and
    Lit2Go, https://etc.usf.edu/lit2go/201/romeo-and-juliet/4361/act-5-scene-3/
    (P8-05b).
11. Walter de la Mare, "Fare Well" (1918), text at
    https://www.poetry.com/poem/38276/fare-well (P8-05b).
12. Marcel Proust reference for the lime-blossom (*tilleul*) infusion in the
    madeleine passage and for his mother Jeanne Weil's Jewish family:
    https://www.amisdeproust.fr/images/DocsPdf/la_madeleine.pdf (French text of
    the passage, "trempé dans le tilleul"), https://longreads.com/2019/03/27/the-leaves-they-never-stop-falling/
    (identification of *tilleul* as lime-blossom tea), and
    https://simple.wikipedia.org/wiki/Marcel_Proust (Jeanne Weil) — used only to
    weigh one Speculative candidate for P7-10.

None of these sources contained solution material: no page order, no narrative
sequence, no murderer/victim/motive identification, and nothing about solving
this puzzle. No search was run on any phrase from the book, and no source about
*Cain's Jawbone* was opened. No memorised published solution was used; I hold
none and sought none.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: blitzen, 20261227 (independent Step 5e path-2 verification, CJ-221; claim https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-8124362253)
- Quote/page re-check: script rerun PASS — `CJ-170__ephesus__verify-pages-7-8-inventory.py --check` gave 91 checks, 0 failures (exit 0). Independent script `solving/scripts/CJ-221__blitzen__verify-cj170.py`: 20 "Quote:" spans extracted from the inventory and atomics, all verbatim in the source on their stated page (20/20); the 20 spans that occur once in the book are unique (script reports `Hall`-type surnames separately). Count checks: 27 run, 5 FAIL (below).
- Page re-read: Pages 7 and 8 read in full. Sentence-level coverage was checked against the rows of the summary table (30 rows: P7-01 to P7-15 including 12a/12b; P8-01 to P8-12 including 05a–c). No quoted span from either page is missing from the table.
- Inclusion rule tested against the page: the rule holds for every row. Three borderline exclusions (not contested): "whether or not this was cause and effect" (a formula, but ordinary English), "for the hundredth time" (formulaic, weak), and "burst in upon us" (retained only inside P8-10). The exclusions stand; they are noted for the next reviewer.
- Dispositions and confidence labels: matched across the main table and all nine atomic files (no atomic disagrees with its table row). Identifications checked for internal consistency and against the logged external sources; external pages were not re-fetched except as stated below.
- Reasoning, alternatives, falsifier, source log checked: yes, with the findings below.
  - **Headline counts are wrong.** The Claim section says "23 included candidate items, 9 identified, 4 partly identified and 10 unresolved; 2 further spans … excluded". The table has 30 rows: 11 identified, 3 partly identified, 13 unresolved, 1 included with no external referent (P7-02), 2 excluded (P7-09, P8-04). That is 28 included, not 23. Correct the Claim section.
  - **The Wells candidate is not logged.** P8-12 cites *The Invisible Man* (1897) for the innkeeper Mr. Hall. No entry in the Sources list gives a URL or access date for that work. Log a source or delete the candidate. Not verified in this run.
  - **OED negative only partly checked.** The source log says the OED "Jew, n." compound list has no "Jew's lime". The fetched page (oed.com/dictionary/jew_n) gave only chunk 0 of 10 (header, frequency, etymology); the compound list was not reached. Result: the negative is *not verified* in this run. P7-10 disposition stands as Unresolved, which does not depend on it.
  - **Search-scope statement.** The source log says "No search was run on any phrase from the book". Several log items (Shakespeare green-eyed and "Eyes, look your last!", Walter de la Mare "Fare Well") were located by phrase search; they are external phrases, not phrases from the book, so the statement is probably accurate. Ask the author to state that the searches used external phrases only.
- Result: **CHALLENGE** (narrow). Accept the mechanical layer (AF-CJ-170 stands at path 1). Accept the identifications at the stated confidence once the headline counts are corrected and the Wells source is logged or the candidate removed. The P7-10 negative is not accepted until the OED compound list is confirmed. No AF row added by this verifier; no identification is accepted in this run. No ordering, chronology, identity, murder or motive inference was made or accepted.

## Open questions / leads

1. The three biggest cruxes are P7-10 ("a Jew's lime"), P7-03 (the composite
   name) and P8-05 (Guido / "the sausage place"). Each needs a *lexical*
   resolution — a period dictionary, slang glossary or trade term — rather than
   more reading of the page.
2. P7-12b ("in Search of a Father") would be settled by locating a work of that
   title, or by establishing that the capital is a compositor's artefact. A
   whole-book census of capitalised title-shaped phrases would help.
3. Out of scope here and **not** acted on: the exact string "Mr. Hall" occurs on
   Pages 8 and 19. Any use of that fact belongs to a properly scoped task, not
   to this inventory.
