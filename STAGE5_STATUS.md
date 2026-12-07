# Stage 5 status (7 Dec 2026)

Branch `claude/stage4-female-anatomy`, on top of Stage 4 (8515eae). `main` untouched. Nothing merged, pushed, built, deployed or uploaded. Cache: `sw.js` av-v173; manifest chunk `b207`, other chunks `b208`.

## 1. Ovary / uterine tube split: prepared, NOT applied (needs your go-ahead)
Read `MIGRATION_REPRO_SPLIT.md`: current vs proposed records, the 8 objectMap changes, how old ids keep working, dry run (125 checks, 0 failures), rollback (tested: manifest byte-identical after apply then rollback).
Tested on a scratch copy in a real browser: legacy ids `ovary`, `uterine-tube`, `uterus` focus and isolate as before; new ids isolate one side; tapping a mesh selects the side-specific record; search finds all new records and synonyms.
Also ran the whole Stage 4 suite on a scratch copy with the migration applied (see section 5). The uterus needed no migration (already its own record).

## 2. Old levator ani retired from the default scene: done
- Old meshes `m_/t_pelvic-floor-muscles_{L,R}` (in `anatomyverse-limbs.glb`) are no longer drawn. File, objectMap and records unchanged. One display filter in the viewer, reversible with `source/retire_legacy_levator_ani.py <root> off` (round trip leaves the viewer identical apart from cache-bust names).
- Hidden fallback: `localStorage av.legacyPelvicFloor = "1"` draws them again (tested).
- Found while testing: legacy ids `pelvic-floor-muscles-left/right` would have isolated to nothing. Fixed by re-parenting my ten sided Stage 4 draft records under them (`source/reparent_pelvic_floor_records.py`, only `parentId` of those ten records; no pre-Stage-4 record touched). The parent id `pelvic-floor-muscles` still reaches all of them.
- Also fixed: view 7 (pelvic floor) now looks from above; from below the muscles rendered almost black.
- Known cosmetic: selecting the aggregate ids shows no name callout (no mesh carries exactly that id now); the structures themselves display. Old attachment markers for the aggregate id are unchanged.

## 3. Commissioning: done (drafts, nothing sent)
`COMMISSIONING_PACKAGES.md`: 35 items in five priority packages, each with separate-mesh node names, technical requirements, rights, source files, attribution, named-anatomist review, budgets, acceptance tests. Coverage is checked by script (every item in exactly one package: A 14, B 4, C 9, D 2, E 6).
`COMMISSIONING_SUPPLIERS_AND_RFQ_EMAILS.md`: eight suppliers/routes with what is verified and what is not, four email templates, per-package paragraphs. Prices, licence terms and reviewer availability are unverified.

## 4. Android: prepared, not built
`ANDROID_TEST_BUILD.md`, `.github/workflows/android-test.yml` (debug APK only, no secrets, no release bundle, no Play step, side-by-side `.test` application id, runs only on `test-build/**` branches or by hand), `tools/android_perf_probe.js`. I could not build here (no Android SDK, build hosts blocked). Needs your yes to push a `test-build/` branch. In-app purchase cannot be tested with that build. **No real-device result exists yet.**

## 5. Quality assurance
| Check | Result |
|---|---|
| Stage 3 branch, `tests/stage3_regression.js` (vs Stage 2) | **120 / 120** |
| Stage 4+5 branch, `tests/stage4_regression.js` (vs Stage 3), before the view 7 change | **364 / 364** |
| Same suite on the final tree | see `experimental/stage5/qa/final_stage4_result.txt` |
| Same suite on a scratch copy with the migration applied | only the 2 hard-coded record-count checks fail (1,787 records, "only twelve added"), as expected; see `stage4_with_migration.log` |
| `tests/stage5_checks.js` (duplicate/overlapping visible meshes, both sexes; old mesh gone; legacy ids not blank; sex-specific meshes; isolate/restore x12 x2 sexes; 10 rapid sex switches; hidden switch) | **22 / 22**; run on the pre-retirement tree it fails 4 as it should |
| `tests/stage5_integrity.py` (ids unique, parents resolve, no cycles, objectMap targets resolve, mapped nodes exist, no duplicate geometry) | all pass on both branches. Against `main`: records 1,763 to 1,783, 20 added, **0 existing changed**, every new record `pending-expert-review`, no objectMap entry changed |
| Eight female views at 360, 393, 412 px | all run from male mode, switch to female, isolate the right structures, no errors (`final_views_contact_*.png`) |
| Pre-existing, not new | 8 older assets map node names missing from their GLB (heart valve parts, tongue, eye pupils, two placeholder files) |

## 6. Changed files
`experimental/stage5/qa/changed_files_stage3_vs_main.txt` (84 entries) and `changed_files_stage4_5_vs_stage3.txt` (126 entries; many are cache-bust renames and evidence images). Code changes since Stage 4: manifest chunk (four record parentIds only changed vs Stage 4 text), `AnatomyViewer` chunk (retirement filter, view 7 camera), `index.html`/`sw.js` (cache names).

## 7. Not done / still open
Real-device Android test; applying the ovary/tube migration; sending any commissioning email; merge; expert review of any new record; aggregate-id callout label; female external structures, vagina and urethra remain schematic shapes.

## Label anchoring fix (callout dots)

Reported: the "Scrotum" callout's leader line ended on the penis.

Cause: `smart-labels.js` placed the dot on the surface sample nearest the
structure's own centre, with no test of whether that point can be seen. For a
structure the camera sees past or through, the dot landed on whatever lies in
front of it. The scrotum's visible middle, from the front, is covered by the
penis.

Change: the dot is now chosen in screen space. A ray through the candidate
pixel, and two neighbouring pixels, must meet the structure itself before
anything else; a sample merely grazing the silhouette of what covers it is
refused. Where no part of a structure can be seen (a testis inside the scrotal
sac), the label points at where the structure lies and is drawn with a dashed
leader and a hollow dot instead of a solid one, and smart mode skips it
altogether rather than planting a dot on a neighbour.

Cost: one pass of ~50 ms when the camera stops, then cached until it moves
again (previously ~15 ms). A whole-frame budget of 18 ms for the visibility
rays keeps this bounded on a phone: structures not judged within the budget
keep the old anchor and are never marked hidden. The selected structure is
anchored first, so it always gets the accurate test.

Checked: anchor audit over male and female, four views, five focus states —
every remaining mismatch is a structure with no visible surface at all, and all
of those are now marked hidden rather than pointing at a neighbour. Stage 4
regression 364/364, Stage 5 checks 22/22, integrity against the Stage 3
baseline all pass. Screenshots at 360, 393 and 412 px.
