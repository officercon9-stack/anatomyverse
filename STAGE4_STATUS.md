# Stage 4 status (branch `claude/stage4-female-anatomy`, 7 Dec 2026)

Starting commit: `e8fc73cbb5531054066c1644ff29d1142b051fd6` (end of `claude/stage3-male-anatomy`). Main is at `41bbcbde24d74d586a52d11a293745973db4a621` and was not touched; the Stage 3 branch was not touched. Not merged, built, deployed, published or uploaded.

## What the brief asked for and what exists
No licensed 3D model exists for most of the female structures, so most items are blocked, not built. Full source check in `THIRD_PARTY_ASSETS.md` (last section) and `STAGE4_COMMISSIONING_SPEC.md`.

| Brief item | Result |
|---|---|
| 2. Mons pubis, labia majora/minora, clitoris (glans, body, crura, bulbs, hood), vestibule, urethral and vaginal openings, hymenal tissue, Bartholin and Skene glands, perineal body | **Blocked: no licensed mesh.** The app's existing mons pubis, labia, clitoris (+ hood), vulva and vagina are generated schematic shapes; I did not replace or delete them. They now carry a **"Schematic 3D shape"** chip (vulva, mons pubis, labia majora, labia minora, clitoris, vagina, vaginal opening). Items without any shape in the app (separate glans/body/crura/bulbs, vestibule, hymen, Bartholin and Skene glands, perineal body) are in the commissioning spec (items 4 to 14). The clitoris view says plainly that the deeper parts are not modelled. |
| 3. Uterus, cervix, tubes, ovaries | **Already in the app** (HuBMAP, CC BY 4.0, scan-derived). Unchanged. **Not done:** separate left/right ovary, tube segments (isthmus, ampulla, infundibulum), uterine fundus/body/isthmus, internal/external os as selectable records. Their meshes already exist as separate nodes but all map to one record (`uterus`, `uterine-tube`, `ovary`, `cervix`), so splitting them changes existing objectMap entries, which you told me to preserve. I did not do it; see "Needs your decision". Endometrium, myometrium, perimetrium, uterine cavity, follicles, ligaments: **blocked**, spec items 16 to 19. |
| 4. Bladder, urethra, rectum, pelvic floor, levator ani, coccygeus | **Done for the pelvic floor** (below). Bladder and rectum already in the app (Z-Anatomy, BodyParts3D). Female urethra stays the generated shape (spec item 20). Perineal muscles, pelvic fascia and puborectalis: **blocked**, spec items 21 to 23. |
| 7. Learning views | **Done: eight guided views** (below). |
| 8. Records, search, selection, isolation, restore, left/right, male/female | **Done for the new structures; tested.** |

## Added in this branch
- **Twelve new structures from Z-Anatomy (CC BY-SA 4.0):** left and right coccygeus, iliococcygeus, pubococcygeus, puboanalis, tendinous arch of levator ani, external anal sphincter. `models/zanatomy-pelvic-floor.glb` (+ `models/lite/`), asset `zanatomy-pelvic-floor`, 12 closed meshes, 15,800 triangles, 292 KB. Fitted to the app pelvis with the scale-and-shift already used for the Z-Anatomy ligaments (the bounding boxes of the fitted Z-Anatomy hip bones and the app hip bones agree to within 2 mm). Not enlarged. Shown in both sexes. Parent: "Levator ani and coccygeus" (breadcrumb works).
- **Twelve draft records**, all `pending-expert-review`, text from standard anatomy with FIPAT TA2 and OpenStax cited: 1,771 -> 1,783; the 1,771 existing records unchanged (checked field by field). `source/make_stage4_pelvic_records.py`, `source/stage4_pelvic_records.json`, applied with `source/add_draft_records.py` (pure insertion, 12 safety checks).
- **objectMap:** only the new asset's twelve node names map to the twelve new ids. No existing mapping changed.
- **Eight guided female views** in the ✨ Animate menu (works on phones): 1 external genital anatomy, 2 clitoris, 3 internal reproductive organs, 4 uterus and cervix, 5 tubes and ovaries, 6 female urinary anatomy, 7 pelvic floor and perineum, 8 midline order (sagittal). Each switches to the female model, isolates its structures and frames them; "Show all" in the View tab restores. The notes under each button say what is not modelled (wall layers, deeper clitoris, follicles). `source/add_female_view_buttons.py`.
- **The same eight views as narrated step-throughs** (33 steps, draft text) in the desktop Explore panel (More: animations and practice > Pathway sequences; that panel is hidden on phone-width screens). `source/add_female_views.py`.
- **"Schematic 3D shape" chip** on the seven generated female structures (one string change).
- Tests, docs, tools: `tests/stage4_regression.js`, `STAGE4_COMMISSIONING_SPEC.md` (draft, not sent), this file; evidence and screenshots in `experimental/stage4/`.

