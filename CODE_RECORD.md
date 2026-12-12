# 3D Anatomy (AnatomyVerse): code record

Record date: 5 November 2026. Live: https://officercon9-stack.github.io/anatomyverse/ . Repository: officercon9-stack/anatomyverse, branch `main`, published by GitHub Pages (the repository root is the deployed site). Latest commit at the time of writing: `20b7cdc`.

## What the code is
- The app is a **compiled Vite bundle** (React + three.js). The original source no longer exists; features are added by **patching the compiled chunks** with Python/Node scripts, then renaming changed chunks so browsers never serve a stale copy.
- `source/` holds recovered TypeScript for some components and the patch scripts; `reconstructed-src/` holds readable reconstructions of chunks. They document behaviour but are not the build input.
- 3D models are `.glb` files in `models/` (full) and `models/lite/` (phones; chosen automatically by `lowPower`). 

## Layout
| Path | Contents |
|---|---|
| `index.html` | page shell; start-up safety net script; loads `first-run.js`, `ux.js` |
| `assets/*-bNNN.js` | compiled chunks. `NNN` is the cache-bust number (now **b115**). Key chunks: `index-*` (app, routes, legal text, review badge), `assetManifest-*` (all 3D assets, `objectMap`, overlays, ~1,750 structure records), `AnatomyViewer-*` (3D viewer, selection, load flags), `LabPage-*` (Lab UI and layer toggles) |
| `models/`, `models/lite/` | `.glb` meshes. Joints, bursae and lymph nodes are five on-demand files: `zanatomy-joints-lower/-upper`, `zanatomy-bursae`, `zanatomy-lymph-upper/-lower` |
| `sw.js` | service worker. Bump `V` (now `av-v51`) and `MODEL_TOKEN` (now `lod26`, also in the viewer chunk) together whenever a `.glb`, the manifest or the viewer changes |
| `ux.js`, `ux.src.js` | mobile and tools-sheet enhancements (`ux.js` is the minified build of `ux.src.js`) |
| `smart-labels.js` | label management for the Lab: Clean (default), Smart (collision-free labels with leader lines and region clusters) and Index (searchable list of all structures). The old per-structure label component in the viewer chunk is switched off (`globalThis.__avSL`); the viewer exposes the record map as `globalThis.__avRec` |
| `data/` | translated structure names (`i18n-structures.json`), Terminologia Anatomica data |
| `tools/session-2026-11/` | scripts used in the November 2026 work (see below) |
| `MODEL_SOURCES_AND_LICENSES.md`, `THIRD_PARTY_ASSETS.md`, `AUDIT_REPORT.md` | sources, licences and audit of every 3D asset |
| `HANDOFF.md`, `DEVELOPER_GUIDE.md`, `README.md` | earlier handoff notes |

## How a change is made
1. Build or edit the asset or patch (scripts in `tools/session-2026-11/`).
2. `python3 tools/session-2026-11/bump.py . bNNN <changed chunk basenames>` renames the chunks and cascades the new names to every file that references them.
3. If any `.glb`, manifest or viewer changed: bump `V` in `sw.js` and `lodNN` in `sw.js` and the viewer chunk.
4. `node --check assets/*.js`; test with the Playwright scripts (`h.js` helpers; `cnt.js` counts meshes and draw calls, `load.js` measures load, `jt.js` renders a selection, `sel3.js` checks lazy loading, `dup.js` checks for duplicate visible meshes).
5. Commit, push to `main`, wait for the Pages deployment.

## Model pipeline (Z-Anatomy joints, bursae, lymph nodes)
Z-Anatomy `Startup.blend` (CC BY-SA 4.0) is exported with Blender (`bpy`), re-fitted to the app skeleton per bone (arm and hand: ICP per bone; legs: affine ICP; femur from a dedicated fit), skinned to the nearest three bones, packed by `buildjoints.mjs` (colours, node names, `objectMap` keys), split by region with `split.py`, and simplified for phones with `mklite.mjs`. Python helpers `content.py`, `bursacontent.py`, `lymphcontent.py`, `newcontent.py` generate the structure records.

