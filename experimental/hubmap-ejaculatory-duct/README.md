# EXPERIMENT: HuBMAP ejaculatory duct (not part of the app)

Isolated on branch `claude/stage2-male-anatomy`. Not referenced by the asset manifest, objectMap, records or any code. Nothing here ships. Delete the folder to remove it.

## Files
- `hubmap-ejaculatory-duct-demo.glb`: the two ducts, simplified to 6,000 triangles each (maximum deviation about 0.075 mm), in the app frame (metres), nodes `ejaculatory-duct-right` and `ejaculatory-duct-left`.
- `side_by_side.png`: current app model, HuBMAP set, and overlay.
- `findings.json`: measurements. `register_and_render.py`, `mesh_tests.py`: scripts (paths point to a local clone of the HuBMAP releases and to Z-Anatomy data used for measurement).

## Licence and attribution
- Source: HuBMAP Human Reference Atlas, "3D Reference Organ for Prostate, Male" v1.1, `VH_M_Prostate.glb`, release HBM229.TSCH.665 (DOI 10.48539/HBM229.TSCH.665), from the ccf-releases repository.
- Licence: CC BY 4.0 (stated on the release page for this exact asset). Creators named there: Kristen Browne and Heidi Schlehlein; reviewer Douglas Strand. Data from the Visible Human Male, provided by the US National Library of Medicine.
- Changes made (CC BY 4.0 requires saying so): node `VH_M_ejaculatory_duct` split into its two ducts, axes rotated to the app frame, uniformly scaled 0.945 and shifted to the app's prostate centre, and decimated to 2,000 triangles each.
- If ever integrated, the credits page must carry this attribution and the change note.

## Findings (details in `findings.json`)
- Geometry: two watertight, consistently wound components, no degenerate faces. Source has 66,688 triangles for about 2.2 cm of duct, far too dense for the app; at 6,000 triangles each the largest deviation is about 0.075 mm.
- Scale: each duct is about 22 mm long and about 0.4 mm mean diameter after scaling. Length fits the textbook figure of about 2 cm; the calibre is thin, so it would be almost invisible on a phone unless drawn thicker (a display change an anatomist should approve).
- Orientation and position: with centre and uniform-scale registration only, 100 percent of sampled duct points lie inside the app's prostate. The ducts run from the posterior-superior surface, where the vesicle bases sit, forward and down through the gland. Plausible, not expert-checked. The app's prostate is a smooth egg, the HuBMAP gland has a real shape, so the fit is approximate (gland extents differ: HuBMAP 3.0 x 3.1 x 3.6 cm, app 3.6 x 3.3 x 2.3 cm).
- Left/right: the file's own labels are inconsistent (prostate zones named L sit at +x; the vas deferens named L sits at -x). The ejaculatory duct is one node holding both ducts, so right/left here was assigned by position (negative x is the patient's right in the app frame), not by the file's labels. Needs expert confirmation.
- Selection and isolation (geometry only, not in the app): the two ducts are separate, named, separable nodes, so isolating one is possible. With the prostate opaque none of the test rays picked a duct first; the duct is only pickable when the prostate is hidden or made transparent, and then it is a very thin target.
- Not usable from the same file: the vas deferens are fragments (about 4 to 5 cm, open meshes) and the seminal vesicle is a single fused, open mesh.

## Decision needed
Integration would need: a thicker display calibre, a transparent-prostate or isolate view for picking, the draft `ejaculatory-duct` record added, and an anatomist's check of placement and left/right.

## In-app test (Stage 2, 7 Dec 2026) - `inapp_test.js`, `inapp_results.json`, `duct_modes_393x852.png`
Run on a throwaway copy of the real app (the two draft records and an experimental asset entry are added to copies only; the repo's manifest, objectMap and records are untouched). 393x852 phone viewport.
- **Correction:** the first demo GLB was in the wrong axis frame (Z-up). It is now exported in the app's Y-up frame, and loads at the right place.
- **Viewing modes:** the app's existing X-ray mode already makes everything except the selected structure transparent (12 percent), and it switches on by itself when the duct is selected. Hidden-prostate and isolate also work (Hide / Isolate). Opaque prostate completely hides the duct, so the transparent or hidden mode is required.
- **Phone visibility without enlarging:** the duct is drawn at true size (about 0.4 mm calibre, 22 mm long, scale 0.945). The only change is a closer camera: for `ejaculatory-duct` the focus distance goes down to 5 cm and the zoom limit to 3 cm (other structures keep 28 cm and 15 cm). At that distance the ducts are about 4 to 5 px wide and 190 px long on the phone screenshot. No geometry was thickened. A "true size" statement is in the sheet chip text.
- **Left/right:** right duct = negative x, left = positive x in the app frame (patient's left is +x), by position. The sheet shows the chip "Left/right by position · pending expert check". The two ducts converge near the midline (centres 0.4 mm and 0.7 mm either side), so the assignment is subtle and needs an anatomist.
- **Selection:** with the duct selected (x-ray emphasis on), 72 of 105 grid clicks around its centre selected it; the other 33 hit empty see-through space and selected nothing. Nothing else was ever selected. With selection cleared and the prostate opaque, clicks select the prostate (0 of 105 on the duct), as expected. With prostate, urethra and bladder hidden, 34 of 105 clicks selected the duct (36 hit the rectum behind it). With only the prostate hidden, the urethra and bladder in front take the clicks (0 on the duct). So the duct is reachable through search or the structure list, and by tapping once it is selected, not by tapping blindly in the default view.
- **Isolation:** `isolate(['ejaculatory-duct'])` shows only the duct; `restoreVisibility` brings everything back.
- **Regression:** prostate, seminal vesicle, testis and scrotum still select; male/female switching works; no page errors.
- **Code added on the branch (inert until the record and asset exist):** the closer camera for this one id (viewer chunk) and the left/right chip (structure sheet chunk).