## Geometry and anatomical quality (`experimental/stage4/pelvic_floor_mesh_quality.json`)
- 12 meshes, all closed (watertight), no degenerate faces; one component each except coccygeus (2: a small separate fragment in the Z-Anatomy source). Left/right on +X/-X as in the app.
- They are Z-Anatomy's low-resolution shapes: thin sheets with small volumes (0.5 cm3 external sphincter to 8 cm3 iliococcygeus), smaller than a real levator ani. They read correctly as a pelvic floor sling in the views but are not scan-quality.
- Source overlap: Z-Anatomy's own puboanalis/pubococcygeus touch its bladder base; with the app's separately fitted bladder the same slight overlap shows. Not corrected (no distortion).
- Frame: the app skeleton is male-derived for both sexes, so the female organs and these muscles sit in a male-shaped pelvis. Nothing here corrects that.
- The older BodyParts3D "Levator ani and coccygeus" mesh is still drawn, so the pelvic floor now shows both the old single shape and the twelve new parts. Not removed (no deleting working models).
- Rest of the female anatomy is unchanged: uterus, cervix, tubes and ovaries are scan-derived (HuBMAP); vulva, clitoris, vagina and female urethra remain generated schematic shapes.

## Mobile performance (`experimental/stage4/` measured in headless Chrome with software rendering, so absolute times are not phone times)
- Added download: 292 KB (+1 GLB; full female load 8,580 KB vs 8,288 KB at Stage 3). Added triangles: 15,800 (about 3 percent of the default scene). Time to load the new model after the app starts: about 0.6 s; time to store ready unchanged (0.70 to 0.83 s); JS heap about 100 MB, unchanged.
- Android packaging step from `.github/workflows/android.yml` simulated (copy, delete full-size top-level GLBs, keep `models/lite/`): the app run from that folder loads the new model from `models/lite/`, no 404, no errors.
- **Not tested on a real Android device or Capacitor build**, and frame rate not measured.

## Regression (`tests/stage4_regression.js`, **364 of 364 pass**; `experimental/stage4/regression/regression_results.json`)
At 360x740, 393x852 and 412x915: record counts and no changes to existing records vs Stage 3; each of the twelve new structures in female and in male mode (select, in 3D model, pending badge, isolate, restore); search for four of them (left and right); parent breadcrumb; the "Schematic 3D shape" chip on the seven generated structures and its absence on five scan-derived ones; all eight views (run from the Animate menu, switch to female, isolate, restore); every Stage 2 and Stage 3 check (ejaculatory duct, cord vessels, neighbours, scrotum/penis chips, sex switching); lessons, a lesson, quiz, FCPS, clinical list and case, reproductive list; credits page lists the new asset; the 4 November statement; no page errors. Separately: desktop Explore panel lists the eight sequences (1280 px).

## Outstanding expert-review items
- Text of the twelve records and of the eight views; the puboanalis arrangement (TA2 lists it under pubococcygeus; Z-Anatomy models it separately); puborectalis is absent from the source.
- Whether the Z-Anatomy pelvic floor shapes are acceptable teaching models given their thinness and the overlap with the bladder.
- Everything in `STAGE4_COMMISSIONING_SPEC.md`.
- The app owner's 4 November statement still covers only the 1,763 original records; none of the new records is expert-reviewed.

## Needs your decision
1. **Split the existing uterus, tube and ovary nodes into separate records** (left/right ovary, isthmus/ampulla/infundibulum per side, fundus/body/lower segment, internal/external os). The meshes already exist; each would need a new record and a changed objectMap entry. Isolating a parent already includes its child records, so parent selection should keep working. I have not done it and have not written the records.
2. **Retire the old BodyParts3D levator ani mesh** now that the Z-Anatomy parts cover it, or keep both.
3. Send `STAGE4_COMMISSIONING_SPEC.md` to suppliers yourself if you want quotes (nothing sent, nothing bought).
4. Merge, build, deploy or Play upload: not done, need your explicit approval.

## Rollback
- Switch the new pelvic-floor model off: `python3 source/duct_switch.py . off zanatomy-pelvic-floor`, then `python3 source/bump.py . b207 assetManifest-D3o27EUe-b203.js` and change `av-v171` to `av-v172` in `sw.js`. The twelve records stay and show "No 3D object in current model".
- Remove the eight view buttons: `python3 source/add_female_view_buttons.py . --remove`, then `python3 source/bump.py . b207 AnatomyViewer-C5q0xwNu-b206.js` and bump `sw.js`.
- Remove everything: switch to `claude/stage3-male-anatomy` (or main) and delete this branch. Neither was changed.
