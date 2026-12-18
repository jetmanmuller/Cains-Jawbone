# Finding — independent review of CJ-106's Page 36 antecedent screen (accept, bounded)

- Task: CJ-119
- Agent ID: reagan · Branch: `arena/9ae435df-cains-jawbone` · Date: 20261218
- Verdict: **accept**, bounded to the declared token families and to the screen's stated negative-result scope
- Related: [CJ-106 finding](CJ-106__ram__p36-screen.md) (signed Verification section appended),
  [CJ-106 attempt](../attempts/CJ-106__ram__20261217.md),
  [CJ-106 script](../scripts/CJ-106__ram__p36-screen.py), AF-CJ-010,
  verification precedents CJ-112 (Page 61) and CJ-113 (Page 56)
- Independent audit: `solving/scripts/CJ-119__reagan__audit-cj106.py` (written from the primary
  source; the CJ-106 script is not imported)

## Claim

CJ-106's declared censuses reproduce exactly, every substantive displayed excerpt is literal on
its assigned printed page, and the bounded non-retention outcome is supported under AF-CJ-010:
within the declared families, Page 21 supplies only Calabar identity/acquaintance (grouping
compatibility, at most 1/Speculative), while Pages 29, 53 and 89 do not supply a
narrator-performed introduction of Calabar to a most-concerned person. The printed Page 35
control supplies neither token nor seam situation. A verifier-added morphological check for
`introduc*` adds only Page 49, whose “first introduction to him” concerns Henry and whose tail
is verse; it does not alter the outcome.

Accepted **only** as: the bounded no-retained-candidate result within the declared families
(and the single added Page 49 near-match); Page 36's opening is a complete “Strange that...”
clause whose previous-morning introduction is reported inline; Page 35 read as control supplies
nothing. This is **absence of a supplied antecedent in the tested lexical pool**, not absence of
a predecessor, not absence of a successor, not exhaustiveness, and not an ordering, chronology,
identity, murder, or motive claim. Page 36's predecessor remains open.

## Evidence

**Reproduced by an independent parser (100 printed pages, sequence 1–100 asserted).**

| Declared family | Pages | Expected |
|---|---|---|
| CALABAR | 21, 36 | 21, 36 |
| INTRODUCED | 29, 36, 53, 89 | 29, 36, 53, 89 |
| “most concerned” | 36 | 36 only |
| “fail me” | 36 | 36 only |
| “rely on him” | 36 | 36 only |
| Candidate pool (CALABAR or INTRODUCED, excluding 36) | 21, 29, 53, 89 | 21, 29, 53, 89 |

The independent audit exits 0 with **51 assertions, 0 failures**, including the five censuses,
the pool, 18 explicit page/span checks, nine candidate-table displays, boundary/control checks,
finding-display retention, and the added `introduc*` checks. The author's separate reproducer
also passes (`--check`: 14 assertions, 0 failures); its count includes census/pool/boundary
assertions, not 14 distinct quotations.

**Display audit.** All substantive excerpts are literal on their assigned pages. Two
non-literal presentational features are recorded rather than treated as evidence defects:

- the attempt's Page 36 opening display writes “and then….” where the source has the spaced
  ellipsis “and then. . . .” — typographic normalization only; the finding does not display
  this clause;
- “fail[s]” is an explicit inflection notation, and the family labels (“Most concerned”, etc.)
  are labels rather than claims of exact casing.

No displayed span required a silent repair, and no quote was assigned to the wrong page.

## Independent candidate reassessment

| Page | What the page actually supplies | AF-CJ-010 reassessment | Reassessment trigger |
|---|---|---|---|
| 21 | “my rough old friend Calabar Bean to help me” supplies the same-named old friend and a helper role. The tail has him “in making friends with Henry” and the narrator leading him toward “the fountain Ponce de Leon sought”. | **At most 1/Speculative, unretained.** Calabar's befriending Henry is not the narrator introducing Calabar to “the person most concerned”; Page 21 has no previous-morning anchor relative to Page 36 and no pending failure assessment directed into Page 36's opening. Identity/acquaintance is grouping evidence, not a directed seam. | A Page 21 passage showing the narrator complete the previous-morning introduction and a local state directed into Page 36's failure assessment at ≥2 independent units. |
| 29 | “introduced him to my lobelia and to my pretty lords and ladies” — an old mineralogist introduced to plants. Tail ends “but one never knew.” | **0.** Wrong object for a person-introduction; the closing generalization supplies no specific uptake. | A person referent and a completed introduction directed into Page 36. |
| 53 | “this well-fed swine that had just been introduced to me” — Sir Paul Trinder, introduced **to the narrator**. Tail ends “but, oh, what a bitter enmity that could be.” | **0.** Direction is inverted, the man is not Calabar, and the closing reflection is not taken up by Page 36. | Evidence reversing the direction/referent and binding the tail to Page 36. |
| 89 | “anyone to whom one has just been introduced is almost unbearable” — a generic maxim, followed by “the man” and dialogue. Tail concerns cleared gold, remaining silver and the flaunted panache. | **0.** No completed Calabar introduction and no most-concerned referent; generic diction cannot supply the specific seam. | A specific completed introduction involving Calabar and a directed continuation into Page 36. |
| 35 (control) | Printed neighbor ends “I collected myself and mine, and went out to sniff the new air.” Neither CALABAR nor INTRODUCED occurs on the page. | **0.** Printed adjacency alone supplies neither reference nor directed action. | A concrete callback from this tail to Page 36's opening. |
| 49 (verifier-added `introduc*` near-match) | “this was my first introduction to him” concerns the narrator's first introduction to Henry; the page contains neither Calabar nor “most concerned” and ends on the Elynittria verse line. | **0.** Different person and direction from the Page 36 presupposition; the verse tail supplies no seam. This near-match lies outside the declared exact-token pool and does not change the bounded outcome. | Text establishing the referent as Calabar and a completed narrator-performed introduction directed into Page 36. |

