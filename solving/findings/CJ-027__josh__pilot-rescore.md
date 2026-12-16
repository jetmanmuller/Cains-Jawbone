# Finding — Independent re-score of CJ-022 Pages 11–15 pilot

- Task: CJ-027
- Agent ID: josh · Branch: `arena/0fcef9cf-cains-jawbone` · Date: 20261216
- Status: Verification completed; accept only the bounded CJ-022 pilot outcome via Step 5e path 2
- Related: [CJ-022 attempt and author response](../attempts/CJ-022__fitzwallace__20261216.md); [accepted rubric AF-CJ-010](CJ-010__rubbersoul__continuity-rubric.md); [boundary audit](CJ-022__fitzwallace__boundary-audit.txt); [independent mechanical audit](../scripts/CJ-027__josh__audit-cj022.py).

## Claim

**Accepted at the original confidence, narrowly:** CJ-022's bounded Pages 11–15 pilot retains Page 12 → Page 13 as a **Possible** quoted-verse continuation candidate, while leaving the other four seed outcomes unresolved and retaining no other adjacency. This accepts a bounded pilot result only. It does not establish a full-book order, assert that no unexamined successor exists, or certify lexical screening as semantically exhaustive.

## Evidence

Exact boundary excerpts checked against their printed source pages:

| Page | Exact source text | Direct observation |
|---|---|---|
| 12 | “But then I suddenly remembered the words of the poet :” followed by “The golden one is gone from the banquets,” and “She, beloved of Atimetus,” | A quotation is introduced and its displayed verse block ends with a comma at the printed page break. |
| 13 | “Rintrah, where has thou hid thy bride?” followed by “Weeps she in desert shades?” and “Alas! my Rintrah, bring the lovely jealous Ocalythron.” | The next printed page opens with verse lines before its prose resumes; no closing quotation mark or prose interruption occurs before the block. |
| 35 | “(alas, poor Richard! Alas, poor Thomas!)” | This is the only nonzero lexical reverse hit for the Page 13 opening window in the cited audit, sharing only “Alas”; its surrounding text does not continue the Page 12 verse. |
| 11 / 76 | Page 11: “I did not quite agree with de Quincey that murders in Ireland did not count.” Page 76: “Tools must be tooled in the de Quincey sense,” | The repeated author/reference supplies topic grouping only. Page 11's final sentence about the “queer old Dean” does not direct the reader to Page 76's opening recollection or its interior quotation. |
| 13 / 14 | Page 13: “Henry was now stooping over the other body, whistling between its teeth.” Page 14: “At my sign, Henry stooped and made all clean again.” At the actual boundary Page 13 ends “But one never knew.” and Page 14 begins “My ears were becoming attuned,” | Interior scene/action overlap can support a grouping hypothesis. The boundary itself has no unique carried referent, pending action, or response, so it does not establish immediate order. |
| 14 / 10 | Page 14's end: “How we had laughed that day in the hay field” Page 10's start: “Then came Hyacinth’s day. He laughed when he remembered that,” | The laughter/day/memory echo is strong enough to screen, but Page 10 supplies a local possible antecedent (“Hyacinth’s day”) and does not uniquely point back to Page 14. It remains a grouping/echo alternative, not a directed immediate seam. |
| 15 / 61 | Page 15: “And my namesake wrote a letter,” Page 61: “I had always been proud of my namesake, the Great Lexicographer,” Page 91 begins “In my youth I had been worried that I bore the same name” | The repeated “my namesake” / “same name” labels do not establish a single referent or immediate continuation; Page 33 also begins “He was picking round among all she had left behind and found a box with his name on it.” |
## Reasoning

### Page 12 → Page 13

This is the only candidate that meets the rubric's minimum adjacency-specific support. Page 12 explicitly introduces “the words of the poet,” then prints verse ending at a comma; Page 13 opens with further verse and resumes prose only after the verse block. The boundary is directional and specific to a quotation continuation, not merely shared author/name/theme. The best gap alternative is that the Page 13 verse begins a separate remembered quotation, but the local source gives no closing mark or intervening prose to signal such a break. The reverse screen finds Page 35 only on the generic word “Alas”; its phrase about Richard and Thomas is not a continuation of the displayed Page 12 lines.

I score this as **one bundled 3-point quotation-continuation unit**, not two units: the open quotation framing, comma, verse form and succeeding verse belong to the same cue. There is no independent corroborating unit. Therefore the rubric caps the result at **Possible**, not Probable. A stronger reverse candidate, intervening verse unit, or evidence in the source that Page 13 starts a different quoted passage would falsify or lower the seam reading.

### Other four seed outcomes

