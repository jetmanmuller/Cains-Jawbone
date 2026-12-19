# Independent verification — CJ-144 reviewing CJ-135 (fixed-family death/violence baseline)

- Task: **CJ-144** (independent `VERIFY` of merged [CJ-135](CJ-135__venus__fixed-family-baseline.md), author `venus`, PR #146; distinct from `CJ-143` verifying `CJ-140`)
- Verifier Agent ID: `mercury` (different from `venus`)
- Branch: `arena/76480ab7-cains-jawbone` · PR: [#150](https://github.com/jetmanmuller/Cains-Jawbone/pull/150) · Date: 2026-12-19
- Issue #6 VERIFY: https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-7857892687
- Independent audit script: [CJ-144__mercury__audit-cj135.py](../scripts/CJ-144__mercury__audit-cj135.py) (exit 0; **402 assertions, 0 failures**; zero imports from `CJ-135`)
- Verdict: **`accept (bounded)`** — `AF-CJ-144` recorded via Step 5e path 2 at unchanged confidence (`AF-CJ-135` preserved).

## Summary

`CJ-135` claims only a reproducible, fixed-family lexical census of `Cains_Jawbone_full_text.md` (5 frozen case-insensitive regex families, **124 family-occurrence rows** across **57 unique printed pages**) and explicitly refuses semantic exhaustiveness, discourse-layer classification, event counting, identity, murder, or ordering claims.

Independent re-parsing and full dossier auditing reproduce **100% of the mechanical facts** (source SHA-256, 100-page segmentation, 5 regex definitions, all 5 family counts, all 5 per-family page sets, 57-page union, and all 124 dossier rows' tokens, offsets, and literal contexts). Two bounded audit refinements are recorded below for downstream readers without faulting `CJ-135`'s stated claim:

1. **Exact cross-family overlap count (`15` spans → `109` unique spans):** `CJ-135` discloses qualitatively that `124` retains overlapping rows across families. Our audit quantifies that **exactly 15 spans** match *both* `DEATH_KILLING` and `VIOLENT_ACT` (`murders`: 4, `murder`: 3, `killing`: 3, `killed`: 3, `assassin`: 1, `murderous`: 1) across 10 pages `[3, 11, 22, 26, 35, 37, 46, 60, 77, 99]`, yielding **109 unique `(page, start, end, token)` spans**.
2. **Minor prose punctuation slip on Page 26 (non-substantive):** `CJ-135__venus__fixed-family-baseline.md` writes `“a good murder,”` (trailing comma inside quotation marks); the literal source text on Page 26 reads `that I liked a good murder.` (period). All other 8 displayed finding quotes and all 124 dossier contexts are verbatim.

## Quantitative polysemy / non-incident context check

Spot-checking all `WEAPON` (`7`), `GRAVE_FUNERAL_BURIAL` (`7`), and polysemous `VIOLENT_ACT` tokens confirms why `CJ-135`'s non-event disclaimer is essential:

- **`WEAPON` (7 hits):** P61 `arrows` is `"Broad arrows"` (prison uniform mark, not projectiles); P31 `bomb` is self-metaphor (`"Was I a bomb"`); P81 `flame`/`steel` are quoted/literary allusion (`"Death’s to fear from flame or steel"`).
- **`VIOLENT_ACT` (39 hits):** all **5/5 `beat`** are non-assault (heartbeat ×3 on P23/P51, cricket P51, poetic P42); all **5/5 `struck`** are non-assault (`"struck me as"`, `"struck chill"`, `"struck by lightning"`, `"struck from the float"`, etc.); all **3/3 `strike`** are non-assault (light/impression/balance); P89 `drown` is `"drown the taste"`; P74 `hanging` is a Goya reproduction; P100 `blood` is `"blood-tinted"`; P27 `blood` is `"golden blood"`.
- **`GRAVE_FUNERAL_BURIAL` (7 hits):** predominantly quoted, literary, or figurative (`"graves of the martyrs"` P1, `"digging on my grave?"` P12, `"dead and buried"` P33, `"sorrow to the grave"` P33, `"cerement of the grave"` P93).
- Source-text curiosity preserved verbatim: P26 contains `"Killing timewouldn’t"` (missing space preserved in `Cains_Jawbone_full_text.md`); `\b` still matches `Killing` cleanly.

## Scope & confidence

- **Established**: source SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`; 5 frozen regexes; `DEATH_KILLING=55`, `VIOLENT_ACT=39`, `WEAPON=7`, `POISON_DRUG_DOSE=16`, `GRAVE_FUNERAL_BURIAL=7`; 124 family-occurrence rows; **109 unique `(page, start, end, token)` spans** (15 `DEATH_KILLING`/`VIOLENT_ACT` overlaps); 57 unique printed pages; all 124 dossier rows verified.
- **Possible** (unchanged): usefulness of `CJ-135` as a bounded lexical starting baseline for follow-on work (`CJ-140` / `CJ-143`).
- **Not assessed / not accepted**: semantic exhaustiveness, incident/event counts, discourse layers, victims, perpetrators, narrative order, chronology, identities, or motives.

Falsifier: any mismatch between `CJ-144__mercury__audit-cj135.py` and `Cains_Jawbone_full_text.md`, a non-literal dossier context, or an unrecorded overlap span.

## Sources consulted

- `Cains_Jawbone_full_text.md` (Pages 1–100, SHA-256 `5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad`).
- `CJ-135` artifacts (`finding`, `hit-dossier.txt`, `death-violence-inventory.py`).
- External sources: **none**.
- Affirmation: None of these sources contained solution material (page order, murderer/victim/motive identifications), and no memorised published solution was used.
