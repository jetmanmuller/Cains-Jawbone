# Finding — bounded food, beverage and ingestion cue census, Pages 51–75

- Task: CJ-163 · Agent: merry · Branch: arena/248e3fab-cains-jawbone · Date: 20261220
- Status: Proposed mechanical lexical inventory; no event interpretations or acceptance asserted.
- Related: CJ-153 (separate Pages 1–25 tranche); CJ-162 (separate Pages 26–50 tranche; in progress); AF-CJ-001 page boundaries.

## Claim

**Established (mechanical, bounded):** the frozen regex families below emit 39 occurrence records on printed Pages 51–75 (16 pages with one or more hits). The dossier preserves each matched span, page-relative offsets, and a literal context. This is a lexical candidate inventory only; a match does not establish that anyone ate or drank, nor does it claim semantic completeness.

## Evidence

Source: `Cains_Jawbone_full_text.md`, printed Pages 51–75 only. Offsets are zero-based Python Unicode code-point offsets within each page body after heading and leading newline removal; end offset is exclusive. Contexts are exact source slices, not normalized prose.

| Family | Regex-defined lexical scope | Occurrences |
|---|---|---:|
| `INGESTION_VERBS` | `eat(?:s|en|ing)?|ate|feed(?:s|ing)?|fed|drink(?:s|ing)?|drank|drunk|swallow(?:s|ed|ing)?|bite|bites|bit|bitten|chew(?:s|ed|ing)?|sip(?:s|ped|ping)?|dine(?:s|d)?|sup(?:s|ped|ping)?|devour(?:s|ed|ing)?|taste(?:s|d|ing)?` | 10 |
| `APPETITE` | `appetite|appetites|hungry|hunger|thirst|thirsty|mouthful|mouthfuls|morsel|morsels` | 0 |
| `MEALS` | `meal|meals|breakfast|luncheon|lunch|dinner|supper|feast|banquet|repast|picnic` | 3 |
| `FOODSTUFF` | `food|foods|dish|dishes|bread|loaf|loaves|meat|beef|mutton|pork|bacon|ham|sausage|sausages|chicken|fish|fishes|egg|eggs|cheese|butter|milk|cream|fruit|fruits|apple|apples|pear|pears|orange|oranges|lemon|lemons|banana|bananas|grape|grapes|plum|plums|cherry|cherries|peach|peaches|medlar|medlars|nut|nuts|bean|beans|potato|potatoes|vegetable|vegetables|soup|stew|salad|cake|cakes|pudding|pie|pies|tart|tarts|biscuit|biscuits|toast|jam|honey|sugar|salt|pepper|mustard|sauce|oil|chocolate|sweet|sweets|savoury|savory|flavour|flavor|savour|savor` | 18 |
| `BEVERAGES` | `beverage|beverages|tea|teas|coffee|coffees|cocoa|wine|wines|champagne|brandy|whisky|whiskey|gin|beer|ale|stout|port|sherry|liqueur|rum|lemonade|soda|tonic|cocktail|cocktails|water|waters|drink|drinks|drinking` | 8 |
| `VESSELS_AND_MEASURES` | `cup|cups|glass|glasses|bottle|bottles|flask|flasks|jug|jugs|pint|pints|draught|draft` | 0 |

Per-page family-occurrence totals (overlapping families count separately):

| Page | Family-occurrence rows |
|---:|---:|
| 51 | 2 |
| 52 | 2 |
| 53 | 3 |
| 54 | 2 |
| 55 | 7 |
| 56 | 2 |
| 57 | 4 |
| 58 | 3 |
| 59 | 0 |
| 60 | 1 |
| 61 | 0 |
| 62 | 0 |
| 63 | 0 |
| 64 | 1 |
| 65 | 0 |
| 66 | 1 |
| 67 | 0 |
| 68 | 2 |
| 69 | 1 |
| 70 | 0 |
| 71 | 3 |
| 72 | 0 |
| 73 | 4 |
| 74 | 0 |
| 75 | 1 |

The machine-readable dossier `solving/findings/CJ-163__merry__food-cue-hits.json` contains 39 family-occurrence rows corresponding to 36 distinct matched spans (3 cross-family duplicate rows). Exact matched spans and contexts are reproduced and checked by `python3 solving/scripts/CJ-163__merry__food-cue-census.py --check`.

## Context review flags

The following 22 distinct spans were manually flagged for polysemy, idiom, metaphor, title/place use, or non-consumption context. A span matched by two families is shown once here; all family records remain in the dossier. These are cautions about the word occurrence, not definitive event classifications.

