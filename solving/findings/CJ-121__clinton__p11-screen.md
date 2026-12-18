# Finding — CJ-121 bounded Page 11 antecedent screen: no retained predecessor candidate

## Claim

Within the declared families and the Tier C seam sweep, no printed page supplies the presuppositions of the Page 11 opening at the AF-CJ-010 directed threshold, and none is retained as Page 11's predecessor. Eleven of twelve specific families (RAVAGER, ORCHARD, CAPSTAN, "tuned and broken", "short legs", "almost pups", GRUNDY, SAPPHIC, "queer old Dean", "second dog", "cast up") occur **only on Page 11 itself**; the single near-match, DE QUINCEY, appears also on Page 76, where it supports a different proposition ("Tools must be tooled in the de Quincey sense") and therefore cannot carry Page 11's "murders in Ireland did not count". Widening to the opening's state presupposition (a narrator needing Henry's counsel) and sweeping every page whose final 200 characters mention Henry gives a 31-page candidate pool, all read in full; the best score is **1/Speculative** (fourteen candidates), none reaches the 2-point directed threshold, and the printed predecessor Page 10 (control) supplies grouping only. This is a bounded result limited to the declared families and sweep: it establishes no predecessor absence and no exhaustiveness, identifies no person, dog, place or newspaper, and proposes no ordering. Page 11's predecessor remains open.

## Evidence

- Reproducible screen ([attempt](../attempts/CJ-121__clinton__20261218.md); [script](../scripts/CJ-121__clinton__p11-screen.py)): full-page censuses — RAVAGER [11], ORCHARD [11], CAPSTAN [11], "tuned and broken" [11], "short legs" [11], "almost pups" [11], GRUNDY [11], SAPPHIC [11], "queer old Dean" [11], "second dog" [11], "cast up" [11], DE QUINCEY [11, 76]; Tier B state families counterfactual Henry [11, 91], "what to do" [11, 95], "I would have to" [5, 20, 37, 51, 76, 78, 91, 98], ordinal + dog [11, 41, 82], weep/tears/emotional [10, 11, 13, 32, 43, 61, 67, 72], Henry-directed question [44], BLIND* [11, 28, 76, 84], IRELAND/IRISH [11, 40], "came back" [11, 22]; Tier C Henry-at-tail sweep [2, 5, 16, 21, 36, 44, 47, 78, 85, 91, 94, 100]; pool = 31 pages, each read in full.
- Displayed spans are literal in the named pages (script `--check`: 96 assertions, 0 failures), including Page 11's opening sentences and tail, the Page 10 control tail, Page 41's verse tail and Page 93's rival continuation, and the tail line of every scored candidate.
- Page 11's opening sentence is a complete counterfactual with no backward anaphora ("If Henry had been there he could have told me what to do."), and the page opens in continuous prose (`"\n" not in pages[11][:120]`), so no syntactic, referential or quotation continuation is required from a predecessor.

## Reasoning