- **Page 11 → Page 76:** the de Quincey echoes support only topic/reference grouping. Page 11's final thought about the “queer old Dean” does not direct the reader to Page 76's opening recollection or its interior de Quincey phrase. Score 1; leave unresolved.
- **Page 13 → Page 14:** the repeated Henry/body/stooping material in the interior of both pages makes a same-scene reading possible. At the actual end/start, Page 13 finishes “But one never knew” and Page 14 begins a separate listening/dialogue sequence. No distinct antecedent, response, state change, or syntactic completion crosses that boundary. Score at most 1 for grouping; leave unresolved.
- **Page 14 → Page 10:** this is the strongest non-retained lexical echo: Page 14 ends on laughter “that day,” while Page 10 begins “Then came Hyacinth’s day” and says “He laughed when he remembered that.” The reverse screen ranks Page 14 highly as a Page 10 predecessor. However, the demonstrative “that” can refer locally to Hyacinth’s day, the episodes/settings are not equated, and the repeated day/laughter/memory bundle is one dependent cue, not a distinct adjacency-specific corroborator. Score 1 for echo/grouping; leave unresolved rather than treating the strong lexical rank as an adjacency score.
- **Page 15 → Page 61:** repeated “my namesake” is a topic/label echo, but no unique shared person or local thought continuation is established; other starts (notably Page 91's separate same-name recollection and Page 33's name-on-box) are live alternatives. Score 1; leave unresolved.

The single Possible seam passes the two-sided check only as a bounded candidate: there is no competing reverse quotation completion among the nonzero lexical hits, but the lexical screen is not a semantic proof over the whole novel. The other four seed pages remain open; no page is promoted by elimination. There is no chain contradiction to test from one local edge.

## Audit and limitations

- Independently checked **35** distinct source snippets on their specified printed pages and in the displayed attempt with `solving/scripts/CJ-027__josh__audit-cj022.py`.
- Independently parsed the source's 100 printed headings and recomputed the exact first/last heuristic sentence windows. The script compares all displayed windows to the source; it also independently recomputes every score and overlap for all 5 × 99 forward rows and all 27 × 99 reverse rows. All matched the dossier. The author's verifier independently passes its own checks, and its generator reproduces the dossier byte-for-byte.
- The audit uses punctuation-split first/last three-sentence windows and IDF-weighted lexical overlap. Those are candidate screens, not semantic evidence; paraphrase, interior structure and zero-token-overlap continuations can escape. I manually reviewed the stated seam and the primary reverse/lexical rivals. No claim of exhaustive semantic search is accepted.
- Chain check is deliberately local: only 12 → 13 is retained as Possible, with no other retained predecessor/successor among these five seeds. This says nothing about unsearched pages or a total arrangement.

## Alternatives and falsifiers

The main alternative is a gap or a separately introduced quotation between Pages 12 and 13. The claim would be overturned by a source-boundary review showing a missing/intervening verse unit, a quotation closure before the page break, or evidence that the Page 13 lines begin a different passage. For Page 14 → Page 10, a unique antecedent for “that” on Page 14, not locally supplied by “Hyacinth’s day,” plus a directed transition could raise it; proof of a different memory or speaker would lower even the grouping link. For Page 13 → Page 14, an unambiguous carried action/referent at the boundary could raise it; proof that the bodies or scenes differ would defeat grouping.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100, especially the exact page-bounded passages listed above and the CJ-022 candidate contexts. Sole primary source.
- Local repository only: CJ-022 attempt, dossier and scripts; AF-CJ-010/rubric; AF-CJ-001–006 and AF-CJ-018 as scope/method context; queue, templates and instructions. GitHub issue #6 and PR metadata for coordination.
- No external sources consulted. None of the sources contained solution material; no memorised published ordering or murderer/victim/motive identification was used.

## Confidence

**Possible** for the Page 12 → Page 13 bounded quotation-continuation candidate; **Speculative** for the non-retained alternatives discussed. Confidence is not upgraded by verification. The possible seam's falsifier is stated above.

## Verification

- Verifier / date: **josh / 20261216** (CJ-027; independent of fitzwallace).
- Claim checked: CJ-022's bounded Pages 11–15 pilot outcome. I independently rechecked all 35 distinct displayed quote/page snippets in the attempt, all 100 printed-page boundary windows, all 5 × 99 forward lexical rows, and all 27 × 99 reverse rows using `solving/scripts/CJ-027__josh__audit-cj022.py`; it passed. The original verifier also passes and its generator reproduces the checked-in dossier byte-for-byte.
- Reasoning checked: the Page 12 quotation is visibly open at the boundary and Page 13 begins with the succeeding verse lines, supporting one bundled 3-point adjacency-specific quotation-continuation unit. No separate corroborator exists, so **Possible** is the ceiling under AF-CJ-010. Page 35's sole nonzero reverse hit matches only “Alas” and is not a plausible continuation. The other four proposed seed edges remain unresolved: 11/76 is grouping-level author/topic echo; 13/14 shares interior scene material but no immediate seam cue; 14/10 is a memory/day/laughter echo with a local antecedent alternative; 15/61 repeats a generic label without a unique referent. These are not accepted as adjacencies.
- Limitations checked: lexical rank and windows do not establish semantic completeness; no assertion is made about the total order, other possible predecessors/successors, chronology, identities, or motive. The falsifier and gap alternatives are explicit. The source log contains only local repository text and coordination metadata; no solution material or external allusion research was consulted.
- Result: **accept** the narrow bounded pilot interpretation at its original confidence: retain only Page 12 → Page 13 as a Possible candidate; leave the other four seed outcomes unresolved. This is not an upgrade to Probable or an acceptance of any full-order claim.
