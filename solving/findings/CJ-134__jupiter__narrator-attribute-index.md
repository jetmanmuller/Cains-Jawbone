# Finding — Narrator self-attribute index, printed Pages 1–100 (evidence-only)

- Task: CJ-134
- Agent ID: jupiter · Branch: `arena/1943014b-cains-jawbone` · Date: 20261219
- Status: Proposed (acceptance per AGENT_PROMPT Step 5e, path 2: independent
  verification by a different agent under CJ-136 — see "Verification" below;
  path 1 is deliberately NOT claimed, because the strength labels and
  discourse-layer tags are judgement calls and only the quoted spans and
  censuses are mechanically checkable)
- Related: AF-CJ-001 (page index), AF-CJ-002 (name index), AF-CJ-003/004/005/006
  (page inventories, whose per-page "Voice" handles this index extends to a
  clause-level register), AF-CJ-010 (continuity rubric: "Voice alone is
  grouping evidence"); companion data file
  `solving/findings/CJ-134__jupiter__narrator-index-data.json`; checker/renderer
  `solving/scripts/CJ-134__jupiter__narrator-index.py`.

## Claim

For each of the 100 printed pages of `Cains_Jawbone_full_text.md` this index
records, with an exact quoted span and a discourse-layer tag, every clause in
which the first-person speaker is characterised: narrating frame and tense,
gender markers, self-naming or forms of address, occupation or role, kinship
and companion relations, bodily state, distinctive habits and possessions,
self-characterisation, clauses bearing on whether the speaker is human, and
first-person wording that belongs to an embedded quotation or another speaker
rather than to the narrator. The index contains **516 entries over 100
pages** (3–8 per page); every quoted span occurs literally on its stated page
(script `--check`: 2557 assertions, 0 failures, source SHA-256
`5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`). The index asserts
nothing about page order, shared narrators, identity, murder or motive.

## Method

1. Close reading of all 100 pages in printed order, one page at a time, with
   no reference to any ordering ledger beyond noting (and not using) the
   adjacency rows already in the repository.
2. For each page: a page-level **tense** tag (`present` = the narrating act is
   contemporaneous with the scene; `past` = retrospective), a one-line page
   note, and 3–8 **entries**. Each entry has a category, a discourse layer,
   the exact quote and an observation. GENDER, SPECIES and QUOTE-I entries
   carry a **strength** label (strong / moderate / weak, defined in the data
   file's `strength_scale`); a few ROLE entries that state a killing, a
   medical act or an occupation outright are also labelled `strong`.
3. The observation column separates what the clause *says* from the readings
   it *permits*; where two readings exist (e.g. a dog or a man, a pen or a
   person), both are written down and neither is chosen.
4. Mechanical layer (script): per-page census of the surface forms
   I / me / my / mine / myself and of two fixed families of first-person verb
   forms (`PRESENT_FORMS`, `PAST_FORMS` in the script). These counts are lexical
   only — they include pronouns inside quoted speech and embedded verse — and
   are frozen in the data file so a verifier can detect any change in the
   source or the script.
5. Literary identifications used in observations (the 1895 comedy, the
   American free-verse poet, the Great Lexicographer, the painter of "The
   Mumpers", Kipling's school story, Newbolt's admiral, Whistler's jibe, Swan
   pens, Bob Martin's powders, St Wigbert's day, Jifjaffa) were made from
   general knowledge only, are flagged "unverified against a primary text in
   this run" where they matter, and are not needed for the span evidence.

### Category and layer vocabulary (from the data file)

| Category | Definition | Entries |
|---|---|---|
| FRAME | narrating act, tense, addressee or present situation of the telling | 60 |
| GENDER | gender marker applied to the speaker (strength noted per entry) | 39 |
| NAME | the speaker's own name, nickname, initials, namesake or form of address | 16 |
| ROLE | occupation, profession, employment or social role of the speaker | 74 |
| KIN | kinship, household, pet, servant, friend or companion relationship stated as the speaker's own | 90 |
| BODY | age, health, physical feature or bodily state of the speaker | 29 |
| HABIT | distinctive possession, consumption, taste or routine of the speaker | 61 |
| SELF | self-characterisation of temperament, competence, origin or class | 99 |
| SPECIES | clause bearing on whether the speaker is human (recorded as a reading, not a conclusion) | 23 |
| QUOTE-I | first-person wording that belongs to an embedded quotation or another speaker, not to the narrator | 25 |

| Layer | Definition | Entries |
|---|---|---|
| scene | current narrative action or situation of the telling | 286 |
| memory | recalled past, explicitly or implicitly earlier than the page's present | 72 |
| speech | direct speech or reported words of a character | 3 |
| quotation | embedded literary quotation (marked or unmarked) | 26 |
| reflection | general commentary, opinion or habit statement by the narrator | 128 |
| hypothetical | wish, plan, conditional or imagined action | 1 |

Strength labels: strong 44, moderate 39, weak 32, unlabelled 401
(unlabelled = categories where strength is not required).

## Cross-page summary (evidence lists — not groupings)

Co-listing pages in one table below means only that the same *kind* of cue
occurs on each; it does not assert that those pages share a speaker. Grouping
pages by voice is downstream work under AF-CJ-010 and is out of scope here.

### Narrating frame and tense

- Every page has first-person narration (minimum pronoun-form total 4 on
  Page 58; 1215 first-person forms across the book; highest counts on
  Pages 69, 51, 67, 8, 28).
- **Present-tense pages (narrating act contemporaneous with the scene), by
  reading: 1, 4, 17, 23, 30, 43, 47, 63, 84, 87, 96, 100** (12 pages). All other 88 pages are
  retrospective (`past`); no page was tagged `mixed`.
- Mechanical cross-check: the fixed verb-form census shows more present than
  past first-person forms on Pages 1, 17, 18, 23, 30, 63, 80, 84, 87, 96, 100
  and ties on Pages 4, 43, 47, 53, 58, 83, 94. The two signals agree on
  9 of the 12 reading-tagged present pages; the disagreements are
  explained in the page notes (Page 4, 43 and 47 are short present scenes
  whose few verbs fall outside the fixed families; Page 18's and Page 80's
  present forms come from quoted speech or maxims inside past narration).
- Pages that open or close inside an embedded verse quotation (first-person
  wording there is the poem's): 13, 41, 42, 49, 50, 86, 87, 92, 93 — listed
  individually; no adjacency is asserted (see QUOTE-I).
- Explicit addressee cues ("you", "all whom it may concern", "believe me") are
  tagged FRAME on their pages (e.g. 1, 7, 34, 42, 50, 67, 68, 69, 75, 94, 100).

### NAME cues (all 16 entries)

| Page | Strength | Layer | Quote (exact) | Observation |
|---|---|---|---|---|
| 6 | — | reflection | “she would not have to change the initials on her parti-panties” | The girl's initials would be unchanged by marriage to the speaker: the speaker's initial(s) equal hers. |
| 15 | — | memory | “And my namesake wrote a letter, in which he said that Sarah’s left eye was injured, and there appeared a black spot on her breast.” | The speaker shares a name with the writer of a letter describing the deaths of John Hewit and Sarah Drew (lightning, barley field). The writer is male (“he”). Identification of the letter-writer is left to allusion work; the page itself distinguishes him from “Alexander, the only noteworthy Pope”. |
| 18 | — | reflection | “He would be, even to start with, for a course of soup, and then another of dishes, as my namesake said, and another of birds.” | The speaker's namesake is quoted on dinner courses (identity left to allusion work). |
| 24 | strong | reflection | “I had always thought that to carry the name of fourteen popes and two anti-popes meant nothing to me either way. To share it with Giulio de Medici might sound more sinister to the uninstructed.” | The speaker bears a papal name shared with Giulio de' Medici; by general historical knowledge the papal name borne by fourteen popes and by Giulio de' Medici (Clement VII) is Clement. This is the strongest self-naming cue in the text. |
| 31 | — | reflection | “This nomenclature business had often bothered me. Sometimes I felt sudden enough, as if my head would burst  sometimes but triturative. Was I a bomb, or only slow and godly and exceeding small?” | The speaker's own name (“nomenclature business”) can be read as sudden/bursting (bomb) or slow-grinding (mill); no name is given. Double space after “burst” is in the source. |
| 46 | strong | memory | “I could have told---it was bad that day---how I detested being called Hal. It was she that did it.” | The speaker is called “Hal” by “she” and detests it. |
| 56 | — | memory | “In fact Mrs. Larkin might have called me Clare, so both voyant and audient was I.” | Hypothetical nickname “Clare” (pun on clairvoyant/clairaudient); not a given name. |
| 58 | strong | scene | “Considering it was my name month, I wasn’t having too much luck.” | The speaker's name is the name of a month; the page's “Nuts in May” and “Be not a Freud” leave the month unstated. |
| 61 | strong | reflection | “I had always been proud of my namesake, the Great Lexicographer, as we, not unnaturally, called him in the family.” | The speaker shares a name with “the Great Lexicographer”, and the family phrase “not unnaturally” implies the shared name is the family's own (a surname reading); by general knowledge the Great Lexicographer is Dr Samuel Johnson. |
| 64 | — | scene | “But until he told me about it to-day, I never knew that the Great Lexicographer had tasted Lotus with him.” | “Great Lexicographer” recurs (cf. Page 61 namesake, echo only); here no namesake claim, only that “he” told the speaker about him. |
| 73 | strong | reflection | “After all, my given name was world-famous as the inherited one of a bold, subtle and delightful painter. I was, perhaps, unreasonably proud of that ; took a sort of proprietary interest in “The Mumpers.”” | Given name = surname of the painter of “The Mumpers” (by general art knowledge, Augustus John); the page adds “Hamlet’s one” and “Runymede” as further hints toward the same name. |
| 85 | strong | memory | “Often as a schoolboy they had guyed my name to a whiskified objectionable one. Whiskified objectionable was Kipling. And I blubbed with my face in the mackintoshes. But I thanked heaven that their childish jibe was true. I was still going strong.” | Schoolboy nickname derived from the speaker's name; the page glosses the key phrase as Kipling's (by general knowledge the “whiskified objectionable” figure in a Kipling school story is a drunken-sounding name); the name is not stated. |
| 88 | — | memory | “It was St. Wigbert’s day, I was told, and Augustus, I remembered, was a chubby lad. I was getting quite clever in that way.” | Day-date cue (St. Wigbert's day, 13 August by general calendar knowledge) and a chubby lad “Augustus” recalled; no self-naming. |
| 90 | strong | reflection | “You will, Oscar, you will. Whistler’s jibe I had always taken personally.” | Takes Whistler's “You will, Oscar, you will” personally: either the speaker is an Oscar, or the speaker identifies with a wit who steals others' phrases; both readings kept. |
| 91 | strong | memory | “In my youth I had been worried that I bore the same name as Newbolt’s admiral and Shakespeare’s sergeant, and it had irked me when, in my student days, I had been known as the Smiler with the Knife. Afterwards I found it better in practice to capitalise my third letter.” | Name shared by Newbolt's admiral and Shakespeare's sergeant; third letter capitalised (a Mac/Mc-type surname by the clue's logic); student nickname “the Smiler with the Knife” (a Chaucer phrase). |
| 94 | strong | scene | “And I tell you I found it awe-inspiring enough to actually see my own name through the window, printed there in great letters for the gaze of all and sundry. With a blush I concentrated again on Henry” | The speaker's own name appears printed in great letters outside a window (a shop sign, poster or hoarding); the name is not given; the speaker blushes. |

### GENDER cues — strong and moderate only

| Page | Strength | Layer | Quote (exact) | Observation |
|---|---|---|---|---|
| 5 | moderate | scene | “I incontinently powdered my nose.” | Face-powdering, a conventionally feminine grooming act in the period register; not conclusive (could be ironic). |
| 6 | moderate | reflection | “If we did decide---and that weighed with a girl---she would not have to change the initials on her parti-panties.” | The speaker contemplates marrying “the dear girl”; in the 1934 register this reads as a male suitor. Also a NAME cue: the speaker's surname initial matches hers. |
| 16 | moderate | scene | “At last the two little horrors ceased in their shrill claim and counter-claim for sweaty quasi-transparencies of colour, and goggled at me while I put black to mine.” | The speaker applies black to his/her own eyebrows (“One’s eyebrows were one’s own”): a conventionally feminine make-up act in the period register. |
| 16 | moderate | memory | “Bill always called them two dark flapper moons.” | Bill's name for the speaker's eyebrows uses “flapper” (a young woman of the 1920s). |
| 30 | strong | scene | “Why should I care? I am a very sick fellow.” | “fellow” applied to self: male noun in ordinary usage. |
| 41 | strong | memory | “But it was not till my marriage with Henry that old Charles Goodfellow dared to hint that I was going gay.” | Married to Henry: in the 1934 register a wife; “going gay” = living fast. |
| 41 | strong | scene | “But it was still the first dog, I couldn’t help realising that, after my husband’s training.” | “my husband” — explicit: the speaker is a wife. |
| 51 | moderate | scene | “As I was not staying, but only passing through, I raised my hat to the eleven that played All England for a thousand guineas” | Raises a hat: male convention of the period. |
| 62 | strong | reflection | “Admittedly I was a warrior, but even I, surely, could be a warrior without being a bounder.” | Self-description as a warrior (soldier) and the male slang “bounder”. |
| 66 | moderate | memory | “Green and white and rose, grit, wisdom and reliability, the find old Head, as we called him, had quipped it.” | Schooled under a male “Head” (source spelling “find”): a boys'-school reading in the period register. |
| 67 | moderate | memory | “ringing with the gloat curses of the Head, as we called him, lubriciously gasping in the grip of ether” | Male Head of the speaker's school (boys'-school reading, moderate). |
| 74 | moderate | memory | “photographs of young and laughing athletes, lads who had profited and gone on, and ringing with those words of the Head, as we called him” | Boys'-school memory (lads, a male Head). |
| 75 | moderate | scene | “Thinking kindly of those two other flowers, which I felt almost certain now would win me the girl I felt I could love, I exulted.” | Plans to win “the girl” by means of two “flowers”: male-suitor reading in the period register. |
| 77 | moderate | scene | “Compact, they call it ; but when I used it, I was feeling anything but so.” | Uses a compact (powder compact in the ordinary 1930s sense): feminine-register object; alternative sense (a compact/agreement) is weaker in context. |
| 82 | moderate | scene | “Bartholomew pawed my ankles even, but I am not superstitious, to ladder danger” | A dog's paws risk laddering the speaker's stockings: a feminine-register reading in a 1934 setting (men's socks do not “ladder”); not conclusive. |
| 85 | strong | memory | “Often as a schoolboy they had guyed my name” | “as a schoolboy” — explicit: the speaker was a boy. |
| 89 | moderate | scene | “I also had flaunted the panache---it lay at that moment beneath my lips---to the public without ever having been satisfied with it.” | A “panache” (plume) beneath the lips = a moustache reading (male); a literal feather in a dish is the alternative. |
| 96 | moderate | memory | “the time we lay outside Jifjaffa, and the Padre said to me” | Encamped with a Padre on campaign: a soldier reading (male in a 1914–18 context); a nurse reading is possible but weaker. |

Weak GENDER cues (conventional attraction / grooming / idiom readings that
admit an ordinary alternative) are recorded on Pages 5, 13, 17, 31, 36, 38, 42, 47, 49, 54, 63, 69, 71, 72, 74, 84, 87, 99, 100.

Explicit strong markers therefore occur on only four pages: Page 30
("fellow"), Page 41 ("my marriage with Henry", "my husband"), Page 62
("warrior … bounder"), Page 85 ("as a schoolboy"); every other gender reading
in the book rests on convention (powdering, eyebrow-blacking, a compact,
stockings that ladder; hat-raising, a moustache-like "panache", a boys'
school, a campaign with a Padre).

### SPECIES cues — moderate only

| Page | Strength | Layer | Quote (exact) | Observation |
|---|---|---|---|---|
| 11 | moderate | memory | “which were my true friend Ravager, which were always good to me since we was almost pups, and never minded of my short legs” | Recalled wording (“it ran through my head”): the speaker and Ravager were “almost pups” together and the speaker has “short legs”. If the words are the speaker's own, this is a canine self-description; alternative: the speaker is recalling another's dialect speech or a text. |
| 22 | moderate | scene | “I lowered myself and made love to Flora.” | “lowered myself” + “made love to” (period sense: courted) Flora; later “I was banished and slept miserably with Flora” — a domestic animal or dependant is one reading, a human lover another. |
| 39 | moderate | reflection | “After all, in all my life with him, I had only had one coat, and that an inherited one. True, it was long and graceful, and fitted beautifully, which was more than could be said for some of hers.” | A single, inherited, long and graceful “coat” — natural reading: an animal's pelt (inherited = bred); alternative: a poor person's one overcoat. |
| 46 | moderate | reflection | “That scandalous rumour of a Maltese landing on our island and seducing an ancestress of mine---or was it an ancestor?---from the path of duty, I never had and never would believe.” | Island ancestry threatened by “a Maltese”: readable as a breed-purity joke (Maltese dog) or as a human Maltese sailor; the speaker is unsure of the ancestor's sex. |
| 46 | moderate | memory | “Some Tom, not the one I killed in the matter of Jasmine, had done that, I gathered.” | The speaker killed “Tom” in the matter of Jasmine (a cat on Page 22): a tom-cat killed by an animal is one reading; a man named Tom another. |
| 48 | moderate | reflection | “I had always thought that Tate essentially meant sugar. This I liked almost next to anything, though mostly not at once, but under the gas fire and pulled out when there was nobody else.” | Hides sugar under the gas fire and retrieves it when alone: a pet's or child's habit; alternative: eccentric adult. |
| 79 | moderate | scene | “next day he would be allowed to fetch back Lagopus Scoticus, whom I knew well, and he hadn’t been allowed to do that for such a long time” | Friend Sandy will be allowed to “fetch back” red grouse (Lagopus scoticus): a gun-dog reading; alternative: a sportsman's shooting season. |
| 79 | moderate | scene | “I made love to Flora again in the back parts ; the result was satisfactory enough.” | Repeats Page 22's Flora courtship “in the back parts” (of a house or garden). |
| 79 | moderate | scene | “I was feeling quite at my best, but I took Bob Martin in completely. After all he liked me to, and he was always right.” | Takes “Bob Martin” because “he” likes it: by general knowledge a proprietary dog-conditioning powder; alternative: deceives a man named Bob Martin. |
| 82 | moderate | scene | “Bartholomew pawed my ankles even, but I am not superstitious, to ladder danger, desiring sweet biscuits. They were so bad for him. He was the third dog I had had in London.” | Owner of a succession of London dogs; Bartholomew paws the speaker's ankles “to ladder danger” (stockings implied — see GENDER). |
| 88 | moderate | scene | “I did not entirely understand ; but I had a lot of good Tate.” | Consoled by sugar (“Tate”, cf. Page 48) when not understanding: pet/child reading; adult sweet-tooth alternative. |
| 99 | moderate | scene | “I had had a dry shampoo that morning, a thing I adored, especially on the old chest. Rather a waste of time, though, as it turned out.” | A dry shampoo “on the old chest” (chest fur of a dog is one reading; a human's chest hair or an idiom another). |
| 99 | moderate | scene | “Still I had three more left.” | After putting “my foot in it”, three feet remain: a four-footed animal reading; idiomatic alternative (three more attempts). |

Weak SPECIES cues are recorded on Pages 10, 19, 39, 48, 83, 88, 90, 92. No page carries a
strong (explicit) non-human self-description; every SPECIES entry is a
reading with a stated human alternative, and the index takes no position.

### QUOTE-I — first-person wording that is NOT the narrator's (25 entries)

| Page | Strength | Layer | Quote (exact) | Observation |
|---|---|---|---|---|
| 2 | strong | quotation | “yet I alive” | First person inside an embedded quotation; not the narrator's self-description. |
| 3 | moderate | quotation | “O my mother was loath to have her go away, all the week she thought of her” | Verse-like recalled lines (“And then there was a forgotten line”); the “my mother” belongs to the quoted text, not necessarily to the speaker. |
| 13 | strong | quotation | “Alas! my Rintrah, bring the lovely jealous” | “my” inside the opening verse quotation; not the narrator. |
| 18 | moderate | quotation | “I have never met any really wicked person before. I feel rather frightened. I am so afraid he will look just like every one else.” | Present-tense first person at the page end; from general literary knowledge these are a young woman's lines in a well-known 1895 comedy, so the “I” is Probable embedded quotation rather than the narrator's own voice (unverified against a primary text in this run). |
| 28 | moderate | quotation | “I have had very little experience of it myself up to the present. I have only been married once. That was in consequence of a misunderstanding between myself and a young person” | From general literary knowledge, a manservant's lines in a well-known 1895 comedy; the “I” is Probable embedded quotation (the speaker then comments on it as a “reason for marriage”). Unverified against a primary text in this run. |
| 28 | moderate | quotation | “No, Sir ; it is not a very interesting subject. I never think of it myself.” | Second block of the same comedy's manservant lines; the “Sir” is addressed within the quotation, not to the narrator. |
| 32 | moderate | quotation | “Henceforth I ask not good fortune, I myself am good fortune, I changed. Henceforth I whimper no more, postpone no more, need nothing, done with indoor complaints, libraries, querulous criticisms.” | First-person lines from a well-known American free-verse poem (general literary knowledge), with “I changed” interpolated; the speaker then says “it didn’t seem to fit”. Not the narrator's self-description. |
| 34 | moderate | quotation | “I hope you have not been leading a double life, pretending to be wicked and being really good all the time. That would be hypocrisy.” | From general literary knowledge, a young woman's lines in the same 1895 comedy quoted on Pages 18/28; Probable embedded quotation (unverified against a primary text in this run). |
| 36 | weak | quotation | “Your good uncle, whom you count the father of your fortune, longed for this alliance.” | Second-person wording that reads as an embedded quotation (unidentified); not addressed to the narrator with certainty. |
| 40 | moderate | quotation | “And some to Flecker turn to pray, and I toward thy bed.” | Adapted line of a Flecker poem; first person belongs to the poem. |
| 41 | strong | quotation | “Then I remembered Henry’s favourite quotation :” | Introduces a verse quotation (shipboard ballad); first-person wording in the verse belongs to the poem. |
| 42 | strong | quotation | “Then I,                 as was meet…” | Verse “I” at the page top belongs to the quoted poem, not to the narrator. |
| 43 | strong | speech | “Alexander’s my name. They ca’d me Ecky when I was a boy. Eh, Ecky! Ye’re a awfu’ old man. Emotional stuff.” | Scots-dialect words of/about Ecky (Alexander) passing to the Dawn; the self-naming is Ecky's, not the narrator's (the narrator comments “Emotional stuff”). |
| 49 | strong | quotation | “I echoed the words of the poet :” | Introduces verse; its wording is the poet's. |
| 50 | moderate | quotation | “To be born, or at any rate bred, in a handbag, whether it had handles or not, seems to me to display a contempt for the ordinary decencies of family life that reminds one of the worst excesses of the French Revolution.” | From general literary knowledge, a grande dame's speech in the 1895 comedy quoted on Pages 18/28/34; the “me” is Probable embedded quotation (unverified against a primary text in this run). |
| 51 | moderate | quotation | “I dance with the dancers and drink with the drinkers. The echoes ring with our indecent calls, I pick out some low person for my dearest friend.” | Closing first-person lines from the same poet; not the narrator's own statement. |
| 65 | moderate | quotation | “All women become like their mothers. That is their tragedy. No man does. That’s his.” | From general literary knowledge, lines in the 1895 comedy quoted elsewhere; the page then names “Jack’s question : is that clever?”, confirming a stage source. Not the speaker's self-statement. |
| 67 | moderate | quotation | “I too had been struck from the float for ever held in solution, I too had received identity by my body, that I knew was of my body, and what I should be I knew I should be of my body.” | Adapted first-person lines of the American free-verse poet (general literary knowledge); the speaker applies them to his/her own birth (“I too”), so the layer is quotation used self-referentially. |
| 73 | moderate | quotation | “O the orator’s joys! O trieste, trieste etait mon ame, to inflate the chest, to roll the thunder of the voice out from the ribs and throat a cause, a cause d’une femme.” | Borrowed exclamations (American poet; French verse); not a self-statement. |
| 78 | moderate | quotation | “If you would care to verify the incident, pray do so. I never travel without my diary. One should always have something sensational to read in the train.” | From general literary knowledge, a young woman's lines in the 1895 comedy quoted on other pages; Probable embedded quotation, not the speaker's habit. |
| 86 | strong | quotation | “I found myself thinking with a strange weakness of the poet’s lines :” | Introduces a verse quotation; the page ends inside the verse (the quotation is broken by the page end — no adjacency asserted here). |
| 87 | strong | quotation | “Of the old bold mate of Henry Morgan.” | Verse tail (the “Henry” here is Henry Morgan of the poem, not the speaker's Henry). |
| 92 | strong | quotation | “Yet now my heart leaps, O beloved!” | Verse “my” belongs to the quoted poem. |
| 93 | strong | quotation | “But M’Cullough he died in the sixties, and---well,                 I’m dying to-night. . . .” | Verse tail: “I’m dying” is the poem's speaker, not the narrator. |
| 97 | strong | quotation | “Oeuvre ton ame et ton oreille au son de ma mandoline : pour toi j’ai fait, pour toi, cette chanson cruelle et caline.” | French song lines: the “ma/j’ai” belong to the song. |

### ROLE cues labelled strong (explicit act or occupation)

| Page | Strength | Layer | Quote (exact) | Observation |
|---|---|---|---|---|
| 60 | strong | scene | “I climbed down from the short flight of folding steps upon which I had secured my inevitable heliographic record of success.” | Photographs (“heliographic record”) the scene of “success” from folding steps: a camera-user by habit (“inevitable”). |
| 77 | strong | scene | “Don’t think me squeamish ; it was my first.” | “my first” (killing, by the page's context); addresses the reader. |
| 77 | strong | scene | “For the other, my own, though it was understandable, there was perhaps no utter warrant.” | Owns a killing that day (“the other, my own”) alongside the public killing of Perceval. |
| 80 | strong | scene | “Determining first to exhibit aconitum, I asked him to take a preliminary glass of sherry. Fleming’s tincture might, and indeed has been, mistaken for this.” | “Exhibit” (medical usage) aconite; knows Fleming's tincture: medically literate poisoner. |
| 81 | strong | scene | “I pulled up his socks for him, and heaved outward with all my strength. The window was no more dark. The fool, with any luck, was dead.” | Commits a killing by defenestration (strength needed: “all my strength”). |
| 86 | strong | scene | “That should be, I thought, a consolation for my patient.” | Calls the guest “my patient”: medical self-positioning. |
| 89 | strong | speech | ““Have you a good memory?” I asked. “Intermittent but long,” he answered. That signed his death warrant. Well, signatures were his business.” | The speaker's own question seals a forger's death warrant: judge-and-executioner stance. |
| 91 | strong | scene | “The Blue Rocket was still going down next day ; in fact, I knew too much to let it go up. It even seemed to be succeeding.” | Administers “the Blue Rocket” (a folk name of aconite) with expert knowledge. |
| 95 | strong | scene | “Leda and Hebe, I gave my swan a drink, and then drew a sheet of notepaper towards me. I took up my pen, after having laid it down again and again, and, seeing that the ink was sufficient, plunged in.” | Fills a pen (a “swan” — Swan was a fountain-pen make, general knowledge) and writes a confession-letter; the writer-with-a-pen role (cf. Page 1 “Aquarius”, echo only). |
| 95 | strong | scene | “In clear terse phrase, utterly neglecting my contact with his infancy, I told him all, hour by hour, day by day, from the inception to the culmination of the horrid act.” | Confesses “the horrid act” in full to a man the speaker knew in his infancy (cf. Page 70 “babbled at me knee”, echo only). |
| 96 | strong | memory | “The whole business reminds me of the time we lay outside Jifjaffa, and the Padre said to me : “I would rather have written that poem than take castor oil in the morning.” I had been reading him my Ode on the Intimations of Immorality in Early Childhood.” | War service (“we lay outside Jifjaffa” — a Sinai place-name, general knowledge) with a Padre; writes verse (an Ode). |
| 97 | strong | scene | “That was the day when I was going to do a thing I had never done before. I looked at Henry, and felt a little sick. I took two pills.” | A first-ever deed planned for the day; nausea; self-medicates with two pills. |
| 99 | strong | scene | “I was old enough to remember her ; she wasn’t the one I’d killed.” | Admits a killing of a woman (“the one I’d killed”), distinguishing her from another woman remembered; “old enough to remember her” places the speaker's age relative to Jasmine. |

Other recurring role vocabularies (unlabelled ROLE entries; page lists are
evidence lists, not groupings): plant poisons and gardening (6, 21, 24, 29,
54, 59, 71, 75, 76, 80, 91); medical / toxicological register (21, 80, 86,
91, 98); writing, pens, forgery and documents (1, 28, 43, 50, 65, 72, 78, 95);
investigation and detection, affirmed or denied (7, 8, 30, 59, 81, 93, 98);
employment under an old man or under Henry's instruction (1, 9, 11, 32, 34,
36, 100); lecturing in mineralogy (9); military service (62, 96); farm labour
(94).

## Evidence — page sections (generated by `--render` from the data file)

Each section gives the page-level flags, the mechanical census, the page note
and the entry table. Quotes are exact; `---` and double spaces are the
source's own typography.

### Page 1
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 5/3/5/0/0 · fixed present/past first-person verb forms = 2/0
- Page note: Opening frame page: the speaker writes in the present, prospectively, by the sea.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I sit down alone at the appointed table and take up my pen to give all whom it may concern an exact account of what may happen.” | The speaker is writing; the account is prospective (“what may happen”); alone at “the appointed table”; addressee “all whom it may concern”. |
| SELF | reflection | “Call me nervous, call me fey, if you will” | Self-characterisation offered to a “you”; the wording echoes a famous novel opening but names no name. |
| HABIT | scene | “this little pen, this mottled black and silver Aquarius, with its nib specially tempered to my order in Amsterdam, is greedy” | Distinctive possession: a pen called Aquarius, nib made to order in Amsterdam. |
| ROLE | memory | “It has not had much work since it flew so nimbly for the dead old man.” | The pen previously did much work “for the dead old man”: the speaker wrote for/on behalf of a now-dead old man (secretary, amanuensis, or author — unresolved). |
| FRAME | scene | “As I watch the sea, Casy Ferris passes with down-dropped eyes.” | Present-tense vantage overlooking the sea; a passer-by (Casy Ferris) and her father are visible. |
| SELF | reflection | “I think she is rash ; but it is none of my business.” | Stance of detached onlooker toward Casy Ferris's marriage day (“to-day is the day”; “St. Lazarus-in-the-Chine is full”). |

### Page 2
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/3/1/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense narration; London setting named; companion Henry present.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “London is like that ; it accepts the wanderer home with a sort of warm indifference.” | The speaker counts as a returning “wanderer” to London (reading of the generalisation as self-referential: Possible). |
| HABIT | scene | “I plunged for the last time. The few remaining figures and letters swam as they came up to me. Then I took them in.” | The speaker is reading/absorbing “figures and letters” that “came up” — an act of plunging and taking in (object unresolved: a document, a bath, a drink). |
| SELF | scene | “I felt I was getting my money’s worth.” | The speaker has paid for the present experience. |
| HABIT | quotation | “I recalled the stark phrases : Which swept an hundred thousand souls away ; yet I alive.” | The speaker recalls a plague-narrative quotation (the “I alive” belongs to the quoted writer, who “had strangely died to-day” per the next sentence) — a reading habit, not the speaker's own state. |
| QUOTE-I (strong) | quotation | “yet I alive” | First person inside an embedded quotation; not the narrator's self-description. |
| KIN | scene | “Where was Henry? Ah, he was standing by her” | Henry is the speaker's companion/associate, looked for in the room. |

### Page 3
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/1/5/1/0 · fixed present/past first-person verb forms = 1/5
- Page note: Past-tense; the speaker is under instructions from Clement and taking pills.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | memory | “At my meeting with Clement yesterday, he had been quite specific” | Associate named Clement gives the speaker specific instructions (walking average, “full ration of the assassin’s wonderful substance”). |
| HABIT | scene | “I felt excellent as I took my second pill.” | Pill-taking routine (second pill of the day). |
| HABIT | memory | “full ration of the assassin’s wonderful substance, a little act of justice at the end of less than a week, and then the glorious stuff galore for ever” | The pills are a ration of “the assassin’s wonderful substance”, promised in unlimited supply after “a little act of justice” (Clement's words as recalled). |
| HABIT | reflection | “they had always been very good to me, what with Austin Freeman, Oppenheim and Mary Roberts Rinehart” | Reader of detective/thriller fiction published by “the major half of a publishing firm”; “Hodder … what a sweet name for a village!”. |
| HABIT | scene | “My signs are a rain-proof coat, good shoes.” | Walking kit as the speaker's identifying “signs”. |
| SELF | reflection | “No friend of mine takes his ease in my chair. I have no chair.” | Self-description as chairless/solitary; present tense. |
| QUOTE-I (moderate) | quotation | “O my mother was loath to have her go away, all the week she thought of her” | Verse-like recalled lines (“And then there was a forgotten line”); the “my mother” belongs to the quoted text, not necessarily to the speaker. |

### Page 4
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 5/4/1/0/0 · fixed present/past first-person verb forms = 0/0
- Page note: Present-tense scene at a table with a dish (“this piled abomination”) and a woman (“she”) opposite; one explicit memory of Henry on stage.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “now that this piled abomination is actually before me” | A disliked dish is before the speaker; a woman tells the speaker “to mash all with a spoon” — the speaker is being served/instructed at table. |
| SELF | scene | “I remember clearly, perhaps because I ought to have my wits about me for another purpose” | The speaker has an undisclosed “other purpose” requiring alertness. |
| HABIT | reflection | “She tells me to mash all with a spoon. If she had said a mashie.” | Pun on the golf club “mashie”: a golfing register (weak habit cue). |
| SELF | scene | “But she is so beautiful. Can I suspect her?” | The speaker is attracted to and suspicious of the woman (“she”) opposite. |
| KIN | memory | “Sir Weedon, once saw Henry taking the part of Lesurques” | Henry, known to the speaker, once acted the stage part of Lesurques. |

### Page 5
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/3/3/0/1 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; the speaker is irritated by a talker while Henry is busy at the ruined lighthouse.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | scene | “I incontinently powdered my nose.” | Face-powdering, a conventionally feminine grooming act in the period register; not conclusive (could be ironic). |
| GENDER (weak) | scene | “I hated my eye for being caught by what didn’t concern me : the powerful grip of the new young man.” | The speaker's eye is caught by a young man's grip; reading as attraction is Speculative. |
| KIN | memory | “my doctor uncle in the war had been just the reverse” | Kin: an uncle who was a doctor, in the war. |
| HABIT | reflection | “I always used Bisto myself” | Domestic cooking habit (gravy powder), said in reply to talk of Cerebos (salt). |
| KIN | scene | “Henry, the angel, was plying his intended fifth with Emperor’s Peg” | Affectionate epithet for Henry (“the angel”); the speaker wants to “attend to poor Henry”. |
| SELF | scene | “It was really the way he took it for granted that I would rather hear him talking about Cerebos and Cerebos and Cerebos or something than attend to poor Henry that irritated me beyond endurance.” | Temperament: irritated by a bore; loyalty to Henry. |

### Page 6
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/1/5/0/0 · fixed present/past first-person verb forms = 0/7
- Page note: Past-tense; smoking, drug failure, gardening with foxgloves, courtship of “the dear girl”, childhood illness in “this very house”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | scene | “I set fire to one end of him, gloatingly, and my nerves benefited.” | Smokes (the lit object is personified: “that venerable”). |
| HABIT | reflection | “Electric Febrifuge may be ; but bad for life’s fitful fever. Its active ingredient had finally let me down.” | A drug/remedy the speaker relies on (“Electric Febrifuge”) has failed. |
| SELF | reflection | “I was nothing if not generous.” | Self-characterisation (ironic context: “I started my fellow garden enthusiast on the foxgloves”). |
| ROLE | scene | “I started my fellow garden enthusiast on the foxgloves.” | Gardener: has a “fellow garden enthusiast”; foxglove (digitalis) is the plant offered. |
| GENDER (moderate) | reflection | “If we did decide---and that weighed with a girl---she would not have to change the initials on her parti-panties.” | The speaker contemplates marrying “the dear girl”; in the 1934 register this reads as a male suitor. Also a NAME cue: the speaker's surname initial matches hers. |
| NAME | reflection | “she would not have to change the initials on her parti-panties” | The girl's initials would be unchanged by marriage to the speaker: the speaker's initial(s) equal hers. |
| KIN | memory | “I thought of the old spare-room in this very house, where Mrs. Gay used to lie upon her visits. When I was ill, I was put there” | The speaker is in a house known since childhood (“this very house”); Mrs. Gay was a visitor; childhood illness there. |
| BODY | memory | “I used of course to have nightmares of the Speckled Band, and awfully scream down the house.” | Childhood nightmares (Speckled Band) in the spare-room with the bell-wire. |

### Page 7
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/2/1/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; reading Conrad; self-styled investigator/judge without powers.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | memory | “I had gone to sleep the night before after rereading Typhoon. It had always struck me as a remarkable work.” | Reads/rereads Conrad's Typhoon (contrast the same page's “I had always found Conrad unreadable”). |
| HABIT | reflection | “But I had always found Conrad unreadable, as far from English as the Poles, and did not mean to try again.” | Contradicts the preceding admiration for Typhoon on the same page; recorded as printed. |
| ROLE | reflection | “I had investigated ; but who would believe an investigator who had not stirred from Baker Street? I was a judge, but with no sombre little cap, and no machinery to make my judgements effective.” | Self-image: an armchair investigator and a powerless “judge” (figurative; no office claimed). |
| HABIT | scene | “Would I be comforted by a Jew’s lime and the concomitant odour? I tried, and felt relieved.” | Consumes a “Jew’s lime” (object unresolved; the odour suggests something lit or drunk). |

### Page 8
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 15/1/1/0/1 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; examining “the body before me” with a glass; a scene with “she”, “he” and Mr. Hall.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “I investigated the body before me with the aid of a powerful glass. At least I always thought of it as powerful, because I never could quite understand how it worked.” | Examines a “body” through a “glass” whose working the speaker does not understand (magnifying glass or drinking glass; unresolved). |
| SELF | scene | “Could I be developing a green-eyed streak?” | Self-suspected jealousy. |
| SELF | reflection | “I wished for the hundredth time I had a better brain.” | Self-deprecation about intelligence. |
| HABIT | reflection | “I loathed bows myself” | Taste: dislikes bows (said of “she … wearing the same bow”). |
| BODY | scene | “I measured the distance carefully with my eye : a good forty inches, I made it.” | Estimates a forty-inch distance by eye. |

### Page 9
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/3/2/0/0 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; the speaker is an academic (mineralogy at Peebles University) awaiting a man summoned by bell.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | memory | “my assistant Charles Day had deputised for me in my lectures on mineralogy at Peebles University” | Occupation: lectures on mineralogy at Peebles University; has an assistant, Charles Day. |
| ROLE | scene | “The finger causing it was, I knew, the index of a most skilful hand, one I had commanded, one that would pluck me from embarrassment, and yet one I vaguely distrusted.” | Has commanded (employed) the skilful hand now ringing the bell; expects rescue from “embarrassment”. |
| SELF | reflection | “Really, if the lower orders don’t set us a good example, what on earth is the use of them?” | Class stance: speaks of “the lower orders” as a separate class. |
| BODY | memory | “when I was returning after a fortnight’s absence” | A fortnight away from lecturing (reason not given). |

### Page 10
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/1/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; garden walk with a laughing “him”; a bet between “he” and “she”; the speaker's mother and mistress mentioned.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | memory | “Ear-drops, as my mother had called them, I never could abide ; probably because I belonged to the other side of the family.” | Mother's vocabulary; the speaker aligns with “the other side of the family”. |
| KIN | scene | “My mistress wore them ; was it for that that I had begun to tire of her already?” | “My mistress” — either a lover or (if the speaker is an animal/servant) a female owner/employer; unresolved. |
| SPECIES (weak) | scene | “They went back two days and formulated their bet, till I could have howled.” | “howled” — ordinary exasperation idiom or a canine cue; the page gives no further animal marker. |
| SELF | reflection | “The latter’s way of expressing himself seemed to me childish ; why should we, of all people, use singular for plural and plural for singular?” | “we, of all people” — the speaker belongs to a group with a reason to be precise about number (unresolved). |

### Page 11
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/6/4/0/0 · fixed present/past first-person verb forms = 0/3
- Page note: Past-tense; grieving in Henry's absence; recalled dialect wording introduced by “it ran through my head”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | scene | “Tears came to my eyes. I was, I supposed, an emotional old fool.” | Self-description: emotional, old. |
| BODY | scene | “I was, I supposed, an emotional old fool.” | Age cue: “old”. |
| SPECIES (moderate) | memory | “which were my true friend Ravager, which were always good to me since we was almost pups, and never minded of my short legs” | Recalled wording (“it ran through my head”): the speaker and Ravager were “almost pups” together and the speaker has “short legs”. If the words are the speaker's own, this is a canine self-description; alternative: the speaker is recalling another's dialect speech or a text. |
| BODY | memory | “never minded of my short legs” | Physical: short legs (inside the recalled wording). |
| KIN | memory | “my true friend Ravager” | Friend named Ravager (within the recalled wording). |
| ROLE | scene | “Henry had taught me a little of his trade, and this, curiously enough, was what had struck.” | Pupil of Henry in “his trade” (unnamed). |
| KIN | scene | “If Henry had been there he could have told me what to do. His great voice, tuned and broken at the capstan bar, would have breezily put me right.” | Dependence on Henry; Henry has a sailor's voice (“capstan bar”). |
| FRAME | scene | “But there was no need for me to weep just at the end of the second dog, nor would I.” | Time/occasion marker “the end of the second dog” (a watch at sea, or a second dog of a series; unresolved). |

### Page 12
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/0/4/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; headache and aspirin; a vis-à-vis bent over documents; closes with an embedded verse quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| BODY | scene | “I rubbed my eyes and massaged my temples with pronated finger-tips. Then I fumbled two aspirin tablets into my mouth” | Headache remedy: two aspirin. |
| BODY | scene | “I had a very bad head.” | Bad head (headache or hangover). |
| SELF | reflection | “It is a very ungentlemanly thing to read a private cigarette case.” | Judges by a gentleman's code (applies to the speaker's own temptation to read the case; weak male-register cue). |
| SELF | scene | “I would get, I felt, what I wanted from this man.” | Has business with the man bowed over documents. |

### Page 13
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/2/4/0/0 · fixed present/past first-person verb forms = 1/5
- Page note: Opens mid-verse (continuation of an embedded quotation); then the speaker colours his/her cheeks; Henry stoops over “the other body”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (weak) | scene | “Then against a possible invasion of my privacy, I touched my white cheeks until they blushed.” | Pinching cheeks to produce colour: a conventionally feminine grooming act, but also readable as nervous gesture or illness-pallor; the “white cheeks” are a bodily cue. |
| BODY | scene | “I touched my white cheeks until they blushed.” | Pale complexion. |
| SELF | reflection | “Really this sort of thing was native to me in a way.” | Claims native aptitude for “this sort of thing” (the situation with the bodies). |
| KIN | reflection | “On the whole, I thought I would have as much nerve as my dear hero.” | Has a “dear hero” whose nerve is a benchmark (Henry is the man acting on the page). |
| QUOTE-I (strong) | quotation | “Alas! my Rintrah, bring the lovely jealous” | “my” inside the opening verse quotation; not the narrator. |

### Page 14
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 3/2/2/0/0 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense; the speaker overhears a woman (“May”) and her companion; Henry obeys the speaker's sign; childhood memory with Janetta Sheringham and John.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| BODY | scene | “My ears were becoming attuned, and for the first time I heard clearly what the woman was saying” | Hearing adjusting to overhear. |
| ROLE | scene | “At my sign, Henry stooped and made all clean again.” | Henry acts at the speaker's sign (the speaker directs Henry). |
| KIN | memory | “The voice was like and yet not like that of Janetta Sheringham. How we had laughed that day in the hay field when John sat on the buttered rolls” | Childhood/youth companions Janetta Sheringham and John; hay-field picnic games. |
| SELF | reflection | “After all it was none of my business.” | Onlooker stance (same formula as Page 1). |

### Page 15
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/0/4/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; the speaker's native land is England (Pope); a namesake who wrote a letter about the lightning-struck lovers; dog Bart.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME | memory | “And my namesake wrote a letter, in which he said that Sarah’s left eye was injured, and there appeared a black spot on her breast.” | The speaker shares a name with the writer of a letter describing the deaths of John Hewit and Sarah Drew (lightning, barley field). The writer is male (“he”). Identification of the letter-writer is left to allusion work; the page itself distinguishes him from “Alexander, the only noteworthy Pope”. |
| SELF | reflection | “Alexander, the only noteworthy Pope of my native land, was demonstrably affected.” | Native land = the land of the poet Pope, i.e. England. |
| KIN | hypothetical | “if sitting at the familiar table with Bart chewing at my moccasins, I could have broadcast it all” | A dog or pet named Bart chews the speaker's moccasins at “the familiar table”; possession: moccasins. |
| SELF | scene | “Now, I considered, in my dear Lyons it would be coming of age hours” | Affection for “my dear Lyons” (a city or a tea-shop; unresolved). |

### Page 16
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/0/2/0 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense; the speaker blackens his/her own eyebrows while two children watch; Bill's nickname for them; Henry “ready to love”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | scene | “At last the two little horrors ceased in their shrill claim and counter-claim for sweaty quasi-transparencies of colour, and goggled at me while I put black to mine.” | The speaker applies black to his/her own eyebrows (“One’s eyebrows were one’s own”): a conventionally feminine make-up act in the period register. |
| GENDER (moderate) | memory | “Bill always called them two dark flapper moons.” | Bill's name for the speaker's eyebrows uses “flapper” (a young woman of the 1920s). |
| KIN | memory | “Though I did remember a case---Aunt Mary’s, to be precise---when it was not so.” | Kin: Aunt Mary (whose eyebrows were lost “after the explosion”). |
| KIN | memory | “Bill always called them” | Intimate named Bill. |
| KIN | scene | “Should I make an effort and go back to Henry? He was ready to love. That at least was obvious.” | Henry as a possible lover the speaker might “go back to”. |

### Page 17
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 6/0/1/0/1 · fixed present/past first-person verb forms = 4/1
- Page note: Present-tense running commentary from a seat between “the Moon” and “the Dawn” (two named places); a beautiful woman takes the chair opposite.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I am conveniently situated, with the Moon on the one hand and the Dawn on the other.” | Present-tense vantage between two establishments named the Moon and the Dawn. |
| HABIT | reflection | “I’ve never tried the stuff myself ; bad for the hand.” | Has never tried “the stuff” (what young Sawnie visits the Moon for); the speaker's “hand” must be protected — an occupation needing a steady hand (unnamed). |
| HABIT | memory | “I remember I once received seven pounds of Lapsang from Grace. Or the Moning, very choice, delicate flavour.” | Tea connoisseur (Lapsang, Moning); acquaintance named Grace. |
| GENDER (weak) | scene | “My heart turns over a little in my breast and then re-settles. She is very beautiful. Why should I think her beauty somewhat sinister? Because, perhaps, marriage is in the air?” | Emotional response to a beautiful woman with marriage “in the air”; a male reading is conventional but not stated. |
| SELF | scene | “I’m sorry.” | Sympathy for “young Sawnie … with a perfectly grey face”. |

### Page 18
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/3/0/0 · fixed present/past first-person verb forms = 4/1
- Page note: Past-tense interview with a hired man; closes with three present-tense sentences that read as an unmarked stage quotation (“I have never met any really wicked person before …”).

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “But would I have called him to me had it not been for money?” | The speaker has summoned a man and is paying him (employer/client). |
| FRAME | scene | “The chapter on the fall of the rupee you may omit. It is somewhat too sensational.” | Addresses a “you” about chapters of a text (the speaker is directing a reader or copyist). |
| NAME | reflection | “He would be, even to start with, for a course of soup, and then another of dishes, as my namesake said, and another of birds.” | The speaker's namesake is quoted on dinner courses (identity left to allusion work). |
| QUOTE-I (moderate) | quotation | “I have never met any really wicked person before. I feel rather frightened. I am so afraid he will look just like every one else.” | Present-tense first person at the page end; from general literary knowledge these are a young woman's lines in a well-known 1895 comedy, so the “I” is Probable embedded quotation rather than the narrator's own voice (unverified against a primary text in this run). |

### Page 19
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/2/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; family origin cue (McCrimmons); a man pulls the speaker's ears and the speaker “made a low noise”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “I, rather surprisingly, liked music. Surprisingly, that is, to anyone who did not know that my people came from the same place as the McCrimmons, that famous race of hereditary music makers.” | Family origin: the McCrimmons' country (hereditary pipers; a Hebridean/Highland origin is the conventional reading). |
| SPECIES (weak) | scene | “So I pulled his sleeve. He pulled my ears, and said it was Wotton” | Ear-pulling and sleeve-pulling exchange; readable as a pet, a child, or playful adult intimacy. |
| SPECIES (weak) | scene | “I made a low noise and at once knew I had done the wrong thing.” | “a low noise” (growl?) for which the speaker is rebuked; alternative: a human murmur. |
| KIN | scene | “He twiddled the polished knob and Mr. Hall came into the room again.” | Same household/scene furniture as Page 8 (knob; Mr. Hall) — recorded as a page-local echo only. |

### Page 20
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/1/4/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; morning routine by the river Mole; literary musing; closes “we two”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | memory | “Nor had either had anything to do with my waking, my strong tea, and my first pill. That all happened by the Mole” | Morning routine: strong tea and “my first pill”; location by the Mole (where “the oldest brass in England” is). |
| SELF | reflection | “The best I had done seemed to me blank and suspicious, my great thoughts as I supposed them, were they not in reality meagre?” | Self-doubt about the quality of own thoughts/work. |
| HABIT | reflection | “Next day I would have to pay for all I had had of solace, and for all I would have later.” | Consumes a “solace” that must be paid for (readable with the pill routine). |
| FRAME | scene | “We have circled and circled till we have arrived home again, we two.” | Present-perfect close: the speaker is one of “we two” who have come home again. |

### Page 21
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 7/3/3/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; garden scene (laurels), Henry over “his latest victim”, poisons (Calabar bean, digitalis) and an old man led to a “deathless” fountain.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | scene | “Just beyond the laurels, I turned sharply and there he was, bending over the body of his latest victim. There was blood all about. I called to him sharply and he seemed dazed.” | Henry (“To reckon with Henry!”) is found by the speaker over a bloody victim; the speaker calls him off. |
| ROLE | memory | “Afterwards I brought in my rough old friend Calabar Bean to help me---this on the very day when I had proved digitalis purpurea, though I did not know if the profession prescribe it usually as such, a signal wash out.” | Uses plant poisons (Calabar bean, digitalis) and distinguishes himself/herself from “the profession” (medical): an amateur, not a prescribing doctor. |
| ROLE | scene | “He pottered about with me and succeeded at last in making friends with Henry. Already he felt that I was leading him to the fountain Ponce de Leon sought, where he who drinks is deathless. And he was not so far wrong.” | Host/guide to an old man who trusts the speaker for health; the irony (“not so far wrong”) is the speaker's. |
| SELF | scene | “But I had to keep my wits about me.” | Alertness formula (cf. Page 4 “I ought to have my wits about me”). |

### Page 22
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/4/1/0/1 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; a “he” who talks murder and is “clement”; Flora, Tusitala, the cat Jasmine; the speaker is “banished” to sleep with Flora.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | memory | “He always talked to me about murder, when we were alone together.” | Intimate companion who talks about murder to the speaker alone. |
| KIN | scene | “But I liked his name, and showed him so, for he had always been very clement to me, even about that cat Jasmine.” | Pun gives the companion's name (clement → Clement); the speaker had an incident with “that cat Jasmine”. |
| SPECIES (moderate) | scene | “I lowered myself and made love to Flora.” | “lowered myself” + “made love to” (period sense: courted) Flora; later “I was banished and slept miserably with Flora” — a domestic animal or dependant is one reading, a human lover another. |
| KIN | scene | “I was banished and slept miserably with Flora.” | Banished (by “him”) to sleep with Flora: household subordinate position. |
| SELF | reflection | “He had always told me that I was absurdly sensitive. It might be so.” | Self-description via the companion: “absurdly sensitive”. |
| SELF | scene | “John and Cornelius, the Dort people ; I can’t say I understood very much.” | Limited understanding of the companion's murder talk. |
| SELF | reflection | “when I first set eyes on her I felt no vibration, no hint at all, of my latter end.” | Retrospective foreboding of the speaker's own death (“my latter end”) tied to first seeing “her”. |
| KIN | scene | “By the bye, Tusitala and Flora had both come over to our place.” | “our place” — the speaker's household, shared with “him”. |

### Page 23
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 10/1/2/0/0 · fixed present/past first-person verb forms = 9/0
- Page note: Present-tense commentary over a newspaper; a female “guest” whose name matches a Duchess in a Wimpole Street poem (the Duchess May); the “dear girl”; closes with verse.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I hate seeing things like this in the paper. Bill to Solve the Traffic Problem. Bill to improve the Secondary Schools. I am never asked. I am not qualified.” | Present tense; reading a newspaper; self-description “never asked … not qualified” (plays on “Bill”). |
| KIN | scene | “I find it hard to reconcile my guest with the Duchess of that name, though I know how popular everything to do with the Wimpole Street singer is just now” | The speaker has a guest whose name is that of a Duchess in the Wimpole Street poet's work (the page's “Toll slowly … May” points to the Duchess May). |
| KIN | scene | “But I feel I am letting the dear girl down.” | Obligation to “the dear girl” (cf. Page 6). |
| SELF | scene | “The thought of that evening in the Left Luggage Office parches me, makes my heart beat differently. I must say I envy Alexander having his first, and perhaps his second, in there.” | A remembered evening in a Left Luggage Office excites the speaker; envies Alexander's “first … second” there (object unstated). |

### Page 24
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 4/3/4/1/1 · fixed present/past first-person verb forms = 0/3
- Page note: Opens with the last verse line of an embedded quotation; the speaker's forename is the name of fourteen popes and two anti-popes; roses; aunt Cynthia; suspicions of Caroline.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | reflection | “I had always thought that to carry the name of fourteen popes and two anti-popes meant nothing to me either way. To share it with Giulio de Medici might sound more sinister to the uninstructed.” | The speaker bears a papal name shared with Giulio de' Medici; by general historical knowledge the papal name borne by fourteen popes and by Giulio de' Medici (Clement VII) is Clement. This is the strongest self-naming cue in the text. |
| ROLE | reflection | “a Chinese confrère of mine might even have called it a hellebore” | Has professional “confrères” (a calling in which a Chinese colleague would use plant names: medicine, botany or gardening). |
| KIN | scene | “It was annoying to share the house with someone who reacted to wild jasmine much as he reacted to roses. He throve on my roses.” | Shares a house with a man; grows roses (“my roses”). |
| HABIT | scene | “Puffing at Gianaclis and blowing at myself for a fool, I tried to consider my competence, or lack of it.” | Smokes Gianaclis (Egyptian cigarettes); self-doubt about competence. |
| SELF | reflection | “At least the quality of mercy was little exerted, much less strained, in me.” | Self-description: unmerciful. |
| KIN | memory | “Roses automatically reminded me of my aunt Cynthia” | Kin: aunt Cynthia. |
| KIN | scene | “Next day I saw that my suspicions of Caroline had been well-founded.” | Suspects a Caroline (cf. “Caroline Jasmine” on Page 86 — name echo only). |

### Page 25
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/1/3/0/1 · fixed present/past first-person verb forms = 1/4
- Page note: Past-tense; the speaker is an artist of a non-literary kind; a “failing” distorts the time factor; wakes at Didling.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | reflection | “After I might just as easily have been a literary bloke, like Jeremy Taylor or Eugene Sue. I told myself that all art was one.” | The speaker practises an art other than literature (“might just as easily have been a literary bloke”). |
| BODY | reflection | “I felt I must take a grip of my failing, in so far, that was, as it distorted the time factor.” | A personal “failing” that distorts the sense of time (consistent with the pill/drug routine on other pages; not asserted). |
| SELF | scene | “I woke to the consciousness that I had done very little in my life. Not Dolittle but Didlittle.” | Self-assessment of a life of little achievement; pun leads to the place-name Didling (“It was at the former that I woke”). |
| FRAME | scene | “It was at the former that I woke to consciousness that morning.” | Woke that morning at “the former” = Didling. |

### Page 26
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/0/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; Henry's “first two killings”; Hodge with a wen; the speaker likes a good murder.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “I realised that I was impressionable, that I liked a good murder.” | Self-description: impressionable; enjoys murder (as reading or spectacle). |
| SELF | reflection | “Perhaps there was something in heredity after all. I pondered to its direction.” | Muses on own heredity. |
| KIN | scene | “The girl had left Henry by this time, thank God. She was an obvious whey-face. She didn’t seem capable for a moment of understanding those first two killings of his.” | Attitude to Henry's companion and to Henry's “first two killings”. |
| KIN | scene | “He asked me about Ben Wade, hitherto merely mutely unemployed, and of course I said the right thing.” | Hodge questions the speaker about Ben Wade; the speaker answers diplomatically. |

### Page 27
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/1/2/0/0 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; breakfast of coffee and “two on toast”; the speaker has a child (“my brat”) and knows the tiny Clem; a house visited years ago.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN (strong) | memory | “He had hushed my brat for me when he was only six, one morning on which I had wanted to go out for a walk.” | The speaker is a parent (“my brat”); Clem hushed the child. |
| KIN | reflection | “To think of the tiny Clem mixed up, nay, a prime mover, in such affairs. Useful, courteous little chip of a bat.” | Knows a small person called Clem (“tiny”, “little chip of a bat”). |
| HABIT | scene | “I had found that I could face my usual mixture of Peaberry Mysore and Blue Mountain. I had made certain havoc of two on toast, their silver skins laced with their golden blood.” | Coffee connoisseur (Mysore/Blue Mountain blend); breakfast of two (fish or eggs) on toast. |
| FRAME | memory | “I had seen, day after day, every sunlit or night obscured detail of the funny old house I had visited so many years ago.” | Repeated visualisation of a house visited many years ago. |

### Page 28
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/1/3/0/4 · fixed present/past first-person verb forms = 2/5
- Page note: Past-tense at Pluckley (Kent) with a pocket volume; two blocks of first-person wording read as unmarked quotation from an 1895 comedy (a manservant's lines); the speaker has never married.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I found myself by that one of the windows which overlooked the stone broach spire---a rarity in Kent---of Pluckley church, and the light would strike my book from over my right shoulder.” | Location: a room overlooking Pluckley church, Kent; reading. |
| QUOTE-I (moderate) | quotation | “I have had very little experience of it myself up to the present. I have only been married once. That was in consequence of a misunderstanding between myself and a young person” | From general literary knowledge, a manservant's lines in a well-known 1895 comedy; the “I” is Probable embedded quotation (the speaker then comments on it as a “reason for marriage”). Unverified against a primary text in this run. |
| KIN (strong) | reflection | “I had never married, and scarcely felt like beginning now.” | The speaker has never married. |
| QUOTE-I (moderate) | quotation | “No, Sir ; it is not a very interesting subject. I never think of it myself.” | Second block of the same comedy's manservant lines; the “Sir” is addressed within the quotation, not to the narrator. |
| ROLE | scene | “I was in for a ticklish business, and I knew it. Forging ahead, I supposed they would call it, since the woman was not yet dead.” | Pun “forging ahead” while a woman is “not yet dead”: the speaker's “ticklish business” is implied to be forgery-adjacent (reading, not asserted). |
| HABIT | scene | “I drew a volume from my pocket ; blind-tooled on the green in a double circle was a single star above what was perhaps a sea.” | Carries a pocket volume (“the tenth edition, of 1917”). |

### Page 29
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/0/5/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; late riser; sausage breakfast arranged with Flora; poison garden (ordeal beans, physostigma, lobelia, lords and ladies) tried on “the old mineralogist”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | reflection | “It had always been my habit to rise with the lark, if there was one going up at about nine.” | Rises about nine. |
| HABIT | scene | “A confirmed botulist, I first arranged with Flora that there should be seven of the long stout shapes rosily bursting from the exquisite, taut but not too elastic brown at breakfast.” | Sausage-lover (“botulist”); Flora here prepares breakfast (cook/housekeeper reading). |
| KIN | scene | “I trusted they would not taste of Flora and the country-green.” | Flora as household cook (pun on a poet's line). |
| ROLE | scene | “If the West African ordeal beans had proved a disappointment, at least the broad ones were giving satisfaction. On that day---and indeed I was well inspired---I discarded my useless physostigma.” | Grows ordeal (Calabar) beans; discards physostigma as useless — poison-gardener. |
| ROLE | scene | “I led the old mineralogist up the garden, if I may be permitted the expression, and introduced him to my lobelia and to my pretty lords and ladies. I wanted to see how the combination would suit him.” | Hosts “the old mineralogist” and tests plant combinations on him. |
| FRAME | scene | “after an unsatisfactory visit to the spareroom” | Visits a spare-room (cf. Page 6's spare-room, echo only). |
| SELF | reflection | “I felt I ought to be drawing towards a close ; but one never knew.” | Senses an approaching close (cf. Page 13/35 “one never knew”). |

### Page 30
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 6/1/1/0/0 · fixed present/past first-person verb forms = 3/0
- Page note: Present-tense; the speaker calls himself “a very sick fellow”; eating with “she” and testing her reaction; local to the place (“our local Dame Quickly”).

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (strong) | scene | “Why should I care? I am a very sick fellow.” | “fellow” applied to self: male noun in ordinary usage. |
| BODY | scene | “I am not at all well.” | Ill (repeated: “a very sick fellow”). |
| FRAME | scene | “She urges me to the American mess. I wolf three-quarters, thinking of Quebec.” | Eating a dish (“the American mess”) urged by “she”; present tense. |
| ROLE | scene | “Then I try her out, saying, with an airy lift of the spoon, this savours not of death, this hath a relish of eternity. Excellent, my dear Watson. But the leopard’s eyes do not bat a blink. Can she be guilty?” | Plays detective (“my dear Watson”) and tests the woman for guilt. |
| SELF | scene | “He is clutched unwillingly into greeting old Mrs. Cave, our local Dame Quickly.” | “our local” — the speaker belongs to the locality. |
| HABIT | scene | “I see that old dandy has purchased Cape Jasmine. Your gardenia is difficult at a distance to determine. It may be florida flore-pleno, double white.” | Botanical expertise in gardenias; addresses a “you”. |

### Page 31
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/1/3/0/0 · fixed present/past first-person verb forms = 1/5
- Page note: Past-tense; a remembered awful night in Paris; the loss of “two”; hand to hip pocket; the speaker's own name puzzles him/her (“nomenclature business”).

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | memory | “I remembered how I had listened for the same sound on that awful night in Paris, when I did not know what I know now.” | Was in Paris on an “awful night”; present knowledge exceeds past. |
| SELF | reflection | “To lose even two like these two, swallowed by the night, was apt to break a balance in one, to suggest that it was time to square accounts.” | Has lost “two” and wants to square accounts. |
| HABIT | scene | “Caseus, ah! And nothing lean or hungry here at all. A friend in the nick of time. I would have no more.” | Eats cheese (Latin caseus) at the scene. |
| GENDER (weak) | scene | “My hand dropped to my hip pocket. I had to reckon with Henry.” | Hip pocket (men's tailoring convention; a flask or weapon is implied, not stated). |
| NAME | reflection | “This nomenclature business had often bothered me. Sometimes I felt sudden enough, as if my head would burst  sometimes but triturative. Was I a bomb, or only slow and godly and exceeding small?” | The speaker's own name (“nomenclature business”) can be read as sudden/bursting (bomb) or slow-grinding (mill); no name is given. Double space after “burst” is in the source. |

### Page 32
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/1/1/0/1 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; Henry's meeting with Clément yesterday; the speaker woke near the sea at yesterday's appointment with “the man who gave me my instructions”; a Whitman-like quotation with “I changed” inserted.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | memory | “I had woken that morning pleasantly near the sea, at yesterday’s capricious place of appointment with the man who gave me my instructions and all I wanted beside.” | Under a man's instructions; he also supplies “all I wanted”; slept near the sea. |
| ROLE | reflection | “My job might prove him right.” | Has a “job” (that may be “hemp at both ends”). |
| KIN | scene | “poor Henry, who had stayed uncomfortably after his meeting with Clément yesterday” | Henry met Clément yesterday (the speaker knows Henry's movements). |
| QUOTE-I (moderate) | quotation | “Henceforth I ask not good fortune, I myself am good fortune, I changed. Henceforth I whimper no more, postpone no more, need nothing, done with indoor complaints, libraries, querulous criticisms.” | First-person lines from a well-known American free-verse poem (general literary knowledge), with “I changed” interpolated; the speaker then says “it didn’t seem to fit”. Not the narrator's self-description. |

### Page 33
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/1/3/0/0 · fixed present/past first-person verb forms = 2/5
- Page note: Past-tense; the speaker watches “him” open a dead woman's parting gift from behind an armchair; gray hairs.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “Happily I was behind the armchair.” | Concealed/unobtrusive position while “he” reads the dead woman's letter. |
| BODY | reflection | “I knew he could never be his old collected self again, and that my gray hairs would go down in sorrow to the grave.” | Gray hairs (age) — phrased with a biblical idiom, so the age cue is moderate. |
| SELF | scene | “I had never seen him so moved.” | Long acquaintance with “him” (said twice on the page). |

### Page 34
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/1/2/1/1 · fixed present/past first-person verb forms = 2/5
- Page note: Past-tense; the speaker has a professional “reputation”; one unmarked first-person quotation from the 1895 comedy; refers back to having “spoken of ironic comment”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | reflection | “It was a petty employ for one of my reputation ; you would not hear, I felt, much more of it.” | Professional reputation; the task is beneath it; addresses “you”. |
| QUOTE-I (moderate) | quotation | “I hope you have not been leading a double life, pretending to be wicked and being really good all the time. That would be hypocrisy.” | From general literary knowledge, a young woman's lines in the same 1895 comedy quoted on Pages 18/28; Probable embedded quotation (unverified against a primary text in this run). |
| FRAME | reflection | “I have spoken of ironic comment.” | The speaker refers back to earlier narration about “ironic comment” (a page-internal narrating-act statement; no page link asserted here). |
| ROLE | reflection | “It was, I said to myself, a bad workman who could not play one tool against another.” | Sees people as tools to be played against one another. |
| SELF | scene | “He took foolish occasion to tell me who he was ; as if I did not know.” | Already knows the man's identity. |

### Page 35
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 3/0/1/1/1 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense; Henry's story “drawing towards a close” amid police, a flying squad and a fictional detective; the speaker's own “end was reached” in comfort.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “For this time being, Henry was drawing towards a close. I was not sorry.” | Henry's affairs are being followed like a narrative reaching its close. |
| SELF | scene | “At least my end was reached, and in some comfort.” | The speaker has reached an “end” (journey's end or goal) comfortably. |
| FRAME | scene | “I collected myself and mine, and went out to sniff the new air.” | Travelling: gathers self and belongings and goes out into new air. |
| SELF | reflection | “Murders were funny things.” | Reflective formula (also on Page 77). |

### Page 36
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/1/0/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; “old Calabar” (the speaker's name for someone/something) fails; little Mavis Kitchener and eggs; the speaker did a woman's bidding; Henry “made up” and buried a corpse.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | scene | “Strange that old Calabar, as I called him, should fail me ; yet on the morning after I had introduced him to the person most concerned, I felt certain that I could not rely on him.” | The speaker's private nickname “old Calabar” for an agent introduced to “the person most concerned” (cf. Page 21 “my rough old friend Calabar Bean”). |
| GENDER (weak) | scene | “How could I marry her in the circumstances?” | Contemplates marrying little Mavis Kitchener (comic): a male-suitor reading in the period register. |
| ROLE | memory | “I remembered, as I wandered among the abortive Bengal attempts of the rhododendrons, that she whose bidding I then did would always make up.” | The speaker did a woman's bidding at that time (a subordinate/agent of “she”); gardens with rhododendrons. |
| SELF | scene | “I spent an hour I could ill afford in finding her an equivalent in wormy raspberries.” | Keeps a garden with raspberries; time pressure. |
| QUOTE-I (weak) | quotation | “Your good uncle, whom you count the father of your fortune, longed for this alliance.” | Second-person wording that reads as an embedded quotation (unidentified); not addressed to the narrator with certainty. |

### Page 37
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/2/2/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; sitting alone at a table knowing murder has been committed; an opaque statement about what the speaker's parents made him/her “soon after birth”; a week in Malta with Ronald Firbank.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | memory | “Well, my parents had seen to it, soon after birth, that I should be one ; but I had never, save during that week in Malta when I met Ronald Firbank and was a trifle jaundiced, been the other.” | After glancing in a mirror by a bowl of yellow jasmine: the parents made the speaker “one” soon after birth (christening is the natural reading) and the speaker was never “the other” except when jaundiced; the two terms are not spelled out. |
| FRAME | memory | “that week in Malta when I met Ronald Firbank” | Travelled to Malta; met the novelist Ronald Firbank there. |
| FRAME | scene | “It was terrible to sit there with only the table in front of me, and to know that murder had been committed.” | Sits alone at a table knowing of a murder; “if I durst open the bores, who would believe me?” (fear of disbelief, cf. Page 7). |
| SELF | scene | “I realised that I would have to do something.” | Resolve to act. |

### Page 38
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/2/2/1/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; covert glances at a woman's elbows; memory of Southend, Sonia Gordon and “my cousin’s rash act”; stabs an omelette with a cry.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (weak) | scene | “I could not, for all my covert glances, see the modelling of the fossettes of the elbows of the woman sitting so near me.” | Covert interest in a woman's body; attraction reading conventional, not stated. |
| KIN | memory | “I pondered on that tragic fortnight at Southend : the pier with its electrical railway, and my cousin’s rash act, and Sonia’s lapse.” | Kin: a cousin; shared past with Sonia Gordon at Southend. |
| HABIT | scene | “Still you couldn’t have an omelette without breaking eggs. And mine was excellent. “You would get off with a whole skin, would you?” I cried softly, as I stabbed once.” | Eating an omelette; the “stab” is at the dish, voiced as mock-violence. |
| BODY | scene | “I was feeling better already, and was glad that a memory, true though dim, had led me to the place.” | Recovering; memory-guided arrival at “the place”. |

### Page 39
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/1/1/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; the speaker has lived “all my life with him” and owned “only one coat, and that an inherited one”; naive misunderstandings; a female M.D.; a bet.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SPECIES (moderate) | reflection | “After all, in all my life with him, I had only had one coat, and that an inherited one. True, it was long and graceful, and fitted beautifully, which was more than could be said for some of hers.” | A single, inherited, long and graceful “coat” — natural reading: an animal's pelt (inherited = bred); alternative: a poor person's one overcoat. |
| KIN | reflection | “in all my life with him” | Has spent all his/her life with “him”. |
| SPECIES (weak) | reflection | “Combe, I had always thought, was where one pottered after rabbits.” | Pottering after rabbits as the speaker's idea of a combe: canine-register cue; alternative: country-walker idiom. |
| SELF | scene | “she said one of his was vicarious and I could not understand what the vicar had to do with it” | Naive misunderstanding of “vicarious” — a childlike or animal narrator reading; alternative: comic pose. |
| SELF | scene | “He said this was his last day. I didn’t care.” | Indifference to “his last day”. |

### Page 40
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 7/0/0/0/1 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; approaching journey's end; a pill; gardening-book quotations; passing Long Ditton (“Thames Ditton’s sister”).

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | scene | “I took a pill. But it was worth it. Yes, it was worth it.” | Pill-taking with a sense of cost (“worth it”). |
| FRAME | scene | “Now that I was approaching journey’s end, I began to ask myself disconcerting questions.” | Travelling toward “journey’s end”. |
| SELF | scene | “It would be terrible if she turned out to be Flecker’s one. And some to Flecker turn to pray, and I toward thy bed.” | Fears “she” is the addressee of a Flecker love-lyric; the quoted “I toward thy bed” is the poet's, not the speaker's. |
| QUOTE-I (moderate) | quotation | “And some to Flecker turn to pray, and I toward thy bed.” | Adapted line of a Flecker poem; first person belongs to the poem. |
| HABIT | quotation | “The bean bursts noiselessly through the mould in the garden. He certainly could put that sort of thing over, the dear old bean. Out of its little hill faithfully rise the potato’s dark green leaves.” | Quotes garden prose with relish (Eric Parker named on the page): gardening reader. |
| FRAME | scene | “Long she was ; but I did not linger to pay court to her.” | Passes Long Ditton (“Thames Ditton’s sister”) without stopping: route through Surrey. |

### Page 41
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 13/0/3/0/1 · fixed present/past first-person verb forms = 0/8
- Page note: Past-tense; the speaker is married to Henry and speaks of “my husband’s training”; an adventurous youth; London shopping; closes with Henry's favourite verse quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (strong) | memory | “But it was not till my marriage with Henry that old Charles Goodfellow dared to hint that I was going gay.” | Married to Henry: in the 1934 register a wife; “going gay” = living fast. |
| KIN (strong) | memory | “my marriage with Henry” | Spouse: Henry. |
| GENDER (strong) | scene | “But it was still the first dog, I couldn’t help realising that, after my husband’s training.” | “my husband” — explicit: the speaker is a wife. |
| ROLE | scene | “after my husband’s training” | Trained by the husband (in what, unstated); “the first dog” as an occasion marker (cf. Page 11 “second dog”, echo only). |
| SELF | memory | “I looked back on my own youth ; I had been about a bit, as they say ; sometimes, to catch a whale, I had cast a sprat over the windmill.” | Self-described adventurous, unconventional youth. |
| KIN | scene | “Poor lonely little Bat.” | Pities “little Bat” (a dog named Bart appears on Pages 15/82; echo only). |
| HABIT | reflection | “had I a mind to go there, I could now get moled and isled on the Selfridget side, though by no means in Bond Street. When I said means, I meant of course lawful ones.” | London shopping register (Selfridges / Bond Street); insists on “lawful” means. |
| QUOTE-I (strong) | quotation | “Then I remembered Henry’s favourite quotation :” | Introduces a verse quotation (shipboard ballad); first-person wording in the verse belongs to the poem. |

### Page 42
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/2/1/0/0 · fixed present/past first-person verb forms = 1/4
- Page note: Opens mid-verse (continuation of an embedded quotation); the speaker addresses “you”, admires a tall woman's voice and “envied Henry”, and studies figures moving in a brown surface.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I assure you I had not seen her enter  but suddenly I was electrically aware that she was sitting near me.” | Addresses a “you”; double space before “but” is in the source. |
| KIN | scene | “I had let Henry guide me.” | Guided by Henry. |
| GENDER (weak) | reflection | “She was very tall ; sometimes, I think, tallness is an excellent thing in women.” | Appraises women's stature; conventional male register, not conclusive. |
| GENDER (weak) | scene | “Her voice purred in my quick ears ; I thought of a jaguar on a lean bough, and envied Henry.” | Envies Henry in relation to the woman (reading: as her companion); attraction cue. |
| BODY | scene | “my quick ears” | Acute hearing (cf. Page 14 “My ears were becoming attuned”). |
| HABIT | scene | “The surface was clear brown, and I discerned white figures within ; stars, and a little heart, mirabile dictu, were moving inside.” | Reads figures in a brown liquid surface (tea-leaf or drink reading; object unresolved). |
| QUOTE-I (strong) | quotation | “Then I,
                as was meet…” | Verse “I” at the page top belongs to the quoted poem, not to the narrator. |

### Page 43
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 6/4/3/0/0 · fixed present/past first-person verb forms = 2/2
- Page note: Present-tense at a table of named sundaes near “the Dawn”; Ecky's reported speech gives Ecky's name, not the speaker's; the speaker's income depends on a steady hand and on “Aquarius”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “This is good. She accepts Lover’s Delight from me. She has spoken very little ; but she urges me to make trial of a Banana Split.” | Present tense; a woman opposite accepts a sundae from the speaker. |
| QUOTE-I (strong) | speech | “Alexander’s my name. They ca’d me Ecky when I was a boy. Eh, Ecky! Ye’re a awfu’ old man. Emotional stuff.” | Scots-dialect words of/about Ecky (Alexander) passing to the Dawn; the self-naming is Ecky's, not the narrator's (the narrator comments “Emotional stuff”). |
| HABIT | reflection | “I almost wish I took it. The hard stuff, I mean ; but it would ruin my hand.” | Abstains from hard liquor to protect the hand (cf. Page 17 “bad for the hand”). |
| ROLE | reflection | “Where would my income be if Aquarius were to turn Gemini?” | Income depends on a steady single hand; “Aquarius” is the name of the pen on Page 1 (echo recorded, no page link asserted) — a livelihood by the pen/hand. |
| KIN | scene | “I have only known her a few minutes ; but I hate to think she would change” | New acquaintance with the woman opposite who speaks of “a doctor friend of hers”. |

### Page 44
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/1/0/0 · fixed present/past first-person verb forms = 1/6
- Page note: Past-tense; Hodge smokes St. Bruno; the speaker follows “Henry’s problem” (second wife's brother, burned marriage certificate) and recalls a fonda in Vera Cruz.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “I sometimes wish, and I wished then, that I had the gift of telling, or at least of following, a story vividly.” | Self-described poor story-teller/follower. |
| FRAME | memory | “Smells meant a lot to me ; I was back in a twinkling at the old fonda in Vera Cruz, and almost saw the young fruit merchant laying down his guitar and wiping the blood off the strings with a kenspeckle handkerchief.” | Has been in Vera Cruz (Mexico); smell-triggered memory of a bloody scene. |
| KIN | scene | “But I must, I felt, at all costs get back to Henry. The position was this : the second wife’s brother had begun to suspect.” | Following Henry's predicament (a second wife; a half-burned marriage certificate). |
| BODY | scene | “Hodge, in the luxury of his first St. Bruno, kept on exacerbating the corner of my eye by fingering his sebaceous arrangement.” | Hodge (with a wen, as on Page 26) distracts the speaker. |

### Page 45
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/0/0/1 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; an observer unsure of Henry's name who has watched “the doctor leading the old man up the garden” many times; lives alone in a building of flats and eavesdrops at doors.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | memory | “I had seen Henry---surely I had heard him called so---bending innocently over an innocent corpse of his own making.” | An onlooker who knows Henry only by overheard name. |
| ROLE | memory | “And I had also seen the doctor leading the old man up the garden, not once or twice, but many times.” | Has repeatedly watched “the doctor” lead “the old man up the garden” (cf. Page 29's “I led the old mineralogist up the garden”, echo only). |
| FRAME | scene | “But one was so helpless alone in a great building of many flats : I was glad I had not given up stealing at the doors.” | Lives/stays alone in a block of flats; habitually “steals at the doors” (eavesdrops). |
| HABIT | scene | “I stayed myself with devilled Epicam and Royans aux Achard, levered into me with Peter Barleys and washed down and out, foul thought, with Villacabras.” | Elaborate solitary meal (tinned delicacies; a drink). |
| KIN | memory | “I remembered that when Hélène told him of her attachment he gave up brandy. And took to absinthe.” | Knows the history of “that half Pole, half Frenchman” and Hélène. |

### Page 46
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/2/1/1/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; family purity and an island ancestry with a “Maltese” rumour; the speaker detests being called “Hal”; killed a Tom “in the matter of Jasmine”; given a chop.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | memory | “I could have told---it was bad that day---how I detested being called Hal. It was she that did it.” | The speaker is called “Hal” by “she” and detests it. |
| SELF | reflection | “I had always been rather a stickler for purity in family life.” | Self-description: stickler for family purity. |
| SPECIES (moderate) | reflection | “That scandalous rumour of a Maltese landing on our island and seducing an ancestress of mine---or was it an ancestor?---from the path of duty, I never had and never would believe.” | Island ancestry threatened by “a Maltese”: readable as a breed-purity joke (Maltese dog) or as a human Maltese sailor; the speaker is unsure of the ancestor's sex. |
| KIN | reflection | “an ancestress of mine---or was it an ancestor?” | Island-born lineage (“our island”). |
| SELF | reflection | “If I had had a real education, instead of just listening to him” | No formal education; learned by listening to “him”. |
| SPECIES (moderate) | memory | “Some Tom, not the one I killed in the matter of Jasmine, had done that, I gathered.” | The speaker killed “Tom” in the matter of Jasmine (a cat on Page 22): a tom-cat killed by an animal is one reading; a man named Tom another. |
| HABIT | scene | “He was enthusiastic and provided a chop for me” | Fed a chop by “him”. |

### Page 47
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 3/4/1/0/0 · fixed present/past first-person verb forms = 0/0
- Page note: Present-tense; Babs and “the figure opposite me”; a verandah memory of tropical heat (“even in England”); tea and sundae names; “Henry does not like it at all”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “But, looking across at the figure opposite me, I realise that it is actually she and not Babs that has got me.” | Present tense; smitten by the woman opposite rather than by Babs. |
| FRAME | memory | “We were sitting in the verandah in the dead, hot, close air, gasping and praying that the black-blue clouds would let down and bring the cool. I always think of that, even in England.” | Has lived through a tropical hot season abroad (verandah, awaited rains); now in England. |
| HABIT | scene | “she is strong enough to wean me from my thoughts of Orange Pekoe to a Special Orange Supreme.” | Tea drinker (Orange Pekoe) tempted to a sundae. |
| KIN | reflection | “Got me, that is a terrible conjunction of two little words ; Henry does not like it at all.” | Henry as an arbiter of usage (present tense). |
| GENDER (weak) | scene | “it is actually she and not Babs that has got me” | Attraction to a woman; conventional male reading, not conclusive. |

### Page 48
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 14/1/1/0/0 · fixed present/past first-person verb forms = 1/3
- Page note: Past-tense; hoards sugar under the gas fire; “a sad dog”; Ecky nearly falls on the speaker's nose; “he” calls “her” Crataegus Oxyacantha (hawthorn = May).

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SPECIES (moderate) | reflection | “I had always thought that Tate essentially meant sugar. This I liked almost next to anything, though mostly not at once, but under the gas fire and pulled out when there was nobody else.” | Hides sugar under the gas fire and retrieves it when alone: a pet's or child's habit; alternative: eccentric adult. |
| HABIT | reflection | “But I didn’t think he would tast so good ; I preferred the sugar one.” | Prefers “the sugar one” (Tate) — “tast” is the source spelling. |
| SPECIES (weak) | reflection | “I became convinced that I must be a sad dog ; I tried to remember all the times when one of the other sex had preoccupied me, and we had been oblivious of all else.” | “a sad dog” is a rake idiom but literal if the speaker is a dog; “one of the other sex” leaves the speaker's sex unstated. |
| SPECIES (weak) | scene | “When I greeted him he nearly fell on my nose.” | Ecky, drunk, nearly falls on the speaker's nose: low stature or face-forward greeting (animal reading possible). |
| KIN | scene | “I met Ecky that evening, he was very happy ; but just about all in.” | Acquainted with Ecky (named on Page 43 as Alexander, echo only). |
| SELF | scene | “I knew it by the way he laughed, and I too rolled about.” | Shares the joke physically (“rolled about”). |

### Page 49
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/0/1/0/0 · fixed present/past first-person verb forms = 3/6
- Page note: Past-tense with habitual present; the speaker is “a simple soul”, dazed, developing “a yen for Henry” at first introduction; closes with a Blake-style verse quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “I always feel a bit dazed on these occasions, and was so then.” | Habitually dazed “on these occasions”. |
| SELF | reflection | “I am a simple soul, and I must confess that I was rather thrilled.” | Self-description: simple; thrilled. |
| GENDER (weak) | scene | “I was developing a bit of a yen for Henry, though this was my first introduction to him.” | Attraction (“yen”) to a fascinating man at first meeting; a female reading is conventional, not conclusive. |
| KIN | scene | “this was my first introduction to him” | First meeting with Henry on this page's occasion. |
| SELF | scene | “And I was still alone ; I could hardly expect otherwise in the circumstances.” | Alone in the circumstances. |
| QUOTE-I (strong) | quotation | “I echoed the words of the poet :” | Introduces verse; its wording is the poet's. |

### Page 50
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/2/0/0/0 · fixed present/past first-person verb forms = 0/1
- Page note: Opens with a verse line; the speaker states a method of narration (“I begin at the beginning … and go straight through to the end”) and watches “wonderful hands” at work with strange pens over a will; one unmarked first-person stage quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | reflection | “I sat quite still ; neither in life nor letters will I consent to jump about. I begin at the beginning, even if you think it prosy of me to say so, and go straight through to the end.” | Writer's self-description of narrative method (“in … letters”), addressed to “you”. |
| ROLE | scene | “And the wonderful hands at the opposite side of the table were at work with a caseful of strange pens.” | Watches a penman at work over “the will” across a table. |
| QUOTE-I (moderate) | quotation | “To be born, or at any rate bred, in a handbag, whether it had handles or not, seems to me to display a contempt for the ordinary decencies of family life that reminds one of the worst excesses of the French Revolution.” | From general literary knowledge, a grande dame's speech in the 1895 comedy quoted on Pages 18/28/34; the “me” is Probable embedded quotation (unverified against a primary text in this run). |
| SELF | scene | “I wondered if I should succeed in hurting the girl. But think of her no more.” | Intends to hurt “the girl”. |
| SELF | reflection | “It is a marvellous gift, I always think.” | Admires the penman's gift. |

### Page 51
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 13/1/6/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; passing through a cricket village raising a hat; “another man’s work”; a favourite author on death; a slowed heartbeat; Whitman-like first-person lines at the close.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | scene | “As I was not staying, but only passing through, I raised my hat to the eleven that played All England for a thousand guineas” | Raises a hat: male convention of the period. |
| ROLE | reflection | “After all, I was doing another man’s work for him.” | Doing “another man’s work” (deputising); the phrase also implies the speaker is a man (weak). |
| HABIT | memory | “I began to remember what my favourite author had called him. He had called him lovely and soothing, and delicate. He had called him cool-enfolding and a dark mother.” | Favourite author's epithets for death (American free-verse poet, general literary knowledge): reading habit. |
| BODY | scene | “I sat on the grass, and counted a distinct ninety between each beat of my heart. I would have to go slow. Each beat, I saw, puffed out of my breast like purple smoke from an exhaust.” | Altered bodily state: very slow perceived heartbeat, visual hallucination. |
| QUOTE-I (moderate) | quotation | “I dance with the dancers and drink with the drinkers. The echoes ring with our indecent calls, I pick out some low person for my dearest friend.” | Closing first-person lines from the same poet; not the narrator's own statement. |

### Page 52
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/0/5/0/0 · fixed present/past first-person verb forms = 0/3
- Page note: Past-tense; a lost-innocence reflection; the speaker receives a young man, explains an “object”, gives him papers, coffee and Westphalian-ham sandwiches, and conducts an “interview”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “At that moment it seemed incredible that I had ever been an innocent child, gambolling among the daisies, and thinking, if I thought of it at all, that the grave would be as little as my bed.” | Self-image: innocence long lost to “the quicksands of crime”. |
| ROLE | scene | “I explained my object, and told him to sit down and make himself comfortable with the papers.” | Directs a young man to papers for a purpose. |
| FRAME | scene | “till the end of my interview, and even after” | The encounter is “my interview”. |
| HABIT | scene | “Coffee and sandwiches of Westphalian ham pleased him too obviously. Why cucumber sandwiches?” | Provides coffee and ham sandwiches (host). |

### Page 53
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/1/0/1 · fixed present/past first-person verb forms = 1/1
- Page note: Past-tense; the speaker is introduced to a drunk “well-fed swine” recognised as Sir Paul Trinder; “I am not good at faces”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “The old fellow’s face seemed vaguely familiar, though I am not good at faces.” | Self-description: poor at faces. |
| ROLE | scene | “He was obviously in drink, and none the worse for that : the better indeed for my purpose.” | Has a “purpose” served by the man's drunkenness. |
| KIN | scene | “this well-fed swine that had just been introduced to me” | Newly introduced to Sir Paul Trinder. |

### Page 54
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/2/0/1/0 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense; horticulture; a letter from Miss Doncaster sending “the old man” to take the speaker's advice and asking him to “pestle a poisoned poison”; smokes a Nestor.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (weak) | scene | “I was feeling about as good as man could feel that day.” | “as man could feel” — generic idiom, weakly male. |
| ROLE | reflection | “Green blood, as I considered before breakfast, I delighted to conserve.” | Horticulturist (“Everything horticultural … was lovely”). |
| ROLE | scene | “I received a letter from Miss Doncaster over the crumbs of toast and the last clear smear of marmalade, telling me that the old man would be coming to-day, on her advice to take mine.” | Gives advice professionally (“to take mine”); correspondent Miss Doncaster. |
| ROLE | scene | “To pestle a poisoned poison behind his crimson lights. That was a nice thing to ask of a comparative stranger.” | Asked, as a comparative stranger, to poison the old man. |
| HABIT | scene | “I lit a Nestor and considered her letter once more.” | Smokes Nestor cigarettes. |
| GENDER (weak) | scene | “I admit that she had stirred me strangely.” | Stirred by Miss Doncaster; attraction reading conventional. |

### Page 55
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 4/2/1/0/0 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense; a journey past the Old Mill at Bramley; first cigarette of the day; smells heard as a chord.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | memory | “I had groped for my first cigarette of the day, eyes hardly open, a few miles on.” | Smoker; travelling (“a few miles on”). |
| FRAME | memory | “The picture of the Old Mill at Bramley, with its medlar tree overhanging the water, its octagonal brick dovecot, and its sweet water grape vine, had not detained me the day before.” | Passed Bramley's Old Mill the day before. |
| BODY | reflection | “The two smells, of the medlar and the vine, had been the two notes of a chord, venetian red and peridot, that bit one ear gently and the other hard” | Synaesthetic perception of smells as sounds/colours (cf. Page 44 “Smells meant a lot to me”, echo only). |

### Page 56
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/2/1/1/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; a sleepless night of recapitulation; childhood at Mrs. Larkin's school with “uncanny powers”; a servant girl burns the sausages.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| BODY | scene | “Heaven knew I would have been in bed, had not my head been surcharged with too perilous a stuff for sleep. I spent those six hours in an agony of recapitulation.” | Six sleepless hours recapitulating. |
| SELF | memory | “Even as a tiny toddler, at old Mrs. Larkin’s school, when I was technically a mixed infant, I had shown signs of possessing these uncanny powers.” | Schooled as an infant at Mrs. Larkin's; claims “uncanny powers” (voyant and audient). |
| NAME | memory | “In fact Mrs. Larkin might have called me Clare, so both voyant and audient was I.” | Hypothetical nickname “Clare” (pun on clairvoyant/clairaudient); not a given name. |
| KIN | scene | “There was that silly girl of mine bursting into pang in the sausage, just like Pippa, as she always did.” | Keeps a servant girl (“that silly girl of mine”) who cooks sausages. |
| FRAME | scene | “For a long time I sat and mused, looking into vacancy across the table.” | Seated at a table, awaiting breakfast. |

### Page 57
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/1/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; “my people” knew the old Armadale Castle; knows nothing of boats; shares Westphalian ham while “he” reads of cruise ships.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “Some of my people had known the old Armadale Castle well enough, doubtless ; but that wasn’t the boat that went to South Africa.” | Family (“my people”) associated with Armadale Castle (a Skye seat and a liner's name; the page keeps both senses). |
| SELF | reflection | “I knew nothing at all about boats.” | Ignorance of boats. |
| HABIT | scene | “Over the Westphalian ham, which I contrived to share, he read bits of paper about Hilary and the Amazon” | Contrives to share “his” Westphalian ham (dependant at table). |
| KIN | scene | “Not that I really liked to think about meat, though we were alone again.” | Alone again with “him”. |

### Page 58
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 2/1/1/0/0 · fixed present/past first-person verb forms = 0/0
- Page note: Past-tense; the speaker's name is a month (“my name month”); Henry's third and fourth victims; a stranger talks Browning.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | scene | “Considering it was my name month, I wasn’t having too much luck.” | The speaker's name is the name of a month; the page's “Nuts in May” and “Be not a Freud” leave the month unstated. |
| KIN | scene | “Henry, though a bit on the spectacular side---to fly the viscera of his third, of the old family lawyer, at his small flagstaff, a little argued the exhibitionist---was sane enough.” | Judges Henry's third killing (old family lawyer). |
| KIN | scene | “Henry was in desperate case, and this other was short-sighted enough not to realise that I should care.” | Cares about Henry's fate. |
| SELF | scene | “this stranger, to judge by the over-vague conversation he began to force on me” | A stranger forces conversation on the speaker (who had also met “the agriculturist” and “the brats”). |

### Page 59
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 7/2/1/0/0 · fixed present/past first-person verb forms = 1/2
- Page note: Past-tense; lights a smoke (“a kea”); doses an old man with Gelsemium at breakfast; a detective-sergeant's visit; Trinder about; “divine Xenocrate”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | scene | “What was it I held in my fingers? Looked at in one way it could just be a kea. I would give the bird a phoenix chance. I lit a match, and the consequences soothed me.” | Smokes (the object is personified as a bird). |
| ROLE | scene | “I put, at petit déjeuner, the cast-iron old object on Gelsemium semper-virens.” | Doses an old man with gelsemium at breakfast (poisoner-host). |
| ROLE | memory | “By the by, I had a visit on that day from a detective-sergeant about a poor fellow who had died strangely.” | Visited by police about a strange death. |
| SELF | reflection | “My slight experience of detective-sergeants is that they have a manner ; but no plural.” | Little prior experience of police. |
| SELF | reflection | “It pleasured me, however, I must confess, to think that I was in a position, though the opportunity was unlikely, to entertain divine Xenocrate with an account of it all.” | Wishes to recount the affair to a woman styled “divine Xenocrate”. |

### Page 60
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/0/4/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; orders Charles to make a Lover's Delight; photographs the result of a killing from folding steps; Henry is “my peerless investigator”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “I ordered Charles to spare no expense in confecting that Sundae known as Lover’s Delight for my companion.” | Gives orders to a Charles (waiter/assistant) for a sundae (name as on Page 43, echo only). |
| ROLE (strong) | scene | “I climbed down from the short flight of folding steps upon which I had secured my inevitable heliographic record of success.” | Photographs (“heliographic record”) the scene of “success” from folding steps: a camera-user by habit (“inevitable”). |
| KIN | scene | “I gave the huddle farewell, and forbade Henry, my peerless investigator, to pursue the matter further.” | Henry is the speaker's investigator, under the speaker's orders. |
| SELF | scene | “I had sufficient knowledge to realise that I had succeeded.” | Claims the knowledge to judge success. |
| SELF | reflection | “I believed in letting a man have a bit in.” | Maxim about treating a man (companion). |

### Page 61
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 4/0/3/0/0 · fixed present/past first-person verb forms = 0/3
- Page note: Past-tense; the speaker's namesake is “the Great Lexicographer” (family usage); fear of ending at Broadmoor; a Surrey village of “William the Schoolman”; French verse.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | reflection | “I had always been proud of my namesake, the Great Lexicographer, as we, not unnaturally, called him in the family.” | The speaker shares a name with “the Great Lexicographer”, and the family phrase “not unnaturally” implies the shared name is the family's own (a surname reading); by general knowledge the Great Lexicographer is Dr Samuel Johnson. |
| SELF | reflection | “But I wondered if part of my life would not rather horribly reverse his. After all he had been born at Colney Hatch. But no, for the goal of my pilgrimage might easily make it Broadmoor ; I rather hated that” | Fears the “goal of my pilgrimage” may be Broadmoor (criminal lunatic asylum): self-awareness of criminal or insane course. |
| FRAME | scene | “William the Schoolman---how like an old war song!---was of that place, and, in spite of Rysbrach’s statues of the first Lord King, it was charming.” | Present location: the village of “William the Schoolman” (Doctor Invincibilis, “he had a razor”), with a Lord King monument — a Surrey village by the allusions. |
| FRAME | scene | “There I saw a hen and two sheep.” | Rural scene at the same place. |

### Page 62
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/2/2/0/2 · fixed present/past first-person verb forms = 1/3
- Page note: Past-tense; the speaker calls himself “a warrior”; touches a sleek cat; recalls the dead man's tale an hour before “they came to take him away”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (strong) | reflection | “Admittedly I was a warrior, but even I, surely, could be a warrior without being a bounder.” | Self-description as a warrior (soldier) and the male slang “bounder”. |
| ROLE | reflection | “Admittedly I was a warrior” | Military role claimed. |
| KIN | scene | “I stretched out my hand and touched a dime shape on the chair beside me ; a sleek cat that horribly exulted at the touch of my fingers.” | A cat beside the speaker. |
| KIN | memory | “how the dead man had told it me, just an hour before...they came to take him away” | Heard the dead man's tale an hour before he was taken away. |
| FRAME | scene | “And I was not sorry to dissociate the last of the gold from the silver, and wait upon events.” | Separates “gold” from “silver” (food on a plate, or coins) while waiting. |
| KIN | memory | “And then I thought of Jim’s uncle, Darius Brockley, and of the flimsy excuse the Vicar’s niece had given when she returned.” | Knows Jim, his uncle Darius Brockley and the Vicar's niece. |

### Page 63
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 9/0/3/0/0 · fixed present/past first-person verb forms = 5/0
- Page note: Present-tense; “my Babbie’s” hair; French verse; a female guest interested in Henry (who has a cap and is “tried out on the table”); sundae names.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| KIN | scene | “I cannot help, even with this supreme distraction, thinking of my Babbie’s---dare I say my Babbie’s---hair as I last saw it, tiger-coloured” | A beloved called “my Babbie” (tentatively possessive). |
| GENDER (weak) | scene | “thinking of my Babbie’s---dare I say my Babbie’s---hair” | Devotion to a woman's hair; conventional male reading, not conclusive. |
| KIN | scene | “Is it a foolish ecstasy to thrill when I see her long warm fingers taking off Henry’s cap and putting it on again, and trying him out on the table?” | “Henry” has a removable cap and is tried out on the table by the guest (an object such as a pen is one reading; a pet another). |
| HABIT | scene | “My dear guest accepts a Rainbow. I clamour for it, and it comes.” | Orders a sundae (“Rainbow”) for a female guest. |
| SELF | reflection | “I have always hated that these writers should be anonymous. What a tribe of them there has been, to be sure! But I have called them all by their names.” | Names the anonymous writers (of the menu titles): naming habit. |
| SELF | scene | “I must be besotted, for I think this amusing.” | Self-aware infatuation. |

### Page 64
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/3/1/0/0 · fixed present/past first-person verb forms = 0/1
- Page note: Past-tense retrospect from after “the last day”; family allegiance to the McLeod; total fealty to “him”; the Great Lexicographer mentioned.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | reflection | “Needless to say I didn’t know that that was the last day. Afterwards I found it terrible to look back” | Narrates from after “the last day”. |
| SELF | reflection | “My people had always owned allegiance to the McLeod of that ilk, among others.” | Family (“my people”) owed allegiance to the McLeod chief: Hebridean/Highland clan background. |
| KIN (strong) | reflection | “There was that in me which needed the exercise of fealty. To give all---as I had given all to him---was very bone of my bone.” | Total devotion to a male master/companion. |
| NAME | scene | “But until he told me about it to-day, I never knew that the Great Lexicographer had tasted Lotus with him.” | “Great Lexicographer” recurs (cf. Page 61 namesake, echo only); here no namesake claim, only that “he” told the speaker about him. |
| SELF | scene | “But that was too big for me.” | Finds “his” reading beyond comprehension. |

### Page 65
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/0/1/0/0 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; reads “Hardy’s exquisite production” and expects to “reap the harvest” while “Ruth would have little gleaning”; unmarked stage quotation; wants to strike “him”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “I started to read Hardy’s exquisite production, and every muscle of my brain was enthralled until I came to the end.” | Reads a document by “Hardy” (likened to a forger, “Jim the Penman”). |
| ROLE | scene | “There could be no slightest doubt. I would now be able to reap the harvest. And Ruth would have little gleaning.” | Expects to “reap the harvest” (inheritance reading) at Ruth's expense. |
| QUOTE-I (moderate) | quotation | “All women become like their mothers. That is their tragedy. No man does. That’s his.” | From general literary knowledge, lines in the 1895 comedy quoted elsewhere; the page then names “Jack’s question : is that clever?”, confirming a stage source. Not the speaker's self-statement. |
| SELF | scene | “I thought of her mother and laughed aloud.” | Laughs at Ruth's mother. |
| SELF | scene | “How, I wondered, did I strike him? I knew I should like to.” | Wishes to strike “him” (pun). |

### Page 66
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/3/2/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; faces “the old school colours” in a dish; schoolboy memories (the Head, fives courts, the Hall); cannot see whether “she” smiles.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | memory | “Green and white and rose, grit, wisdom and reliability, the find old Head, as we called him, had quipped it.” | Schooled under a male “Head” (source spelling “find”): a boys'-school reading in the period register. |
| SELF | memory | “I remembered the place of my initiation into so much that was glowing and splendid ; I remembered the clanging fives courts, and the solemn old Hall, hung round with” | Old school with fives courts and a Hall (page ends mid-sentence). |
| BODY | scene | ““I don’t call that very terrible,” she was saying, and I wished I could see whether she were smiling or not as she said it.” | Cannot see the woman's face (position or eyesight). |
| SELF | reflection | “Could it be thought morbid of me, I wondered, to sentimentalise a little as I sat and faced the old school colours frozen there before me?” | Sentimental about school colours seen in a frozen dish. |

### Page 67
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/0/6/0/1 · fixed present/past first-person verb forms = 0/4
- Page note: Opens mid-sentence (school Hall hung with Beardsley and Rops); birthplace given by three allusions; first-person Whitman-like lines; “another ration of my herb of grace”; addresses “you all”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | memory | “I took the first blink of the light at the place of the Whympers. Mrs. Allingham painted the fishshop, I remembered, and the author of the Land of Mist played cricket for it till he went up the hill.” | Birthplace described by allusion (the Whympers; a fish-shop painted by Mrs. Allingham; a cricket-playing author of The Land of Mist); not resolved here. |
| QUOTE-I (moderate) | quotation | “I too had been struck from the float for ever held in solution, I too had received identity by my body, that I knew was of my body, and what I should be I knew I should be of my body.” | Adapted first-person lines of the American free-verse poet (general literary knowledge); the speaker applies them to his/her own birth (“I too”), so the layer is quotation used self-referentially. |
| HABIT | reflection | “Ought I to allow myself another ration of my herb of grace, and sheerly rejoice, or should I merely weep?” | Takes rationed “herb of grace” (rue; a drug reading is available, cf. Page 3 “ration”). |
| SELF | reflection | “though celebration was one of my specialties” | Self-description: a celebrator. |
| FRAME | reflection | “and you all know by this time the result of that” | Addresses a plural audience (“you all”). |
| GENDER (moderate) | memory | “ringing with the gloat curses of the Head, as we called him, lubriciously gasping in the grip of ether” | Male Head of the speaker's school (boys'-school reading, moderate). |

### Page 68
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/0/3/0/1 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; a chapel fire “here” in 1906; whistles in a frugal bath; a myopic stranger who eavesdropped at “my last crucial meeting with the old man”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | reflection | “how often had I not caught myself whistling Alexander’s Ragtime Wedding Feast in my frugal bath” | Whistles in the bath; frugal habits. |
| KIN | scene | “I felt that Henry was about all I could hope to cope with, or with whom, if you like, I could hope to cope.” | Henry is a handful; addresses “you”. |
| FRAME | scene | “Surely this has eavesdropped at my last crucial meeting with the old man.” | Had a “last crucial meeting with the old man”, apparently overheard. |
| FRAME | scene | “that was, no tragedy comparable with the fire here in the Latham Chapel in 1906” | “here” has a Latham Chapel that burned in 1906 (location cue). |

### Page 69
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 15/0/2/0/5 · fixed present/past first-person verb forms = 1/10
- Page note: Past-tense; waking from a “waking dream”; boyhood collections (eggs, bus tickets); has watched “a poor old man done slowly to death”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| BODY | scene | “I came out of my waking dream with temples moist and tongue most damnably dry.” | Physical after-effects of a waking dream (drug reading available). |
| SELF | reflection | “I had to believe myself, for I had never previously deceived myself.” | Claims never to have deceived himself/herself. |
| FRAME | scene | “Yes, I cam to myself, if you must know, when yon same star, that’s westward from the pole, had made his course to illume that part of heaven where now it burns.” | Addresses “you”; time given by adapted stage verse; “cam” is the source spelling. |
| GENDER (weak) | memory | “When I was ten I had messily collected eggs. When I was twelve I had collected bus tickets” | Boyhood-coded collecting hobbies (birds' eggs, bus tickets) — weak gender cue. |
| ROLE | scene | “I had seen every minute of it. I had seen a poor old man done slowly to death before my eyes.” | Eyewitness to the slow killing of an old man. |

### Page 70
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/4/4/0/0 · fixed present/past first-person verb forms = 1/6
- Page note: Past-tense; London (Eros / Queen's Hall) recalled; has written down “all I knew” to be posted; “he” once babbled at the speaker's arthritic knee; fear of being done in.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “Rather I intended to finish what I had begun. The girl would find it in the morning, franked, and all ready to go upon its way. I had told all I knew, and felt very tired.” | Has written a full account to be posted; “the girl” (servant) will find it. |
| BODY | memory | “when he had babbled at me knee, the arthritic one” | Arthritic knee (age); “me knee” is the source form. |
| KIN | memory | “relying on our old association, when he had babbled at me knee” | “He” was a child at the speaker's knee: the speaker is of the older generation to him (nurse/parent/tutor relation unresolved). |
| SELF | scene | “Or would he simply try to do me in?” | Fears being killed by “him”. |
| FRAME | reflection | “It flashed through my mind that the place between Eros and the Queen’s Hall had horribly changed since Orpen painted it in 1912” | Knows London's West End over twenty years. |

### Page 71
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/4/2/0/1 · fixed present/past first-person verb forms = 0/7
- Page note: Past-tense; a poison figured as “that religious fellow’s head drapery” failing; “Spartan mother”; May; Henry climbs over the speaker at tea; Elsie's coastguard.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “But next day that religious fellow’s head drapery, if I might thus unscientifically express myself, showed signs, it seemed to me, after that initial success, of failing.” | Administers a plant poison (monk's-hood, by the riddle) and apologises for an “unscientific” expression: a scientific self-image. |
| GENDER (weak) | reflection | “Why should I not play the Spartan mother with emotion, be the Lucius Junius Brutus of my kind?” | Adopts a female (Spartan mother) and a male (Brutus) exemplar; “of my kind” leaves sex open. |
| KIN | scene | “I felt that I was letting May down.” | Obligation to “May” (also “I thought of May.” on the same page). |
| KIN | scene | “Henry, before our tea of anchovy toast and various hot dishes (I was never a stinter) riotously displayed himself all over me. He hit me once full in the eye” | Henry romps all over the speaker and hits the speaker's eye; the speaker is a generous host (“never a stinter”). |
| HABIT | scene | “our tea of anchovy toast and various hot dishes (I was never a stinter)” | Lavish tea; hospitality. |

### Page 72
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/2/3/0/1 · fixed present/past first-person verb forms = 1/5
- Page note: Past-tense; leaving “old Medehamstede”; pale lips and claret; Paris memory (Pasquier); “my short stories”; a magazine.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “Of course I was sorry to say good-bye to old Medehamstede ; but it was pleasant to sit down and to really find myself alone at last.” | Departing Medehamstede (an old name for Peterborough) and now alone. |
| GENDER (weak) | scene | “I felt that my lips were paler than I liked ; but a touch of Pasquier’s claret soon put me right.” | Concern for lip colour, remedied by “claret” (wine or lipstick): feminine-register reading possible, not conclusive. |
| KIN | memory | “Dear old Pasquier, I had come across him in Paris, at that little place in the Rue de la Harpe” | Paris acquaintance (cf. Page 31 Paris night, echo only). |
| ROLE | reflection | “The embrace in my short stories---and my life was all short stories, I had come to think---occurred in the first few words. And afterwards the plot.” | “my short stories”: a writer of short fiction, or a life of brief affairs; both readings kept. |
| SELF | reflection | “I was all for love ; but fading out on an embrace never appealed to me.” | Self-description in love. |
| HABIT | scene | “I opened a magazine and looked hastily through the last paragraphs of the short stories.” | Reads magazine fiction endings first. |

### Page 73
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 3/1/4/0/1 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; the speaker's given name is a famous painter's surname (“The Mumpers”); an artist; “the stuff”; initiation in Marseille; a quiet country town.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | reflection | “After all, my given name was world-famous as the inherited one of a bold, subtle and delightful painter. I was, perhaps, unreasonably proud of that ; took a sort of proprietary interest in “The Mumpers.”” | Given name = surname of the painter of “The Mumpers” (by general art knowledge, Augustus John); the page adds “Hamlet’s one” and “Runymede” as further hints toward the same name. |
| ROLE | scene | “All the artist in me flared up.” | Self-described artist. |
| HABIT | scene | “I rather relished my sandwich. But food and drink were so bad for the stuff.” | Takes “the stuff” (drug), impaired by food and drink. |
| FRAME | memory | “I remembered the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms hung round with” | Initiated (into the stuff, by context) in secret rooms behind the old Port at Marseille (page ends mid-sentence). |
| FRAME | scene | “But that was far away, and instead was a quiet country town, gabled and venerable, unmodernised and unambitious, with a river, a Tudor ruin, a park of deer, heather commons” | Present setting: a quiet gabled country town with river, Tudor ruin, deer park, heather commons and woods. |
| QUOTE-I (moderate) | quotation | “O the orator’s joys! O trieste, trieste etait mon ame, to inflate the chest, to roll the thunder of the voice out from the ribs and throat a cause, a cause d’une femme.” | Borrowed exclamations (American poet; French verse); not a self-statement. |

### Page 74
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 3/1/2/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Opens mid-sentence (school photographs, the Head); failing eyes; a husky-voiced woman and an old man discuss Goya reproductions from Leningrad.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | memory | “photographs of young and laughing athletes, lads who had profited and gone on, and ringing with those words of the Head, as we called him” | Boys'-school memory (lads, a male Head). |
| BODY | scene | “my wretched eyes that could not tell me the truth, for instance, about that Goya reproduction” | Failing eyesight. |
| GENDER (weak) | reflection | “To love her would be a liberal, no, a communist education.” | Contemplates loving the husky-voiced woman; conventional male reading. |
| FRAME | scene | ““Will anyone know about them?” that husky miracle of a voice was asking, and I thought, not for the first time, that it would have caresses for all, a golden impartiality.” | Overhears the husky-voiced woman (and “the old man”) at close quarters. |

### Page 75
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/1/3/0/0 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; alone among marigolds; “those two other flowers” to win “the girl”; Gerard's Herball; cannot read documents; smokes “Indian tobacco”; addresses “you”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | scene | “Thinking kindly of those two other flowers, which I felt almost certain now would win me the girl I felt I could love, I exulted.” | Plans to win “the girl” by means of two “flowers”: male-suitor reading in the period register. |
| ROLE | scene | “I saw to it that I should be for a moment alone among the marigolds.” | Gardener among marigolds (Calendula per Gerard). |
| HABIT | reflection | “Dear old Gerard, he said it was called Calendula as it is to be seene to flower in the calends of almost everie month.” | Reads Gerard's Herball. |
| BODY | scene | “I turned the strong searchlights of my eyes upon the orange tinted documents. But I could not read them. My eyes, or something, were not good enough.” | Cannot read documents (eyes or intoxication). |
| HABIT | reflection | “You would have noticed my oriental preference when I smoke, and would not have been surprised that my Indian tobacco, after a scant four-and-twenty hours, was doing excellent work.” | Smokes with an “oriental preference”; “Indian tobacco” (a name of Lobelia inflata) is “doing excellent work” after 24 hours; addresses “you”. |
| SELF | reflection | “And yet I was not among those who attempt, ek parergou, to confound ephphatha with epea pteroenta.” | Greek learning displayed. |

### Page 76
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/2/0/0/1 · fixed present/past first-person verb forms = 1/4
- Page note: Past-tense; recalls Lord Pentarry and his minion; horticultural metaphors; “I am not that type”; Henry quoted.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “And then arrived the blinding realisation that if I did not do the thing myself---and I am not that type---I would be merely robbing a whirlwind to reap a scorpion.” | Self-description: not the type to “do the thing” personally. |
| ROLE | scene | “Young women are green : I spoke horticulturally. My metaphor was drawn from fruits.” | Horticultural idiom; speaks of young women's immaturity. |
| KIN | memory | “I could not help recalling old Lord Pentarry and his minion.” | Acquaintance with Lord Pentarry (a Scottish nobleman) and his minion. |
| KIN | scene | “Those little golden escapes, those logical thoughts, came on me like stars upon some gloomy grove, as Henry said.” | Quotes Henry's phrase. |

### Page 77
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 7/4/2/0/0 · fixed present/past first-person verb forms = 0/3
- Page note: Past-tense; uses a “compact”; “it was my first”; touched the victim's bony ankles; Henry's third wife's aunt; the speaker's own killing that day.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| GENDER (moderate) | scene | “Compact, they call it ; but when I used it, I was feeling anything but so.” | Uses a compact (powder compact in the ordinary 1930s sense): feminine-register object; alternative sense (a compact/agreement) is weaker in context. |
| ROLE (strong) | scene | “Don’t think me squeamish ; it was my first.” | “my first” (killing, by the page's context); addresses the reader. |
| ROLE (strong) | scene | “For the other, my own, though it was understandable, there was perhaps no utter warrant.” | Owns a killing that day (“the other, my own”) alongside the public killing of Perceval. |
| BODY | scene | “The last little contact with the bony ankles, so warm and so soon, if Nature’s great force were to do its work, to be so cold, had touched me, I confess it.” | Touched the victim's ankles; confesses feeling. |
| KIN | scene | “it took me a few minutes to visualise Henry’s predicament with the detached calm which it deserved. That old aunt of his third wife had turned up again.” | Follows Henry's predicament (third wife's aunt). |
| SELF | reflection | “But I had never been strong on politics.” | Self-description: not political. |

### Page 78
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/1/1/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; a man hands the speaker “the new instrument”; an unmarked stage quotation about a diary; a dying woman's wishes guided by a falser hand; Henry quoted on forgetting.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “He handed me the new instrument, and stood half in furtive assurance and half, I thought, in fear. I felt I could afford to be suave.” | Receives “the new instrument” from a fearful subordinate; superior position. |
| QUOTE-I (moderate) | quotation | “If you would care to verify the incident, pray do so. I never travel without my diary. One should always have something sensational to read in the train.” | From general literary knowledge, a young woman's lines in the 1895 comedy quoted on other pages; Probable embedded quotation, not the speaker's habit. |
| ROLE | scene | “But this memorial of, as I thought, a soon to be dead woman’s silly wishes, now cleverly guided a little, by a stranger if falser hand, was even more so.” | Handles a document of a soon-to-be-dead woman's wishes altered by “a stranger if falser hand”. |
| KIN | scene | “must, as Henry said, learn the hateful art, how to forget. Yes, I would have to learn that.” | Henry quotes verse to the speaker. |

### Page 79
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/3/3/0/0 · fixed present/past first-person verb forms = 0/6
- Page note: Past-tense; “my friend Sandy” who will fetch grouse; “made love to Flora again in the back parts”; “took Bob Martin in completely”; family hair rules.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SPECIES (moderate) | scene | “next day he would be allowed to fetch back Lagopus Scoticus, whom I knew well, and he hadn’t been allowed to do that for such a long time” | Friend Sandy will be allowed to “fetch back” red grouse (Lagopus scoticus): a gun-dog reading; alternative: a sportsman's shooting season. |
| SPECIES (moderate) | scene | “I made love to Flora again in the back parts ; the result was satisfactory enough.” | Repeats Page 22's Flora courtship “in the back parts” (of a house or garden). |
| SPECIES (moderate) | scene | “I was feeling quite at my best, but I took Bob Martin in completely. After all he liked me to, and he was always right.” | Takes “Bob Martin” because “he” likes it: by general knowledge a proprietary dog-conditioning powder; alternative: deceives a man named Bob Martin. |
| KIN | scene | “It was that day my friend Sandy told me he was sure he wouldn’t sleep all night.” | Friend named Sandy. |
| BODY | scene | “there was something wrong, something disjoined about my very front” | Something “disjoined” about the speaker's “front”. |
| KIN | reflection | “she wore her hair in a cluster of little sly curls, a thing which in our family emphatically was not done” | Family rules about hair/curls (“our family”). |
| SELF | scene | “But I had come to the conclusion that I loathed her ; she kept colouring up.” | Loathes “her”. |

### Page 80
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/6/0/0 · fixed present/past first-person verb forms = 1/0
- Page note: Past-tense; hosts Sir Paul at “my little home” with cellar, library and bottled worms; “exhibit aconitum” with sherry; Henry has a “slack ear”; May.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “I wanted to do my best for this hopeful newcomer. My cellar, my library, my curious collection of bottled worms ; all should be at his disposition.” | Householder with a cellar, library and a collection of bottled worms (naturalist/physician register). |
| ROLE | speech | ““You do infinite honour to my little home, Sir Paul,” I said.” | The speaker's own direct speech, as host, welcoming Sir Paul to “my little home” (host role; Sir Paul's name, not the speaker's). |
| ROLE (strong) | scene | “Determining first to exhibit aconitum, I asked him to take a preliminary glass of sherry. Fleming’s tincture might, and indeed has been, mistaken for this.” | “Exhibit” (medical usage) aconite; knows Fleming's tincture: medically literate poisoner. |
| SELF | reflection | “I am not incautious.” | Self-description: cautious (present tense). |
| KIN | scene | “And at the same time, of course, I wanted to do my best for May.” | Obligation to May. |
| KIN | scene | “I somewhat foolishly said to Henry, who gave a slack ear to me” | Henry present, inattentive (“slack ear”). |

### Page 81
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/1/0/0 · fixed present/past first-person verb forms = 1/2
- Page note: Past-tense; the speaker pushes a man (“the victim”) out of a window after pulling up his socks; cannot decode his last words; “I was no detective”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE (strong) | scene | “I pulled up his socks for him, and heaved outward with all my strength. The window was no more dark. The fool, with any luck, was dead.” | Commits a killing by defenestration (strength needed: “all my strength”). |
| ROLE | reflection | “No, I could make nothing of that. But, thank goodness, I was no detective.” | Self-description: not a detective; cannot decode “Quails and Arty and Fakes”. |
| FRAME | scene | “The victim, for that I must now reluctantly call him, blocked all the sweet air from the window.” | Reluctant to call the man “victim”: a first-time or squeamish killer register. |
| HABIT | scene | “A babbled o’ green fields (sorry, even in retrospect the habit is catching)” | Habit of quotation (“the habit is catching”), with a Shakespearean deathbed tag; apologises to the reader. |

### Page 82
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 13/2/3/0/0 · fixed present/past first-person verb forms = 1/9
- Page note: Past-tense (with present asides); a dog Bartholomew paws the speaker's ankles; “the third dog I had had in London”; Lapsang; addresses “you” about Henry; the Poet Laureate on Cain.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SPECIES (moderate) | scene | “Bartholomew pawed my ankles even, but I am not superstitious, to ladder danger, desiring sweet biscuits. They were so bad for him. He was the third dog I had had in London.” | Owner of a succession of London dogs; Bartholomew paws the speaker's ankles “to ladder danger” (stockings implied — see GENDER). |
| GENDER (moderate) | scene | “Bartholomew pawed my ankles even, but I am not superstitious, to ladder danger” | A dog's paws risk laddering the speaker's stockings: a feminine-register reading in a 1934 setting (men's socks do not “ladder”); not conclusive. |
| KIN | reflection | “It was the first dog I noticed, and at the very beginning. You might have thought it strange for me to say these things, but you never knew Henry.” | Dogs numbered “first … third” as life markers; addresses a “you” who never knew Henry (Henry is past: “knew”). |
| HABIT | scene | “gazing at the steaming Lapsang before me, I became lost in reverie” | Drinks Lapsang souchong tea. |
| ROLE | scene | “I had looked upon carnal, bloody and unnatural acts.” | Witness (not stated actor) of violent acts; Hamlet's closing phrase. |
| BODY | scene | “I felt as if great asses of mice were pressing down on my head, with all the cold weight of my certainty.” | Head-pressure sensation; “asses of mice” (cf. Page 88 “mice were dancing on my little slab”, echo only). |

### Page 83
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 4/3/1/0/0 · fixed present/past first-person verb forms = 1/1
- Page note: Past-tense; a flower-seller in a London café/restaurant; English identity queried (“For I was, was I not?”); wants to learn Spanish; a sign brings Henry “cat-like”; an old man and a daughter-like companion.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “Oh, to be in England ; how unquotable he had become. For I was, was I not? I must learn Spanish one of these days, only for that slow sweet name’s sake.” | Affirms being in England (with a doubt); wishes to learn Spanish for a name's sake (the “slow sweet name” unresolved). |
| KIN | scene | “I paused to pass my tongue over the dew distilled by the red rose, the sole survivor, and made a sign which brought Henry cat-like to me over the floor.” | Henry answers a sign “cat-like … over the floor” (a pet-like or servant-like movement; also the speaker tongues dew from a rose). |
| SPECIES (weak) | scene | “I paused to pass my tongue over the dew distilled by the red rose” | Licks dew from a flower: animal-coded gesture, but an affected human one is available. |
| FRAME | scene | “The hoarse newsboys with their shouting of the late night final, as of accomplished mal de mer, disturbed me a little.” | Urban evening setting (late-night newspaper final). |
| KIN | scene | “Here the old man dropped some metallic object and his companion retrieved it with daughterly swiftness.” | Observes “the old man” and a daughter-like companion nearby. |

### Page 84
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 8/3/0/0/0 · fixed present/past first-person verb forms = 8/0
- Page note: Present-tense; wishes “she” would explain why “the deceased wished us to know each other”; watches Barbara (yellow one-piece, tawny curls, bronze legs) by a pool; Alistair and his mother.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “I wish she would tell me more. I wish she would give me some hint as to why the deceased wished us to know each other.” | Introduced to a woman at a dead person's wish; present tense. |
| GENDER (weak) | scene | “The tawny curls of her are springes to catch woodcocks, and more than woodcocks. She waves a towel capriciously, take it or leave it, at me.” | Barbara's curls as snares and a towel waved at the speaker: an attraction cue toward a girl; conventional male reading, not conclusive. |
| KIN | scene | “Auroral imbibitious have set Alistair on young uncertain feet once more, and he’s handsomely taken the Dagenham bus en route for the converted oast-house where his mother lives.” | Knows Alistair (a young drinker) and his mother's oast-house home. |
| SELF | scene | “Sitting here, stung by those wild gold waspish eyes, I wonder terribly. I wonder dreadfully. I do think it is a pity.” | Unsettled by the woman's “wild gold waspish eyes” (cf. Page 20 “golden eyes”, echo only). |
| SELF | reflection | “What would I do now, if the other leaned across and said what the blind sailor said?” | Imagines a declaration from “the other”. |

### Page 85
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/1/3/0/0 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense retrospect at the end of “all the weary business”; schoolboy nickname puns on Kipling's “whiskified objectionable”; drives Henry home; an unlimited supply of “the stuff”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | memory | “Often as a schoolboy they had guyed my name to a whiskified objectionable one. Whiskified objectionable was Kipling. And I blubbed with my face in the mackintoshes. But I thanked heaven that their childish jibe was true. I was still going strong.” | Schoolboy nickname derived from the speaker's name; the page glosses the key phrase as Kipling's (by general knowledge the “whiskified objectionable” figure in a Kipling school story is a drunken-sounding name); the name is not stated. |
| GENDER (strong) | memory | “Often as a schoolboy they had guyed my name” | “as a schoolboy” — explicit: the speaker was a boy. |
| SELF | reflection | “I had, it occurred to me, been something of an automaton.” | Self-description: automaton-like. |
| FRAME | reflection | “But wasn’t I thrusting my head, when bent on such a business in this street, into the twin mouths of two lions, of Mycroft’s brother and of the pale but multitudinous Blake?” | In a street associated with the great consulting detective's brother's brother (i.e. the fictional sleuth) and with a Blake: detective-fiction setting (street unresolved). |
| KIN | scene | “I put Henry’s keenness a few inches below the withered salt-cellar. I drove Henry home, and left him.” | Handles Henry's “keenness” at table and drives Henry home: Henry as an object or a passenger (both readings kept). |
| HABIT | scene | “A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever.” | Unlimited “stuff” (drug) now available; a dog mourning next door. |
| ROLE | reflection | “The murderer that is to be hung next day, how does he sleep? I only knew that all the weary business was ended.” | Self-comparison to a condemned murderer at the end of the business. |

### Page 86
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/5/0/1 · fixed present/past first-person verb forms = 2/3
- Page note: Past-tense with present asides; employs “Caroline Jasmine” for “my guest”/“my patient”; a “tool I have used, and shall use again”; Mithradates inoculation; a “ravishing correspondent”; opens a verse quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE (strong) | scene | “That should be, I thought, a consolation for my patient.” | Calls the guest “my patient”: medical self-positioning. |
| ROLE | reflection | “Just because a tool I have used, and shall use again, turned, as it were, under my hand last week and said it?” | A human “tool” used and to be used again (present tense): manipulator of persons. |
| KIN | scene | “Next day I let Caroline Jasmine---what a name!---do her very damnedest for my guest.” | Sets “Caroline Jasmine” to work on a male guest (“What a man!”). |
| ROLE | reflection | “Surely such a confirmed old tub-thumper would not have had the wit to think out the Mithradates inoculation for himself, and put it into practice?” | Thinks in toxicological terms (mithridatism) about a poison victim's resistance. |
| KIN | scene | “Also my ravishing correspondent would have told me.” | A “ravishing” female correspondent (cf. Page 54 Miss Doncaster's letter, echo only). |
| QUOTE-I (strong) | quotation | “I found myself thinking with a strange weakness of the poet’s lines :” | Introduces a verse quotation; the page ends inside the verse (the quotation is broken by the page end — no adjacency asserted here). |

### Page 87
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 4/1/0/1/0 · fixed present/past first-person verb forms = 3/0
- Page note: Opens with the verse tail “Of the old bold mate of Henry Morgan”; present-tense scene by “the little bay”; a Byzantine-beauty guest, Sanders, the dead man's letter.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| QUOTE-I (strong) | quotation | “Of the old bold mate of Henry Morgan.” | Verse tail (the “Henry” here is Henry Morgan of the poem, not the speaker's Henry). |
| FRAME | scene | “My guest has, I think, a Byzantine beauty, as of a golden snake. Is she, or is she not, a little pale about the Gills?” | Present tense; a female guest. |
| KIN | scene | “I follow his gaze and see, as Henry saw when he was at home in Woodstock, twisted trees in front of the thick-windowed little house” | Henry once “at home in Woodstock”; a bayside house. |
| KIN | scene | “She has let me see the original of the dead man’s letter. It is funny, it is rather fearful, to feel a wet skeleton hand putting hers into mine.” | Given the dead man's original letter; the dead man “puts” her hand into the speaker's (a bequest-introduction, cf. Page 84 “the deceased wished us to know each other”, echo only). |
| GENDER (weak) | scene | “My guest has, I think, a Byzantine beauty, as of a golden snake.” | Appraises a woman's beauty; conventional male reading, not conclusive. |

### Page 88
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 11/0/1/0/0 · fixed present/past first-person verb forms = 0/9
- Page note: Past-tense; listens to “him” (stepson, third son); St. Wigbert's day and “Augustus … a chubby lad”; “a lot of good Tate”; a couple's first quarrel about distemper; “my little slab”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SPECIES (moderate) | scene | “I did not entirely understand ; but I had a lot of good Tate.” | Consoled by sugar (“Tate”, cf. Page 48) when not understanding: pet/child reading; adult sweet-tooth alternative. |
| SPECIES (weak) | scene | “I don’t know why, but I felt that mice were dancing on my little slab.” | “my little slab” (a sleeping-slab or a tombstone; cf. Page 82 “asses of mice … on my head”). |
| NAME | memory | “It was St. Wigbert’s day, I was told, and Augustus, I remembered, was a chubby lad. I was getting quite clever in that way.” | Day-date cue (St. Wigbert's day, 13 August by general calendar knowledge) and a chubby lad “Augustus” recalled; no self-naming. |
| KIN | scene | “I had got a little sick, too, of the way they went on ; like that Tom and Flora’s Jasmine.” | Knows Tom, Flora and Jasmine (named cats/people on Pages 22/46/79, echo only). |
| SELF | scene | “I always liked to listen to him.” | Attached listener to “him”. |
| SELF | scene | “Yet I knew they’d get over that. I had.” | Has got over a first quarrel of his/her own. |

### Page 89
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/0/2/0/0 · fixed present/past first-person verb forms = 0/2
- Page note: Past-tense; a moor, collops and Spey Royal; “I would give the rogue a chance”; a forger whose “signatures were his business”; the speaker's “panache” beneath the lips.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| HABIT | reflection | “Personally, as far as my stomach went, I could not love the deer so much, loved I not on a moor, with concomitant Spey Royal to drown the taste.” | Dislikes venison unless on a moor with Spey Royal whisky. |
| ROLE (strong) | speech | ““Have you a good memory?” I asked. “Intermittent but long,” he answered. That signed his death warrant. Well, signatures were his business.” | The speaker's own question seals a forger's death warrant: judge-and-executioner stance. |
| GENDER (moderate) | scene | “I also had flaunted the panache---it lay at that moment beneath my lips---to the public without ever having been satisfied with it.” | A “panache” (plume) beneath the lips = a moustache reading (male); a literal feather in a dish is the alternative. |
| FRAME | scene | “The gold was being cleared out of the light ; the remaining silver was, how shall I say?, unsatisfactory.” | Gold/silver cleared from the light (cf. Page 62 “dissociate the last of the gold from the silver”, echo only). |
| SELF | reflection | “But even a momentary separation from anyone to whom one has just been introduced is almost unbearable.” | Maxim on new acquaintance (cf. Page 53 introduction, echo only). |

### Page 90
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/2/2/0/1 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; a soigné restaurant with glacial parquet; an old gentleman with a deer-stalker; a distant dog's howling; Whistler's jibe to Oscar taken personally; endeavour “in the future”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | reflection | “You will, Oscar, you will. Whistler’s jibe I had always taken personally.” | Takes Whistler's “You will, Oscar, you will” personally: either the speaker is an Oscar, or the speaker identifies with a wit who steals others' phrases; both readings kept. |
| SELF | reflection | “Was all my endeavour to be in the future? Would I never do anything in the present? It all seemed so fatuous.” | Self-doubt about acting rather than planning. |
| FRAME | scene | “I considered within myself what such an obvious hermit could be doing among the brilliant lights of this notoriously soigné place.” | Setting: a fashionable, notoriously soigné restaurant with glacial parquet. |
| HABIT | scene | “Gathering a fungus in the other golden ruin before me” | Eats (a mushroom in a dish). |
| SPECIES (weak) | scene | “A dog was patently sorrowing in the distance. The two had their heads close together. The poor brute’s howling bothered me, and I was glad when it ceased.” | Disturbed by a dog's howling (cf. Page 85 “A dog barked and mourned from the next room”, echo only). |

### Page 91
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 10/1/4/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; the speaker's name is that of Newbolt's admiral and Shakespeare's sergeant; student nickname “the Smiler with the Knife”; capitalises the third letter; the “Blue Rocket” poison; a Black Museum with Cadaver Charlie's eyeball.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | memory | “In my youth I had been worried that I bore the same name as Newbolt’s admiral and Shakespeare’s sergeant, and it had irked me when, in my student days, I had been known as the Smiler with the Knife. Afterwards I found it better in practice to capitalise my third letter.” | Name shared by Newbolt's admiral and Shakespeare's sergeant; third letter capitalised (a Mac/Mc-type surname by the clue's logic); student nickname “the Smiler with the Knife” (a Chaucer phrase). |
| ROLE (strong) | scene | “The Blue Rocket was still going down next day ; in fact, I knew too much to let it go up. It even seemed to be succeeding.” | Administers “the Blue Rocket” (a folk name of aconite) with expert knowledge. |
| ROLE | reflection | “The snowy-banded, dilettante, delicate-handed? At least I was the last. I would not say at last I was the least.” | Claims to be “delicate-handed” (a Tennyson epithet for a priest): fine manual skill. |
| HABIT | scene | “I tried to interest him in my little Black Museum, and indeed elicited a frisson with the preserved eyeball of the well-known and respected Cadaver Charlie.” | Keeps a private “Black Museum” of crime relics. |
| KIN | scene | “It looked, though, as if Henry had been playing about with this exhibit. I would have to take steps.” | Henry tampers with the exhibit; the speaker will discipline him. |

### Page 92
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/4/0/1 · fixed present/past first-person verb forms = 0/3
- Page note: Past-tense; indulgence now versus earlier days; oysters; a great aunt's bombazine knee and nursery stories; a watch as mentor; closes with a verse quotation.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| SELF | reflection | “My earlier days had been so different. There hadn’t been the comfort, the sense of indulgence, or of adventure, that there was now.” | Earlier life poorer in comfort and adventure. |
| KIN | memory | “Cascading down the bombazine of my great aunt’s knee, what futility! When all her desire had been to give me a lap.” | Childhood with a great aunt (bombazine = mourning dress) who wanted the speaker on her lap: child or small pet reading. |
| SPECIES (weak) | memory | “When all her desire had been to give me a lap. What frustration of her, and incidentally of myself, when to be nursed by her and to submit to her stories had meant access to that secret caddis-hoard of Devona or of minty humbugs.” | Nursed on a lap for access to sweets: a child's memory in the plain reading; lap-animal reading available. |
| HABIT | scene | “I bit into the last of the oysters and someone carried away the shells.” | Eats oysters (served). |
| BODY | scene | “My eyes had groped foolishly at the barren moon of the near-by clock, and then fallen away. My watch must be my mentor.” | Weak eyes cannot read a clock; relies on a watch (cf. Pages 74/75 eyes, echo only). |
| QUOTE-I (strong) | quotation | “Yet now my heart leaps, O beloved!” | Verse “my” belongs to the quoted poem. |

### Page 93
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 5/1/3/0/0 · fixed present/past first-person verb forms = 1/4
- Page note: Opens with a verse tail (“I’m dying to-night”); past-tense; two literary tags; an aching head with “Bunny and Perry” debating; suspects “the erstwhile cleanser of my old headgear” and “the other”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| QUOTE-I (strong) | quotation | “But M’Cullough he died in the sixties, and---well,
                I’m dying to-night. . . .” | Verse tail: “I’m dying” is the poem's speaker, not the narrator. |
| BODY | scene | “I knew, after arguing it out from one side of my aching head to another---those little Bunny and Perry, Pro and Con, had been at it hammer and tongs on the centre court between the two lobes of my brain” | Aching head; internal debate personified as tennis players (cf. Page 97, echo only). |
| ROLE | reflection | “that if I had no tangible proof against the erstwhile cleanser of my old headgear, I had merely a thistledown of semi-conviction against the other.” | Weighs proof against two suspects, one a former hat-cleaner (the speaker owns “old headgear”): investigator stance. |
| HABIT | reflection | “Had not the author of Wails of a Tayside Inn said of them that they were the living poems and that all the rest were dead?” | Literary allusion habit (a comic misnaming of the Longfellow title). |
| SELF | reflection | “Anyway their hour had come and was now over ; just but emphatically over, and I could not be sorry.” | Unregretful at the ending of “their hour”. |

### Page 94
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 9/2/3/0/1 · fixed present/past first-person verb forms = 0/0
- Page note: Past-tense; sees “my own name through the window, printed there in great letters”; a last night of farm labour; Colonel Anthony commemorated; Henry waiting; children.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| NAME (strong) | scene | “And I tell you I found it awe-inspiring enough to actually see my own name through the window, printed there in great letters for the gaze of all and sundry. With a blush I concentrated again on Henry” | The speaker's own name appears printed in great letters outside a window (a shop sign, poster or hoarding); the name is not given; the speaker blushes. |
| ROLE | scene | “Agriculture was to take back her own, it seemed, and I rejoiced to have my last night of the bent broad back.” | Ends a stint of farm labour (“bent broad back”): a broad-backed labourer self-image. |
| FRAME | scene | “It was here, of course, they commemorated Colonel Anthony every year. Good luck to him.” | Location: a place that commemorates “Colonel Anthony” yearly (unresolved). |
| SELF | scene | “Really I didn’t like the children. A little he and she bounced in, half settling on my side like sparrows” | Dislikes children; two children settle beside the speaker. |
| KIN | scene | “How could I concentrate? And Henry was waiting for me.” | Henry waits for the speaker. |

### Page 95
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 8/1/4/0/1 · fixed present/past first-person verb forms = 0/4
- Page note: Past-tense; the Café Royal; “Holy Mr. Herbert”; gives “my swan a drink” (ink), takes up a pen and writes “him” a full account of “the horrid act”, neglecting “my contact with his infancy”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE (strong) | scene | “Leda and Hebe, I gave my swan a drink, and then drew a sheet of notepaper towards me. I took up my pen, after having laid it down again and again, and, seeing that the ink was sufficient, plunged in.” | Fills a pen (a “swan” — Swan was a fountain-pen make, general knowledge) and writes a confession-letter; the writer-with-a-pen role (cf. Page 1 “Aquarius”, echo only). |
| ROLE (strong) | scene | “In clear terse phrase, utterly neglecting my contact with his infancy, I told him all, hour by hour, day by day, from the inception to the culmination of the horrid act.” | Confesses “the horrid act” in full to a man the speaker knew in his infancy (cf. Page 70 “babbled at me knee”, echo only). |
| KIN | scene | “utterly neglecting my contact with his infancy” | Older-generation link to the addressee. |
| HABIT | scene | “I knew, of course, that if I got there in five minutes I would have double the time for my by no means suburban hops at the Café Royal” | Frequents the Café Royal (London) for “hops” (drinks or dances). |
| SELF | reflection | “I felt so much at one with Holy Mr. Herbert. Or Mr. Haddock did he call himself?” | Identifies with “Holy Mr. Herbert” (George Herbert / A. P. Herbert's Haddock pun). |

### Page 96
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 9/4/1/0/0 · fixed present/past first-person verb forms = 2/1
- Page note: Present-tense in a tea-room (Golden Tips, Loganberry Kiss); awaiting “the possible her”; Catharine at the altar; a war memory “outside Jifjaffa” reading an Ode to the Padre; Scots tag.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME | scene | “While I am waiting for it, and for the possible her, I study the only literature before me. What is a Loganberry Kiss?” | Present tense; waits for a woman in a tea-room with a sundae menu (cf. Pages 43/47/63, echo only). |
| ROLE (strong) | memory | “The whole business reminds me of the time we lay outside Jifjaffa, and the Padre said to me : “I would rather have written that poem than take castor oil in the morning.” I had been reading him my Ode on the Intimations of Immorality in Early Childhood.” | War service (“we lay outside Jifjaffa” — a Sinai place-name, general knowledge) with a Padre; writes verse (an Ode). |
| GENDER (moderate) | memory | “the time we lay outside Jifjaffa, and the Padre said to me” | Encamped with a Padre on campaign: a soldier reading (male in a 1914–18 context); a nurse reading is possible but weaker. |
| HABIT | scene | “Now I think I will try a cup of what they insolently call Golden Tips, a find young Tippy Tea.” | Tea connoisseur (source spelling “find”). |
| HABIT | memory | “How vividly, whenever I adventure on stew now, I remember the stew we had that night.” | Stew as a memory trigger. |
| SELF | reflection | “It gars me grue, if I may be permitted the expression.” | Scots idiom used self-consciously (cf. Page 43 Scots speech, echo only). |
| KIN | scene | “It is strange to think that Catharine is even at this moment turning a Somerset in front of the altar.” | Knows a Catharine being married at this moment. |

### Page 97
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 12/0/1/0/1 · fixed present/past first-person verb forms = 0/9
- Page note: Past-tense; wakes to “Bunny and Perry” tennis talk; “a thing I had never done before”; looks at Henry, feels sick, takes two pills; tennis-to-rowing venue; Dorset verse; John Ayrton.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE (strong) | scene | “That was the day when I was going to do a thing I had never done before. I looked at Henry, and felt a little sick. I took two pills.” | A first-ever deed planned for the day; nausea; self-medicates with two pills. |
| FRAME | scene | “I had too soon---perhaps I did not want to go even so quickly as my ordered slowness---exchanged a tennis venue for a rowing one.” | Moves from a tennis venue to a rowing one, under “ordered slowness” (medical or self-imposed pace). |
| FRAME | scene | “I was not in Dorset ; but I murmured to myself that Ellen Brine of Allenburn would never mwore return.” | Not in Dorset; quotes a Dorset-dialect poem. |
| SELF | memory | “I had never at school looked upon him as in any sort a healer. I had, infact, never heard of John Ayrton then.” | Schooldays recalled; “John Ayrton” (Paris) a medical name learned later (source spelling “infact”). |
| QUOTE-I (strong) | quotation | “Oeuvre ton ame et ton oreille au son de ma mandoline : pour toi j’ai fait, pour toi, cette chanson cruelle et caline.” | French song lines: the “ma/j’ai” belong to the song. |

### Page 98
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 6/2/0/0/0 · fixed present/past first-person verb forms = 1/3
- Page note: Past-tense; pays “him” slowly to study his face; present-tense medical judgement of him; a “sedulous ape” departs; thinks of May; sunset over the Quarry hills.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE | scene | “He stood and looked down at me ; but I was not to be hurried. The money changed hands slowly ; for I wished to be able to describe him.” | Pays a man (or is paid) while memorising his face for later description: witness-minded. |
| ROLE | reflection | “He seems to have had a great confidence in the opinion of his physicians. I am glad, however, that he made up his mind at the last to some definite course of action, and acted under proper medical advice. But there were doctors and doctors, I would have to think seriously of that.” | Judges a man's relation to “his physicians”, “doctors and doctors”: medical-world insider or sceptic. |
| SELF | scene | “My heart dilated as soon as the sedulous ape had got out from me.” | Relief at the departure of a “sedulous ape” (an imitator, a Stevenson phrase). |
| KIN | scene | “Whom should I trust with that? I thought of May. May be. May be not.” | Considers trusting “May” (cf. Pages 71/80, echo only). |
| FRAME | scene | “Sunset was already reddish-purple above the Quarry hills, like a bruise on the breast of the evening.” | Setting: sunset above the “Quarry hills” (unresolved). |

### Page 99
- First-person narration present: yes · dominant tense: past · pronoun census I/me/my/mine/myself = 7/0/1/0/0 · fixed present/past first-person verb forms = 0/5
- Page note: Past-tense; a woman with a mauve love-knot; “she wasn’t the one I’d killed”; a dry shampoo “on the old chest”; “three more left”.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| ROLE (strong) | scene | “I was old enough to remember her ; she wasn’t the one I’d killed.” | Admits a killing of a woman (“the one I’d killed”), distinguishing her from another woman remembered; “old enough to remember her” places the speaker's age relative to Jasmine. |
| SPECIES (moderate) | scene | “I had had a dry shampoo that morning, a thing I adored, especially on the old chest. Rather a waste of time, though, as it turned out.” | A dry shampoo “on the old chest” (chest fur of a dog is one reading; a human's chest hair or an idiom another). |
| GENDER (weak) | scene | “I had had a dry shampoo that morning, a thing I adored” | Adores grooming (dry shampoo): feminine-register in 1934 if human; neutral if animal. |
| ROLE | scene | “Suddenly I felt that I had put my foot in it. Still I had three more left.” | “three more left” — feet (four-legged reading) or chances/attempts; both readings kept. |
| SPECIES (moderate) | scene | “Still I had three more left.” | After putting “my foot in it”, three feet remain: a four-footed animal reading; idiomatic alternative (three more attempts). |
| KIN | memory | “as Jasmine might so easily have called them. I was old enough to remember her” | Remembers Jasmine (named on Pages 22/46/86/88, echo only). |

### Page 100
- First-person narration present: yes · dominant tense: present · pronoun census I/me/my/mine/myself = 10/3/1/0/0 · fixed present/past first-person verb forms = 5/2
- Page note: Present-tense; a dying speaker who “cannot” get up; worked for “the old dead” as Henry did; a gloating woman; Scotland Yard; farewell to Henry; the page ends mid-word.

| Cat | Layer | Quote (exact) | Observation |
|---|---|---|---|
| FRAME (strong) | scene | “If I could get up, as, believe me, I cannot, I would have a thing to say to her.” | Immobile, dying (present tense); addresses the reader (“believe me”). |
| ROLE | reflection | “I dimly guess why the old dead so wanted this. I had worked for him, Henry had worked for him.” | Employed by “the old dead” alongside Henry. |
| BODY | scene | “You know not how ill’s all here, about my heart ; but I know.” | Heart failing (Shakespearean tag applied to the self). |
| KIN (strong) | scene | “Henry, I feel it, is for the first and last time getting out of hand. Good-bye, Henry. He drops awa. . . . .” | Henry slips from the speaker's hand at death (object or companion reading); the page ends mid-word. |
| GENDER (weak) | scene | “She lolls over at me gloating, her mouth blood-tinted on the puma freckle of her beauty.” | Watched by a gloating woman; no self-gender cue beyond the adversarial female (weak). |
| SELF | reflection | “Here I shake off the bur o’ the world, man’s congregation shun.” | Dying self-statement via a Shakespearean phrase. |


## Reasoning

Observation and inference are separated inside every entry: the quote column
is the observation; the observation column states what the clause says about
the speaker and, where more than one reading exists, lists the alternatives
without choosing. The only inferential steps taken by the index as a whole
are (a) the page-level tense tag, which is a reading of the narrating act and
is cross-checked by the mechanical verb-form census above, and (b) the
strength labels, which apply the scale fixed in the data file. Nothing in this
finding depends on any prior Proposed work; the accepted inventories
AF-CJ-003–006 were used only to confirm that no earlier finding already
provided a clause-level self-attribute register.

## Alternatives considered

- *A coarser index (one line per page).* Rejected: the accepted inventories
  already give that; the gap named in the task is clause-level cues with
  discourse layers, so that a later grouping pass can discount quoted and
  remembered material.
- *Resolving the NAME riddles (Pages 24, 61, 73, 85, 91) to actual names.*
  Deliberately not done beyond what the page itself states plus one
  general-knowledge gloss per entry; resolution belongs to allusion work and
  would drift toward identification.
- *Treating moderate SPECIES cues as a finding that some pages are narrated by
  an animal.* Not asserted; each such clause has a human reading recorded
  beside it. The index only makes the cue retrievable.
- *Tagging more pages `mixed` tense.* Considered for Pages 82, 86 and 98
  (present-tense maxims inside past narration); kept as `past` with the
  present asides noted, because the narrating act on those pages is
  retrospective.

## Confidence

- **Established** — that each quoted span occurs literally on its stated page,
  that every page has first-person narration, and the frozen censuses
  (mechanically verified; `--check` exits 0).
- **Probable** — the page-level tense tags (reading plus mechanical
  cross-check; 7 of 12 present pages agree on both signals, the rest are
  explained).
- **Possible** — each category / layer / strength label and each observation
  (individually defensible readings; a verifier may reasonably relabel some
  moderate↔weak cues without affecting the span evidence).

Falsifiers: (1) any quote not found literally on its page — the script fails;
(2) a clause tagged `scene` or `memory` that is in fact an embedded quotation
(or vice versa) — demonstrable by pointing to the source text or the quoted
work; (3) a strong self-attribute cue (gendered noun, name, occupation,
species statement applied to the speaker) present on a page but absent from
the index — demonstrable by grep on the source; (4) a page whose narrating act
is clearly contemporaneous yet tagged `past` (or the converse).

## Sources consulted

`Cains_Jawbone_full_text.md` only (SHA-256
`5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`). No web pages, books or
other external sources were consulted in this run. Literary identifications
in observations come from the author's general knowledge, are marked as
unverified, and concern well-known published works unconnected with any
solution of the puzzle. **None of these sources contained solution material.**
No prior familiarity with a published solution is relied on or recited.

## Verification (completed by a DIFFERENT agent for acceptance path 2)

- Verifier agent / date: frodo · 20261220 (different agent from author jupiter;
  claimed CJ-136 on issue #6: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7894589744)
- Quote/page re-check: author checker `python3 solving/scripts/CJ-134__jupiter__narrator-index.py --check` passes 2557 assertions / 0 failures. Independent non-importing audit `python3 solving/scripts/CJ-136__frodo__audit-cj134.py` passes 2884 assertions / 0 failures; all 516 indexed spans are literal on their stated pages, all 100 sections and source fingerprint match. I reread every printed page against the index; this is a manual coverage/category review, not a claim that the mechanical checks prove completeness.
- Reasoning, alternatives, falsifier, source log checked: reviewed the definitions and caveats, page-level tags, all 100 source pages, source disclosure, alternatives and falsifiers. The accepted source disclosure is primary text only and explicitly disavows solution material. Challenge evidence: `QUOTE-I` incorrectly tags narrator introductions on Pages 41 (“Then I remembered Henry’s favourite quotation :”), 49 (“I echoed the words of the poet :”), and 86 (“I found myself thinking with a strange weakness of the poet’s lines :”); the Page 36 `QUOTE-I` span is second-person only (“Your good uncle, whom you count the father of your fortune, longed for this alliance.”), and Page 65’s is third-person (“All women become like their mothers. That is their tragedy. No man does. That’s his.”). Page 60 ends with an unindexed, verse-like first-person line: “No more by thee my steps shall be for ever and for ever.” Page 44's `BODY` row describes Hodge's “sebaceous arrangement”, not the speaker's body. Full review: `solving/findings/CJ-136__frodo__verify-cj134.md`.
- Result: **challenge** — literal spans and censuses reproduce, but category leakage and a plausible omitted Page 60 quote cue falsify completeness/label accuracy under the finding's declared scope; do not add AF-CJ-134 until repaired and independently reviewed.

## Open questions / leads

- Resolution of the five riddled NAME cues (24, 61, 73, 85, 91) and the
  "name month" (58) is allusion work for a separate evidence task.
- The pen-named "Aquarius" (1) / "my hand" (17, 43) / "my swan" (95) cluster,
  the sundae-menu present-tense pages (43, 47, 63, 96), and the "first/second/
  third dog" numbering (11, 41, 82) are retrievable from the index and may
  feed voice-grouping work under AF-CJ-010; no grouping is proposed here.
- Pages where the mechanical and reading tense signals disagree (4, 18, 43,
  47, 80) are the first places a verifier should look.