The five presupposition bundles are each discharged inside Page 11's own first paragraph: the present perplexity and the wished-for counsellor ("would have breezily put me right"), the nautical characterization of that counsellor ("tuned and broken at the capstan bar"), the return and the remembered incident ("So I came back and waited in Orchard ... where he cast up blinded that night"), the narrator's own animal body and companion ("we was almost pups", "my short legs", "my true friend Ravager") with a watch-clock for the moment ("just at the end of the second dog"), and the previous day's report with its allusion glossed in place ("the Grundy Sapphic of yesterday", "de Quincey ... that murders in Ireland did not count", "when the queer old Dean was alive"). A predecessor would have had to air the Irish killing, name the newspaper, place the narrator at Orchard, or supply Henry's absence; the censuses show no page does under the declared tokens, and the tail sweep shows that pages ending on Henry close their own states (burial on Page 36, farewell on Page 100, decided action on Page 95) or offer the wrong relation (Page 16's return to a lover, Page 94's Henry waiting, Page 2's Henry located and present).

Two candidates deserve their reasons stated, because both are attractive on a first read:

- **41 → 11 is defeated twice.** Page 41 shares a genuine motif pair ("it was still the first dog", "after my husband's training" against Page 11's "second dog" and "Henry had taught me a little of his trade"), but if the "dog" phrases are watches then "still the first dog" cannot be immediately followed by "just at the end of the second dog" — an intervening watch is required; and Page 41's tail is an unclosed verse list ("... and bath and a Social Hall") whose live rival continuation is AF-CJ-042's Possible 41→93 ("And pipes for closets all over, and cutting the frames"), which Page 11's prose opening cannot continue.
- **85 → 11 is the one structural pairing worth remembering.** Page 85 ends "I drove Henry home, and left him. A dog barked and mourned from the next room, but I could have all the stuff I wanted for ever." — a separation from Henry at the seam plus a mourning dog, against Page 11's dog frame and "there was no need for me to weep". It stays at 1 because the separation-state is the book's default, the identity of the barking dog with Page 11's narrator is an inference rather than an observation, and Page 85's final clause closes on a completed satisfaction.

## Alternatives considered

- **Treating the empty Tier A pool as a predecessor-absence proof.** Rejected: the claim is bounded to declared lexical families, exactly as in the CJ-095/CJ-098/CJ-105/CJ-106/CJ-107/CJ-108/CJ-109/CJ-110/CJ-111 outcomes.
- **Declaring the generic word "Henry" as a family.** Rejected as the primary test (38 pages) but converted into the data-driven Tier C sweep on page tails, which is reproducible and narrower; the sweep itself covers only the final 200 characters and only this one name.
- **Upgrading 44 → 11 above CJ-042's independent 1.** Rejected: [CJ-042](../attempts/CJ-042__toby__20261216.md) scored the same pair at 1/Speculative, and the reversal "But I was wrong." closes its own expectation without Page 11 ever reporting its content; agreement at 1 is the honest reading, not an upgrade.
- **Reading Page 10's animal-adjacent voice as a licensed adjacency.** Rejected: AF-CJ-010 treats voice as grouping evidence, and the printed pagination is not the narrative order.

## Confidence

**Established** for the reproduced censuses, the 31-page pool, and every displayed span (script-reproduced); **Possible** for the bounded no-retained-candidate result, unchanged in kind from the preceding screen outcomes; tested adjacencies **Speculative** and unretained. Inheritance: AF-CJ-042 (41→93) untouched and used only as a rival; AF-CJ-101's unretained 41→84 rival gives Page 41 a second live successor candidate; AF-CJ-027 (12→13) unaffected.

Falsifiers: a missed hit in any declared family on a page other than 11; a page whose tail supplies a named pending decision that Page 11's "told me what to do" immediately resolves; or evidence that Page 11's narrator is the dog of Page 85's next room, which would raise 85→11 above 1.

## Sources consulted

`Cains_Jawbone_full_text.md`, Pages 1–100 (sole primary source; every span verified literally by the committed script). Local repository context: AF-CJ-010 rubric; AP-CJ-042 working attempt; AF-CJ-101; CJ-022/CJ-023; CJ-095/CJ-098/CJ-105/CJ-106/CJ-107/CJ-108/CJ-109/CJ-110/CJ-111 screen precedents. GitHub issue #6 and PR metadata for coordination only.

**No external sources were consulted, and no solution material — published page order, murderer/victim identification, or memorised published solution — was used. None of the sources contained solution material.**

## Open questions / leads

Page 11's predecessor remains open. Out-of-scope lead (recorded in the session log, not chased): Page 85's "A dog barked and mourned from the next room" is the only other page in the book presenting a mourning dog at a page seam and would be the natural seed for a *Page 85 successor* screen. A different-agent verification of this screen is required before any ledger row (Step 5e path 2).

## Verification

- Verifier agent / date: kennedy · 20261218 (CJ-122; different from author clinton)
- Quote/page re-check: `python3 solving/scripts/CJ-122__kennedy__audit-cj121.py` independently parses the 100 printed headings and checks the declared Tier A/B censuses, Tier C final-200-character Henry sweep, 31-page candidate pool, every candidate row's source fragments and tail, Page 11's opening excerpts, Page 41/Page 93 quotation boundary, and Page 85 structural excerpt. Result: **108 assertions, 0 failures**. The author's audit rerun also passes 96 assertions, 0 failures.
- Reasoning/alternatives/falsifier/source log: read all 31 candidate pages in full and reassessed each tail under AF-CJ-010. Candidate scores remain at most 1; I adjust the individual triage points for Page 2 (1→0; Henry is found present in that page's own “Where was Henry?” sequence) and Page 67 (0→1; weak weeping-frame echo, resolved within the page). The total remains fourteen 1-point and seventeen 0-point candidates; no result changes. Page 85's dog/Henry separation is the strongest Speculative lead but does not establish identity or directed continuation. Page 41's quotation end and the accepted non-exclusive 41→93 rival remain live; AF-CJ-101's 41→84 rival remains unretained. The original lexical, semantic, and no-absence limits and falsifiers remain explicit. No external sources or solution material were used.
- Result: **accept, bounded**, at unchanged Possible confidence for the no-retained-candidate assessment. This is not predecessor absence, exhaustiveness, a page-order claim, or an accepted adjacency. Page 11 remains open; Page 85→11 stays Speculative/unretained.
