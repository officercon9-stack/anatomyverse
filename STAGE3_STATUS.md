# Stage 3 status (branch `claude/stage3-male-anatomy`, 7 Dec 2026)

Starting commit: `fe1fc8ed19b49e8a0f076b43da548752b4585203` (end of `claude/stage2-male-anatomy`). Main and Stage 2 branches untouched. Not merged, built, deployed, published or uploaded.

## Outcome by structure
| Brief item | Result |
|---|---|
| A. Scrotal layers (skin/rugae/raphe, dartos, septum, external and internal spermatic fascia, cremaster, tunica vaginalis) | **Blocked: no licensed mesh.** Z-Anatomy has none (full-model scan); HuBMAP none; BodyParts3D excluded. Commissioning spec written (`STAGE3_COMMISSIONING_SPEC.md`, items 1 to 7), not sent. The schematic scrotum stays, labelled "Schematic 3D shape". |
| B. Spermatic cord contents | **Done for three of the contents, from Z-Anatomy:** left and right testicular artery, testicular vein and genital branch of the genitofemoral nerve (6 new selectable structures). Ductus deferens already shown (Z-Anatomy centreline, thickened; record `ductus-deferens` from Stage 2 still has no mesh mapped). **Blocked:** pampiniform plexus (Z-Anatomy has only the main vein), cremasteric vessels, fascial coverings (spec items 6, 8, 9). |
| C. Bulbourethral glands and ducts | **Blocked: no licensed mesh.** Spec item 10. |
| D. Flaccid penis | **Blocked: no licensed mesh.** Existing model stays labelled "Erect anatomical model". Spec item 11. Erect/flaccid switch needs the flaccid set first. |
| E. Perineal muscles | **Checked for duplicates: none exist** (only `pelvic-floor-muscles-left/right`, levator ani and coccygeus, and the external anal sphincter in Z-Anatomy). **Blocked: Z-Anatomy has no bulbospongiosus, ischiocavernosus, transverse perineal or urethral sphincter meshes.** Spec item 12. |

## Added in this branch
- `models/zanatomy-cord-vessels-nerve.glb` (+ `models/lite/`), asset `zanatomy-cord-vessels-nerve` (Z-Anatomy, CC BY-SA 4.0; attribution on the credits page; entry in `THIRD_PARTY_ASSETS.md`).
- 6 records, all `pending-expert-review`: `testicular-artery-left/right`, `testicular-vein-left/right`, `genital-branch-genitofemoral-nerve-left/right`. Text is written from standard anatomy and cited to FIPAT TA2 and OpenStax; nothing is expert-verified. 1,765 -> 1,771 records; the 1,765 existing records unchanged (checked field by field).
- objectMap: only the new asset's own six node names map to the six new ids. No existing mapping changed, nothing replaced or deleted.
- Magnified view (viewer): focusing one of the six frames the cord segment at the deep inguinal ring from 14 cm, zoom limit 3 cm; X-ray turns on automatically when one is selected. The tubes are not enlarged. Other structures unchanged.
- Tools: `source/add_draft_records.py` (now takes a records file and anchor), `source/duct_switch.py` (now takes an asset id), `tests/stage3_regression.js`.
- Docs: `STAGE3_COMMISSIONING_SPEC.md`, this file; evidence and screenshots in `experimental/stage3/`.

## Geometry validation (`experimental/stage3/cord_mesh_quality.json`)
Six tubes, 1,728 to 10,080 triangles each (41,760 total), single connected component each, no degenerate faces, 0.5 mm radius as in the Z-Anatomy source. They are open tubes: 24 boundary edges each, the two open ends, which are not capped (visible only at maximum zoom). Orientation and frame match the app (same frame as the Z-Anatomy ductus deferens). Paths descend smoothly from the abdomen to the testis (see `cord_magnified.png`).

## Mobile performance
- Added download: 623 KB per file (+623 KB in the lite folder that the Android bundle uses; the Android workflow deletes the full copy). Added triangles: 41,760 on top of about 473,000 in the default scene (about 9 percent), male view only, loaded as an overlay. The file is not meshopt-compressed (no compression tool available here); compressing would cut it substantially.
- Simulated the Android packaging step (same copy and delete commands as `.github/workflows/android.yml`) and ran the app from that folder: the new model loads from `models/lite/`, no missing files, no errors.
- **Not tested on a real Android device or Capacitor build** (not possible from here), and frame rate was not measured (software rendering only).

## Regression (`tests/stage3_regression.js`, 120 of 120 pass; results in `experimental/stage3/regression_results.json`)
At 360x740, 393x852 and 412x915: record counts and no changes to existing records vs Stage 2; the six new structures (select, X-ray auto, in 3D model, pending badge, isolate, restore, search); the Stage 2 duct checks; search, select, isolate and restore for eight neighbouring structures; scrotum, penis and heart chips; male/female switching; lessons, a lesson, quiz, FCPS, clinical list and case, reproductive list; credits attribution; no page errors.

## Outstanding expert-review items
- Placement of the new tubes: they follow Z-Anatomy's own centrelines. The existing generated cord (sheath, artery, pampiniform plexus) was fitted around the app's enlarged testes and lies about 1 to 2 cm medial to the Z-Anatomy vessels (generated parts at |x| up to 3 cm, Z-Anatomy vessels at about 4 cm). Both are now visible; the generated cord parts were not removed. Whether to retire them needs your approval and an anatomist's view.
- The same enlarged-testis offset (about 1.4x, 0.75 cm lower) affects where the tubes end relative to the testis.
- Text of the six new records; left/right assignments (by position).
- Everything in the commissioning spec.

## Rollback
- Switch the new structures off: `python3 source/duct_switch.py . off zanatomy-cord-vessels-nerve`, then `python3 source/bump.py . b203 assetManifest-D3o27EUe-b200.js` and change `av-v167` to `av-v168` in `sw.js`. The records stay and show "No 3D object in current model".
- Remove Stage 3 entirely: switch to `claude/stage2-male-anatomy` (or main) and delete this branch. Neither was changed.
