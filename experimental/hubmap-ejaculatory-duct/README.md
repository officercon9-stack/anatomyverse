# EXPERIMENT: HuBMAP ejaculatory duct (not part of the app)

Isolated on branch `claude/stage2-male-anatomy`. Not referenced by the asset manifest, objectMap, records or any code. Nothing here ships. Delete the folder to remove it.

## Files
- `hubmap-ejaculatory-duct-demo.glb`: the two ducts, simplified to 2,000 triangles each, in the app frame (metres), nodes `ejaculatory-duct-right` and `ejaculatory-duct-left`.
- `side_by_side.png`: current app model, HuBMAP set, and overlay.
- `findings.json`: measurements. `register_and_render.py`, `mesh_tests.py`: scripts (paths point to a local clone of the HuBMAP releases and to Z-Anatomy data used for measurement).

## Licence and attribution
- Source: HuBMAP Human Reference Atlas, "3D Reference Organ for Prostate, Male" v1.1, `VH_M_Prostate.glb`, release HBM229.TSCH.665 (DOI 10.48539/HBM229.TSCH.665), from the ccf-releases repository.
- Licence: CC BY 4.0 (stated on the release page for this exact asset). Creators named there: Kristen Browne and Heidi Schlehlein; reviewer Douglas Strand. Data from the Visible Human Male, provided by the US National Library of Medicine.
- Changes made (CC BY 4.0 requires saying so): node `VH_M_ejaculatory_duct` split into its two ducts, axes rotated to the app frame, uniformly scaled 0.945 and shifted to the app's prostate centre, and decimated to 2,000 triangles each.
- If ever integrated, the credits page must carry this attribution and the change note.

## Findings (details in `findings.json`)
- Geometry: two watertight, consistently wound components, no degenerate faces. Source has 66,688 triangles for about 2.2 cm of duct, far too dense for the app; at 2,000 triangles each the largest deviation is about 0.11 to 0.13 mm.
- Scale: each duct is about 22 mm long and about 0.4 mm mean diameter after scaling. Length fits the textbook figure of about 2 cm; the calibre is thin, so it would be almost invisible on a phone unless drawn thicker (a display change an anatomist should approve).
- Orientation and position: with centre and uniform-scale registration only, 100 percent of sampled duct points lie inside the app's prostate. The ducts run from the posterior-superior surface, where the vesicle bases sit, forward and down through the gland. Plausible, not expert-checked. The app's prostate is a smooth egg, the HuBMAP gland has a real shape, so the fit is approximate (gland extents differ: HuBMAP 3.0 x 3.1 x 3.6 cm, app 3.6 x 3.3 x 2.3 cm).
- Left/right: the file's own labels are inconsistent (prostate zones named L sit at +x; the vas deferens named L sits at -x). The ejaculatory duct is one node holding both ducts, so right/left here was assigned by position (negative x is the patient's right in the app frame), not by the file's labels. Needs expert confirmation.
- Selection and isolation (geometry only, not in the app): the two ducts are separate, named, separable nodes, so isolating one is possible. With the prostate opaque none of the test rays picked a duct first; the duct is only pickable when the prostate is hidden or made transparent, and then it is a very thin target.
- Not usable from the same file: the vas deferens are fragments (about 4 to 5 cm, open meshes) and the seminal vesicle is a single fused, open mesh.

## Decision needed
Integration would need: a thicker display calibre, a transparent-prostate or isolate view for picking, the draft `ejaculatory-duct` record added, and an anatomist's check of placement and left/right.