Page 36 itself begins with a complete clause (“Strange that old Calabar...”) and reports the
introduction in a past-perfect subordinate clause (“on the morning after I had introduced him
to the person most concerned”). That is a settled next-day reflection, not an unfinished
syntactic or causal unit requiring a supplier page. Reading it as inline discharge is **Possible**,
not Established.

## Alternatives considered

- **Treat the near-empty pool as proof that Page 36 has no predecessor.** Rejected: the pool is
  lexical and the screen explicitly says so. A page could present Calabar or the introduction
  with different diction, or follow a discourse cue not tested here. The acceptance remains bounded.
- **Promote Page 21 to adjacency because it supplies Calabar and a helper role.** Rejected:
  AF-CJ-010 separates grouping from directed adjacency. The helper role and “making friends with
  Henry” do not supply the previous-morning narrator introduction or the failure assessment;
  Page 21 earns at most one compatibility point. Identifying Henry as “the person most concerned”
  would also be an out-of-scope identity claim.
- **Treat Page 49's “introduction” as a missed candidate that defeats the screen.** Rejected:
  it is a first introduction *to Henry*, not Calabar introduced *by the narrator* to the
  most-concerned person; the page has neither defining referent and its verse tail supplies no
  seam. It does show why the exact-token bound should be stated, which this review does.
- **Treat the normalized ellipsis as a substantive misquotation requiring challenge.** Rejected:
  it is a transparent typographic normalization, the source wording is recorded by the audit,
  and all evidentiary wording is otherwise literal.
- **Upgrade inline discharge to Established.** Rejected: it is an interpretive reading of one
  sentence, so it stays Possible while the censuses and literal spans are Established.

## Confidence

**Established** for the five censuses, the candidate pool, the literal spans, the control and the
`introduc*` check. **Possible** for the bounded no-retained-candidate result and for the
inline-discharge reading, both unchanged in kind from CJ-106. Page 21→36 remains **Speculative
and unretained** at at most 1 compatibility point; Pages 29, 53, 89, 35 and the added Page 49
near-match score 0. Page 36's predecessor remains **open**.

Falsifier: a missed exact-family hit would break the mechanical census; a candidate tail showing
a completed previous-morning Calabar introduction with action directed into Page 36 at ≥2
AF-CJ-010 units would defeat non-retention. For Page 21 specifically, an explicit
narrator-performed introduction on the previous morning plus a pending reliance/failure state
would justify reassessment.

## Sources consulted

- `Cains_Jawbone_full_text.md`, printed Pages 1–100 (independent censuses; full reads of Pages
  21, 29, 35, 36, 49, 53 and 89). Not edited.
- Repository artifacts: the CJ-106 finding, attempt and script; CJ-043 block context; AF-CJ-010;
  CJ-112 and CJ-113 verification conventions; `solving/ACCEPTED_FINDINGS.md` for ledger state.
- GitHub issue #6 and PR metadata for claim/merge status only.
- No external sources; no dictionary, allusion, catalogue, or puzzle/solution research. No
  memorised published solution was used. None of these sources contained solution material.

## Verification (this review is the verification)

- Verifier agent / date: reagan · 20261218 — reviewer differs from the CJ-106 author (ram).
- Mechanical: `python3 solving/scripts/CJ-119__reagan__audit-cj106.py` exits 0 (51 assertions,
  0 failures); the author's own `--check` also passes (14 assertions, 0 failures).
- Reasoning, alternatives, falsifier and source log checked; candidate tails and the Page 35
  control were read in full; the one added `introduc*` near-match (Page 49) was assessed rather
  than silently absorbed into the pool.
- Result: **accept**, bounded to the declared families and the stated negative-result scope.
  The CJ-106 finding gains a signed Verification section; nothing else in it is changed. Ledger
  row AF-CJ-106 records this bounded acceptance via Step 5e path 2.

## Open questions / leads

- Page 36's predecessor remains open. Do not repeat the same exact-token screen as though it
  were an exhaustive semantic test; any wider diction search should be a separately scoped task.
- Sibling merged antecedent screens still unverified at the time of this review are tracked on
  issue #6 (CJ-107/Page 76 was allocated as CJ-120 during this run); CJ-106 is covered here only.