| Page | Matched form | Exact local snippet | Caution |
|---:|---|---|---|
| 51 | `drink` |  like purple smoke from an exhaust. I dance with the dancers and drink with the drinkers. The echoes ring with our indecent calls, I pi | ‘drink with the drinkers’: generic/idiomatic phrasing; no beverage is named. |
| 53 | `fed` |  now I keenly wondered how we should agree, myself and this well-fed swine that had just been introduced to me. He was obviously in d | ‘well-fed’: adjectival description rather than a narrated feeding event. |
| 53 | `drink` | d swine that had just been introduced to me. He was obviously in drink, and none the worse for that : the better indeed for my purpose. | ‘in drink’: idiom for intoxication; no specific beverage is named. |
| 55 | `medlar` | The picture of the Old Mill at Bramley, with its medlar tree overhanging the water, its octagonal brick dovecot, and its | tree in a landscape description, not a prepared food. |
| 55 | `water` | of the Old Mill at Bramley, with its medlar tree overhanging the water, its octagonal brick dovecot, and its sweet water grape vine, ha | landscape and vine context; not an ingestion/drinking event. |
| 55 | `sweet` | tree overhanging the water, its octagonal brick dovecot, and its sweet water grape vine, had not detained me the day before. I had grop | part of the botanical phrase ‘sweet water grape vine’. |
| 55 | `water` | verhanging the water, its octagonal brick dovecot, and its sweet water grape vine, had not detained me the day before. I had groped for | landscape and vine context; not an ingestion/drinking event. |
| 55 | `grape` | ging the water, its octagonal brick dovecot, and its sweet water grape vine, had not detained me the day before. I had groped for my fi | grape vine in a garden/landscape description. |
| 55 | `medlar` | to me, and I doubted if it was to anyone. The two smells, of the medlar and the vine, had been the two notes of a chord, venetian red an | tree in a landscape description, not a prepared food. |
| 55 | `bit` | ad been the two notes of a chord, venetian red and peridot, that bit one ear gently and the other hard---or did I mean loud and tenuo | ‘bit one ear’: figurative sensory description, not ingestion. |
| 56 | `sausage` | ted. There was that silly girl of mine bursting into pang in the sausage, just like Pippa, as she always did.   | ‘bursting into pang in the sausage’: figurative/unclear phrasing; no event inferred. |
| 58 | `bit` | as my name month, I wasn’t having too much luck. Henry, though a bit on the spectacular side---to fly the viscera of his third, of th | ‘a bit on the spectacular side’: degree idiom. |
| 58 | `nuts` | on, and the brats who had only uttered mutually---was distinctly nuts. Nuts in May, how Freudian. Be not a Freud ; thy help is near. B | ‘distinctly nuts’ / ‘Nuts in May’: idiom and wordplay, not food in this context. |
| 58 | `Nuts` | d the brats who had only uttered mutually---was distinctly nuts. Nuts in May, how Freudian. Be not a Freud ; thy help is near. But was | ‘distinctly nuts’ / ‘Nuts in May’: idiom and wordplay, not food in this context. |
| 60 | `bit` | r’s Delight for my companion. I believed in letting a man have a bit in. A couple of hours later the parson in the pulpit had, with h | ‘have a bit in’: idiomatic/unclear expression; no ingestion inferred. |
| 64 | `tasted` | e about it to-day, I never knew that the Great Lexicographer had tasted Lotus with him. There was that in me which needed the exercise o | ‘tasted Lotus’: possible allusive or figurative use; no specific food event classified. |
| 66 | `fed` | if I speculated. I attacked the viridescence in front of me, and fed my brain on cleaner things. I remembered the place of my initiat | ‘fed my brain’: metaphorical language. |
| 68 | `Feast` | en had I not caught myself whistling Alexander’s Ragtime Wedding Feast in my frugal bath. I felt that Henry was about all I could hope  | ‘Alexander’s Ragtime Wedding Feast’: title/phrase in a musical reference. |
| 68 | `fed` |  or with whom, if you like, I could hope to cope. I was the more fed up, therefore, with the incursion of an untidy fellow, a myopic- | ‘fed up’: idiom, not eating. |
| 69 | `eggs` |  answer was plain enough. When I was ten I had messily collected eggs. When I was twelve I had collected bus tickets and, if I had kno | ‘collected eggs’: collection, not consumption. |
| 73 | `Port` | he stuff. I remembered the place of my initiation behind the old Port at Marseille, the furtive plush, the little airless secret rooms | ‘old Port at Marseille’: likely a place/harbour reference, not the drink. |
| 75 | `orange` | erie month. I turned the strong searchlights of my eyes upon the orange tinted documents. But I could not read them. My eyes, or somethi | ‘orange tinted documents’: colour term, not fruit. |

## Reasoning

The script pins the source SHA-256 (`5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`), checks all 100 page headings are unique and in printed order, then applies the explicit case-insensitive word-boundary patterns only to pages 51–75. Distinct families can overlap at the same span; dossier records are per-family matches and are not a deduplicated count of food events. The hand-reviewed cautions are local lexical ambiguity notes only; no event classification is encoded.

## Alternatives considered

The cue families are intentionally bounded and may omit valid food/drink language or include non-food senses. `fish`, `taste`, `swallow`, `feed`, `water`, `port`, `sweet`, `glass`, `toast`, `oil`, and similar words may be literal, figurative, proper-name/place, or unrelated uses depending on context. Some hits may be quotation, idiom, metaphor, negation, hypothetical, or discussion rather than an event. Accordingly, all rows are evidence handles, not event assertions; no cross-page linkage or narrative role is inferred.

## Confidence

Established for the exact frozen regex occurrence sets, offsets, and literal contexts on printed Pages 51–75 only. No claim of semantic exhaustiveness or event classification.

Falsifier: any missing/out-of-range/duplicated heading in the declared page range, a hit not produced by its frozen regex, an omitted regex match, a wrong page-relative offset/context, or a source-hash mismatch.

## Sources consulted

Only `Cains_Jawbone_full_text.md` and repository workflow files. No external sources were consulted; no solution material or remembered published solution was used.

## Open questions / leads

Potential literal senses and false positives remain to be manually discussed if this evidence is used downstream. Pages 1–50 and 76–100 are outside scope; no whole-book absence or completeness claim is made.
