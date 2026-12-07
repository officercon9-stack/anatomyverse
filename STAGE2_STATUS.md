# Stage 2 status (branch `claude/stage2-male-anatomy`, 7 Dec 2026)

Not merged, built, deployed, published or uploaded. Main untouched (baseline `c437880ae88a9f41e251bee8523a71a8dc96af9b`).

## What is in the branch
1. **Records:** `ductus-deferens` and `ejaculatory-duct` added (both `pending-expert-review`). 1,763 -> 1,765 records, the 1,763 existing ones unchanged (checked field by field in the running app). `ductus-deferens` has no 3D object.
2. **HuBMAP ejaculatory duct** in the app, true size, CC BY 4.0 attribution and modification note on the credits page. Sheet chips: "Expert review pending", "Left/right by position · pending expert check". X-ray turns on automatically when it is selected (search, list or tap). Camera can go close (5 cm focus, 3 cm zoom limit, this structure only).
3. **Review claims:** on the owner's instruction (12:00, 7 Dec) the "Reviewed by experts" wording is restored everywhere (badges, Home, Quiz, Tutor, Legal page with the dated 4 Nov statement). Only records whose status is not `reviewed` show "Expert review pending": the two new draft records (kept pending as instructed earlier) and 5 older ones. Scrotum and cord keep "Schematic 3D shape"; penis parts "Erect anatomical model". Note: no per-record sign-off exists (review pack sign-off is blank); the badge rests on the owner's 4 Nov 2026 statement.
4. Cache names bumped to `b199` chunks, service worker `av-v164`.

## Changed files (vs main)
- Chunks (renamed by the cache-bust, content changes in four): `assetManifest` (records, duct asset, overlay), `index` (badge, Home, Legal text), `LabPage` (sheet chips), `AnatomyViewer` (close focus, auto X-ray), `QuizPage`, `TutorPage` (wording); all other chunks renamed only. `index.html`, `sw.js`.
- New: `models/hubmap-ejaculatory-duct.glb`, `models/lite/hubmap-ejaculatory-duct.glb`.
- Tools: `source/add_draft_records.py`, `source/stage2_draft_records.json`, `source/duct_switch.py`, `tests/stage2_regression.js`.
- Docs: `STAGE2_STATUS.md`, `STAGE2_RECORDS_PATCH_REVIEW.md`, `REVIEW_CLAIMS_AUDIT.md`, `THIRD_PARTY_ASSETS.md` (entry added), `experimental/hubmap-ejaculatory-duct/` (research, experiment, final screenshots in `final/`).

## Rollback
- **Switch the duct off only:** `python3 source/duct_switch.py . off`, then `python3 source/bump.py . b200 assetManifest-D3o27EUe-b197.js` and change `av-v164` to `av-v165` in `sw.js`. The record stays and shows "No 3D object in current model". `... on` reverses it. Tested.
- **Remove everything from Stage 2:** `git checkout main` and delete the branch (`git branch -D claude/stage2-male-anatomy`); main was never changed. If merged later: `git revert -m 1 <merge commit>`, or redeploy c437880.
- Original models and meshes were not modified or removed (the duct is an addition).

## Tests (all pass, 81 of 81 after the wording change; `tests/stage2_regression.js`, results in `experimental/.../final/regression_results.json`)
At 360x740, 393x852 and 412x915: records vs main; search (ejaculatory duct, vas deferens); select, focus, X-ray auto-on, hide prostate, isolate and restore; 8 neighbouring structures; scrotum, penis and heart sheet chips; male/female switching; lessons, a lesson, quiz, FCPS, clinical list and case, reproductive system list; credits attribution; dated 4 Nov statement; no page errors.

## Needs expert review (unresolved)
- Duct placement and left/right assignment (ducts converge near the midline; sides differ by under 1 mm).
- The app's prostate is a smooth egg, the HuBMAP duct was fitted to it by centre and uniform scale only.
- Duct to epididymis connection (9 mm overhang vs 6 mm lift) not decided; BodyParts3D vas deferens and vesicles not imported (licence unresolved).
- Text of both new records. Scrotum, penile and bulbourethral models still missing or schematic.