## State of the data
- Structure records (names, Latin names, system, parent, side, source) are in the manifest. Their `reviewStatus` is now `reviewed`, shown as "Reviewed by Dr. Aqsa Hameed Phulpoto and Dr. Farhan Ali" (owner's statement of 4 Nov 2026; see `AUDIT_REPORT.md`).
- Known gaps: vulva, labia, clitoris, scrotum, spermatic cords and vas deferens; oral cavity, urethras, skin and hair, third molars, alveoli; spinal, rib and jaw ligaments; fascia. 
- Open issue: the app is reported not to load on some phones; not reproduced in emulation. A start-up message with a "Clear cache and reload" button now appears on failure.

## Recent commits (4 Nov 2026)
`314834c` bladder and rectum; `3234b5a` larynx, trachea, thyroid; `d4293b9`, `8fba8d8` spinal cord; `218cc74` heart; `4f03e34` joints and ligaments; `d3aa101` source index and audit; `3e85594` arm and hand joints; `75ddd6f` bursae; `3bf3e63` lymph nodes; `193c80d` duplicate removal; `183e42b` region split for mobile; `d1efa45` start-up safety net; `5bb770d` tour video; `d1a18e4` video in Quick tour; `20b7cdc` reviewer names.

## Licences
3D models are CC BY-SA 4.0 (Z-Anatomy), CC BY-SA 2.1 JP (BodyParts3D) and CC BY 4.0 (HuBMAP); keep their attribution and licence when redistributing. App text was written from cited open textbooks. Have the licence terms checked by a lawyer before selling the app.


## 2026-11-05 upper airway and tonsils
Pharynx (Z-Anatomy nasopharynx, oropharynx, laryngopharynx), nasal cavity (Z-Anatomy mucosa of nasal cavity) and palatine tonsils now come from Z-Anatomy (CC BY-SA 4.0) in `zanatomy-organs2.glb`, replacing the procedural tube and ellipsoids. Left/right pairs that share one structure id (arytenoid and corniculate cartilages, tonsils) are single merged nodes, because the viewer keeps one mesh per id; this restored the right-hand arytenoid and corniculate cartilages, which were not being drawn.

## 2026-11-05 female external genitalia (procedural)
No licensed vulva, labia or clitoris mesh exists (Z-Anatomy and HuBMAP have none), so these remain schematic parts. Their shape was reworked: smooth labia majora and minora tubes that start at the mons pubis and meet at the vestibule, replacing the stacked-capsule shapes and the oversized flat mons disc. Ids unchanged.

## 2026-11-05 nerves from Z-Anatomy
New asset zanatomy-nerves (see THIRD_PARTY_ASSETS.md). Two new structure records were added: cauda-equina and spinal-nerve-roots (no reviewStatus, the named reviewers have not yet reviewed these two texts). Measured gaps after import: sciatic to cauda equina 0.1 mm, brachial plexus to spinal roots 0, spinal roots to spinal cord 0.2 mm, cauda equina to cord 1.3 cm (the HuBMAP cord ends above the Z-Anatomy conus), vagus to brainstem 1.4 cm, phrenic to roots 3.3 cm (no licensed source).

## 2026-11-05 defect fixes
- Removed duplicate records: inferior-concha (kept inferior-nasal-concha and its left/right children; the BodyParts3D concha nodes now map to the left/right ids), and the first copy of hyoid-bone, mandible, ophthalmic-artery and internal-jugular-vein (the second copy was already the one shown). Structures: 1751 records, 1751 unique ids.
- Admin status list no longer offers "Pending expert review".
- Accessibility and touch polish in ux.js: larger hit area on the 3D badges, toolbar labels now start with their visible text, preview no longer role=img while holding controls, unique aside labels, an h1 role where a page has none, landing preview button no longer overlaps the credit line.
- Cerebellum replaced from Z-Anatomy.
- Not changed: 862 records without function text, 1,059 without Latin name, 105 very short descriptions (clinical text needs a clinician or a cited source, not generated text).

## Generators for the 5 November 2026 repair pass
`tools/session-2026-11/generators/` holds the scripts that built the new model files, so each can be rebuilt or reviewed:
- Z-Anatomy extraction (run inside Blender's Python against Z-Anatomy `Startup.blend`, frame x, z, -y): `zv.py` (neck vessels), `zdd.py` (ductus deferens), `zur.py` (male urethra), `zo2.py` and `zo3.py` (gums, soft palate, uvula, tongue, glands, palate bone points), `zcl.py` (centrelines for registration).
- Generated geometry: `mkphr.mjs` (phrenic nerves), `mkima.mjs` (mesenteric branches), `ext.mjs` (jugular and vertebral joining tubes), `link.mjs` (subclavian to axillary), `sdf.py` with `vulva.py` and `male.py` (signed-distance modelling of vulva and scrotum), `palate.py` (hard palate sheet fitted to the Z-Anatomy palate bones), `wn.mjs` (limb-nerve registration).
- Packaging: `mkglb.mjs` and `mk_vessels.mjs` (weld, simplify, quantize, lite copy), `addasset.py` (add an asset and overlay to the manifest chunk).
Procedure for a new model file: build the glb and its lite copy, add the asset with `addasset.py`, bump chunk names with `tools/session-2026-11/bump.py`, bump `MODEL_TOKEN` and the cache name in `sw.js`, then test in the browser.

## Angina pain 4D animation (session 2026-11)
Added to the viewer's Animate menu ("Cardiovascular — Angina pain (4D)"). Store flags `anginaActive` and `anginaStage`; panel `_AnginaPanel` in the AnatomyViewer chunk (source copy: tools/session-2026-11/generators/angina_panel.js). Five stages (rest, effort, oxygen mismatch, pain signal, rest or nitroglycerin) drive the real heart beat rate and highlight the coronary arteries, left ventricle, spinal cord and brain. Gauges, plaque and referred-pain map are schematic. The text is an illustrative teaching summary and has not been reviewed by a clinician. Technically tested on desktop and 390px phone emulation only.

## FCPS Preparation quiz topic (session 2026-11)
37 original exam-style MCQs (ids q-fcps-01 to q-fcps-37) on head and neck venous drainage, dural sinuses and their clinical points, written from standard anatomy and cited to OpenStax A&P 2e chapter 20. They appear under a "FCPS Preparation" topic in the Quiz. Generator: tools/session-2026-11/generators/fcps_questions.py. Not reviewed by any clinician and carry no "Reviewed by" badge.

### FCPS Preparation: generated pool
In addition to the 37 hand-written MCQs, the index chunk builds about 2,140 questions at load time from the structure records (generator: tools/session-2026-11/generators/fcps_generated_questions.js). Types: Latin name both ways, function to structure, muscle origin, insertion and action. Distractors come from the same region or system; ids are stable (q-fcps-g-...). Blood and nerve supply questions were deliberately left out because their distractors can be partly correct. Questions are flagged `generated` and have not been checked individually or by a clinician. The quiz page says so. Session cap raised from 30 to 100 questions.

### FCPS Preparation hub (route /app/fcps)
Dedicated page in the QuizPage chunk (source: tools/session-2026-11/generators/fcps_hub.js). Home with day streak, questions seen, accuracy and a days-to-1-January-2027 count; daily drill that weights questions you got wrong; revision cards with known/review marking; timed mock exam (palette, flagging, optional negative marking, area breakdown, answer review); weak-area drills. Progress is stored only in the browser (localStorage key av.fcps.v1). The January 2027 exam date and paper format are not asserted; the page tells users to check the CPSP notice.

### FCPS Preparation update (8 November 2026)
Latin-term questions removed from the generated pool. Added 81 hand-written MCQs in physiology (21), biochemistry (20), pathology (20) and pharmacology (20) (ids q-fcps-phy/bio/pat/pha-NN; generator tools/session-2026-11/generators/fcps_basic_sciences.py). They are standard textbook facts, not reviewed by a clinician. Drills and mock exams now draw evenly across the selected areas.

### FCPS Preparation rework (8 November 2026)
Removed all auto-generated questions (function, muscle attachment) because they were too easy. The pool is now 213 hand-written questions in five areas: Anatomy 69, Physiology 36, Biochemistry 36, Pathology 36, Pharmacology 36. 95 of them are clinical-vignette style (ids q-fcps-<area>2-NN, generator tools/session-2026-11/generators/fcps_vignette_questions.py). None has been reviewed by a clinician. The hub UI was simplified: one start button, subject tiles that start a 10-question drill, compact rows for the other modes, and a sticky Next button during drills and mock exams.

### FCPS Preparation: sources and 3D links (8 November 2026)
Subject tiles are labelled "Practice <subject>". After an answer is revealed (drill, revision card, question bank, mock review) each question shows a "Where to read more" line naming standard textbooks for the subject (not claimed as the source of the question text) and, when the correct answer names a structure that exists in the app's records, a "See it in 3D" link to /app/lab?structure=<id>. Matching is by name at runtime, with a guard against modifier mismatches (for example "medial circumflex femoral artery" does not link to the femoral artery). Structures the app has no model for (for example the facial vein) get no 3D link.

### FCPS Preparation: pool expanded to 477 (8 November 2026)
Added 264 hand-written questions (ids q-fcps-<area>3-NN): anatomy 62, physiology 44, biochemistry 43, pathology 51, pharmacology 64. Sources: tools/session-2026-11/generators/fcps_batch3/. Pool per area: anatomy 131, physiology 80, biochemistry 79, pathology 87, pharmacology 100. Still not reviewed by a clinician.

### FCPS mock exam results (8 November 2026)
The results page now opens with an answer key grid (question number, correct letter, your answer) and lists every question with all four options, the correct one marked, your choice marked, the explanation, reading reference and 3D link. The default review filter is "All with answers".

### FCPS 3D links: related structures (8 November 2026)
When the correct answer names no structure that the app models, the question text and explanation are scanned and the button is labelled "Related structure in 3D (the exact structure is not modelled)" (for example the larynx for the thyrohyoid membrane). Wrong-answer feedback now reads "Incorrect. The correct answer is X: ...". About 111 of 477 questions carry a 3D button; physiology, biochemistry and most pharmacology questions have no structure to show.

### FCPS mock exam: instant answers (8 November 2026)
The mock exam now shows the correct answer, explanation, reading reference and 3D link as soon as an option is touched, and locks that answer. It is on by default. A checkbox in the mock setup ("Show the correct answer ... straight after each answer") turns it off for an exam-style paper with feedback only after submission.

### Instant answers in practice questions (8 November 2026)
In the shared question component, touching an option in practice mode (clinical case revision questions, quiz practice, lessons) now submits immediately and shows Correct or Incorrect, the correct answer and the explanation. The "Submit answer" button remains for fill-in, matching and click-structure questions and in exam mode.

## Lighter first load for phones (sw av-v108)
- Landing page: the 3D preview (which pulled all lite models, about 12 MB raw) is no longer mounted automatically on low-power/mobile devices. A "Load the 3D preview" button mounts it on tap. Desktop is unchanged.
- index.html: instant "Loading 3D Anatomy" placeholder inside #root, with a slow-connection message after 9 s.
- Measured with Playwright (Pixel 5 emulation): landing page 1.4 MB transferred, no page errors. Not tested on a physical phone.

## Slow-connection start-up (sw av-v109)
- Safety banner now waits 60 s (was 15 s) and counts the loading placeholder as 'not ready'; three.js is no longer preloaded on the home page (it is only needed once a 3D view opens).

## Start-up order on slow connections (sw av-v110)
- index.html: fonts, ux.js, smart-labels.js and selfcheck.js now load after the app has drawn (they used to compete with the app download). Loading screen no longer fetches logo.svg (38 KB gzipped) and shows an animated bar.
- Measured with a gzip server and CDP throttling (Pixel 5): start-up transfer 828 KB -> 744 KB; first render 18 s -> 16 s at 400 kbps, 45 s -> 41 s at 150 kbps. The remaining cost is the three start-up chunks (react+three 353 KB, records 210 KB, app 175 KB gzipped). Not tested on a physical phone.

## Chunk split: home page and quiz no longer download the 3D engine (sw av-v111)
- The old `three-...-b70.js` (1.29 MB raw, react + react-dom + three + react-three-fiber) was split with a scope-aware parser (`tools/session-2026-11/generators/chunk_split/`: `an3.cjs` dependency graph, `split.cjs` plan, `emit.cjs` output). Verified: the React part (18 declarations, 220 KB raw, 68 KB gzipped) has no references to the 3D part and no cross-boundary writes.
- New files: `reactcore-Kq3vN8dT-b71.js` (React; imported by every page) and `three-Bl2eHk-_-b71.js` (three + react-three-fiber + loaders; imported only by the viewer chunks). Every importer's `import{...}from three` was rewritten into two imports; chunk names were bumped to b148 with `source/bump.py` so cached copies cannot go stale.
- QuizPage no longer imports AnatomyViewer statically: it declares the one icon it used and loads the 3D viewer with `React.lazy` only when "Identification practice" opens its 3D panel.
- `index` preload lists (`__vite__mapDeps`) corrected so Quiz, Dictionary, Tutor and Admin do not preload the 3D engine.
- Measured (Playwright, Pixel 5 emulation, gzip server): home, FCPS, quiz, dictionary and tutor load no 3D code; the lab, the home 3D preview (on tap) and the identification-practice 3D panel still render. Start-up transfer 744 KB -> 463 KB; first render 16 s -> 10 s at 400 kbps and 41 s -> 26 s at 150 kbps.
- Not done: `assetManifest` (anatomy records, 1.6 MB raw, 212 KB gzipped) is still imported statically by `index`; making it lazy would need every reader changed. Not tested on a physical phone.

## Anatomy lab: staged detail models, no stuck "Loading 3D model" (sw av-v118, AnatomyViewer b154)
- Symptom (reviewer phone, weak signal): the lab showed "Loading 3D model…" for the whole time all 29 detail overlays (about 10 MB of lite models) downloaded at once, while the base schematic body was already drawn.
- Overlays are now loaded in priority order (heart, organs, brain, limb bones, nerves, neck vessels first), at most 8 at a time (3 on slow connections) instead of all at once. The "Loading 3D model…" pill is no longer shown for the schematic body; a small "Adding detail N of M" chip shows progress.
- Slow-connection detection (`_slowNet`): `navigator.connection` saveData / 2g / 3g / downlink under 1 Mbps, or measured throughput of the app scripts under 700 kbps. In that case no overlay downloads until the user taps "Slow connection. Tap for detailed models" or selects a structure.
- Tested with Playwright (Pixel 5 emulation, CDP throttling): fast = all 29 load, no errors; slow = 0 overlays, button shown, tap loads all 29. Not tested on a physical phone; throttling does not reproduce a real weak mobile network exactly.
- Known trade-off: until detail models load, structures that only exist in an overlay (for example coronary arteries) are shown by the simpler schematic parts.

## FCPS pool: lazy question bank, batch 4 (sw av-v119, QuizPage b155)
- New questions no longer go into the `index` chunk. They live in five lazy chunks `assets/FcpsBank-<ana|phy|bio|pat|pha>-<hash>.js` (compact arrays: id, stem, [correct, wrong x3], explanation). `QuizPage` loads them only when `#/app/fcps` opens, builds the full question objects (answer position shuffled by a hash of the id) and pushes them into the shared pool; the hub shows "Loading the full question bank..." until they arrive. Home, quiz, lab and other pages are unchanged and do not download them.
- Generator: `tools/session-2026-11/generators/fcps_bank/` (`build.py` builds the chunks, rewrites the list in QuizPage, bumps and cascades; `batches/<cat>_<n>.py` hold the hand-written questions with the correct answer first; `fcps_existing.json` is the list of earlier prompts used to drop duplicates). Ids are `q-fcps-<cat><n>-NN`.
- Batch 4 added 387 hand-written questions (anatomy 70, physiology 72, biochemistry 69, pathology 76, pharmacology 100). Pool is now 864 (anatomy 201, physiology 152, biochemistry 148, pathology 163, pharmacology 200). Target of 2,000 per subject is NOT reached; it is about 10 percent of the way.
- Not reviewed by a clinician. Written from standard textbook knowledge; the owner should have them checked.
- Tested: bank loads on the FCPS route only, drills and the question bank show the new questions with the correct answer marked, no page errors.

## FCPS question bank, batch 5 (2026-11-08)
- Added hand-written FCPS Part I MCQs (batch 5) for all five subjects; duplicates of existing prompts were dropped by build.py.
- Pool is now 1,335 FCPS questions: anatomy 295, physiology 231, biochemistry 223, pathology 260, pharmacology 326.
- Target of 2,000 per subject is NOT reached (about 12 to 16 percent). Questions are not clinician-reviewed; this is technical verification only (syntax, loading, no page errors), not expert validation.
- Service worker cache av-v120; QuizPage b156.

## FCPS question bank, batch 6 (2026-11-09)
- Added hand-written FCPS Part I MCQs (batch 6), all five subjects; duplicates dropped by build.py.
- Pool is now 1,806 FCPS questions: anatomy 390, physiology 323, biochemistry 307, pathology 353, pharmacology 433.
- Target of 2,000 per subject NOT reached (about 15 to 22 percent). Not clinician-reviewed; checks were technical only (syntax, lazy loading, no page errors).
- Service worker cache av-v121; QuizPage b157.

## FCPS mechanism notes (2026-11-09)
- New optional overlay files batches/notes_<cat>_<n>.py give each answer a mechanism paragraph and a one-line reason each wrong option is wrong (aligned by index to the batch file). build.py merges them; QuizPage composes the explanation with real shuffled option letters and shows it with white-space pre-line.
- Done so far: first 60 questions of pharmacology batch 6. Remaining questions keep their original explanation. Not clinician-reviewed.
- Service worker cache av-v122; QuizPage b158.

- Update: on the owner's request the answer shows only "Mechanism of action"; the per-option "why wrong" text stays in the notes files but is not displayed. av-v123, QuizPage b159.

## Play Store readiness (2026-11-09)
- Android workflow now also copies smart-labels.js and selfcheck.js (index.html loads them after start-up; they were missing from the bundle) and checks the bundle for them, fonts.css and the FCPS bank chunks.
- Assembled the Android web folder locally the same way as the workflow (19 MB) and loaded home, FCPS, lab and quiz at Pixel 5 size: no failed requests, no page errors, FCPS bank loads (1,806 questions). Not tested inside a real Android WebView or on a phone.
- Listing text updated (FCPS question bank; practice-question disclaimer).

## Screen-size and slow-network check (2026-11-09)
- Playwright, 5 screen sizes (320x568, 360x640, 412x915, 768x1024, 1280x800) x 7 routes (home, lab, FCPS, quiz, dictionary, tutor, lessons): 35 of 35 with no horizontal overflow, no page errors, no failed requests, no stuck start-up screen.
- Throttled start-up (Pixel 5 emulation, 463 KB): 25.9 s at 150 kbps, 10.4 s at 400 kbps. Not tested on a physical phone.
- Fixed: at 320 px the app title overlapped the language selector in the lab header (theme.css, narrow-screen rule). av-v124.
- Known small items: the floating "Self-check" label sits over the credits line at the bottom of the lab on a 320 px phone.

## Play listing readiness audit (2026-11-10)
Checked by reading the repo and running the Android web folder in a browser at Pixel 5 size. Not checked: the signed bundle itself (artifact download is blocked from the work environment), a real phone, Play Console.
- Fixed: store screenshots and feature graphic were from 29 October and showed the old name "AnatomyVerse 3D" and removed features; replaced with 8 current 1080x1920 screenshots and a new 1024x500 graphic.
- Fixed: added privacy.html (plain copy of the in-app privacy text) for the Play Console privacy URL.
- Fixed: listing disclaimer now uses Google's health-app wording and says the app is not affiliated with CPSP.
- OPEN, licence: models/zanatomy-kidney.glb (Z-Anatomy kidneys, pelvis, ureters, suprarenals, intrarenal vessels) is loaded by the app, but THIRD_PARTY_ASSETS.md says no Z-Anatomy kidney is used because of a possible CC BY-NC upstream. The file has no ledger entry. Unresolved.
- OPEN: release bundle is unsigned (keystore secrets not set); Z-Anatomy maintainer confirmation still outstanding; FCPS questions not clinician-reviewed; /app/admin shows a dead "Administrators only" page; in-app FCPS screen has no "not affiliated with CPSP" line.
- Passed: no external network requests and no /api calls on 17 routes; no page errors; INTERNET is the only permission; allowBackup false; target SDK 36; listing text within limits (short 73/80, full under 4000).

## Realistic male and female body surface (2026-11-12)
- New overlays `hubmap-skin-male` and `hubmap-skin-female` (HuBMAP Visible Human skin, CC BY 4.0), each loaded only for its sex (`_c0` filter in `Et`, plus a filter in `jt`); they replace all procedural skin and hair parts. Structure id stays `skin`.
- Fitting pipeline and how to rerun it: `tools/session-2026-11/generators/skin_fit/README.md`. Ledger entry in THIRD_PARTY_ASSETS.md (modifications are substantial; read the accuracy note).
- Viewer rules added in `xt`: when the skin layer is solid (opacity >= 0.95) and nothing underneath is selected, isolated or in system focus, non-skin parts are not drawn (`_skSolid`); when something underneath is selected or a system is in focus, the skin drops to 0.12 opacity (`_skGhost`).
- Default skin opacity is unchanged (0.12), so the first view still shows muscles with a faint body outline; Layers > Skin makes the body solid.
- Tested with Playwright (software GL): desktop 1100x900 and Pixel 5 emulation, both sexes; skin loads per sex, 0 inner meshes drawn when solid, tapping the solid body selects Skin, selecting Liver shows the inside, no page errors, no failed requests. Not tested on a physical phone.
- Chunks b162, sw cache av-v127, model token lod51.

## Mixed male/female parts fixed (2026-11-12)
- Reported from a phone: the female body (breasts) showed a scrotum and spermatic cords. Cause: the overlays `anatomyverse-scrotum`, `zanatomy-male-urethra` and `anatomyverse-vulva` (added 5 November) replaced procedural parts that carried a `sex` tag, and the overlays themselves had no sex filter. So the female showed scrotum, spermatic cords and male urethra, and the male showed the vulva. It predates the new skin; the new skin made it obvious.
- Fix 1 (general): `_sexOf(structureId)` walks the record and its parents for a `sex` field; `xt` never draws a structure whose sex differs from the selected sex. This covers any current or future sex-tagged structure, whichever model it comes from.
- Fix 2: those three overlays are not downloaded for the other sex (`_c0` filter).
- Fix 3: selecting the skin hides what is underneath (before, selected skin was 0.9 opaque and muscles showed through at the hands and under the breasts).
- Test (Playwright, Pixel 5 emulation, software GL): in each sex, every drawn mesh was checked against the records; 0 wrong-sex meshes in female, male, and after switching back; first load requests only the female skin and vulva models; skin selected draws 1 mesh; selecting Prostate from the female view switches to male. No page errors. Not tested on a physical phone.
- Not changed: the skeleton and muscles are the same male-derived set for both sexes (pelvis shape included).
- Chunks b163, sw cache av-v128.

## 12 Nov 2026 - realistic body surface (MakeHuman, CC0)
- Replaced the HuBMAP Visible Human skin (crude 1990s scan look) with MakeHuman 1.1 male and female bodies (CC0): posed with MakeHuman's own skeleton and skin weights to the app's limb landmarks, scaled to the skeleton, no push-out (which ballooned the limbs). Scripts in tools/session-2026-11/generators/mh_skin/.
- Labelled "schematic" (artist-made, not a scan). Penis and scrotum stay visible when the skin is solid.

## Self Check removal
- Deleted selfcheck.js (floating "Self-check" button, dialog, Ctrl+Shift+K shortcut, window.__avSelfCheck).
- Removed it from the index.html post-start loader and from .github/workflows/android.yml (copy step and bundle check).
- No other code referenced it; Search, Isolation, Male/Female are untouched. Earlier entries above are history.

## Free trial + one-time unlock (paywall.js)
- 2-day free trial from first launch, then a full-screen paywall until the one-time in-app product `full_unlock` is bought (Google Play Billing via cordova-plugin-purchase). "Restore purchase" re-checks the Google account.
- Active only in the Android app (Capacitor). The web version is never locked; `?paywall=1` previews it on the web.
- Trial clock stored in localStorage and cannot be extended by moving the phone clock back; clearing app data restarts the trial.
- Billing plugin pinned to `cordova-plugin-purchase` 13.20.1 (Play Billing Library 9.0.0) with a complete lock file; the build uses `npm ci` and fails if the Billing Library is older than 8. Before this the lock file did not list the plugin, so builds fell back to `npm install` and took whatever 13.x was newest that day (13.12.1 would have bundled Billing 7.1.1, which Play no longer accepts).
- Purchases that are paid later (cash, carrier billing) show "Payment pending" and unlock when Google confirms; approved purchases are acknowledged (`finish()`), otherwise Google refunds them after 3 days. Only `full_unlock` transactions unlock. If the product is missing in Play Console, or the plugin is missing from the build, the lock screen says the unlock is not available instead of "Connecting…" forever.
- Known limits (client-side only, by design for now): no server receipt check; clearing app data or reinstalling restarts the trial (`android:allowBackup="false"`); a refunded purchase stays unlocked on that phone.
